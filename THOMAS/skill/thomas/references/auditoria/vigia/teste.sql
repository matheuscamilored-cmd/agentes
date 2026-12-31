-- Ataques de mentira contra a vigia, num Postgres local e vazio. Rodado pelo testar.sh.
\set ON_ERROR_STOP on
\set QUIET on
set client_min_messages = warning;
create table public._ok (n serial, nome text);
create function public.confere(nome text, ok boolean) returns void language plpgsql as $$ begin
  if ok is not true then raise exception 'FALHOU: %', nome; end if; insert into public._ok (nome) values (nome); end $$;
revoke all on function public.confere from public; revoke all on public._ok from public;

-- o app de mentira
create table public.perfis (id int primary key, email text, papel text default 'cliente', bio text);
alter table public.perfis enable row level security;
grant select, insert, update, delete on public.perfis to authenticated;
create policy dono on public.perfis for all to authenticated using (true) with check (id > 0);
insert into public.perfis select g, 'c' || g || '@exemplo.test', 'cliente' from generate_series(1, 200) g;
insert into public.perfis values (9999, 'helena.prado@exemplo.test', 'cliente');  -- a isca
update vigia.config set valor = 'Sistema de Teste' where chave = 'projeto';
select vigia.vigiar_papel('public.perfis', 'papel');
select vigia.vigiar_isca('public.perfis', 'email', 'helena.prado@exemplo.test');
select vigia.vigiar_massa('public.perfis', 50);
select vigia.vigiar_contas();
select vigia.aceitar_portas();
select confere('a lista de portas pega a política que libera tudo', exists (select 1 from vigia.portas where chave = 'politica_aberta:public.perfis:dono' and aceita));

-- 1. uso normal não toca
update public.perfis set bio = 'oi' where id = 5; insert into public.perfis values (300, 'novo@exemplo.test'); delete from public.perfis where id = 300;
update public.perfis set bio = 'lote' where id between 1 and 50;
select confere('uso normal não avisa', not exists (select 1 from vigia.avisos));

-- 2. cliente logado vira administrador (o ataque do campo a mais)
begin; set local role authenticated; set local request.jwt.claims = '{"sub":"7b1c0000-0000-4000-8000-000000000007"}';
update public.perfis set papel = 'Admin' where id = 7; commit;
select confere('virou administrador: avisa na hora', (select count(*) = 1 from vigia.avisos where tipo = 'virou_admin' and nivel = 'agora'));
select confere('guarda quem foi, só dentro do banco', exists (select 1 from vigia.eventos where tipo = 'virou_admin' and quem = 'u:7b1c0000-0000-4000-8000-000000000007'));
select confere('a mensagem saiu para o Telegram', (select count(*) = 1 from net.enviados where url like 'https://api.telegram.org/bot%/sendMessage'));
select confere('a mensagem diz sistema, onde e o que fazer', (select corpo ->> 'text' ~ 'Sistema: Sistema de Teste' and corpo ->> 'text' ~ 'Onde: public.perfis.papel' and corpo ->> 'text' ~ 'Faça primeiro:' from net.enviados limit 1));
select confere('a mensagem não leva dado de pessoa', (select not (corpo::text ~ '7b1c' or corpo::text ~ '@') from net.enviados limit 1));
select vigia.bater(); select vigia.bater();
select confere('o mesmo fato não toca duas vezes', (select count(*) = 1 from vigia.avisos where tipo = 'virou_admin'));

update public.perfis set papel = 'dono' where id = 8;
select confere('um segundo administrador logo depois espera o silêncio', (select count(*) = 1 from vigia.avisos where tipo = 'virou_admin'));
update vigia.avisos set quando = quando - interval '6 minutes'; update vigia.eventos set quando = quando - interval '6 minutes' where detalhe ->> 'linha' = '7';
select vigia.bater();
select confere('e não se perde: o relógio avisa depois', (select count(*) = 2 from vigia.avisos where tipo = 'virou_admin'));

-- 3. mexeram na isca
update public.perfis set bio = 'x' where id = 9999;
select confere('tocar na isca avisa', (select count(*) = 1 from vigia.avisos where tipo = 'isca_tocada'));
-- 4. apagão e tabela esvaziada
delete from public.perfis where id between 60 and 199;
select confere('apagar em massa avisa', (select count(*) = 1 from vigia.avisos where tipo = 'mudanca_em_massa'));
truncate public.perfis;
select confere('esvaziar a tabela avisa', (select count(*) = 1 from vigia.avisos where tipo = 'tabela_esvaziada'));

