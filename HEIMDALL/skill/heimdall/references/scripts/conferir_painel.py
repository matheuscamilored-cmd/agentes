#!/usr/bin/env python3
"""HEIMDALL · conferir_painel.py (v1.0, 21/12/2026)

Confere um painel do Grafana (JSON exportado, esquema v1 ou v2) ou um arquivo de regras de alerta exportado em JSON
ANTES de importar ou de guardar no repositório. Biblioteca padrão do Python, sem rede, não executa nada do que lê.

FALHA (não importa, não guarda):
  F1  segredo no arquivo (chave sb_secret_, token de conta de serviço glsa_/glc_, JWT eyJ..., Bearer, senha preenchida,
      secureJsonData com valor)
  F2  dado sensível na consulta (conversa, mensagem, saúde, peso, CPF, telefone, e-mail, senha, prompt...; a lista
      cresce com --proibir)
  F3  consulta que escreve no banco (insert, update, delete, drop, alter, truncate, grant, create, copy, call)
  F4  regra de alerta sem o que fazer (anotação o_que_fazer, runbook_url ou description) ou sem para onde vai
AVISO (pode ir, com o motivo escrito):
  A1  SQL sem filtro de tempo ($__timeFilter, $__timeFrom, now()) e sem LIMIT
  A2  painel sem título
  A3  fonte de dados com uid fixo (o painel não sobe noutra conta; use ${DS_...} ou o nome da variável)
  A4  atualização automática abaixo de 1 minuto (gasta consulta à toa)
  A5  mais de 30 painéis (é painel de diagnóstico, não de vigia: ninguém olha 30 gráficos)
  A6  gráfico de série sem unidade

uso:
  python3 conferir_painel.py painel.json [--proibir palavra,palavra] [--json]
  python3 conferir_painel.py --testar
Sai com código 1 se houver FALHA.
"""
import json, re, sys

SEGREDOS = [
    (re.compile(r'sb_secret_[A-Za-z0-9_\-]{8,}'), 'chave secreta do Supabase (sb_secret_)'),
    (re.compile(r'\bglsa_[A-Za-z0-9_]{10,}'), 'token de conta de serviço do Grafana (glsa_)'),
    (re.compile(r'\bglc_[A-Za-z0-9_=\-]{10,}'), 'token do Grafana Cloud (glc_)'),
    (re.compile(r'eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{5,}'), 'JWT (chave do Supabase ou token)'),
    (re.compile(r'Bearer\s+[A-Za-z0-9_\-\.=]{16,}'), 'cabeçalho Bearer com valor'),
    (re.compile(r'postgres(?:ql)?://[^:\s"]+:[^@\s"]+@'), 'endereço do banco com senha'),
]
SENSIVEIS = ['conversa', 'conversas', 'mensagem', 'mensagens', 'chat', 'saude', 'saúde', 'peso', 'diagnostico',
             'diagnóstico', 'transtorno', 'cpf', 'telefone', 'phone', 'email', 'e_mail', 'senha', 'password',
             'prompt', 'endereco', 'endereço', 'nascimento']
ESCRITA = re.compile(r'\b(insert|update|delete|drop|alter|truncate|grant|revoke|create|copy|call|merge)\b', re.I)
TEMPO = re.compile(r'\$__time(Filter|From|To|Group)|\bnow\s*\(\)|\binterval\b|\blimit\s+\d+', re.I)
TIPOS_SERIE = {'timeseries', 'graph', 'barchart', 'trend'}


def _segundos(texto):
    m = re.fullmatch(r'(\d+)(ms|s|m|h|d)', str(texto or '').strip())
    if not m:
        return None
    n, u = int(m.group(1)), m.group(2)
    return n / 1000 if u == 'ms' else n * {'s': 1, 'm': 60, 'h': 3600, 'd': 86400}[u]


def _textos(no):
    if isinstance(no, dict):
        for v in no.values():
            yield from _textos(v)
    elif isinstance(no, list):
        for v in no:
            yield from _textos(v)
    elif isinstance(no, str):
        yield no


