-- VIGIA · v1.0 (31/12/2026) · Thomas, seção 22.1
-- O que faz: anota os sinais de ataque dentro do banco e avisa quem manda, na hora, por fora do sistema.
-- Onde rodar: SQL Editor do Supabase, uma vez por projeto. Pode rodar de novo: não apaga nada.
-- Depois: os passos do LEIA-ME.md desta pasta (canal, tabelas a vigiar, portas aceitas, relógio e batida).
-- Regra de ouro: a vigia nunca derruba o sistema. Todo gatilho engole o próprio erro.

create schema if not exists vigia;
revoke all on schema vigia from public;

-- 1. AS REGRAS -------------------------------------------------------------------------------------------
create table if not exists vigia.regras (
  tipo      text primary key,
  titulo    text not null,                              -- vai no aviso: nunca com dado de pessoa
  nivel     text not null check (nivel in ('agora', 'tarefa', 'registro')),
  limite    int  not null default 1 check (limite > 0), -- quantas vezes...
  janela    interval not null default '10 minutes',     -- ...neste tempo...
  por_quem  boolean not null default false,             -- ...contando cada pessoa ou endereço em separado
  por_onde  boolean not null default false,             -- ...e cada tabela ou rota em separado
  silencio  interval not null default '30 minutes',     -- depois de avisar, espera isto para repetir
  fazer     text not null,                              -- a primeira coisa a fazer. Aviso sem isto não existe
  ligada    boolean not null default true
);