-- 5. portas: RLS desligada, tabela nova sem tranca, função de dono aberta, visão, usuário forte
alter table public.perfis disable row level security;
create table public.segredos (id int); grant select on public.segredos to anon;
create function public.vira_tudo() returns int language sql security definer as $$ select 1 $$; grant execute on function public.vira_tudo to anon;
create view public.todos as select * from public.perfis; grant select on public.todos to anon;
create role invasor login bypassrls;
select vigia.bater();
select confere('RLS desligada vira porta aberta', exists (select 1 from vigia.avisos where tipo = 'porta_abriu' and onde = 'sem_rls:public.perfis'));
select confere('tabela nova sem RLS vira porta aberta', exists (select 1 from vigia.avisos where tipo = 'porta_abriu' and onde = 'sem_rls:public.segredos'));
select confere('função de dono aberta', exists (select 1 from vigia.avisos where onde like 'funcao_aberta:%vira_tudo%'));
select confere('visão que pula a RLS', exists (select 1 from vigia.avisos where onde = 'visao_aberta:public.todos'));
select confere('usuário do banco que ignora a RLS', exists (select 1 from vigia.avisos where onde = 'papel_forte:invasor'));
select count(*) as antes from vigia.avisos where tipo = 'porta_abriu' \gset
select vigia.bater();
select confere('porta já avisada não repete', (select count(*) = :antes from vigia.avisos where tipo = 'porta_abriu'));
alter table public.perfis enable row level security; select vigia.bater();
select confere('porta fechada sai da lista', not exists (select 1 from vigia.portas where chave = 'sem_rls:public.perfis'));

-- 6. estrutura
select vigia.vigiar_estrutura();
create table public.nova (id int); drop table public.nova;
select confere('criar e apagar tabela fica registrado', (select count(*) >= 2 from vigia.eventos where tipo = 'estrutura_mudou' and onde = 'public.nova'));

-- 7. quem invade desliga o alarme
alter table public.perfis disable trigger vigia_papel; select vigia.bater();
select confere('desligar um gatilho avisa', exists (select 1 from vigia.avisos where tipo = 'vigia_desligado' and onde like '%perfis vigia_papel'));
drop trigger vigia_isca on public.perfis; select vigia.bater();
select confere('apagar um gatilho avisa', exists (select 1 from vigia.avisos where tipo = 'vigia_desligado' and onde like '%perfis vigia_isca'));

-- 8. contas do Auth
insert into auth.users values ('00000000-0000-4000-8000-000000000001', 'a@exemplo.test', 'h1', '{"provider":"email"}');
update auth.users set encrypted_password = 'h2';
update auth.users set raw_app_meta_data = '{"provider":"email","role":"admin"}';
select confere('troca de senha fica registrada sem avisar', exists (select 1 from vigia.eventos where tipo = 'senha_mudou') and not exists (select 1 from vigia.avisos where tipo = 'senha_mudou'));
select confere('admin pelo app_metadata avisa', exists (select 1 from vigia.avisos where tipo = 'virou_admin' and onde = 'auth.users.app_metadata'));

-- 9. o que o servidor conta: limite por pessoa
select vigia.registrar('sem_permissao', 'u:b', '/api/pedidos/123?token=abc') from generate_series(1, 9);
select vigia.registrar('sem_permissao', 'u:c', '/api/pedidos') from generate_series(1, 9);
select confere('9 recusas de duas pessoas ainda não avisam', not exists (select 1 from vigia.avisos where tipo = 'sem_permissao'));
select vigia.registrar('sem_permissao', 'u:b', '/api/pedidos/123?token=abc');
select confere('a 10ª da mesma pessoa avisa', (select count(*) = 1 from vigia.avisos where tipo = 'sem_permissao' and quem = 'u:b' and vezes = 10));
select confere('o "onde" perde o que vem depois do ?', not exists (select 1 from vigia.eventos where onde like '%token%'));
select confere('o "onde" perde e-mail e número comprido', vigia.limpar_onde('/c/joao@x.com/cpf/12345678901') = '/c/(e-mail)/cpf/(número)');
select vigia.registrar('login_falhou', 'ip:203.0.113.9', '/entrar') from generate_series(1, 40);
select confere('senha testada em massa vira tarefa, sem tocar na hora', (select count(*) = 1 and bool_and(enviado_em is null) from vigia.avisos where tipo = 'login_falhou'));