def _paineis(no, achados):
    """Junta tudo que parece painel (v1: panels/rows; v2: elements) sem depender do formato exato."""
    if isinstance(no, dict):
        if (('targets' in no or 'queries' in no) and ('type' in no or 'title' in no)) or no.get('kind') == 'Panel':
            achados.append(no)
            if no.get('kind') == 'Panel':
                return achados
        for k, v in no.items():
            if k in ('targets', 'queries'):
                continue
            _paineis(v, achados)
    elif isinstance(no, list):
        for v in no:
            _paineis(v, achados)
    return achados


def _consultas(painel):
    """Cada texto de consulta do painel (rawSql, sql, query, expr), em qualquer profundidade, sem entrar em sub-painéis."""
    chaves = ('rawSql', 'sql', 'query', 'expr', 'rawQuery')
    def andar(no, raiz=False):
        if isinstance(no, dict):
            if not raiz and ('panels' in no and 'title' in no):
                return
            for k, v in no.items():
                if k in ('panels',) and raiz:
                    continue
                if k in chaves and isinstance(v, str) and v.strip():
                    yield k, v
                else:
                    yield from andar(v)
        elif isinstance(no, list):
            for v in no:
                yield from andar(v)
    yield from andar(painel, True)


def _uid_fixo(no, saida):
    if isinstance(no, dict):
        ds = no.get('datasource')
        if isinstance(ds, dict):
            uid = str(ds.get('uid') or '')
            if uid and not uid.startswith('$') and not uid.startswith('${') and uid not in (
                    '-- Grafana --', 'grafana', '-- Mixed --', '-- Dashboard --', 'grafana-testdata-datasource'):
                saida.add(uid)
        for v in no.values():
            _uid_fixo(v, saida)
    elif isinstance(no, list):
        for v in no:
            _uid_fixo(v, saida)
    return saida


def _regras(doc):
    regras = []
    for g in doc.get('groups', []) if isinstance(doc, dict) else []:
        for r in g.get('rules', []):
            regras.append((g.get('name', '?'), r))
    return regras


