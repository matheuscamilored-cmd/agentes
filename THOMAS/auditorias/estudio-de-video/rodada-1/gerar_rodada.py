"""Gera coverage-ledger.json, findings.json e run-metadata.json da rodada 1 da auditoria completa do Estúdio de Vídeo.
Uso: python3 gerar_rodada.py <pasta de saída>"""
import json, os, shutil, sys, unicodedata
from urllib.parse import quote

SAIDA = sys.argv[1]
AQUI = os.path.dirname(os.path.abspath(__file__))
FONTE = '047b123'  # main do videomaker auditada
SUB = 'profile/quick/all-in-scope-subsystems'


def enc(s):
    assert unicodedata.normalize('NFC', s) == s and s == s.strip()
    return quote(s.encode('utf-8'), safe='-._~')


def companion(arquivo, classe):
    return [f'{arquivo}#{classe}', f'{arquivo}#Core discipline', f'{arquivo}#Universal moves', f'{arquivo}#Validation rules']


def check(agent, paths, invariante, resultado, artefato=None):
    return {'agent_id': agent, 'reviewed_paths': paths, 'invariant': invariante,
            'method': 'local' if artefato else 'source', 'result': resultado, 'artifact': artefato}


def unidade(surface, boundary, classe, ordinaria, companheiros, inicio, status, checks=(), achados=(), pendente=()):
    refs = {'surface': surface[0], 'boundary': boundary[0], 'subsystem': SUB, 'attack_class': classe}
    cid = '::'.join(enc(refs[k]) for k in ('surface', 'boundary', 'subsystem', 'attack_class'))
    checks = list(checks)
    revisados = sorted({p for c in checks for p in c['reviewed_paths']})
    dono = None if status in ('planned', 'not_applicable', 'out_of_scope', 'deferred') else 'thomas'
    return {
        'coverage_id': cid, 'canonical_refs': refs,
        'surface': surface[1], 'boundary': boundary[1], 'subsystem': 'Estúdio inteiro (perfil rápido)', 'attack_class': classe.split('#', 1)[1],
        'starting_paths': inicio, 'ordinary_attack_class_block': ordinaria,
        'selected_companion_blocks': companheiros, 'excluded_blocks': [],
        'prior_status': 'none', 'attempts': [], 'wave': 1, 'status': status, 'agent_id': dono,
        'reviewed_paths': revisados, 'local_checks': checks, 'result_fingerprints': list(achados), 'unresolved': list(pendente),
    }


T = 'thomas'
V = 'segundo-olhar'
A = 'agents/thomas/artifacts/'
U = []

# 1. Entrar, trocar a senha e sair: CSRF, cookie, quem é membro
U.append(unidade(('api/entrar.js#POST|PATCH|DELETE /api/entrar', 'Entrar, trocar a senha e sair'),
                 ('api/_lib/sessao.js#mesmaOrigem', 'Mesma origem + cookie SameSite=Strict'),
                 'WEB-PROTOCOL-AND-AUTH.md#Ordinary CSRF', 'ATTACK-CLASSES.md#Access control',
                 companion('WEB-PROTOCOL-AND-AUTH.md', 'Ordinary CSRF'), ['api/entrar.js', 'api/_lib/sessao.js'], 'covered',
                 [check(T, ['api/entrar.js', 'api/_lib/sessao.js'],
                        'Pedido que muda algo só vale da própria página.',
                        'POST, PATCH e DELETE passam por mesmaOrigem() (Origin igual ao host, ou Sec-Fetch-Site same-origin) e o cookie é SameSite=Strict. Nada a relatar.')]))
U.append(unidade(('api/_lib/sessao.js#cookieSessao', 'Cookie da sessão'),
                 ('api/_lib/sessao.js#COOKIE __Host-estudio', 'Cookie __Host- HttpOnly Secure'),
                 'WEB-PROTOCOL-AND-AUTH.md#Cookie scope and transport', 'ATTACK-CLASSES.md#Access control',
                 companion('WEB-PROTOCOL-AND-AUTH.md', 'Cookie scope and transport'), ['api/_lib/sessao.js', 'vercel.json'], 'covered',
                 [check(T, ['api/_lib/sessao.js', 'vercel.json'],
                        'O token da sessão não pode ser lido por script nem ir por http.',
                        '__Host-, HttpOnly, Secure, SameSite=Strict, Path=/; HSTS de 2 anos no vercel.json. O cookie não é assinado, mas quem decide o acesso é o token do Supabase, conferido a cada chamada (o "u" do cookie só vira chave do limite de textos: ver o achado do limite).')]))
U.append(unidade(('api/entrar.js#POST /api/entrar', 'Entrar com usuário e senha'),
                 ('api/_lib/supabase.js#membro', 'Lista de membros (estudio_membros)'),
                 'ATTACK-CLASSES.md#Access control', 'ATTACK-CLASSES.md#Access control', [],
                 ['api/entrar.js', 'api/_lib/supabase.js', 'supabase/1-criar-tabelas.sql'], 'covered',
                 [check(T, ['api/entrar.js', 'api/_lib/supabase.js', 'supabase/1-criar-tabelas.sql'],
                        'Só conta liberada em estudio_membros entra e usa o estúdio.',
                        'Quem não é membro leva 403 e sai do Supabase; as tabelas e o Storage pedem estudio_sou_membro() no RLS. Freio de senha por IP só na memória da função (barreira a mais; o Supabase Auth também limita).')]))

