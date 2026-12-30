# HEIMDALL · scripts

Biblioteca padrão do Python, sem rede, sem executar nada do que leem. Cada um tem `--testar` (35 testes ao todo em 21/12/2026: 19 + 7 + 9). Rodar com `python3 -I`.

| Script | Para quê |
| :---- | :---- |
| `conferir_painel.py painel.json [--proibir a,b] [--json]` | Antes de importar ou guardar um painel ou regras de alerta (JSON): segredo, dado sensível, consulta que escreve, alerta sem o que fazer ou sem destino (FALHA); SQL sem filtro de tempo, sem título, uid fixo, atualização abaixo de 1 min, mais de 30 painéis, gráfico sem unidade (AVISO). Lê os esquemas v1 e v2 do Grafana 13 |
| `cota.py inventario.json [--json]` | Se a vigia planejada cabe no Grafana Cloud Free (séries, testes de API e de navegador, usuários, logs, k6), com a margem de 80% da casa e as estimativas marcadas [CONFERIR] |
| `orcamento.py --slo 99.5 [--fora-min X \| --ruins N --total M] [--dias-passados D] [--alertas]` | O orçamento de erro do SLO em minutos, quanto já foi gasto, a velocidade de queima, VERDE, AMARELO ou VERMELHO pela política da casa, e os limites dos alertas por queima (duas janelas) |

Saída com FALHA (ou VERMELHO, no `orcamento.py`) termina com código 1. Mudança aqui roda o `--testar` dos três e vai ao Thomas se mexer na leitura de arquivo.