-- 9b. entrou depois de errar muito
select count(vigia.registrar('login_falhou', 'ip:192.0.2.7', '/entrar')) from generate_series(1, 10);
select vigia.registrar('entrou', 'ip:192.0.2.7', '/entrar'); select vigia.registrar('entrou', 'ip:192.0.2.8', '/entrar');
select confere('entrar depois de 10 erros toca na hora, e só para quem errou', (select count(*) = 1 and bool_and(quem = 'ip:192.0.2.7' and enviado_em is not null) from vigia.avisos where tipo = 'login_depois_de_falhas'));
select vigia.vigiar_contas();
select confere('ligar a vigia das contas duas vezes não quebra', (select count(*) = 1 from pg_trigger where tgname = 'vigia_contas'));

-- 10. resumo do dia (a hora é forçada para já ter passado)
update vigia.config set valor = '0' where chave = 'resumo_hora'; delete from vigia.config where chave = 'resumo_em';
select vigia.bater();
select confere('o resumo do dia junta as tarefas', (select count(*) = 1 from net.enviados where corpo ->> 'text' like 'Segurança, para olhar com calma%Senhas testadas em massa%'));
select confere('o resumo chega sem barulho', (select (corpo ->> 'disable_notification')::boolean from net.enviados where corpo ->> 'text' like 'Segurança, para olhar%'));
select vigia.bater();
select confere('o resumo sai uma vez por dia', (select count(*) = 1 from net.enviados where corpo ->> 'text' like 'Segurança, para olhar%'));

-- 11. a batida: bate quando entrega; cala quando não consegue avisar
insert into net._http_response select id, 200 from net.enviados on conflict do nothing;
select confere('com tudo entregue, bate', vigia.bater() = 'ok' and exists (select 1 from net.batidas));
delete from net.batidas; update vault.decrypted_secrets set name = 'tirado' where name = 'vigia_telegram_token';
select vigia.registrar('gasto_alto', 'ip:1', '/api/ia');
update vigia.avisos set enviado_em = enviado_em - interval '5 minutes' where not entregue;
select confere('sem conseguir avisar, cala a batida', vigia.bater() = 'sem conseguir avisar' and not exists (select 1 from net.batidas));

-- 12. a vigia quebrada nunca derruba o sistema
alter table public.perfis enable trigger vigia_papel; alter table vigia.eventos rename to eventos_x; set client_min_messages = error;
insert into public.perfis values (2, 'y@exemplo.test', 'admin'); insert into auth.users values ('00000000-0000-4000-8000-000000000002', 'b@exemplo.test', 'h', '{}');
create table public.segue (id int);
select confere('com a vigia quebrada, o sistema grava normal', (select count(*) = 1 from public.perfis where id = 2) and (select count(*) = 2 from auth.users) and to_regclass('public.segue') is not null);
alter table vigia.eventos_x rename to eventos; set client_min_messages = warning;

-- 13. enxurrada e tranca
select count(vigia.registrar('busca_de_porta', 'ip:198.51.100.' || (g % 200), '/.env')) from generate_series(1, 5600) g;
select confere('enxurrada não enche o banco', (select count(*) = 5000 from vigia.eventos where tipo = 'busca_de_porta'));
do $$ declare r text; q text; passou boolean; begin
  foreach r in array array['anon', 'authenticated'] loop foreach q in array array['select * from vigia.eventos', 'select vigia.registrar(''entrou'')', 'select public.vigia_registrar(''entrou'')', 'delete from vigia.avisos'] loop
    passou := true; begin execute 'set local role ' || r; execute q; exception when insufficient_privilege then passou := false; end; reset role;
    if passou then raise exception 'FALHOU: % conseguiu: %', r, q; end if; end loop; end loop; end $$;
select confere('visitante e cliente não leem, não gravam e não apagam a vigia', true);
begin; set local role service_role; select public.vigia_registrar('entrou', 'u:s'); commit;
select confere('o servidor consegue registrar', exists (select 1 from vigia.eventos where quem = 'u:s'));
begin; set local role service_role; do $$ begin delete from vigia.avisos; raise exception 'FALHOU'; exception when insufficient_privilege then null; end $$; commit;
select confere('nem a chave do servidor apaga os avisos', true);
\set QUIET off
\t on
select count(*) || ' conferências do banco passaram' from public._ok;
