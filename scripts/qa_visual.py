"""QA visual: screenshot desktop/tablet/mobile com baseline, axe sem
critical/serious, console limpo e regressão visual por pixel."""
import functools
import http.server
import pathlib
import sys
import threading

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "reports/qa-visual"
BASELINES = RAIZ / "tests/visual"
AXE = RAIZ / "tools-axe/node_modules/axe-core/axe.min.js"
LARGURAS = [("desktop", 1440, 900), ("tablet", 834, 1112), ("mobile", 390, 844)]


class Silencioso(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


def main() -> int:
    SAIDA.mkdir(parents=True, exist_ok=True)
    # HTTP local, nao file://: sob file:// o axe tenta ler o CSS por XHR e
    # o navegador bloqueia por CORS, gerando erro de console que nao e da
    # pagina. Servir como em producao mantem o console limpo de verdade.
    manipulador = functools.partial(Silencioso, directory=str(RAIZ))
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), manipulador)
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    url = f"http://127.0.0.1:{servidor.server_address[1]}/index.html"
    erros = []
    falhas = []
    with sync_playwright() as pw:
        navegador = pw.chromium.launch()
        for nome, largura, altura in LARGURAS:
            contexto = navegador.new_context(
                bypass_csp=True, viewport={"width": largura, "height": altura})
            pagina = contexto.new_page()
            pagina.on("console", lambda m: erros.append(m.text)
                      if m.type == "error" else None)
            pagina.on("pageerror", lambda e: erros.append(str(e)))
            pagina.goto(url)
            pagina.wait_for_timeout(400)
            overflow = pagina.evaluate(
                "document.documentElement.scrollWidth > innerWidth + 1")
            if overflow:
                falhas.append(f"rolagem horizontal em {nome}")
            sem_rotulo = pagina.evaluate(
                "[...document.querySelectorAll('input,select,textarea')]"
                ".filter(e=>!e.closest('label')&&(!e.id||!document.querySelector(`label[for='${e.id}']`)))"
                ".length")
            if sem_rotulo:
                falhas.append(f"campo sem rótulo em {nome}: {sem_rotulo}")
            titulo = pagina.title()
            if not titulo:
                falhas.append(f"página sem título em {nome}")
            captura = SAIDA / f"{nome}.png"
            pagina.screenshot(path=str(captura), full_page=True)
            # axe real injetado da ferramenta versionada
            assert AXE.exists(), "axe-core ausente: rode npm ci --prefix tools-axe"
            pagina.add_script_tag(path=str(AXE))
            violacoes = pagina.evaluate(
                "async () => { const r = await window.axe.run(document,"
                " {resultTypes: ['violations']}); return r.violations"
                " .filter(v => ['critical','serious'].includes(v.impact))"
                " .map(v => v.id + ' (' + v.impact + ')'); }")
            if violacoes:
                falhas.append(f"axe {nome}: {violacoes}")
            # regressao visual: baseline versionada ou gravada p/ adocao
            baseline = BASELINES / f"baseline-{nome}.png"
            if baseline.exists():
                base = Image.open(baseline).convert("RGB")
                atual = Image.open(captura).convert("RGB")
                if base.size != atual.size:
                    falhas.append(
                        f"baseline {nome}: dimensao mudou {base.size} -> {atual.size}")
                else:
                    diff = ImageChops.difference(base, atual).convert("L")
                    diferentes = sum(1 for p in diff.getdata() if p > 25)
                    fracao = diferentes / (base.width * base.height)
                    if fracao > 0.005:
                        falhas.append(f"regressao visual {nome}: {fracao:.4%}")
            else:
                BASELINES.mkdir(parents=True, exist_ok=True)
                baseline.write_bytes(captura.read_bytes())
                print(f"baseline visual {nome} gravada para adocao")
            pagina.close()
            contexto.close()
        navegador.close()
    servidor.shutdown()
    if erros:
        falhas.append(f"console com erro: {erros}")
    if falhas:
        # Coleta todas as larguras antes de reprovar: uma falha nao esconde
        # as demais nem impede a captura dos outros viewports no artefato.
        print("qa visual REPROVADO:")
        for falha in falhas:
            print(f"- {falha}")
        return 1
    print("qa visual ok: 3 larguras, sem overflow, console limpo, rótulos ok")
    return 0


if __name__ == "__main__":
    sys.exit(main())
