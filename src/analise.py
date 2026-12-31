"""Análise reproduzível a partir de data/casos.csv (sem dependência)."""
from __future__ import annotations

import csv
import json
import pathlib

from ransomware_dados import avaliar

if __name__ == "__main__":
    caminho = pathlib.Path(__file__).resolve().parent.parent / "data/casos.csv"
    casos = [{"nome": l["nome"], "dias_parada": float(l["valor"]),
              "backup": None, "vazamento": None}
             for l in csv.DictReader(caminho.open(encoding="utf-8"))]
    print(json.dumps(avaliar({"casos": casos}), ensure_ascii=False, indent=2))