insert into vigia.regras (tipo, titulo, nivel, limite, janela, por_quem, silencio, fazer) values
  -- quase certeza de invasão: uma vez basta
  ('isca_tocada',      'Alguém mexeu na isca',                          'agora', 1, '10 minutes', false, '30 minutes', 'Ninguém de verdade usa a isca. Derrube as sessões, troque as chaves do servidor e chame o Thomas.'),
  ('isca_saiu',        'A isca saiu numa resposta do sistema',          'agora', 1, '10 minutes', false, '30 minutes', 'Alguém está lendo a lista de clientes. Desligue a rota que aparece em "Onde".'),
  ('virou_admin',      'Uma conta ganhou poder de administrador',       'agora', 1, '10 minutes', false, '5 minutes',  'Foi você? Se não, tire o papel dela agora e derrube as sessões.'),
  ('porta_abriu',      'Uma porta do banco ficou aberta',               'agora', 1, '10 minutes', false, '5 minutes',  'Abra o banco e feche o que aparece em "Onde". Se foi mudança sua, aceite com vigia.aceitar_portas().'),
  ('mudanca_em_massa', 'Muitas linhas mudadas ou apagadas de uma vez',  'agora', 1, '10 minutes', false, '15 minutes', 'Foi rotina sua? Se não, ponha o sistema em manutenção e separe a cópia de segurança antes de mexer.'),
  ('tabela_esvaziada', 'Uma tabela foi esvaziada',                      'agora', 1, '10 minutes', false, '5 minutes',  'Ponha em manutenção e restaure a cópia num banco ao lado, sem gravar por cima.'),
  ('vigia_desligado',  'Desligaram um gatilho da vigia',                'agora', 1, '10 minutes', false, '30 minutes', 'Quem invade desliga o alarme primeiro. Trate como invasão até provar que foi você.'),
  ('variavel_mudou',   'Mudaram uma chave ou variável na Vercel',       'agora', 1, '10 minutes', false, '10 minutes', 'Foi você? Se não, troque a senha da Vercel, saia de todos os aparelhos e refaça as chaves.'),
  ('publicacao_estranha', 'Publicação que não veio de você',            'agora', 1, '10 minutes', false, '10 minutes', 'Volte para a publicação anterior na Vercel e confira quem subiu.'),
  ('pagina_mudou',     'A página no ar mudou sem publicação',           'agora', 1, '10 minutes', false, '60 minutes', 'Compare com o repositório. Programa de fora na página de pagamento rouba cartão: tire do ar.'),
  ('saida_em_massa',   'Alguém baixou dados demais',                    'agora', 1, '10 minutes', true,  '30 minutes', 'Bloqueie a conta e veja no registro o que ela levou.'),
  ('login_depois_de_falhas', 'Entrou depois de errar muitas vezes',     'agora', 1, '10 minutes', true,  '30 minutes', 'Pode ser senha adivinhada. Derrube a sessão e peça troca de senha.'),
  ('sessao_morta_usada', 'Usaram uma sessão que já tinha acabado',      'agora', 3, '10 minutes', true,  '60 minutes', 'Sinal de sessão roubada. Derrube todas as sessões dessa conta.'),
  ('gasto_alto',       'O gasto do dia passou do teto',                 'agora', 1, '60 minutes', false, '3 hours',    'Desligue a função cara e veja quem está chamando.'),
  ('ataque_de_volume', 'Enxurrada de pedidos contra o site',            'agora', 1, '60 minutes', false, '2 hours',    'Na Vercel, abra o Firewall do projeto e ligue o Attack Mode (de graça) até passar.'),
  ('sem_permissao',    'Conta logada tentando ver o que é dos outros',  'agora', 10, '10 minutes', true, '60 minutes', 'Bloqueie a conta e confira se alguma tentativa passou.'),
  -- tentativa ou mudança que pede olhar com calma: resumo do dia
  ('login_falhou',     'Senhas testadas em massa',                      'tarefa', 20, '10 minutes', true,  '6 hours',  'Confira se o limite de tentativas segurou e se alguma conta entrou.'),
  ('busca_de_porta',   'Robô procurando porta aberta',                  'tarefa', 15, '10 minutes', true,  '12 hours', 'É ruído comum. Vale olhar se algum endereço respondeu 200.'),
  ('injecao_tentada',  'Tentativa de injeção em campo ou endereço',     'tarefa', 3,  '10 minutes', true,  '6 hours',  'Confira se a rota que aparece em "Onde" usa parâmetro na consulta.'),
  ('campo_proibido',   'Pedido tentando mudar o próprio papel ou dono', 'tarefa', 1,  '10 minutes', true,  '3 hours',  'Confira se a rota ignora o campo. Quem tenta isso conhece o sistema.'),
  ('webhook_falso',    'Aviso de pagamento com assinatura errada',      'tarefa', 5,  '10 minutes', false, '6 hours',  'Veja se algum pedido foi liberado sem pagamento.'),
  ('arquivo_bomba',    'Arquivo feito para travar o servidor',          'tarefa', 1,  '60 minutes', true,  '6 hours',  'A trava segurou. Veja qual conta mandou.'),
  ('ia_ordem_escondida', 'Texto tentando dar ordem à IA',               'tarefa', 3,  '60 minutes', true,  '12 hours', 'Confira se a IA fez algo que a pessoa não podia fazer.'),
  ('csp_barrou',       'O navegador barrou programa de fora',           'tarefa', 20, '60 minutes', false, '24 hours', 'Pode ser extensão do visitante. Se for sempre o mesmo endereço, investigue.'),
  ('conta_criada',     'Muitas contas novas de uma vez',                'tarefa', 30, '60 minutes', false, '12 hours', 'Robô se cadastrando? Ligue a confirmação de e-mail ou o captcha.'),
  ('estrutura_mudou',  'A estrutura do banco mudou',                    'tarefa', 1,  '10 minutes', false, '6 hours',  'Foi migração sua? Se não, trate como invasão.'),
  ('publicacao',       'Versão nova publicada',                         'tarefa', 1,  '10 minutes', false, '1 minute', 'Só confira se foi você.'),
  ('certificado_novo', 'Emitiram um certificado para o seu domínio',    'tarefa', 1,  '60 minutes', false, '24 hours', 'Se não foi a Vercel nem você, alguém mexeu no DNS.'),
  ('bloco_perdido',    'O vigia de fora achou algo fora do lugar',      'tarefa', 1,  '60 minutes', false, '12 hours', 'Veja o relatório do olho de fora.'),
  -- só fica guardado, para contar a história depois
  ('papel_mudou',      'Mudança de papel',                              'registro', 1, '10 minutes', false, '1 hour', 'Nada a fazer.'),
  ('senha_mudou',      'Troca de senha',                                'registro', 1, '10 minutes', false, '1 hour', 'Nada a fazer.'),
  ('entrou',           'Entrada no sistema',                            'registro', 1, '10 minutes', false, '1 hour', 'Nada a fazer.')
on conflict (tipo) do nothing;   -- rodar de novo não desfaz o que foi ajustado à mão
update vigia.regras set por_onde = true where tipo in ('isca_tocada', 'isca_saiu', 'virou_admin', 'porta_abriu', 'mudanca_em_massa', 'tabela_esvaziada', 'vigia_desligado', 'pagina_mudou');