# 2. Baixar o vídeo da Venice: o servidor busca o link guardado (achado 1)
U.append(unidade(('api/video.js#GET /api/video?acao=baixar', 'Baixar ou assistir o vídeo'),
                 ('api/_lib/venice.js#linkSeguro', 'Link do vídeo guardado na linha (só https)'),
                 'ATTACK-CLASSES.md#Resource and file handling', 'ATTACK-CLASSES.md#Resource and file handling',
                 companion('CLOUD-AND-DEPLOYMENT.md', 'Metadata and internal-service reachability'),
                 ['api/video.js', 'api/_lib/venice.js', 'supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql'], 'candidate',
                 [check(T, ['api/video.js', 'api/_lib/venice.js', 'supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql'],
                        'O servidor só busca endereço que a própria Venice deu.',
                        'Quebrado: o papel authenticated muda url, status e tarefa da própria linha; baixar() passa v.url para arquivoDoVideo(), que aceita qualquer https e segue redirecionamento.'),
                  check(T, ['supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql', 'testes/banco-supabase-falso.sql'],
                        'Membro comum não grava endereço na própria linha.',
                        'Quebrado no banco de teste local: INSERT com provedor venice e UPDATE de url, status e tarefa passaram como authenticated.', A + 'poc_banco.log'),
                  check(T, ['api/_lib/venice.js'],
                        'arquivoDoVideo() não alcança serviço interno.',
                        'Quebrado em 127.0.0.1: link https que redireciona para http interno devolveu o corpo do serviço interno.', A + 'poc_fetch.log'),
                  check(V, ['api/video.js', 'api/_lib/venice.js', 'supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql'], 'O segundo olhar tenta derrubar o achado.', 'Mantido: qualquer linha da Venice já serve (url continua editável depois da tarefa fixa); impacto interno não demonstrado (a Vercel roda em AWS Lambda, sem endereço de metadados); o content-type escolhido só atinge quem pediu.')],
                 ['estudio-video:ssrf-link-venice']))

# 3. A tarefa plantada na própria linha (achado 2, a conferir)
U.append(unidade(('api/video.js#GET /api/video?acao=status|baixar', 'Consultar e baixar pelo código da tarefa'),
                 ('supabase/1-criar-tabelas.sql#estudio_videos_antes_de_mudar', 'Código da tarefa fixo depois de gravado'),
                 'DATA-ISOLATION-AND-LIFECYCLE.md#Missing tenant or owner enforcement', 'ATTACK-CLASSES.md#Access control',
                 companion('DATA-ISOLATION-AND-LIFECYCLE.md', 'Missing tenant or owner enforcement'),
                 ['api/video.js', 'api/_lib/minimax.js', 'api/_lib/venice.js', 'supabase/1-criar-tabelas.sql'], 'candidate',
                 [check(T, ['api/video.js', 'api/_lib/minimax.js', 'api/_lib/venice.js', 'supabase/1-criar-tabelas.sql'],
                        'O servidor só consulta tarefa criada por ele para aquela pessoa.',
                        'Quebrado na fonte: a pessoa grava a tarefa na própria linha (uma vez) e o servidor consulta com a chave do estúdio; falta saber se os códigos são adivinháveis.'),
                  check(V, ['api/video.js', 'api/_lib/minimax.js', 'supabase/7-pessoas-e-compartilhar.sql'], 'O segundo olhar tenta derrubar o achado.', 'Mantido: o código da MiniMax vai no nome do arquivo do vídeo compartilhado (video.js 207 e 214); os da Venice são uuid e não dá para adivinhar.')],
                 ['estudio-video:tarefa-plantada']))

# 4. Limite de textos (achado 3)
U.append(unidade(('api/dados.js#POST /api/dados?acao=escrever', 'Criar o texto com a Venice'),
                 ('api/_lib/sessao.js#sessaoDoPedido', 'Id da pessoa lido do cookie'),
                 'RESOURCE-EXHAUSTION-AND-AVAILABILITY.md#Quota-accounting scope and reset gaps', 'ATTACK-CLASSES.md#Business logic',
                 companion('RESOURCE-EXHAUSTION-AND-AVAILABILITY.md', 'Quota-accounting scope and reset gaps'),
                 ['api/dados.js', 'api/_lib/sessao.js'], 'candidate',
                 [check(T, ['api/dados.js', 'api/_lib/sessao.js'],
                        'O limite de 40 textos por hora vale por pessoa.',
                        'Quebrado: a chave do limite é o "u" do cookie, que a pessoa escreve como quiser.'),
                  check(T, ['api/_lib/sessao.js'],
                        'O "u" da sessão é o dono do token.',
                        'Quebrado em teste local: dois cookies com o mesmo token e "u" diferentes viraram duas pessoas.', A + 'poc_cookie.log'),
                  check(V, ['api/dados.js', 'api/_lib/sessao.js'], 'O segundo olhar tenta derrubar o achado.', 'Mantido e mais fácil: pedidos ao mesmo tempo passam todos, porque a conta só é gravada depois de duas esperas.')],
                 ['estudio-video:limite-textos-cookie']))

