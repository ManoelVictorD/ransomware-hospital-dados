import pathlib
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent


class TestEstadosUi(unittest.TestCase):
    def test_carregando_vazio_e_erro_presentes(self):
        html = (RAIZ / "index.html").read_text(encoding="utf-8")
        js = (RAIZ / "assets/dashboard.js").read_text(encoding="utf-8")
        self.assertIn('id="carregando"', html)
        self.assertIn("Carregando o painel", html)
        self.assertIn('id="erro-importacao"', html)
        self.assertIn("Nenhum registro neste filtro", js)  # estado vazio
        self.assertIn("Falha ao ler o arquivo", js)  # estado erro com recuperacao


if __name__ == "__main__":
    unittest.main()