-- 2. O QUE ACONTECEU E O QUE FOI AVISADO -------------------------------------------------------------------
create table if not exists vigia.eventos (
  id      bigint generated always as identity primary key,
  quando  timestamptz not null default clock_timestamp(),
  tipo    text not null references vigia.regras (tipo),
  quem    text,            -- 'u:<id da conta>' ou 'ip:<endereço>'. Fica só aqui dentro, nunca vai no aviso
  onde    text,            -- tabela ou rota, sem o que vem depois do "?"
  detalhe jsonb not null default '{}'
);
create index if not exists eventos_tipo_quando on vigia.eventos (tipo, quando desc);
create index if not exists eventos_quando on vigia.eventos (quando);

create table if not exists vigia.avisos (
  id         bigint generated always as identity primary key,
  quando     timestamptz not null default clock_timestamp(),
  tipo       text not null,
  nivel      text not null,
  titulo     text not null,
  onde       text,
  vezes      int not null,
  quem       text,
  fazer      text not null,
  pedido     bigint,                 -- número do envio no pg_net
  tentativas int not null default 0,
  enviado_em timestamptz,
  entregue   boolean not null default false,
  resolvido  text                    -- o que era de verdade, escrito por gente: 'fui eu', 'falso', 'ataque'
);
create index if not exists avisos_tipo_quando on vigia.avisos (tipo, quando desc);

create table if not exists vigia.config (chave text primary key, valor text not null);
insert into vigia.config values ('projeto', 'Projeto sem nome'), ('canal', 'telegram'), ('guardar_dias', '180'), ('resumo_hora', '8')
on conflict (chave) do nothing;

create table if not exists vigia.portas (chave text primary key, motivo text not null, vista_em timestamptz not null default now(), aceita boolean not null default false);
create table if not exists vigia.postos (tabela text not null, gatilho text not null, criado_em timestamptz not null default now(), primary key (tabela, gatilho));

-- Ninguém de fora lê nem escreve aqui. RLS ligada sem política: segunda tranca.
do $$ declare t text; r text; begin
  foreach t in array array['regras','eventos','avisos','config','portas','postos'] loop
    execute format('alter table vigia.%I enable row level security', t);
    execute format('revoke all on vigia.%I from public', t);
    foreach r in array array['anon','authenticated','service_role'] loop
      if exists (select 1 from pg_roles where rolname = r) then execute format('revoke all on vigia.%I from %I', t, r); end if;
    end loop;
  end loop;
end $$;

-- 3. AJUDANTES -----------------------------------------------------------------------------------------------
create or replace function vigia.eu() returns text language plpgsql stable set search_path = '' as $$
declare v text;
begin
  v := nullif(current_setting('request.jwt.claims', true), '')::jsonb ->> 'sub';
  return coalesce('u:' || v, 'banco:' || session_user);
exception when others then return 'banco:' || session_user;
end $$;

-- "Onde" vai no aviso: corta a parte depois do "?", e-mail, número comprido e texto longo.
create or replace function vigia.limpar_onde(p text) returns text language sql immutable set search_path = '' as $$
  select nullif(left(regexp_replace(regexp_replace(regexp_replace(split_part(coalesce(p, ''), '?', 1),
    '[^\s@/]+@[^\s@/]+', '(e-mail)', 'g'), '\d{6,}', '(número)', 'g'), '[[:cntrl:]]', ' ', 'g'), 120), '')
$$;

create or replace function vigia.segredo(p_nome text) returns text language plpgsql stable set search_path = '' as $$
declare v text;
begin
  execute 'select decrypted_secret from vault.decrypted_secrets where name = $1 limit 1' into v using p_nome;
  return v;
exception when others then return null;
end $$;

-- Manda o texto para fora. Sai só quando a transação termina (é assim que o pg_net funciona).
create or replace function vigia.enviar(p_texto text, p_urgente boolean default true) returns bigint language plpgsql set search_path = '' as $$
declare canal text; a text; b text; id bigint;
begin
  select valor into canal from vigia.config where chave = 'canal';
  if canal = 'telegram' then
    a := vigia.segredo('vigia_telegram_token'); b := vigia.segredo('vigia_telegram_chat');
    if a is null or b is null then return null; end if;
    execute 'select net.http_post(url := $1, body := $2, timeout_milliseconds := 8000)' into id
      using 'https://api.telegram.org/bot' || a || '/sendMessage',
            jsonb_build_object('chat_id', b, 'text', p_texto, 'disable_notification', not p_urgente);
  elsif canal = 'ntfy' then
    a := vigia.segredo('vigia_ntfy_topico');
    if a is null then return null; end if;
    execute 'select net.http_post(url := $1, body := $2, timeout_milliseconds := 8000)' into id
      using 'https://ntfy.sh', jsonb_build_object('topic', a, 'message', p_texto, 'priority', case when p_urgente then 5 else 3 end);
  end if;
  return id;
