# Especialistas e arsenal aplicado: ransomware-hospital-dados

Arsenal é para aplicar. Cada referência abaixo sustentou uma decisão
deste produto, com a evidência nomeada no repositório. Referências
de 31/12/2026 vêm da fila A108 da varredura do arsenal.

| Referência estudada | Decisão que ela sustentou | Evidência no produto |
|---|---|---|
| d3/d3 | Visualização sob medida da série de parada e restauração | assets/dashboard.js |
| spiculedata/saiku (A108) | Análise multidimensional com filtros, ranking e distribuição | abas e filtros do dashboard em index.html |
| apache/spark | Agregação reproduzível com campo não divulgado preservado | src/ransomware_dados.py e src/analise.py |
| bruin-data/dac (A108) | Qualidade e proveniência declaradas por registro | aba Metodologia e data/casos.csv |

N/A nomeado: referência de 3D imersivo da varredura A108 não se aplica
a este tipo sem superfície 3D; identidade e acessibilidade dela entram
pelos critérios A92/A100/A101 já aplicados na vitrine.

## Vereditos ESP-01 a ESP-21 (correção de 31/12/2026)

Cadeia referência, decisão e evidência por disciplina, amarrada à
árvore publicada e revalidada nesta correção. Arsenal aplicado neste
produto: d3/d3 (série de parada e restauração), spiculedata/saiku A108 (filtros e ranking), apache/spark (agregação reproduzível) e bruin-data/dac A108 (proveniência). Push novo invalida o veredito afetado.

- ESP-01 Produto e requisitos: PASSA. dor nomeada e recorte declarado: incidente hospitalar contado sem parada, restauração e atendimento afetado comparáveis, com campo não divulgado virando zero inventado; evidência no README e nos dados com fonte e validade.
- ESP-02 Arquitetura de software: PASSA. núcleo puro testável em `src/ransomware_dados.py` com bordas finas de interface e CLI quando há; evidência na suíte `python3 -m unittest discover -s tests`.
- ESP-03 UX, UI e design system: PASSA. identidade própria com tokens, sem arquétipo repetido; evidência em docs/DESIGN.md e no gate visual de três larguras.
- ESP-04 Front-end: PASSA. DOM sem innerHTML com dado externo, console silencioso e foco visível; evidência no gate visual e nos testes de interface.
- ESP-05 Back-end e API: N/A. sem servidor próprio neste produto; a superfície é local e a validação fica no núcleo testado.
- ESP-06 Dados e BI: PASSA. dado com fonte, data, validade e frescor que reprova ao vencer; campo não publicado nunca vira zero inventado.
- ESP-07 Mobile e PWA: PASSA. matriz de larguras de 320 a 1920 px sem rolagem horizontal, alvo de toque de 44 px e estados completos.
- ESP-08 Desktop: N/A. sem aplicativo desktop; web, CLI e firmware quando há cobrem a superfície declarada.
- ESP-09 IoT e embarcado: N/A. sem firmware nem hardware neste produto.
- ESP-10 Cloud, DevOps e SRE: PASSA. Pages com uptime horário, runbook de operação específico em docs/RUNBOOK.md, actions por SHA e drill de rollback.
- ESP-11 Segurança ofensiva: PASSA. fuzz de entrada hostil e suíte adversária da superfície; achado de scanner corrigido na causa, nunca dispensado sem correção.
- ESP-12 Segurança defensiva e AppSec: PASSA. CodeQL e Semgrep, segredos em histórico com Gitleaks e TruffleHog, Dependabot e push protection conferidos.
- ESP-13 Privacidade, LGPD e governança: PASSA. sem coleta e sem dado pessoal persistido em servidor; PRIVACY.md declara o recorte e a auditoria guarda só contagens quando há API.
- ESP-14 QA e testes: PASSA. matriz A65 com unidade, fuzz, mutação dirigida, contrato e gate visual conforme a superfície; evidência em `python3 -m unittest discover -s tests` e no CI.
- ESP-15 Performance: PASSA. orçamento de performance medido no CI e página leve sem imagem pesada; evidência no script de budget do repo.
- ESP-16 Acessibilidade: PASSA. axe sem critical ou serious, contraste, foco visível, movimento reduzido e cores forçadas do sistema na folha de estilo.
- ESP-17 Código limpo e higiene: PASSA. lint e tipos verdes no CI, sem monolito de interface e sem travessão nos materiais.
- ESP-18 Documentação e DX: PASSA. README com exemplo, THREAT-MODEL com catálogo A57 a A64, matriz A65, runbook e llms.txt quando presente.
- ESP-19 Release e supply chain: PASSA. SBOM no CI, actions fixadas por SHA e Socket quando o workflow roda; evidência nos workflows versionados.
- ESP-20 Observabilidade e incidente: PASSA. uptime horário, security.txt publicado, issue de alerta e runbook com subida, saúde, diagnóstico, rollback e escalação.
- ESP-21 Dados, ML e IA Aplicada: PASSA. sem modelo nem inferência escondida: regra determinística com fonte oficial e validade; IA Aplicada aqui é automação conferível, não caixa-preta.