# 5. Isolamento entre pessoas nas tabelas e no Storage
U.append(unidade(('api/video.js|api/imagem.js|api/dados.js#lista, criar, arquivo, pastas, mover', 'Listas, pedidos, pastas e arquivos'),
                 ('supabase/1-criar-tabelas.sql#estudio_sou_membro', 'RLS por dono + membro, gatilhos de pasta e de arquivo'),
                 'DATA-ISOLATION-AND-LIFECYCLE.md#Missing tenant or owner enforcement', 'ATTACK-CLASSES.md#Access control',
                 companion('DATA-ISOLATION-AND-LIFECYCLE.md', 'Missing tenant or owner enforcement'),
                 ['api/video.js', 'api/imagem.js', 'api/dados.js', 'supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql', 'supabase/6-pastas.sql'],
                 'covered',
                 [check(T, ['api/video.js', 'api/imagem.js', 'api/dados.js', 'api/_lib/supabase.js', 'supabase/1-criar-tabelas.sql',
                            'supabase/4-venice-e-imagens.sql', 'supabase/6-pastas.sql'],
                        'Cada pessoa só lê e muda o que é dela.',
                        'RLS em todas as tabelas (dono + estudio_sou_membro), permissão por coluna, gatilho de pasta de outro, arquivo fixo na pasta do dono e Storage só na própria pasta. Nada a relatar além do link e da tarefa (unidades acima).')]))

# 6. Funções de administrador
U.append(unidade(('api/dados.js#pessoas, mudar-pessoa, senha-pessoa, compartilhar', 'Pessoas e compartilhar (administrador)'),
                 ('supabase/7-pessoas-e-compartilhar.sql#estudio_admin_conferir', 'Função do banco confere o administrador'),
                 'ATTACK-CLASSES.md#Access control', 'ATTACK-CLASSES.md#Access control', [],
                 ['api/dados.js', 'supabase/7-pessoas-e-compartilhar.sql'], 'covered',
                 [check(T, ['api/dados.js', 'supabase/7-pessoas-e-compartilhar.sql'],
                        'Só o administrador cria pessoa, troca senha, muda limite e compartilha.',
                        'Todas as funções SECURITY DEFINER com search_path vazio chamam estudio_admin_conferir(); nova senha só em conta @estudio.local não administradora e nunca a própria; compartilhar só pasta do próprio administrador.')]))

# 7. Compartilhados
U.append(unidade(('api/dados.js#GET compartilhados; api/video.js#baixar; api/imagem.js#arquivo', 'Ver e baixar o que foi compartilhado'),
                 ('supabase/7-pessoas-e-compartilhar.sql#estudio_item_compartilhado', 'Item compartilhado pela pasta do dono'),
                 'DATA-ISOLATION-AND-LIFECYCLE.md#Blob and signed-reference overreach', 'ATTACK-CLASSES.md#Access control',
                 companion('DATA-ISOLATION-AND-LIFECYCLE.md', 'Blob and signed-reference overreach'),
                 ['supabase/7-pessoas-e-compartilhar.sql', 'api/dados.js', 'api/video.js', 'api/imagem.js'], 'covered',
                 [check(T, ['supabase/7-pessoas-e-compartilhar.sql', 'api/dados.js', 'api/video.js', 'api/imagem.js'],
                        'Quem recebeu vê só o pronto das pastas compartilhadas, sem o texto e sem o código da tarefa.',
                        'As funções exigem membro ativo dos dois lados, pasta do próprio dono do item, item pronto e não apagado; não devolvem texto nem tarefa; o Storage lê só o arquivo da linha compartilhada.')]))

# 8. Tela: HTML montado com dado
U.append(unidade(('app.js#innerHTML', 'Tela (37 lugares que montam HTML)'),
                 ('app.js#esc', 'esc() e CSP script-src self'),
                 'CLIENT-SIDE.md#DOM-based XSS', 'ATTACK-CLASSES.md#Injection',
                 companion('CLIENT-SIDE.md', 'DOM-based XSS'), ['app.js', 'vercel.json', 'index.html'], 'covered',
                 [check(T, ['app.js', 'vercel.json'],
                        'Texto que vem do banco, da Venice ou da pessoa nunca vira HTML.',
                        'Os 230 ${...} dentro de HTML foram listados por script: o dado de fora passa por esc() (erro, avisinho, listas, modelos da Venice); o resto é número ou texto fixo. CSP sem unsafe-inline segura script e atributo on*. Nada a relatar.')]))

# 9. Service worker
U.append(unidade(('sw.js#fetch', 'Service worker'),
                 ('sw.js#url.pathname /api/', 'Nada de /api no cache'),
                 'CLIENT-SIDE.md#Service-worker cache and identity confusion', 'ATTACK-CLASSES.md#Feature abuse and data leakage',
                 companion('CLIENT-SIDE.md', 'Service-worker cache and identity confusion'), ['sw.js'], 'covered',
                 [check(T, ['sw.js'], 'Dado de uma conta não fica no aparelho para a próxima.',
                        'Só guarda a casca (lista fixa); /api e outro domínio passam direto. Nada a relatar.')]))