exception when others then
  raise warning 'vigia: envio falhou (%)', sqlstate;
  return null;
end $$;

create or replace function vigia.texto_do_aviso(a vigia.avisos) returns text language sql stable set search_path = '' as $$
  select 'ALERTA DE SEGURANÇA' || chr(10) || a.titulo || chr(10) || chr(10)
    || 'Sistema: ' || coalesce((select valor from vigia.config where chave = 'projeto'), '?') || chr(10)
    || case when a.onde is not null then 'Onde: ' || a.onde || chr(10) else '' end
    || 'Vezes: ' || a.vezes || chr(10)
    || 'Hora: ' || to_char(a.quando at time zone 'America/Sao_Paulo', 'DD/MM HH24:MI') || chr(10) || chr(10)
    || 'Faça primeiro: ' || a.fazer
$$;

-- Vê se a regra estourou. Se sim, grava o aviso e, quando é "agora", manda na hora.
create or replace function vigia.avaliar(p_tipo text, p_quem text, p_onde text) returns bigint language plpgsql set search_path = '' as $$
declare r vigia.regras; n int; v_quem text; ultimo timestamptz; av vigia.avisos;
begin
  select * into r from vigia.regras where tipo = p_tipo;
  if r.tipo is null or not r.ligada or r.nivel = 'registro' then return null; end if;
  v_quem := case when r.por_quem then p_quem end;
  -- Um de cada vez, sem fazer ninguém esperar: quem não pega a vez deixa para o relógio.
  if not pg_catalog.pg_try_advisory_xact_lock(pg_catalog.hashtextextended('vigia:' || p_tipo || coalesce(v_quem, ''), 0)) then return null; end if;
  select max(a.quando) into ultimo from vigia.avisos a
    where a.tipo = p_tipo and a.quem is not distinct from v_quem and (not r.por_onde or a.onde is not distinct from p_onde);
  if ultimo > clock_timestamp() - r.silencio then return null; end if;
  -- Só conta o que veio depois do último aviso: o mesmo fato não toca duas vezes.
  select count(*) into n from vigia.eventos e
    where e.tipo = p_tipo and e.quando > greatest(clock_timestamp() - r.janela, coalesce(ultimo, '-infinity'))
      and (not r.por_quem or e.quem is not distinct from p_quem) and (not r.por_onde or e.onde is not distinct from p_onde);
  if n < r.limite then return null; end if;
  insert into vigia.avisos (tipo, nivel, titulo, onde, vezes, quem, fazer)
    values (p_tipo, r.nivel, r.titulo, p_onde, n, v_quem, r.fazer) returning * into av;
  if r.nivel = 'agora' then
    update vigia.avisos set pedido = vigia.enviar(vigia.texto_do_aviso(av)), tentativas = 1, enviado_em = clock_timestamp() where id = av.id;
  end if;
  return av.id;
end $$;

-- A porta de entrada de tudo. Devolve o número do aviso, quando disparou um.
create or replace function vigia.registrar(p_tipo text, p_quem text default null, p_onde text default null, p_detalhe jsonb default '{}')
returns bigint language plpgsql security definer set search_path = '' as $$
declare v_onde text := vigia.limpar_onde(p_onde); v_quem text := left(coalesce(p_quem, vigia.eu()), 120); n int;
begin
  -- Enxurrada: acima de 5.000 iguais em 1 hora, para de gravar (o ataque não pode encher o banco).
  select count(*) into n from (select 1 from vigia.eventos where tipo = p_tipo and quando > clock_timestamp() - interval '1 hour' limit 5000) x;
  if n < 5000 then
    insert into vigia.eventos (tipo, quem, onde, detalhe)
      values (p_tipo, v_quem, v_onde, case when pg_catalog.pg_column_size(p_detalhe) > 2000 then '{"cortado": true}' else coalesce(p_detalhe, '{}') end);
  end if;
  -- Entrou depois de errar muito: o servidor só anota 'login_falhou' e 'entrou' com o mesmo "quem"; a conta é feita aqui.
  if p_tipo = 'entrou' and (select count(*) from vigia.eventos where tipo = 'login_falhou' and quem = v_quem and quando > clock_timestamp() - interval '30 minutes') >= 10 then
    return vigia.registrar('login_depois_de_falhas', v_quem, v_onde);
  end if;
  return vigia.avaliar(p_tipo, v_quem, v_onde);
