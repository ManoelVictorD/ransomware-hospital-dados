# Runbook de operação: Ransomware Hospital Dados

Dashboard e análise reproduzível de incidentes hospitalares. Operação
aqui é integridade do dado: parada, restauração, atendimento afetado
e campo não divulgado marcado como não divulgado, nunca zero.

## Subida
Workflow de Pages monta a vitrine a partir de `index.html` e
`assets/`; a análise roda com `python3 -m unittest discover -s tests`
e `python3 scripts/quality.py` antes de publicar. Caso novo entra em
`data/casos.csv` com categoria, valor, validade e proveniência; linha
sem fonte não sobe. Confira abas, filtros, ranking e metodologia no
gate visual em três larguras.

## Saúde e qualidade do dado
Uptime horário na vitrine e no security.txt. Contrato de dados em
`scripts/contrato_dados.py` reprova linha fora do domínio, e o frescor
reprova quando o recorte vence. Sinal de alerta: comparativo mudando
sem caso novo, que indica agregação em `src/analise.py` tocada sem
teste, e importação do usuário gerando erro em série, que costuma ser
CSV com coluna trocada e a mensagem precisa dizer isso.

## Diagnóstico
Número estranho no painel: reproduza pela análise em Python com o
mesmo filtro e compare com o CSV; divergência entre dashboard e
análise é defeito, não arredondamento. Campo vazio virando zero:
procure a conversão em `assets/dashboard.js` e em
`src/ransomware_dados.py`, porque não divulgado é informação. Página
com rolagem horizontal em tablet já aconteceu e o gate visual existe
para não repetir.

## Rollback
Dado errado publicado: reverta o commit do CSV e da análise juntos,
republique e registre o período em que o número errado esteve no ar.
Código ruim sem dado novo: reverta só o código. Nunca corrija caso
histórico em silêncio; correção de caso é linha nova com proveniência
e nota na metodologia.

## Escalação
Fonte nova ou correção de caso escala para conferência da fonte
primária citada, com data. Segurança pelo relato privado; queda da
vitrine pela issue de uptime. Mantenedor só fecha com dashboard,
análise e CSV concordando no mesmo filtro.
