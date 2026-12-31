#!/usr/bin/env bash
# Prova a vigia inteira neste computador: Postgres vazio e temporário, sem internet. Uso: bash testar.sh
set -euo pipefail
AQUI="$(cd "$(dirname "$0")" && pwd)"
SAIDA="$(node --test --test-reporter=tap "$AQUI/vigia.test.mjs" 2>&1)" || { echo "$SAIDA" | grep -E "^not ok|error:" ; echo "FALHOU: teste do servidor"; exit 1; }
echo "$SAIDA" | sed -n 's/^# pass \([0-9]*\)$/ \1 testes do servidor passaram/p'
BIN="$(ls -d /usr/lib/postgresql/*/bin 2>/dev/null | sort -V | tail -1)"
[ -n "$BIN" ] || { echo "Falta o Postgres (apt install postgresql). O teste do banco não rodou."; exit 1; }
DIR="$(mktemp -d)"; cp "$AQUI"/*.sql "$DIR"/; chmod -R a+rX "$DIR"
QUEM=""; [ "$(id -u)" = 0 ] && { QUEM="runuser -u postgres --"; chown -R postgres "$DIR"; }
fim() { $QUEM "$BIN/pg_ctl" -D "$DIR/db" -m immediate stop >/dev/null 2>&1 || true; rm -rf "$DIR"; }; trap fim EXIT
$QUEM "$BIN/initdb" -D "$DIR/db" -U postgres -A trust -E UTF8 --locale=C.UTF-8 >/dev/null
$QUEM "$BIN/pg_ctl" -D "$DIR/db" -o "-k $DIR -c listen_addresses=''" -l "$DIR/log" -w start >/dev/null
P="$QUEM env PGOPTIONS=--client-min-messages=warning psql -h $DIR -U postgres -d postgres -v ON_ERROR_STOP=1 -q"
$P >/dev/null <<'SQL'
create role anon nologin; create role authenticated nologin; create role service_role nologin bypassrls;
create schema auth; create table auth.users (id uuid primary key, email text, encrypted_password text, raw_app_meta_data jsonb);
-- pg_net e Vault de mentira: guardam o que seria mandado
create schema net; create sequence net.n; create table net.enviados (id bigint, url text, corpo jsonb); create table net.batidas (url text); create table net._http_response (id bigint primary key, status_code int);
create function net.http_post(url text, body jsonb default '{}', params jsonb default '{}', headers jsonb default '{}', timeout_milliseconds int default 2000) returns bigint language sql as $$ insert into net.enviados values (nextval('net.n'), url, body) returning id $$;
create function net.http_get(url text, params jsonb default '{}', headers jsonb default '{}', timeout_milliseconds int default 2000) returns bigint language sql as $$ insert into net.batidas values (url); select 1::bigint $$;
create schema vault; create table vault.decrypted_secrets (name text, decrypted_secret text);
insert into vault.decrypted_secrets values ('vigia_telegram_token', '000:falso'), ('vigia_telegram_chat', '1'), ('vigia_batida_url', 'https://exemplo.test/batida');
SQL
$P -f "$DIR/1-vigia.sql" >/dev/null; $P -f "$DIR/1-vigia.sql" >/dev/null   # duas vezes: rodar de novo não quebra
$P -f "$DIR/teste.sql" | tail -2
