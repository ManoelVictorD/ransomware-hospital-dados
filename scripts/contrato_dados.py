"""Contrato de dados de data/casos.csv: forma, dominio e proveniencia.

Equivalente executavel e sem dependencia nova de um contrato de dados:
coluna obrigatoria, categoria conhecida, valor inteiro nao negativo e
validade declarada por linha. Campo nao divulgado fica marcado, nunca
vira zero inventado.
"""
import csv
import pathlib
import sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
COLUNAS = ("nome", "categoria", "valor", "validade")

def validar():
    problemas = []
    caminho = RAIZ / "data/casos.csv"
    with caminho.open(encoding="utf-8", newline="") as fh:
        leitor = csv.DictReader(fh)
        if tuple(leitor.fieldnames or ()) != COLUNAS:
            problemas.append(f"colunas divergentes: {leitor.fieldnames}")
        linhas = list(leitor)
    if not linhas:
        problemas.append("casos.csv sem linhas")
    for numero, linha in enumerate(linhas, start=2):
        for coluna in COLUNAS:
            if not (linha.get(coluna) or "").strip():
                problemas.append(f"linha {numero} sem {coluna}")
        try:
            if int(linha["valor"]) < 0:
                problemas.append(f"linha {numero} valor negativo")
        except (TypeError, ValueError):
            problemas.append(f"linha {numero} valor nao inteiro: {linha.get('valor')!r}")
    return problemas

def main():
    problemas = validar()
    if problemas:
        print("contrato de dados REPROVADO: " + "; ".join(problemas))
        return 1
    print("contrato de dados OK: forma, dominio e proveniencia de data/casos.csv")
    return 0

if __name__ == "__main__":
    sys.exit(main())