exception when others then
  raise warning 'vigia: registro falhou (% %)', p_tipo, sqlstate;
  return null;
end $$;

-- Para o servidor chamar pela API (supabase.rpc). Só a chave do servidor pode.
create or replace function public.vigia_registrar(p_tipo text, p_quem text default null, p_onde text default null, p_detalhe jsonb default '{}')
returns bigint language sql security definer set search_path = '' as $$ select vigia.registrar(p_tipo, p_quem, p_onde, p_detalhe) $$;

-- 4. OS GATILHOS ---------------------------------------------------------------------------------------------
-- 4.1 Ganhou poder: coluna de papel passou a valer 'admin' (ou o que for passado)
create or replace function vigia.ao_mudar_papel() returns trigger language plpgsql security definer set search_path = '' as $$
declare col text := tg_argv[0]; fortes text[] := string_to_array(tg_argv[1], '|'); antes text; depois text;
begin
  begin
    depois := to_jsonb(new) ->> col;
    if tg_op = 'UPDATE' then antes := to_jsonb(old) ->> col; end if;
    if depois is distinct from antes then
      perform vigia.registrar(case when lower(depois) = any (fortes) then 'virou_admin' else 'papel_mudou' end, null,
        tg_table_schema || '.' || tg_table_name || '.' || col, jsonb_build_object('de', antes, 'para', depois, 'linha', to_jsonb(new) ->> 'id'));
    end if;
  exception when others then raise warning 'vigia: ao_mudar_papel (%)', sqlstate; end;
  return null;
end $$;

-- 4.2 Isca: uma linha que ninguém de verdade usa foi mudada ou apagada
create or replace function vigia.ao_tocar_isca() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  perform vigia.registrar('isca_tocada', null, tg_table_schema || '.' || tg_table_name, jsonb_build_object('acao', tg_op));
  return null;
end $$;

-- 4.3 Em massa: um comando só mexeu em linha demais, ou esvaziou a tabela
create or replace function vigia.ao_mudar_em_massa() returns trigger language plpgsql security definer set search_path = '' as $$
declare n int; lim int := tg_argv[0]::int;
begin
  begin
    if tg_op = 'TRUNCATE' then
      perform vigia.registrar('tabela_esvaziada', null, tg_table_schema || '.' || tg_table_name);
    else
      select count(*) into n from (select 1 from antigas limit lim + 1) x;
      if n > lim then
        perform vigia.registrar('mudanca_em_massa', null, tg_table_schema || '.' || tg_table_name, jsonb_build_object('acao', tg_op, 'mais_de', lim));
      end if;
    end if;
  exception when others then raise warning 'vigia: ao_mudar_em_massa (%)', sqlstate; end;
  return null;
end $$;

-- 4.4 Contas do Supabase Auth: cadastro, troca de senha e papel guardado no app_metadata
create or replace function vigia.ao_mudar_conta() returns trigger language plpgsql security definer set search_path = '' as $$
begin
  begin
    if tg_op = 'INSERT' then
      perform vigia.registrar('conta_criada', 'u:' || (new.id)::text, 'auth.users');
    elsif new.encrypted_password is distinct from old.encrypted_password then
      perform vigia.registrar('senha_mudou', 'u:' || (new.id)::text, 'auth.users');
    end if;
    if new.raw_app_meta_data::text ~* '"[a-z_]*admin[a-z_]*"' and (tg_op = 'INSERT' or old.raw_app_meta_data::text !~* '"[a-z_]*admin[a-z_]*"') then
      perform vigia.registrar('virou_admin', 'u:' || (new.id)::text, 'auth.users.app_metadata');
    end if;
  exception when others then raise warning 'vigia: ao_mudar_conta (%)', sqlstate; end;
  return null;
end $$;

-- 4.5 Estrutura: criaram, mudaram ou apagaram tabela, política, função ou permissão
create or replace function vigia.ao_mudar_estrutura() returns event_trigger language plpgsql security definer set search_path = '' as $$
declare c record;
begin
  if tg_event = 'sql_drop' then
    for c in select object_type as tipo, object_identity as nome from pg_catalog.pg_event_trigger_dropped_objects()
             where original and not is_temporary and coalesce(schema_name, '') !~ '^pg_' limit 20 loop
      perform vigia.registrar('estrutura_mudou', null, c.nome, jsonb_build_object('comando', 'DROP ' || c.tipo));
    end loop;
  else
    for c in select command_tag as tipo, object_identity as nome from pg_catalog.pg_event_trigger_ddl_commands()
             where not in_extension and coalesce(schema_name, '') !~ '^pg_' limit 20 loop
      perform vigia.registrar('estrutura_mudou', null, coalesce(c.nome, c.tipo), jsonb_build_object('comando', c.tipo));
    end loop;
  end if;