# 10. Cabeçalhos e publicação
U.append(unidade(('vercel.json#headers', 'Cabeçalhos de segurança'),
                 ('vercel.json#Content-Security-Policy', 'CSP, HSTS, nosniff, frame-ancestors'),
                 'ATTACK-CLASSES.md#Obvious things', 'ATTACK-CLASSES.md#Obvious things', [], ['vercel.json'], 'covered',
                 [check(T, ['vercel.json'], 'A página não roda script de fora nem abre dentro de outra.',
                        "CSP default-src self, script-src self, object-src none, frame-ancestors none; HSTS; nosniff; Referrer no-referrer. media-src https: é necessário para o vídeo da MiniMax.")]))

# 11. Dependências
U.append(unidade(('package.json#dependencies', 'Dependências'),
                 ('package.json#dependencies', 'Nenhuma dependência'),
                 'SUPPLY-CHAIN-AND-RELEASE.md#Dependency source and namespace confusion', None,
                 companion('SUPPLY-CHAIN-AND-RELEASE.md', 'Dependency source and namespace confusion'), ['package.json'], 'covered',
                 [check(T, ['package.json'], 'Nada de fora entra no que vai para a Vercel.',
                        'package.json sem dependências; o servidor usa só o Node e fetch. Nada a relatar.')]))

# 12. Texto pela IA
U.append(unidade(('api/dados.js#escrever', 'Criar o texto com a IA'),
                 ('api/_lib/venice.js#instrucoesDoTexto', 'Pedido da pessoa vira texto só para ela'),
                 'AI-AND-LLM.md#Prompt role and provenance confusion', 'ATTACK-CLASSES.md#Injection',
                 companion('AI-AND-LLM.md', 'Prompt role and provenance confusion'), ['api/dados.js', 'api/_lib/venice.js'], 'covered',
                 [check(T, ['api/dados.js', 'api/_lib/venice.js'], 'Instrução escondida no pedido não ganha poder.',
                        'A IA não tem ferramenta nem dado de outra pessoa; a resposta volta só para quem pediu e passa por esc() na tela. Nada a relatar.')]))

# 13. Cotação e catálogo sem conferir membro
U.append(unidade(('api/video.js#POST cotacao; GET modelos-venice', 'Cotação e lista de modelos da Venice'),
                 ('api/_lib/sessao.js#sessaoDoPedido', 'Só a sessão, sem conferir membro'),
                 'RESOURCE-EXHAUSTION-AND-AVAILABILITY.md#Pre-authentication work imbalance', 'ATTACK-CLASSES.md#Business logic',
                 companion('RESOURCE-EXHAUSTION-AND-AVAILABILITY.md', 'Pre-authentication work imbalance'), ['api/video.js'], 'candidate',
                 [check(T, ['api/video.js', 'api/_lib/sessao.js'], 'Quem não entrou não usa a chave da Venice do estúdio.',
                        'Quebrado: cotação e catálogo não falam com o Supabase; o cookie só é conferido no formato, então um cookie inventado passa.', A + 'poc_cookie.log'),
                  check(V, ['api/video.js', 'api/_lib/sessao.js'], 'O segundo olhar tenta derrubar o achado.', 'Achado do segundo olhar: cookie {a:x, r:y, e:9999999999} e Origin falso pelo curl chamam /video/quote com a chave do estúdio.')],
                 ['estudio-video:cotacao-sem-login']))

# 4b. Limite do dia (achado do segundo olhar)
U.append(unidade(('api/video.js|api/imagem.js#POST criar', 'Pedir vídeo ou imagem'),
                 ('supabase/1-criar-tabelas.sql#estudio_videos_antes_de_criar', 'Limite do dia contado na criação'),
                 'RESOURCE-EXHAUSTION-AND-AVAILABILITY.md#Quota-accounting scope and reset gaps', 'ATTACK-CLASSES.md#Business logic',
                 companion('RESOURCE-EXHAUSTION-AND-AVAILABILITY.md', 'Quota-accounting scope and reset gaps'),
                 ['api/video.js', 'api/imagem.js', 'supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql'], 'candidate',
                 [check(V, ['api/video.js', 'api/imagem.js', 'supabase/1-criar-tabelas.sql', 'supabase/4-venice-e-imagens.sql'], 'O limite do dia segura quantos pedidos pagos a pessoa faz.',
                        'Quebrado (achado do segundo olhar): enquanto o servidor espera a IA, a pessoa muda a própria linha para nao_enviado e libera a vaga; depois o servidor grava queued ou pronta por cima.'),
                  check(T, ['supabase/1-criar-tabelas.sql', 'testes/banco-supabase-falso.sql'], 'O limite do dia segura quantos pedidos pagos a pessoa faz.',
                        'Quebrado no banco de teste local: com limite 1, duas linhas terminaram em queued.', A + 'poc_limite.log')],
                 ['estudio-video:limite-do-dia-nao-enviado']))