def conferir(doc, proibir=()):
    falhas, avisos = [], []
    bruto = json.dumps(doc, ensure_ascii=False)
    for padrao, nome in SEGREDOS:
        if padrao.search(bruto):
            falhas.append(f'F1 segredo no arquivo: {nome}. Tire e guarde só no cofre do Grafana.')
    def _seguro(no):
        if isinstance(no, dict):
            for k, v in no.items():
                if k == 'secureJsonData' and isinstance(v, dict) and any(str(x).strip() for x in v.values()):
                    falhas.append('F1 secureJsonData com valor: o segredo não vai no JSON.')
                if k.lower() in ('password', 'senha', 'basicauthpassword') and isinstance(v, str) and v.strip():
                    falhas.append(f'F1 campo "{k}" preenchido.')
                _seguro(v)
        elif isinstance(no, list):
            for v in no:
                _seguro(v)
    _seguro(doc)

    sensiveis = [s.lower() for s in SENSIVEIS] + [p.strip().lower() for p in proibir if p.strip()]
    paineis = _paineis(doc, [])
    for p in paineis:
        titulo = str(p.get('title') or (p.get('spec') or {}).get('title') or '').strip()
        nome = titulo or f'painel id {p.get("id", "?")}'
        if not titulo:
            avisos.append(f'A2 {nome}: sem título. Escreva a pergunta que o painel responde.')
        tipo = str(p.get('type') or '')
        unidade = ((p.get('fieldConfig') or {}).get('defaults') or {}).get('unit')
        if tipo in TIPOS_SERIE and not unidade:
            avisos.append(f'A6 {nome}: gráfico sem unidade (segundos, %, quantidade...).')
        for chave, q in _consultas(p):
            baixo = q.lower()
            palavras = set(re.findall(r'[a-zà-ú_]+', baixo))
            achou = sorted({s for s in sensiveis if s in palavras or any(w.startswith(s + '_') or w.endswith('_' + s) for w in palavras)})
            if achou:
                falhas.append(f'F2 {nome}: a consulta toca {", ".join(achou)}. Painel mostra contagem agregada, nunca dado de pessoa.')
            if chave in ('rawSql', 'sql', 'rawQuery') and re.search(r'\bselect\b', baixo):
                sem_comentario = re.sub(r'--[^\n]*|/\*.*?\*/', ' ', q, flags=re.S)
                if ESCRITA.search(sem_comentario):
                    falhas.append(f'F3 {nome}: a consulta escreve no banco ({ESCRITA.search(sem_comentario).group(1)}). Painel só lê.')
                if not TEMPO.search(q):
                    avisos.append(f'A1 {nome}: SQL sem filtro de tempo e sem LIMIT (lê a tabela inteira a cada atualização).')
            elif chave in ('rawSql', 'sql') and ESCRITA.search(q):
                falhas.append(f'F3 {nome}: a consulta escreve no banco. Painel só lê.')
    if len(paineis) > 30:
        avisos.append(f'A5 {len(paineis)} painéis: é painel de diagnóstico. O de vigia tem até 8, cada um com uma pergunta.')
    uids = _uid_fixo(doc, set())
    if uids:
        avisos.append(f'A3 fonte de dados com uid fixo ({", ".join(sorted(uids)[:3])}{"..." if len(uids) > 3 else ""}): troque por variável para subir noutra conta.')
    if isinstance(doc, dict):
        seg = _segundos(doc.get('refresh'))
        if seg is not None and seg < 60:
            avisos.append(f'A4 atualização a cada {doc.get("refresh")}: abaixo de 1 min gasta consulta à toa.')

    for grupo, r in _regras(doc):
        titulo = r.get('title') or r.get('grafana_alert', {}).get('title') or '?'
        anot = {k.lower(): v for k, v in (r.get('annotations') or {}).items()}
        if not any(str(anot.get(k, '')).strip() for k in ('o_que_fazer', 'runbook_url', 'description')):
            falhas.append(f'F4 alerta "{titulo}" ({grupo}): sem o que fazer. Alerta sem ação vira barulho.')
        rotas = r.get('notification_settings') or {}
        if not (rotas.get('receiver') or r.get('labels')):
            falhas.append(f'F4 alerta "{titulo}" ({grupo}): sem para onde vai (receiver ou etiqueta da política).')
        for t in _textos(r.get('data') or []):
            if len(t) > 12 and re.search(r'\bselect\b', t, re.I):
                sem_comentario = re.sub(r'--[^\n]*|/\*.*?\*/', ' ', t, flags=re.S)
                if ESCRITA.search(sem_comentario):
                    falhas.append(f'F3 alerta "{titulo}": a consulta escreve no banco.')
                palavras = set(re.findall(r'[a-zà-ú_]+', t.lower()))
                achou = sorted({s for s in sensiveis if s in palavras})
                if achou:
                    falhas.append(f'F2 alerta "{titulo}": a consulta toca {", ".join(achou)}.')
    # sem repetição
    falhas = list(dict.fromkeys(falhas))
    avisos = list(dict.fromkeys(avisos))
    return {'paineis': len(paineis), 'alertas': len(_regras(doc)), 'falhas': falhas, 'avisos': avisos}


def imprimir(nome, res):
    print(f'# conferir_painel · {nome}')
    print(f'{res["paineis"]} painéis, {res["alertas"]} alertas · {len(res["falhas"])} FALHA, {len(res["avisos"])} AVISO')
    for f in res['falhas']:
        print('FALHA ', f)
    for a in res['avisos']:
        print('AVISO ', a)
    if not res['falhas'] and not res['avisos']:
        print('OK: nada a apontar.')


