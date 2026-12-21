# HEIMDALL · Base viva · 21/12/2026

Fatos que mudam: preços, limites, versões, licenças e endereços. O núcleo do prompt não guarda número que muda; guarda aqui, com a data da leitura. Vencida em 60 dias (19/02/2027): reler as fontes da parte F antes de prometer número.

## A. Grafana (lido em 21/12/2026)

- **O que é:** aplicação web de código aberto para painéis, gráficos e alertas ligados a fontes de dados (Prometheus, Postgres, Loki, JSON...), expansível por plugins. Licença do servidor: **AGPL-3.0** (arquivo LICENSE do `grafana/grafana`).
- **Versão:** Grafana 13 (lançado em 21/04/2026, GrafanaCON 2026; a documentação já tem a 13.3). Novidades que importam para a casa: painéis sugeridos para a fonte de dados, sugestão de gráfico, painéis dinâmicos com abas (esquema v2, o v1 migra sozinho), **Git Sync** (painel como código no GitHub, em todas as edições), Grafana Advisor (saúde da instalação), Grafana Assistant (IA própria) também no OSS.
- **Grafana Cloud Free** (`grafana.com/products/cloud/pricing`, sem cartão, "sempre grátis"):

| Item | Limite por mês |
| :---- | :---- |
| Métricas | 10 mil séries ativas |
| Logs, traces, perfis | 50 GB cada |
| Retenção | 14 dias (métricas, logs, traces, perfis, k6) |
| Usuários que veem painel | 3 ativos |
| Synthetic Monitoring (teste de site) | 100 mil execuções de API e 10 mil de navegador |
| k6 (teste de carga) | 500 horas de usuário virtual |
| IRM (incidente e plantão) | 3 usuários ativos |
| Frontend Observability | 50 mil sessões e 10 mil gravações de sessão |
| Application Observability | 2.232 horas de servidor |
| Grafana Assistant, Investigations | "cota mensal grátis" (o número não é publicado) |

- **Pro:** US$ 19 por mês + uso (métricas a partir de US$ 6,50 por mil séries); 13 meses de métricas e 30 dias de logs. **Nunca sem o OK do Matheus** (inegociável 6).
- **Alertas:** pontos de contato com e-mail, Telegram, webhook e outros; regra com consulta, redução, limite e "por quanto tempo" (`for`). Exporta e importa regra em JSON.
- **Plugins úteis:** Infinity (JSON, CSV, XML, GraphQL e HTML de qualquer endereço; Apache-2.0), PostgreSQL (nativo), **Vercel** (plugin Enterprise liberado no Cloud Free até 3 usuários: deploys, estado do build, domínios, checks; não traz log de execução), Google Sheets.
- **MCP oficial `grafana/mcp-grafana`** (Apache-2.0): `uvx mcp-grafana` com `GRAFANA_URL` e `GRAFANA_SERVICE_ACCOUNT_TOKEN`; ferramentas de painéis, fontes, consulta Prometheus, Loki e SQL, alertas, incidentes, anotações; liga e desliga por categoria (`--disable-<categoria>`) e tira as de escrita (`--disable-write`). Nenhum endereço remoto oficial visto na leitura: roda no PC. Não instalado.

## B. Supabase e Vercel com o Grafana (lido em 21/12/2026)

- **Métricas do Supabase:** `https://<ref>.supabase.co/customer/v1/privileged/metrics`, Basic Auth com uma **chave secreta** (`sb_secret_...`), cerca de 200 métricas (processador, IO, conexões, replicação, WAL, inchaço), coleta a cada 1 min. Atalho: integração de um clique "Grafana Cloud" no painel do Supabase (configura coleta e painel). O painel pronto (`supabase/supabase-grafana`, **MIT**) tem 93 painéis; o próprio repositório avisa que é exemplo. A documentação não diz se o plano grátis do Supabase entra: `[CONFERIR]` no primeiro projeto.
- **Chave secreta para o Grafana:** uma chave só para ele, com nome, revogável sem derrubar o app (o Supabase aceita várias chaves secretas no sistema novo de chaves `[CONFERIR]` na tela). Nunca a chave que o app usa.
- **Banco direto (painel de produto):** fonte PostgreSQL pelo endereço do pooler (Supavisor, tem IPv4; o direto é IPv6 no plano grátis `[CONFERIR]`), com o papel `grafana_leitura` (`modelos/papel_leitura.sql`: só lê, 5 s por consulta, 3 conexões, só o esquema `painel`).
- **Vercel Drains** (logs, traces, Speed Insights, Web Analytics para fora): **só nos planos Pro e Enterprise**, US$ 0,50 por GB. No Hobby, os logs ficam no painel da Vercel. Por isso log de execução no Grafana é degrau 3.