# Fora do escopo e adiado
for s, b, c, motivo, st in [
    (('supabase/config#Auth settings', 'Configuração do Supabase (cadastro aberto, e-mail, senha)'), ('supabase/config#User Signups', 'Painel do Supabase'),
     'CLOUD-AND-DEPLOYMENT.md#Unexpected service or management-plane reachability', 'Configuração do painel não está no repositório; o README manda desligar o cadastro aberto. Conferir no painel.', 'out_of_scope'),
    (('vercel/project#settings', 'Projeto na Vercel (variáveis, domínios, proteção)'), ('vercel/project#env', 'Painel da Vercel'),
     'CLOUD-AND-DEPLOYMENT.md#Workload identity and IAM attack classes', 'Configuração do painel não está no repositório.', 'out_of_scope'),
    (('scripts/|testes/#teste local', 'Teste local e scripts'), ('scripts/servidor-local.mjs#127.0.0.1', 'Só no computador'),
     'ATTACK-CLASSES.md#Wildcard', 'Não vai para a Vercel (.vercelignore).', 'out_of_scope'),
    (('app.js#href, src, download', 'Tela: links, src e download montados com dado'), ('app.js#encodeURIComponent', 'Montagem de URL na tela'),
     'CLIENT-SIDE.md#DOM clobbering', 'Perfil rápido: o app.js (119 KB) foi lido por busca nos innerHTML, não linha a linha. Fica para a rodada 2.', 'deferred'),
]:
    U.append(unidade(s, b, c, None, [], [], st, pendente=[motivo]))

U.sort(key=lambda u: u['coverage_id'])
ids = [u['coverage_id'] for u in U]
assert len(ids) == len(set(ids)), 'coverage_id repetido'
for u in U:
    assert u['reviewed_paths'] == sorted({p for c in u['local_checks'] for p in c['reviewed_paths']})


# ---------------------------------------------------------------- achados
def tr(kind, f, l, scope, d): return {'kind': kind, 'file': f, 'line': l, 'scope': scope, 'description': d}
def ev(f, l, d): return {'file': f, 'line': l, 'description': d}