exception when others then raise warning 'vigia: ao_mudar_estrutura (%)', sqlstate;
end $$;

-- 5. LIGAR CADA GATILHO NA SUA TABELA --------------------------------------------------------------------------
create or replace function vigia.vigiar_papel(p_tabela regclass, p_coluna text, p_fortes text[] default array['admin','administrador','owner','dono']) returns void language plpgsql set search_path = '' as $$
begin
  if not exists (select 1 from pg_catalog.pg_attribute where attrelid = p_tabela and attname = p_coluna and not attisdropped) then
    raise exception 'A tabela % não tem a coluna %', p_tabela, p_coluna; end if;
  execute format('drop trigger if exists vigia_papel on %s', p_tabela);
  execute format('create trigger vigia_papel after insert or update of %I on %s for each row execute function vigia.ao_mudar_papel(%L, %L)',
    p_coluna, p_tabela, p_coluna, (select string_agg(lower(x), '|') from unnest(p_fortes) x));
  insert into vigia.postos values (p_tabela::text, 'vigia_papel') on conflict do nothing;
end $$;

create or replace function vigia.vigiar_isca(p_tabela regclass, p_coluna text, p_valor text) returns void language plpgsql set search_path = '' as $$
begin
  execute format('drop trigger if exists vigia_isca on %s', p_tabela);
  execute format('create trigger vigia_isca after update or delete on %s for each row when (old.%I::text = %L) execute function vigia.ao_tocar_isca()', p_tabela, p_coluna, p_valor);
  insert into vigia.postos values (p_tabela::text, 'vigia_isca') on conflict do nothing;
end $$;

create or replace function vigia.vigiar_massa(p_tabela regclass, p_limite int default 50) returns void language plpgsql set search_path = '' as $$
begin
  execute format('drop trigger if exists vigia_massa_mudar on %1$s; drop trigger if exists vigia_massa_apagar on %1$s; drop trigger if exists vigia_massa_esvaziar on %1$s', p_tabela);
  execute format('create trigger vigia_massa_mudar after update on %s referencing old table as antigas for each statement execute function vigia.ao_mudar_em_massa(%L)', p_tabela, p_limite);
  execute format('create trigger vigia_massa_apagar after delete on %s referencing old table as antigas for each statement execute function vigia.ao_mudar_em_massa(%L)', p_tabela, p_limite);
  execute format('create trigger vigia_massa_esvaziar after truncate on %s for each statement execute function vigia.ao_mudar_em_massa(%L)', p_tabela, p_limite);
  insert into vigia.postos select p_tabela::text, g from unnest(array['vigia_massa_mudar','vigia_massa_apagar','vigia_massa_esvaziar']) g on conflict do nothing;
end $$;

create or replace function vigia.vigiar_contas() returns void language plpgsql set search_path = '' as $$
begin
  -- auth.users é do Supabase: dá para criar gatilho, mas apagar pode pedir o dono. Por isso só cria quando falta.
  if not exists (select 1 from pg_catalog.pg_trigger where tgname = 'vigia_contas' and tgrelid = 'auth.users'::regclass) then
    create trigger vigia_contas after insert or update of encrypted_password, raw_app_meta_data on auth.users for each row execute function vigia.ao_mudar_conta();
  end if;
  insert into vigia.postos values ('auth.users', 'vigia_contas') on conflict do nothing;
end $$;

create or replace function vigia.vigiar_estrutura() returns void language plpgsql set search_path = '' as $$
begin
  drop event trigger if exists vigia_estrutura; drop event trigger if exists vigia_apagou;
  create event trigger vigia_estrutura on ddl_command_end execute function vigia.ao_mudar_estrutura();
  create event trigger vigia_apagou on sql_drop execute function vigia.ao_mudar_estrutura();
  insert into vigia.postos values ('(banco)', 'vigia_estrutura'), ('(banco)', 'vigia_apagou') on conflict do nothing;
end $$;

