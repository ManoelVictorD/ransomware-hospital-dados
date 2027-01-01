"""Injecao de falha de rede do verificador de links (baseline A132).

Equivalente gratuito ao toxiproxy para esta superficie: servidor HTTP
local descartavel simula latencia, corte e timeout na rota de
sonda, provando retry com limite e degradacao visivel. O buzzer
local nunca depende da rede; o que se prova aqui e que o aviso remoto
falha nomeado, sem travar e sem sucesso silencioso.
Uso: python3 scripts/falha-rede-check.py
"""
from __future__ import annotations

import http.server
import socket
import sys
import threading
import time
import urllib.error
import urllib.request

TENTATIVAS_MAX = 3

class FalhaDeRedeVisivel(RuntimeError):
    pass

class Manipulador(http.server.BaseHTTPRequestHandler):
    cortes = 2
    def log_message(self, *args):
        pass
    def do_GET(self):
        if self.path == "/sonda-latencia":
            time.sleep(0.4)
            corpo = b'{"sonda": true, "via": "latencia"}'
        elif self.path == "/sonda-corte":
            if Manipulador.cortes > 0:
                Manipulador.cortes -= 1
                self.connection.shutdown(socket.SHUT_RDWR)
                self.connection.close()
                return
            corpo = b'{"sonda": true, "via": "apos_corte"}'
        elif self.path == "/sonda-lento":
            time.sleep(3)
            corpo = b'{"sonda": true, "via": "tarde"}'
        else:
            self.send_response(404); self.end_headers(); return
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(corpo)))
        self.end_headers()
        self.wfile.write(corpo)

def buscar(url, timeout):
    if not url.startswith("http://127.0.0.1:"):
        raise FalhaDeRedeVisivel(f"URL fora da allowlist local: {url}")
    ultimo = None
    for tentativa in range(1, TENTATIVAS_MAX + 1):
        abridor = urllib.request.OpenerDirector()
        abridor.add_handler(urllib.request.HTTPHandler())
        abridor.add_handler(urllib.request.HTTPDefaultErrorHandler())
        abridor.add_handler(urllib.request.HTTPErrorProcessor())
        try:
            with abridor.open(url, timeout=timeout) as resp:
                return resp.read()
        except (urllib.error.URLError, TimeoutError, ConnectionError, OSError) as erro:
            ultimo = erro
            if tentativa < TENTATIVAS_MAX:
                time.sleep(0.1 * tentativa)
    raise FalhaDeRedeVisivel(f"sonda sem resposta apos {TENTATIVAS_MAX} tentativas: {ultimo}")

def main():
    servidor = http.server.ThreadingHTTPServer(("127.0.0.1", 0), Manipulador)
    porta = servidor.server_address[1]
    threading.Thread(target=servidor.serve_forever, daemon=True).start()
    base = f"http://127.0.0.1:{porta}"
    falhas = []
    try:
        if b"latencia" not in buscar(base + "/sonda-latencia", 2):
            falhas.append("latencia dentro do limite nao entregou sonda")
        if b"apos_corte" not in buscar(base + "/sonda-corte", 2):
            falhas.append("corte nao foi superado pelo retry limitado")
        inicio = time.monotonic()
        try:
            buscar(base + "/sonda-lento", 0.5)
            falhas.append("timeout nao estourou no limite declarado")
        except FalhaDeRedeVisivel:
            if time.monotonic() - inicio > 5:
                falhas.append("timeout demorou demais para falhar visivel")
    finally:
        servidor.shutdown(); servidor.server_close()
    if falhas:
        print("REPROVADO: " + "; ".join(falhas)); return 1
    print("APROVADO: simula latencia, corte e timeout do sonda; retry limitado e degradacao visivel provados.")
    return 0

if __name__ == "__main__":
    sys.exit(main())