ACHADOS = [
    {
        'verdict': 'confirmed',
        'fingerprint': 'estudio-video:limite-do-dia-nao-enviado',
        'title': 'Membro passa do limite do dia de vídeos e imagens mudando a própria linha para nao_enviado',
        'description': 'O limite do dia é contado quando a linha nasce, sem as linhas nao_enviado. Enquanto o servidor espera a MiniMax ou a Venice, a linha fica enviando e sem tarefa, e a pessoa pode mudá-la para nao_enviado direto no Supabase com o próprio token. A vaga volta, ela pede de novo, e o servidor depois grava queued (vídeo) ou pronta (imagem) por cima. Resultado: pedidos pagos sem limite, na conta do estúdio.',
        'root_cause': 'O servidor grava com o token da pessoa, então a pessoa tem os mesmos direitos de UPDATE em status, tarefa e url. O gatilho de mudança só barra ir para nao_enviado depois que existe tarefa (vídeo) ou fora de enviando (imagem), e não barra sair de nao_enviado.',
        'intended_behavior': 'Só o servidor decide se um pedido foi enviado. nao_enviado é final, e a pessoa não muda status, tarefa nem url da própria linha.',
        'trace': [
            tr('entrypoint', 'api/video.js', 308, 'fetch (acao=criar)', 'POST /api/video?acao=criar'),
            tr('propagation', 'supabase/1-criar-tabelas.sql', 103, 'estudio_videos_antes_de_criar', 'conta só as linhas do dia que não são nao_enviado'),
            tr('propagation', 'api/video.js', 125, 'criarNaVenice', 'a linha fica enviando enquanto a Venice responde (a MiniMax em criarNaMinimax, linha 158; a imagem em api/imagem.js, linha 90, leva 40 a 49 s)'),
            tr('propagation', 'supabase/1-criar-tabelas.sql', 243, 'grant update', 'authenticated pode mudar status, tarefa e url da própria linha'),
            tr('sink', 'api/video.js', 136, 'criarNaVenice', 'o servidor grava {tarefa, status: queued} por cima de nao_enviado (MiniMax na linha 169, imagem pronta em api/imagem.js, linha 108)'),
        ],
        'evidence': [
            ev('supabase/1-criar-tabelas.sql', 134, 'só barra ir para nao_enviado quando já há tarefa; sair de nao_enviado é livre'),
            ev('supabase/4-venice-e-imagens.sql', 114, 'na imagem, enviando pode ir para nao_enviado, e nada barra voltar'),
            ev('api/imagem.js', 108, "mudarLinha(..., { status: 'pronta', arquivo }) grava por cima sem conferir o status de antes"),
        ],
        'conditions': [
            {'kind': 'authentication_level', 'description': 'Conta liberada em estudio_membros com limite do dia maior que zero (não "só ver").'},
            {'kind': 'system_configuration', 'description': 'A chave pública do Supabase e a URL do projeto, para falar com o PostgREST direto.'},
            {'kind': 'timing_dependency', 'description': 'Mudar a linha enquanto o servidor espera a IA: segundos no vídeo, 40 a 49 s na imagem.'},
        ],
        'execution': {
            'attacker_perspective': 'Membro comum do estúdio, com a própria sessão.',
            'payloads': ['PATCH /rest/v1/estudio_imagens?id=eq.<id da linha enviando> {"status":"nao_enviado"}'],
            'instructions': ['Pedir uma imagem (ou um vídeo) no estúdio.',
                             'Enquanto o botão conta os segundos, mudar a própria linha para nao_enviado pelo PostgREST.',
                             'Pedir de novo: o gatilho deixa passar, porque a primeira não conta mais.',
                             'As duas terminam prontas (ou queued) e cobradas.'],
            'observed_result': 'Banco de teste local, limite 1: a linha "um" foi para nao_enviado, a "dois" passou, e as duas terminaram queued (agents/thomas/artifacts/poc_limite.log). Nada foi feito em produção.',
        },
        'remediation': {
            'strategy': 'No banco: nao_enviado vira final (o gatilho recusa sair dele), e status, tarefa e url saem do GRANT de UPDATE de authenticated. As gravações do servidor passam para funções SECURITY DEFINER que exigem um segredo do servidor, conferido pelo sha256 contra o Vault (o mesmo jeito do LifeFit). Alternativa menor: o servidor assina (HMAC) o estado e confere antes de gravar.',
        },
        'severity': {
            'likelihood': {'score': 'medium', 'reason': 'Pede uma conta de membro, a chamada direta ao Supabase e acertar a janela; o estúdio tem poucas pessoas, todas criadas pelo dono.'},
            'impact': {'score': 'high', 'reason': 'O limite do dia é a única trava de gasto por pessoa: sem ele, um membro gasta o saldo da MiniMax e da Venice até acabar.'},
            'overall_severity': 'high',
        },
        'confidence': {'score': 'high', 'reason': 'Achado do segundo olhar, conferido na fonte e reproduzido no banco de teste local.'},
    },
    {
        'verdict': 'confirmed',
        'fingerprint': 'estudio-video:ssrf-link-venice',
        'title': 'Membro do estúdio faz o servidor buscar qualquer endereço e devolver a resposta (proxy aberto, SSRF com leitura)',
        'description': 'O link do vídeo da Venice fica na coluna url da linha da própria pessoa, e a pessoa pode mudar essa coluna direto no Supabase com o próprio token, em qualquer linha Venice dela (a url não fica fixa, nem depois de pronta). Ao baixar, o servidor busca esse link (qualquer https, seguindo redirecionamento) e devolve o corpo e o content-type para quem pediu.',
        'root_cause': 'O servidor confia num valor que a própria pessoa consegue gravar: o GRANT de UPDATE em url, status e tarefa existe porque o servidor grava com o token da pessoa, e arquivoDoVideo() só confere que o endereço é https.',
        'intended_behavior': 'O servidor só busca o link que a própria Venice devolveu para aquele pedido, e nunca segue redirecionamento para endereço interno.',
        'trace': [
            tr('entrypoint', 'api/video.js', 319, 'fetch (acao=baixar)', 'GET /api/video?acao=baixar&id=<linha da pessoa>'),
            tr('propagation', 'supabase/1-criar-tabelas.sql', 243, 'grant update', 'authenticated pode mudar tarefa, status e url da própria linha'),
            tr('propagation', 'supabase/4-venice-e-imagens.sql', 36, 'grant insert (provedor)', 'authenticated cria linha com provedor venice'),
            tr('propagation', 'api/video.js', 229, 'baixar', 'v.url da linha vai para venice.arquivoDoVideo'),
            tr('sink', 'api/_lib/venice.js', 253, 'arquivoDoVideo', "fetch(link, { redirect: 'follow' }) só com linkSeguro (https)"),
            tr('sink', 'api/video.js', 219, 'repassarVideo', 'o corpo e o content-type da resposta voltam para quem pediu'),
        ],
        'evidence': [
            ev('supabase/1-criar-tabelas.sql', 243, 'grant update (tarefa, status, url, erro, segundos_cobrados, apagado_em) on public.estudio_videos to authenticated'),
            ev('supabase/1-criar-tabelas.sql', 131, 'o gatilho de mudança só fixa a tarefa depois de gravada e barra voltar para nao_enviado; url e status ficam livres'),
            ev('api/_lib/venice.js', 299, 'linkSeguro aceita qualquer https'),
            ev('api/_lib/venice.js', 253, "redirect: 'follow' leva de um https de fora para um http interno"),
        ],
        'conditions': [
            {'kind': 'authentication_level', 'description': 'Conta liberada em estudio_membros (membro comum basta).'},
            {'kind': 'system_configuration', 'description': 'A chave pública do Supabase (feita para ser pública) e a URL do projeto, para falar com o PostgREST direto.'},
        ],
        'execution': {
            'attacker_perspective': 'Membro comum do estúdio, com a própria sessão.',
            'payloads': ['PATCH /rest/v1/estudio_videos?id=eq.<id> {"tarefa":"x","status":"succeeded","url":"https://site-do-atacante/redireciona"}',
                         'https://site-do-atacante/redireciona -> 302 http://<serviço interno>/'],
            'instructions': ['Pedir um vídeo pela Venice no estúdio (cria a linha com provedor venice).',
                             'Com o token da própria sessão e a chave pública, mudar tarefa, status e url da linha pelo PostgREST.',
                             'Abrir /api/video?acao=baixar&id=<id>: o servidor busca o link, segue o redirecionamento e devolve o corpo.'],
            'observed_result': 'Banco de teste local: o UPDATE passou como authenticated (agents/thomas/artifacts/poc_banco.log). Node local: arquivoDoVideo() com link https que redireciona para http em 127.0.0.1 devolveu "SEGREDO-DO-SERVICO-INTERNO /metadados" (poc_fetch.log). Nada foi feito em produção.',
        },
        'remediation': {
            'strategy': 'Assinar o link: quando a Venice devolve o link, o servidor guarda junto uma assinatura HMAC (segredo só do servidor, sobre id da linha + link) e só busca link com assinatura válida. Buscar com redirect "manual" e seguir só para https fora de faixa interna, ou fixar os domínios da Venice. A mesma assinatura vale para a tarefa (achado 2).',
        },
        'severity': {
            'likelihood': {'score': 'medium', 'reason': 'Pede uma conta de membro e uma chamada direta ao Supabase; o estúdio tem poucas pessoas, todas criadas pelo dono.'},
            'impact': {'score': 'medium', 'reason': 'O servidor vira proxy com leitura completa para qualquer site, com o endereço da Vercel. O alcance interno é especulativo: as funções da Vercel rodam no AWS Lambda, que não tem endpoint de metadados, e não achamos serviço interno alcançável. O content-type escolhido só chega a quem pediu (XSS em si mesmo).'},
            'overall_severity': 'medium',
        },
        'confidence': {'score': 'high', 'reason': 'Caminho inteiro lido na fonte, as duas metades demonstradas localmente e o segundo olhar confirmou (com a correção do impacto).'},
    },
    {
        'verdict': 'needs_validation',
        'fingerprint': 'estudio-video:tarefa-plantada',
        'title': 'Código de tarefa de outra pessoa plantado na própria linha',
        'description': 'A pessoa grava a tarefa da própria linha uma vez, direto no Supabase. O servidor consulta a MiniMax ou a Venice com a chave do estúdio e devolve o vídeo dessa tarefa, de quem for.',
        'claimed_root_cause': 'O servidor confia que a tarefa da linha foi ele que gravou; o índice único é só por pessoa (user_id, tarefa).',
        'trace': [
            tr('entrypoint', 'api/video.js', 319, 'fetch (acao=baixar)', 'GET /api/video?acao=baixar&id=<linha da pessoa>'),
            tr('propagation', 'supabase/1-criar-tabelas.sql', 43, 'estudio_videos_tarefa', 'índice único por (user_id, tarefa): a mesma tarefa pode estar em duas contas'),
            tr('sink', 'api/video.js', 232, 'baixar', 'consultarVideo(v.tarefa) com a chave da MiniMax do estúdio e o vídeo volta para quem pediu'),
        ],
        'evidence': [
            ev('supabase/1-criar-tabelas.sql', 131, 'a tarefa só fica fixa depois de gravada: enquanto é nula, a pessoa escolhe'),
            ev('api/_lib/minimax.js', 83, 'consultarVideo usa só o código, com a chave do estúdio'),
            ev('api/video.js', 207, 'nomeDoArquivo põe o código inteiro da MiniMax no nome do arquivo baixado (a Venice só os 8 primeiros)'),
            ev('api/video.js', 214, 'o nome vai no content-disposition, inclusive do vídeo compartilhado'),
            ev('supabase/1-criar-tabelas.sql', 134, 'plantar a tarefa numa linha nao_enviado não gasta o limite do dia'),
        ],
        'blockers': ['Os códigos da Venice são uuid (não dá para adivinhar). Os da MiniMax são números e o código completo vaza no nome do arquivo de um vídeo compartilhado; mas quem recebe o compartilhado já pode baixar aquele vídeo, então o ganho é baixo. Falta saber se os números da MiniMax seguem sequência.'],
        'validation_plan': {
            'local': 'Olhar 10 códigos reais da MiniMax e da Venice na tabela (só os do dono) e ver se seguem sequência.',
            'deployment': 'Com duas contas de teste: plantar na conta B a tarefa de um vídeo da conta A e abrir o baixar da conta B.',
        },
    },
    {
        'verdict': 'confirmed',
        'fingerprint': 'estudio-video:limite-textos-cookie',
        'title': 'O limite de 40 textos por hora usa o id escrito no cookie',
        'description': 'O limite de textos pela Venice conta pelo "u" do cookie, que não é conferido com o token. Trocando o "u" a cada pedido, um membro passa do limite e gasta a conta da Venice. Há também uma corrida: a conta é lida antes de dois await e só gravada depois, então pedidos simultâneos passam juntos mesmo sem mexer no cookie.',
        'root_cause': 'sessaoDoPedido() devolve o "u" que veio no cookie (o cookie não é assinado) e escrever() usa esse valor como chave; a conta é lida e gravada em momentos diferentes, com espera no meio.',
        'intended_behavior': 'O limite conta pelo id da pessoa dono do token (o sub do JWT ou o id que o Supabase devolve).',
        'trace': [
            tr('entrypoint', 'api/dados.js', 324, 'fetch (acao=escrever)', 'POST /api/dados?acao=escrever'),
            tr('propagation', 'api/_lib/sessao.js', 32, 'decodificar', 'u vem do cookie sem conferir'),
            tr('sink', 'api/dados.js', 272, 'escrever', 'pedidosDeTexto.get(sessao.u): a chave do limite'),
        ],
        'evidence': [ev('api/dados.js', 288, 'pedidosDeTexto.set(sessao.u, recentes)'), ev('api/_lib/sessao.js', 43, 'sessão ainda válida volta como veio, sem ir ao Supabase')],
        'conditions': [{'kind': 'authentication_level', 'description': 'Conta de membro que pode criar (não "só ver").'}],
        'execution': {
            'attacker_perspective': 'Membro comum com a própria sessão.',
            'payloads': ['cookie __Host-estudio = base64url({"a":<token>,"r":<refresh>,"e":<futuro>,"u":"qualquer-coisa-N"})'],
            'instructions': ['Trocar o "u" do cookie a cada pedido de texto.'],
            'observed_result': 'Teste local: dois cookies com o mesmo token e "u" diferentes viraram duas pessoas para sessaoDoPedido (agents/thomas/artifacts/poc_cookie.log).',
        },
        'remediation': {'strategy': 'Usar como chave o sub do token (ler o JWT) ou o id devolvido pelo membro(), e reservar a vaga (gravar a conta) antes do primeiro await. O limite em memória vale por instância: guardar a conta no banco se o gasto crescer.'},
        'severity': {
            'likelihood': {'score': 'low', 'reason': 'Pede membro que mexa no próprio cookie.'},
            'impact': {'score': 'low', 'reason': 'Cada texto custa menos de 1 centavo de dólar; o dano é gasto, não dado.'},
            'overall_severity': 'low',
        },
        'confidence': {'score': 'high', 'reason': 'Fonte e teste local batem.'},
    },
    {
        'verdict': 'confirmed',
        'fingerprint': 'estudio-video:cotacao-sem-login',
        'title': 'Cotação e lista de modelos da Venice respondem a cookie inventado',
        'description': 'A cotação (/video/quote) e a lista de modelos usam a chave da Venice do estúdio sem conferir se a pessoa é membro. O cookie não é assinado e, com a validade no futuro, volta como veio sem ir ao Supabase. Um cookie inventado mais um Origin falso (fácil fora do navegador) basta.',
        'root_cause': 'cotacao() e modelosVenice() não chamam membro(), e sessaoDoPedido() só confere o formato do cookie.',
        'intended_behavior': 'Só membro usa a chave da Venice do estúdio, como já faz o saldo.',
        'trace': [
            tr('entrypoint', 'api/video.js', 311, 'fetch (acao=cotacao)', 'POST /api/video?acao=cotacao (e GET acao=modelos-venice, linha 309)'),
            tr('propagation', 'api/_lib/sessao.js', 43, 'sessaoDoPedido', 'cookie com validade futura volta sem conferir o token'),
            tr('sink', 'api/video.js', 255, 'cotacao', 'chama a Venice com a chave do estúdio, sem membro()'),
        ],
        'evidence': [
            ev('api/video.js', 248, 'modelosVenice não confere membro'),
            ev('api/video.js', 282, 'saldo confere membro: a cotação deveria fazer o mesmo'),
            ev('api/_lib/sessao.js', 30, 'o cookie é JSON em base64url, sem assinatura'),
        ],
        'conditions': [{'kind': 'authentication_level', 'description': 'Nenhuma conta: basta inventar o cookie.'}],
        'execution': {
            'attacker_perspective': 'Qualquer pessoa na internet, fora do navegador.',
            'payloads': ['cookie __Host-estudio = base64url({"a":"x","r":"y","e":9999999999}) e Origin igual ao do estúdio'],
            'instructions': ['Mandar POST /api/video?acao=cotacao com o cookie inventado, repetidas vezes, variando o pedido para fugir do cache.'],
            'observed_result': 'Teste local: sessaoDoPedido aceitou o cookie sem ir ao Supabase (agents/thomas/artifacts/poc_cookie.log). A chamada à Venice de verdade não foi feita.',
        },
        'remediation': {'strategy': 'Chamar membro() na cotação e na lista de modelos, como no saldo. Mais para frente, assinar o cookie (HMAC) ou ler o sub do JWT.'},
        'severity': {
            'likelihood': {'score': 'medium', 'reason': 'Não pede conta; só saber o caminho.'},
            'impact': {'score': 'low', 'reason': 'A cotação é de graça e tem cache; o risco é gastar o limite de pedidos da chave da Venice e travar o estúdio por um tempo.'},
            'overall_severity': 'low',
        },
        'confidence': {'score': 'high', 'reason': 'Fonte lida pelos dois olhares; a parte do cookie reproduzida localmente.'},
    },
]

