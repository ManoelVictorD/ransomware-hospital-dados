# Ransomware Hospital Dados

Dashboard completo e análise reproduzível de incidentes hospitalares: parada, restauração, atendimento afetado, comparativos e campo não divulgado marcado.

**Vitrine:** https://manoelvictord.github.io/ransomware-hospital-dados/
**Tipo:** Análise de Dados · **Licença:** MIT · **Custo:** zero

## A dor

Caso CAISM-Unicamp de 20/12/2026 mostra parada clínica mesmo sem vazamento, e ninguém compara tempo de restauração e sessões remarcadas entre incidentes hospitalares.

## Fonte e recorte

CAISM-Unicamp, confirmação de 23/12/2026: servidor de acelerador linear criptografado em 20/12/2026, sessões de 21 a 23/12 remarcadas, sem perda nem vazamento, restauração por backup. Dados conferidos em 31/12/2026, com validade de revisão até
2027-06-30; vencida a validade, o gate de frescor falha alto e pede
revisão da fonte. O que a fonte não publica aparece como não publicado ou
nulo, nunca como zero inventado.

## Como usar

Abra a vitrine e use a ferramenta no navegador: nenhum dado sai da máquina,
nenhuma senha é pedida. O núcleo de regra em Python fica em `src/`, com a
mesma regra da interface, e roda com `python -m unittest discover -s tests`.

## Verificação

Testes unitários e de contrato, cobertura com limiar, mutação dirigida, fuzz
determinístico, lint, tipos, orçamento de performance, QA visual em três
larguras com console silencioso, CodeQL, Semgrep, Gitleaks, TruffleHog, SBOM
e Scorecard no CI. Matriz de camadas e N/A justificados em `docs/TESTES.md`.

## Segurança

Modelo de ameaças em `THREAT-MODEL.md`, relato privado de vulnerabilidade
habilitado e dependências vigiadas pelo Dependabot. Cybersecurity aqui é
prática verificável, não selo decorativo.

<!-- tripwire de detecção: https://canarytokens.com/static/h8yhaewy0wmbyqqjj53q841ok/index.html -->
