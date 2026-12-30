-- HEIMDALL · papel_leitura.sql (v1.0, 21/12/2026)
-- Papel SÓ LEITURA para o Grafana ler um projeto do Supabase, vendo apenas as visões do esquema `painel`.
-- Rodar no SQL Editor do projeto (é arquivo novo numerado no repositório do projeto: copie para supabase/ com o
-- próximo número). Nunca re-rodar pedaço solto. O Thomas confere antes (HEIMDALL, seção 2).
-- No Grafana: fonte de dados PostgreSQL, endereço do POOLER do Supabase (Supavisor, modo sessão, porta 5432,
-- que tem IPv4), usuário `grafana_leitura.<ref do projeto>`, senha no cofre do Grafana, SSL obrigatório.

-- 1) o papel: entra, só lê, nunca demora
do $$ begin
  if not exists (select 1 from pg_roles where rolname = 'grafana_leitura') then
    -- troque a senha antes de rodar (gen_random_uuid() no SQL Editor e guarde só no cofre do Grafana)
    create role grafana_leitura login password 'TROQUE-ANTES-DE-RODAR' noinherit;
  end if;
end $$;
alter role grafana_leitura set default_transaction_read_only = on;
alter role grafana_leitura set statement_timeout = '5s';
alter role grafana_leitura set idle_in_transaction_session_timeout = '10s';
alter role grafana_leitura connection limit 3;

-- 2) o esquema das visões do painel (só contagens e estados, nunca dado de pessoa)
create schema if not exists painel;
revoke all on schema public from grafana_leitura;
grant usage on schema painel to grafana_leitura;

-- 3) a visão das rotinas do pg_cron: a última vez que cada uma rodou, como terminou e quantas falharam em 24 h.
--    Serve para o alerta "rotina parada" (o 5º sinal da casa). Requer a extensão pg_cron (o Supabase tem).
create or replace view painel.rotinas as
select j.jobname                                                  as rotina,
       j.schedule                                                 as quando,
       max(d.end_time)                                            as ultima_vez,
       (array_agg(d.status order by d.end_time desc nulls last))[1] as ultimo_status,
       count(*) filter (where d.status = 'failed'
                          and d.end_time > now() - interval '24 hours') as falhas_24h,
       round(extract(epoch from (now() - max(d.end_time))) / 60)::int as minutos_desde
from cron.job j
left join cron.job_run_details d on d.jobid = j.jobid
                                 and d.end_time > now() - interval '7 days'
group by j.jobname, j.schedule;

grant select on painel.rotinas to grafana_leitura;

-- 4) exemplo de visão do produto (troque pela tabela do projeto): pedidos por hora e por estado, SEM coluna de pessoa.
-- create or replace view painel.pedidos_hora as
-- select date_trunc('hour', criado_em) as hora, status, count(*) as quantos
-- from public.<tabela> where criado_em > now() - interval '14 days' group by 1, 2;
-- grant select on painel.pedidos_hora to grafana_leitura;

-- Conferência (rodar como o papel): set role grafana_leitura; select * from painel.rotinas; reset role;
-- Desfazer: drop schema painel cascade; drop role grafana_leitura;
