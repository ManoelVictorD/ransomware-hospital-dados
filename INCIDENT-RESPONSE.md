# Resposta a incidente: Ransomware Hospital Dados

Incidente aqui é dado hospitalar errado no ar, vitrine fora do ar ou
relato de segurança. Não há servidor próprio nem dado pessoal de
paciente neste repositório; o dano possível é número errado orientando
decisão, e a resposta trata isso como prioridade.

## Detecção
Uptime horário, frescor e contrato de dados no CI, ZAP semanal e
relato privado do GitHub. Número divergente entre dashboard e análise
em Python é sinal de incidente até prova contrária.

## Contenção
Dado errado: reverta o commit do CSV e da análise juntos e republique
a vitrine pelo workflow de Pages. Vitrine comprometida ou com conteúdo
estranho: reverta para a árvore anterior conhecida e confira o título
servido e o security.txt antes de anunciar volta.

## Erradicação e recuperação
Corrija a causa na fonte: linha do CSV com proveniência, agregação em
`src/analise.py` com teste, ou conversão em `assets/dashboard.js` que
transformou não divulgado em zero. Recuperação só fecha com dashboard,
análise e CSV concordando no mesmo filtro e gate visual verde nas três
larguras.

## Comunicação e escalação
Registre na issue o período em que o número errado esteve no ar, o
commit da correção e a fonte conferida. Correção de caso histórico
nunca é silenciosa: linha nova com proveniência e nota na metodologia.
Segurança pelo canal privado; mantenedor único responde na issue até
o fechamento provado.
