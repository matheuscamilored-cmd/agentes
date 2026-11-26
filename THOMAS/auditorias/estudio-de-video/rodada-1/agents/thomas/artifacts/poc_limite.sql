-- PoC local (banco de teste): membro com limite de 1 vídeo por dia passa do limite
-- mudando a própria linha para nao_enviado enquanto o servidor espera a IA.
insert into auth.users (id, email) values ('00000000-0000-0000-0000-0000000000d1', 'duda@estudio.local');
insert into public.estudio_membros (user_id, nome, limite_dia) values ('00000000-0000-0000-0000-0000000000d1', 'Duda', 1);
select set_config('request.jwt.claims', json_build_object('sub', '00000000-0000-0000-0000-0000000000d1', 'role', 'authenticated')::text, false);
set role authenticated;
-- pedido 1 (o servidor reserva a vaga e vai falar com a IA)
insert into public.estudio_videos (texto, modo, modelo, resolucao, duracao, formato) values ('um', 'texto', 'MiniMax-H3', '768P', 6, '16:9');
-- enquanto a IA não responde, a pessoa libera a vaga direto no PostgREST
update public.estudio_videos set status = 'nao_enviado' where texto = 'um';
-- pedido 2: o limite é 1, mas passa
insert into public.estudio_videos (texto, modo, modelo, resolucao, duracao, formato) values ('dois', 'texto', 'MiniMax-H3', '768P', 6, '16:9');
update public.estudio_videos set status = 'nao_enviado' where texto = 'dois';
-- a IA responde e o servidor grava o código e queued nas duas: o banco aceita sair de nao_enviado
update public.estudio_videos set tarefa = 'tarefa1', status = 'queued' where texto = 'um';
update public.estudio_videos set tarefa = 'tarefa2', status = 'queued' where texto = 'dois';
select texto, tarefa, status from public.estudio_videos order by texto;
reset role;