-- 6. PORTAS ABERTAS: o que qualquer um alcança com a chave pública ------------------------------------------------
create or replace function vigia.portas_abertas() returns table (chave text, motivo text) language plpgsql stable set search_path = '' as $$
begin
  return query
  with papeis as (select oid, rolname from pg_catalog.pg_roles where rolname in ('anon', 'authenticated')),
  tab as (select c.oid, c.relkind, c.relrowsecurity, n.nspname || '.' || c.relname as nome, c.reloptions from pg_catalog.pg_class c join pg_catalog.pg_namespace n on n.oid = c.relnamespace
          where n.nspname = 'public' and c.relkind in ('r', 'p', 'v', 'm')),
  livre as (select distinct t.* from tab t, papeis p where pg_catalog.has_table_privilege(p.oid, t.oid, 'select,insert,update,delete'))
  select 'sem_rls:' || l.nome, 'Tabela sem RLS que a chave pública alcança' from livre l where l.relkind in ('r', 'p') and not l.relrowsecurity
  union all
  select 'visao_aberta:' || l.nome, 'Visão que passa por cima da RLS' from livre l where l.relkind = 'm' or (l.relkind = 'v' and not coalesce(l.reloptions::text ~* 'security_invoker=(true|on|1)', false))
  union all
  select 'politica_aberta:' || p.schemaname || '.' || p.tablename || ':' || p.policyname, 'Política que libera tudo (' || p.cmd || ')' from pg_catalog.pg_policies p
    where p.schemaname in ('public', 'storage') and p.permissive = 'PERMISSIVE' and (p.qual = 'true' or p.with_check = 'true') and p.roles && array['anon', 'public', 'authenticated']::name[]
  union all
  select 'funcao_aberta:' || f.oid::regprocedure::text, 'Função com poder de dono que qualquer um chama' from pg_catalog.pg_proc f join pg_catalog.pg_namespace n on n.oid = f.pronamespace
    where n.nspname = 'public' and f.prosecdef and f.prorettype <> 'trigger'::regtype and exists (select 1 from papeis p where p.rolname = 'anon' and pg_catalog.has_function_privilege(p.oid, f.oid, 'execute'))
  union all
  select 'papel_forte:' || r.rolname, 'Usuário do banco que ignora a RLS' from pg_catalog.pg_roles r where (r.rolsuper or r.rolbypassrls) and r.rolcanlogin;
  if to_regclass('storage.buckets') is not null then
    return query execute 'select ''bucket_publico:'' || id, ''Pasta de arquivos aberta'' from storage.buckets where public';
  end if;
end $$;

create or replace function vigia.conferir_portas() returns int language plpgsql set search_path = '' as $$
declare p record; n int := 0;
begin
  for p in select a.* from vigia.portas_abertas() a where not exists (select 1 from vigia.portas v where v.chave = a.chave) loop
    insert into vigia.portas (chave, motivo) values (p.chave, p.motivo);
    perform vigia.registrar('porta_abriu', 'vigia', p.chave, jsonb_build_object('motivo', p.motivo));
    n := n + 1;
  end loop;
  -- Porta fechada sai da lista: se abrir de novo, avisa de novo.
  delete from vigia.portas v where not exists (select 1 from vigia.portas_abertas() a where a.chave = v.chave);
  return n;
end $$;

-- Rodar depois de LER a lista de vigia.portas_abertas(): diz "estas eu conheço e aceito".
create or replace function vigia.aceitar_portas() returns int language plpgsql set search_path = '' as $$
declare n int;
begin
  insert into vigia.portas (chave, motivo, aceita) select chave, motivo, true from vigia.portas_abertas() on conflict (chave) do update set aceita = true;
  get diagnostics n = row_count; return n;
end $$;

