# HEIMDALL · rodadas (21/12/2026)

Rodadas em material real, sem conta no Grafana (o Matheus ainda não criou a conta e nada foi ligado).

## r1 · A cota dos projetos (`r1-cota-dos-projetos/`)
- **Cenário A, vigiar tudo:** 10 sites a cada 5 min e 5 projetos do Supabase = 86.400 testes de API (86% do grátis, acima da margem de 80%) e cerca de 7.900 séries (79%, estimativa). Cabe, mas no limite: qualquer site novo ou teste a cada 1 min passa do grátis.
- **Cenário B, só quem dá certo:** 3 projetos em 2 locais e a rotina do Holofote = 60.480 testes (60%) e cerca de 3.280 séries (33%). Sobra para crescer.
- **Lição:** a regra do Matheus ("opção de expansão para projeto que está tendo sucesso", 21/12/2026) também é a conta que fecha: vigiar tudo come o plano grátis sem trazer nada para o projeto que ainda está validando.
- Os nomes do cenário B são exemplo: quem está no degrau 1 é o Matheus que diz (seção 8).

## r2 · O papel só leitura (`r2-papel-leitura/`)
- `modelos/papel_leitura.sql` rodou num Postgres 16 local com um esquema `cron` de mentira (3 rotinas, uma parada há 120 min, uma com falha nas últimas 24 h).
- `painel.rotinas` deu as 3 linhas certas; o papel não leu `public.conversas` (permission denied) e não gravou nada (`read-only transaction`).
- **Lição:** `set role` não aplica os ajustes do papel (`statement_timeout` deu 0); eles valem só no login. Por isso a conferência do modelo agora é pelo login de verdade (`saida_login.txt`: 5s e read only on).

## r3 · O painel oficial do Supabase (`r3-painel-oficial-supabase/`)
- `conferir_painel.py` no `dashboard.json` do `supabase/supabase-grafana` (MIT, baixado em quarentena em 21/12/2026, 282 KB): 93 painéis, 0 FALHA, 56 AVISO (54 gráficos sem unidade, uid fixo, 93 painéis).
- **Lição:** o painel oficial é bom de diagnóstico (abre quando algo deu errado) e ruim de vigia (ninguém olha 93 gráficos). A vigia é o `modelos/painel_vigia.json` com 4 perguntas; o oficial entra pelo botão do Supabase, como está, só para consulta.