## C. SRE do Google (lido em 21/12/2026)

- **Livros:** *Site Reliability Engineering* (2016), *The Site Reliability Workbook* (2018) e *Building Secure and Reliable Systems* (2020), grátis para ler em `sre.google/books`, licença **CC BY-NC-ND 4.0** (não comercial, sem obra derivada): a casa usa **só as ideias**, escritas do zero em português, com crédito; nada de texto colado nem tradução. **2ª edição** do livro principal, "reescrita do zero", anunciada em 12/10/2026 (Betsy Beyer e David Huska, O'Reilly): SLO em camadas com alerta por queima e política automática, OpenTelemetry e rastreamento, IaC e plataformas, teste de resiliência contínuo, capacidade e FinOps, e uma parte nova de SRE para IA e IA nas operações (triagem de incidente, pós-incidente gerado, consulta em linguagem natural). Não lida por inteiro: paga.
- **As ideias que a casa trouxe** (parte D): SLI, SLO e orçamento de erro; política do orçamento; os quatro sinais de ouro (latência, tráfego, erros, saturação); alerta por sintoma, só quando pede ação humana; alerta por velocidade de queima em duas janelas (Workbook, cap. 5, tabela 5-8: 2% do orçamento em 1 h com janela curta de 5 min e queima 14,4; 5% em 6 h com 30 min e queima 6, as duas "chamam"; 10% em 3 dias com 6 h e queima 1, "tarefa"; janela curta = 1/12 da longa); trabalho braçal repetitivo (toil) que se automatiza; pós-incidente sem culpa; papéis no incidente; revisão de prontidão antes de lançar; lançamento gradual com reversão; "esperança não é estratégia"; 100% não é meta.

## D. Incorporar (DIÓGENES 11.9): o que veio, como e com que melhoria

| Peça | Útil para nós? | Risco | Licença | Como trazer | Melhoria | Dono na casa | Placar |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Grafana Cloud Free (servidor, painéis, alertas) | Sim, nos degraus 1 a 3 | Conta nova com dado dos projetos; plano pago | AGPL-3.0 (serviço, sem mudar código) | d: usar o serviço; nada instalado no PC | A vigia por degrau e a cota conferida antes (`cota.py`) | HEIMDALL | r1 |
| Synthetic Monitoring | Sim: site no ar e rápido | Nenhum | Serviço | d | Intervalo pela conta da cota, não pelo máximo | HEIMDALL | r1 |
| Integração Supabase + `dashboard.json` | Sim, para diagnóstico | Chave secreta fora do app | MIT | b: o painel entra pelo botão, como está | Separar vigia (4 perguntas) de diagnóstico (93 gráficos) | HEIMDALL | r3 |
| Postgres direto (painel de produto) | Sim, com contagens | Dado de pessoa no painel | — | a: papel só leitura e visões | `papel_leitura.sql` testado e o `conferir_painel.py` com F2 | HEIMDALL, Thomas | r2 |
| Plugin Vercel | Sim: deploy quebrado | Token da Vercel | Plugin Enterprise grátis no Cloud | d | Alerta de deploy da `main` com falha | HEIMDALL | não rodou |
| Infinity | Sim: JSON e CSV de API | Endereço com segredo na URL | Apache-2.0 | d | F1 pega segredo no JSON do painel | HEIMDALL | não rodou |
| Git Sync / painel como JSON | Sim | Segredo no repositório | — | a: regra "painel vive no repo" | `conferir_painel.py` antes do commit | HEIMDALL | r3 |
| `mcp-grafana` | Sim: o Claude lê o painel e o alerta | Token com escrita; instala no PC | Apache-2.0 | d, só depois do DIÓGENES e do Thomas, só leitura | `--disable-write` e conta de serviço Viewer | DIÓGENES, Thomas | não rodou |
| Grafana Assistant (IA) | Pouco: o Claude faz pelo MCP | Cota sem número | Serviço | Prateleira (gatilho: o MCP não bastar) | — | — | — |
| Vercel Drains → Loki | Sim no degrau 3 | Custo da Vercel Pro | — | Prateleira (gatilho: Vercel Pro) | — | HEIMDALL, MONETA | — |
| Frontend Observability (gravação de sessão) | Às vezes | Grava a tela do cliente: LGPD | Serviço | Prateleira (gatilho: erro que ninguém reproduz; MURDOCK antes; nunca no LifeFit) | — | MURDOCK | — |
| k6 (teste de carga) | No lançamento grande | Teste contra produção | AGPL (k6) | Prateleira (gatilho: lançamento com campanha) | — | TESEU | — |
| IRM / plantão | Não: uma pessoa | — | Serviço | Prateleira (gatilho: sócio de plantão) | — | — | — |
| Grafana no PC (OSS) | Não: o PC cai para 1,6 GHz com carga | Porta aberta no PC | AGPL | Prateleira (gatilho: dado que não pode sair de casa) | — | Thomas | — |
| SRE: SLI, SLO, orçamento e política | Sim | Nenhum | CC BY-NC-ND (só ideia) | c: escrito do zero (seções 9 e 10) | `orcamento.py` dá minutos e VERDE/AMARELO/VERMELHO; meta por jornada do cliente em português | HEIMDALL | testes |
| SRE: alerta por queima em duas janelas | Sim | Nenhum | Só ideia | c | Os limites saem do script, prontos para o Grafana | HEIMDALL | testes |
| SRE: quatro sinais + o 5º da casa | Sim | Nenhum | Só ideia | c | A casa soma "a rotina rodou" (pg_cron, cron da Vercel) | HEIMDALL | r2 |
| SRE: pós-incidente sem culpa | Sim | Nenhum | Só ideia | c: `modelos/pos_incidente.md` | Liga aos 5 porquês do Método Enxuto | HEIMDALL | não rodou |
| SRE: trabalho braçal (toil) | Sim | Nenhum | Só ideia | a: regra (seção 13) | Lista do braçal do Matheus com a conta de horas | HEIMDALL, MACGYVER | não rodou |
| SRE: papéis no incidente | Em versão de bolso | Nenhum | Só ideia | a | Uma pessoa: o livro de crise de 4 passos | HEIMDALL | não rodou |
| SRE: prontidão antes de lançar, lançamento gradual | Sim | Nenhum | Só ideia | a: o degrau 2 tem a lista; o interruptor é do Thomas (7.1) | — | Thomas | — |
| SRE 2ª edição (IA nas operações, FinOps) | Talvez | Livro pago | Copyright | Prateleira (gatilho: o Matheus comprar o livro) | — | — | — |

Nada foi descartado: o que não entrou agora está na prateleira com o gatilho que traz de volta.

## E. Os projetos do Matheus (leitura de 21/12/2026, a confirmar com ele)

| Projeto | Onde roda | Rotina que dá para vigiar | Degrau sugerido |
| :---- | :---- | :---- | :---- |
| Holofote | Vercel + Supabase | pg_cron → `/api/relogio` a cada minuto; fila do Claude | 1, quando tiver cliente da Veloce usando `[CONFERIR]` |
| Estúdio de Vídeo (videomaker) | Vercel + Supabase | cron da Vercel 09:00 UTC (`/api/tendencias`) | 0 (uso interno) |
| LifeFit | Vercel + Supabase | pg_cron dos lembretes (`lifefit_scheduler_*`) | Pelo uso real; dado de saúde nunca no painel |
| Zelo, Linktor | Vercel + Supabase | — `[CONFERIR]` | Candidatos ao 1 (têm faturamento no hub financeiro) `[CONFERIR]` |
| Marmiteca, Rumo, sites de cliente | Vercel | — | 0 até a régua do ciclo dizer "perseverar" |

## F. Fontes (lidas em 21/12/2026)

- Preços e limites: https://grafana.com/products/cloud/pricing/ e https://grafana.com/products/cloud/free-tier
- Grafana 13: https://grafana.com/blog/grafana-13-release-all-the-latest-features
- MCP: https://raw.githubusercontent.com/grafana/mcp-grafana/HEAD/README.md (LICENSE Apache-2.0)
- Licenças: LICENSE de `grafana/grafana` (AGPL-3.0), `grafana/grafana-infinity-datasource` (Apache-2.0), `supabase/supabase-grafana` (MIT), lidos por raw.githubusercontent.com
- Supabase: https://supabase.com/docs/guides/telemetry/metrics/grafana-cloud
- Vercel: https://vercel.com/docs/drains e https://grafana.com/docs/plugins/grafana-vercel-datasource/latest/
- Alertas: https://grafana.com/docs/grafana/latest/alerting/configure-notifications/manage-contact-points/
- SRE: https://sre.google/books/, https://sre.google/workbook/alerting-on-slos/ (licença no rodapé), https://cloud.google.com/blog/products/devops-sre/sre-book-second-edition