-- 7. O RELÓGIO ------------------------------------------------------------------------------------------------------
create or replace function vigia.bater() returns text language plpgsql security definer set search_path = '' as $$
declare p record; a vigia.avisos; st int; calado boolean := false; resumo text; hoje date := (clock_timestamp() at time zone 'America/Sao_Paulo')::date; url text;
begin
  -- a) os gatilhos continuam no lugar e ligados?
  for p in select po.tabela, po.gatilho from vigia.postos po where not (
      exists (select 1 from pg_catalog.pg_trigger t where t.tgname = po.gatilho and t.tgenabled <> 'D' and t.tgrelid = to_regclass(po.tabela))
      or exists (select 1 from pg_catalog.pg_event_trigger e where e.evtname = po.gatilho and e.evtenabled <> 'D' and po.tabela = '(banco)')) loop
    perform vigia.registrar('vigia_desligado', 'vigia', p.tabela || ' ' || p.gatilho);
  end loop;
  -- b) alguma porta nova?
  perform vigia.conferir_portas();
  -- c) regra que estourou sem ninguém avaliar (dois pedidos no mesmo instante)
  for p in select e.tipo, case when r.por_quem then e.quem end as quem, case when r.por_onde then e.onde end as por, max(e.onde) as onde
           from vigia.eventos e join vigia.regras r using (tipo)
           where r.nivel <> 'registro' and e.quando > clock_timestamp() - r.janela group by 1, 2, 3 loop
    perform vigia.avaliar(p.tipo, p.quem, coalesce(p.por, p.onde));
  end loop;
  -- d) o aviso chegou? Se não, tenta de novo (até 5 vezes)
  for a in select v.* from vigia.avisos v where v.nivel = 'agora' and not v.entregue and v.quando > clock_timestamp() - interval '24 hours' loop
    st := null;
    begin execute 'select status_code from net._http_response where id = $1' into st using a.pedido; exception when others then st := null; end;
    if st between 200 and 299 then
      update vigia.avisos set entregue = true where id = a.id;
    elsif a.enviado_em < clock_timestamp() - interval '2 minutes' or a.enviado_em is null then
      calado := true;
      if a.tentativas < 5 then
        update vigia.avisos set pedido = vigia.enviar(vigia.texto_do_aviso(a)), tentativas = tentativas + 1, enviado_em = clock_timestamp() where id = a.id;
      end if;
    end if;
  end loop;
  -- e) resumo do dia, uma vez, só quando tem o que contar
  if extract(hour from clock_timestamp() at time zone 'America/Sao_Paulo') >= (select valor::int from vigia.config where chave = 'resumo_hora')
     and coalesce((select valor from vigia.config where chave = 'resumo_em'), '') <> hoje::text then
    select string_agg('- ' || x.titulo || ' (' || x.n || ')' || coalesce(' · ' || x.onde, '') || chr(10) || '  ' || x.fazer, chr(10)) into resumo from
      (select titulo, fazer, count(*) as n, max(onde) as onde from vigia.avisos where nivel = 'tarefa' and enviado_em is null group by titulo, fazer order by count(*) desc limit 10) x;
    if resumo is not null and vigia.enviar('Segurança, para olhar com calma: ' || (select valor from vigia.config where chave = 'projeto') || chr(10) || chr(10) || resumo, false) is not null then
      update vigia.avisos set enviado_em = clock_timestamp(), entregue = true where nivel = 'tarefa' and enviado_em is null;
    end if;
    insert into vigia.config values ('resumo_em', hoje::text) on conflict (chave) do update set valor = excluded.valor;
    delete from vigia.eventos where quando < clock_timestamp() - make_interval(days => (select valor::int from vigia.config where chave = 'guardar_dias'));
  end if;
  -- f) a batida: diz ao vigia de fora que estou vivo. Se não consigo avisar, fico quieto de propósito,
  --    e quem percebe o silêncio é ele, que manda e-mail por outro caminho.
  if calado then return 'sem conseguir avisar'; end if;
  url := vigia.segredo('vigia_batida_url');
  if url is not null then execute 'select net.http_get(url := $1)' using url; end if;
  return 'ok';
end $$;

-- Para o painel (HEIMDALL): só contagem, sem quem e sem detalhe.
create or replace view vigia.resumo with (security_invoker = true) as
  select date_trunc('hour', quando) as hora, tipo, count(*) as vezes from vigia.eventos group by 1, 2;

-- 8. QUEM PODE CHAMAR ---------------------------------------------------------------------------------------------------
do $$ declare f record; r text; begin
  for f in select p.oid::regprocedure as nome from pg_proc p join pg_namespace n on n.oid = p.pronamespace where n.nspname = 'vigia' or (n.nspname = 'public' and p.proname = 'vigia_registrar') loop
    execute format('revoke all on function %s from public', f.nome);
    foreach r in array array['anon', 'authenticated', 'service_role'] loop
      if exists (select 1 from pg_roles where rolname = r) then execute format('revoke all on function %s from %I', f.nome, r); end if;
    end loop;
  end loop;
  if exists (select 1 from pg_roles where rolname = 'service_role') then
    grant execute on function public.vigia_registrar(text, text, text, jsonb) to service_role;
  end if;
end $$;

select 'Vigia instalada. Siga o passo 2 do LEIA-ME.' as resultado;