os.makedirs(SAIDA + '/agents/thomas/artifacts', exist_ok=True)
for nome in ['poc_limite.log', 'poc_limite.sql', 'poc_banco.log', 'poc_fetch.log', 'poc_cookie.log', 'poc_banco.sql', 'poc_fetch.mjs', 'poc_cookie.mjs']:
    origem = os.path.join(AQUI, nome)
    if not os.path.exists(origem):  # dentro do repo, as provas já estão em agents/thomas/artifacts/
        origem = os.path.join(AQUI, 'agents/thomas/artifacts', nome)
    if os.path.abspath(origem) != os.path.abspath(SAIDA + '/agents/thomas/artifacts/' + nome):
        shutil.copy2(origem, SAIDA + '/agents/thomas/artifacts/' + nome)
json.dump(U, open(SAIDA + '/coverage-ledger.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump(ACHADOS, open(SAIDA + '/findings.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
json.dump({'profile': 'quick', 'scope_paths': ['api/', 'regras.js', 'app.js', 'sw.js', 'vercel.json', 'package.json', 'supabase/'],
           'target': 'matheuscamilored-cmd/videomaker', 'source_ref': FONTE, 'date': '2026-11-26', 'run': 1,
           'auditor': 'Thomas v6.46', 'status': 'complete-partial-coverage'},
          open(SAIDA + '/run-metadata.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print(len(U), 'unidades;', sum(u['status'] == 'covered' for u in U), 'cobertas;', sum(u['status'] == 'candidate' for u in U), 'com achado;',
      len(ACHADOS), 'achados')