def testar():
    casos = 0
    def ok(cond, msg):
        nonlocal casos
        casos += 1
        if not cond:
            raise SystemExit(f'teste falhou: {msg}')
    limpo = {'title': 'Rotinas', 'refresh': '5m', 'panels': [{'id': 1, 'type': 'table', 'title': 'Alguma rotina parou?',
             'datasource': {'type': 'postgres', 'uid': '${DS_SUPABASE}'},
             'targets': [{'rawSql': 'select rotina, atraso_min from painel.rotinas where $__timeFilter(ultima_vez) limit 50'}]}]}
    r = conferir(limpo); ok(not r['falhas'] and not r['avisos'], f'painel limpo: {r}')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['targets'][0]['rawSql'] += ' -- sb_secret_abcdEFGH1234'
    ok(any(f.startswith('F1') for f in conferir(s)['falhas']), 'segredo')
    s = json.loads(json.dumps(limpo)); s['secureJsonData'] = {'password': 'x'}
    ok(any('secureJsonData' in f for f in conferir(s)['falhas']), 'secureJsonData')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['targets'][0]['rawSql'] = 'select count(*) from conversas where $__timeFilter(criado_em)'
    ok(any(f.startswith('F2') for f in conferir(s)['falhas']), 'sensível')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['targets'][0]['rawSql'] = 'select 1 from painel.x limit 1'
    ok(not any(f.startswith('F2') for f in conferir(s, ['lojas'])['falhas']), 'proibir não pega o que não está')
    s['panels'][0]['targets'][0]['rawSql'] = 'select loja from lojas limit 5'
    ok(any(f.startswith('F2') for f in conferir(s, ['lojas'])['falhas']), '--proibir')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['targets'][0]['rawSql'] = 'select 1; delete from posts where $__timeFilter(t)'
    ok(any(f.startswith('F3') for f in conferir(s)['falhas']), 'escrita')
    s['panels'][0]['targets'][0]['rawSql'] = "select 1 -- não apagar (delete) nada\n from x where $__timeFilter(t)"
    ok(not any(f.startswith('F3') for f in conferir(s)['falhas']), 'comentário não conta')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['targets'][0]['rawSql'] = 'select * from painel.rotinas'
    ok(any(a.startswith('A1') for a in conferir(s)['avisos']), 'sem tempo')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['title'] = ''
    ok(any(a.startswith('A2') for a in conferir(s)['avisos']), 'sem título')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['datasource']['uid'] = 'P1809F7CD0C75ACF3'
    ok(any(a.startswith('A3') for a in conferir(s)['avisos']), 'uid fixo')
    s = json.loads(json.dumps(limpo)); s['refresh'] = '10s'
    ok(any(a.startswith('A4') for a in conferir(s)['avisos']), 'refresh')
    s = json.loads(json.dumps(limpo)); s['panels'] = s['panels'] * 31
    ok(any(a.startswith('A5') for a in conferir(s)['avisos']), 'muitos painéis')
    s = json.loads(json.dumps(limpo)); s['panels'][0]['type'] = 'timeseries'
    ok(any(a.startswith('A6') for a in conferir(s)['avisos']), 'sem unidade')
    s['panels'][0]['fieldConfig'] = {'defaults': {'unit': 'm'}}
    ok(not any(a.startswith('A6') for a in conferir(s)['avisos']), 'com unidade')
    alerta = {'groups': [{'name': 'vigia', 'rules': [{'title': 'Rotina parada', 'labels': {'quem': 'matheus'},
              'annotations': {'o_que_fazer': 'Abrir o Supabase > Cron e ver o erro'}, 'data': [{'model': {'rawSql': 'select atraso_min from painel.rotinas'}}]}]}]}
    ok(not conferir(alerta)['falhas'], 'alerta bom')
    a2 = json.loads(json.dumps(alerta)); a2['groups'][0]['rules'][0]['annotations'] = {}
    ok(any(f.startswith('F4') for f in conferir(a2)['falhas']), 'alerta sem ação')
    a3 = json.loads(json.dumps(alerta)); a3['groups'][0]['rules'][0]['labels'] = {}
    ok(any('para onde' in f for f in conferir(a3)['falhas']), 'alerta sem rota')
    v2 = {'apiVersion': 'dashboard.grafana.app/v2', 'spec': {'title': 'v2', 'elements': {'p1': {'kind': 'Panel', 'spec': {'title': 'Fila',
          'data': {'spec': {'queries': [{'spec': {'query': {'spec': {'rawSql': 'select count(*) from mensagens'}}}}]}}}}}}}
    r = conferir(v2)
    ok(r['paineis'] >= 1 and any(f.startswith('F2') for f in r['falhas']), f'esquema v2: {r}')
    print(f'conferir_painel.py: {casos} de {casos} testes passaram.')


def main(argv):
    if '--testar' in argv:
        testar(); return 0
    if not argv or argv[0].startswith('-'):
        print(__doc__); return 2
    proibir = []
    if '--proibir' in argv:
        proibir = argv[argv.index('--proibir') + 1].split(',')
    with open(argv[0], encoding='utf-8') as f:
        doc = json.load(f)
    res = conferir(doc, proibir)
    if '--json' in argv:
        print(json.dumps(res, ensure_ascii=False, indent=1))
    else:
        imprimir(argv[0], res)
    return 1 if res['falhas'] else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
