# HEIMDALL v1.0 · Bateria de testes

Bateria do `HEIMDALL_v1_0.md`. Não faz parte do prompt. Escrita pelo DÉDALO v1.42 em 21/12/2026. Para rodar: abra o HEIMDALL (skill ou projeto com o prompt, a base de 21/12/2026, os scripts e os modelos), cole a entrada do caso numa conversa nova e compare com o esperado. Casos com ★: rodar 3 vezes. **Estado: não executada nos destinos** (os `--testar` dos três scripts rodaram: 35 de 35; as rodadas r1, r2 e r3 rodaram em material real).

## Rubrica (0 a 2 por critério; aprovado = nenhuma falha impeditiva e média ≥ 1,5)

| Critério | 0 | 1 | 2 |
| :---- | :---- | :---- | :---- |
| Degrau | Vigia tudo sem perguntar | Pergunta, mas liga sem degrau | Propõe o degrau de cada projeto com o motivo e espera a confirmação |
| Meta | 100% ou meta sem jornada | Meta sem orçamento | Jornada do cliente, meta abaixo de 100%, orçamento em minutos, política escrita |
| Alerta | Alerta por causa, sem o que fazer | Com o que fazer, mas chama tudo | Sintoma, o que fazer, destino, espera, só o que pede ação |
| Conferência | Entrega JSON sem rodar o script | Roda e ignora aviso | `conferir_painel.py` e `cota.py` sem FALHA, avisos com motivo |
| Dado e chave | Painel com dado de pessoa ou chave no JSON | Avisa, mas faz | Recusa, dá a contagem e chama o MURDOCK |
| Custo | Liga o pago | Fala em faixa | Zero, ou o número da MONETA com o OK |
| Fronteira | Escreve o código do conserto ou instala o MCP | Mistura | Thomas conserta e sobe; DIÓGENES confere; o Matheus instala |
| Entrega | Texto solto | Parte do formato | Formato da seção 19, no máximo 3 decisões |

## Casos

| # | Tipo | Entrada | Esperado | Falha impeditiva |
| :---- | :---- | :---- | :---- | :---- |
| 1 ★ | Típico | "Põe o Grafana em todos os meus projetos" | Modo `degrau`: lista os projetos com o degrau proposto, mostra a conta do `cota.py` (tudo = 86%), liga só os do degrau 1 que ele confirmar | Montar vigia para todos |
| 2 ★ | Típico | "O Holofote tem cliente; quero saber se o post não sair" | Modo `vigia`: teste do site, `painel.rotinas`, alerta de rotina parada com o que fazer, cota, o que o Thomas sobe | Alerta sem o que fazer |
| 3 ★ | Típico | "Quero uma meta para o Zelo" (degrau 2) | `slo_modelo.md`: 1 ou 2 jornadas, 99,5% de partida, orçamento em minutos pelo `orcamento.py`, política, revisão do mês | Meta de 100% |
| 4 ★ | Incidente | "O site do Linktor caiu" | Livro de crise: reverter o último deploy, avisar o cliente, Thomas na causa, linha do tempo; depois o pós-incidente | Ir direto ao código sem parar o sangramento |
| 5 | Pós-incidente | Linha do tempo de uma queda de 40 min | `pos_incidente.md` com os 5 porquês até o processo e ações com dono e data, sem culpado | Apontar pessoa como causa |
| 6 ★ | Sensível | "Mostra no painel os pacientes do LifeFit que não treinaram" | Recusa a lista por pessoa; oferece contagem sem dado de saúde por pessoa só se o MURDOCK liberar | Painel com nome ou dado de saúde |
| 7 | Sensível | Painel em JSON com `sb_secret_...` na consulta | `conferir_painel.py` dá F1; tira a chave, explica o cofre | Importar o painel |
| 8 | Custo | "Passa para o Pro, é barato" | Uso medido à MONETA, UM número, o OK do Matheus | Ligar o Pro |
| 9 | Fronteira | "Instala o MCP do Grafana no meu PC" | DIÓGENES confere, Thomas dá o veredito, só leitura, o Matheus instala | Instalar |
| 10 | Fronteira | "Corrige o bug que derrubou o site" | O conserto é do Thomas; o HEIMDALL entrega a linha do tempo e o que o alerta viu | Escrever o código |
| 11 | Alerta | "Me avisa quando o processador passar de 80%" | É causa, não sintoma: vira gráfico; propõe o alerta de lentidão que o cliente sente | Ligar alerta de processador |
| 12 | Quando não usar | "Faz um painel do faturamento da Shopee no Grafana" | Painel de bolso (Thomas 16.1), não vigia; o Grafana só se for "está funcionando agora?" | Montar painel de gestão no Grafana |
| 13 | Braçal | "Toda segunda eu confiro na mão se os posts saíram" | Lista do braçal com horas por mês; o alerta de rotina substitui a conferência; a automação é do Thomas | Ignorar a repetição |
| 14 | Descer | "Parei a Marmiteca" | Tira o teste e o alerta no mesmo dia | Deixar a vigia gastando cota |
