import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / 'src'))
import unittest

from ransomware_dados import avaliar

CASOS = [
    {"nome": "CAISM-Unicamp", "dias_parada": 3, "backup": True,
     "vazamento": False},
    {"nome": "demonstrativo B", "dias_parada": 7, "backup": True,
     "vazamento": True},
    {"nome": "demonstrativo C", "dias_parada": None, "backup": False,
     "vazamento": None},
]


class TestRansomware(unittest.TestCase):
    def test_estatisticas(self):
        r = avaliar({"casos": CASOS})
        self.assertEqual(r["parada_media_dias"], 5.0)
        self.assertEqual(r["parada_mediana_dias"], 5.0)
        self.assertEqual(r["parada_max_dias"], 7.0)

    def test_nao_divulgado_nao_vira_zero(self):
        self.assertEqual(avaliar({"casos": CASOS})["parada_nao_divulgada"], 1)

    def test_backup_e_sem_vazamento(self):
        r = avaliar({"casos": CASOS})
        self.assertEqual((r["restaurados_por_backup"], r["sem_vazamento"]), (2, 1))

    def test_vazio(self):
        self.assertTrue(avaliar({"casos": []})["vazio"])
