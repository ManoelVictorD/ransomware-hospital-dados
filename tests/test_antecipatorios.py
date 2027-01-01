import pathlib
import sys
import unittest

RAIZ = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

from src.ransomware_dados import avaliar


class TestAntecipatorios(unittest.TestCase):
    def test_metamorfico_caso_sem_parada_divulgada_nao_muda_media(self):
        base = {"casos": [{"dias_parada": 4, "backup": True, "vazamento": False}]}
        com_nd = {"casos": base["casos"] + [{"dias_parada": None}]}
        self.assertEqual(avaliar(base)["parada_media_dias"],
                         avaliar(com_nd)["parada_media_dias"])
        self.assertEqual(avaliar(com_nd)["parada_nao_divulgada"], 1)

    def test_golden_vazio_e_media(self):
        self.assertTrue(avaliar({"casos": []})["vazio"])
        r = avaliar({"casos": [{"dias_parada": 2}, {"dias_parada": 6}]})
        self.assertEqual(r["parada_media_dias"], 4)
        self.assertEqual(r["parada_max_dias"], 6)


if __name__ == "__main__":
    unittest.main()
