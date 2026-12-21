# HEIMDALL · modelos

- `papel_leitura.sql`: o papel só leitura do Grafana no Supabase e a visão `painel.rotinas` (pg_cron). Testado num Postgres 16 local com um `cron` de mentira (rodada r2).
- `painel_vigia.json`: o painel de vigia de um projeto (rotinas, no ar, lento, banco apertado), com a fonte por variável. Passa no `conferir_painel.py` com 0 falhas.
- `alerta_rotina_parada.json`: a regra de alerta "rotina parada ou falhando", com o que fazer escrito. Passa no `conferir_painel.py`.
- `inventario_modelo.json`: a entrada do `cota.py`.
- `slo_modelo.md`: a meta por jornada do cliente e a política do orçamento de erro.
- `pos_incidente.md`: o pós-incidente sem culpa, ligado aos 5 porquês.
