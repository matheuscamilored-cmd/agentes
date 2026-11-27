#!/usr/bin/env python3
"""ARIADNE · conferir_seo.py v1.0 (26/11/2026)

Conferência de SEO local e de busca por IA, SEM REDE: lê só arquivos já baixados.

  python3 conferir_seo.py pagina arquivo.html [--cidade Londrina]
  python3 conferir_seo.py robots robots.txt
  python3 conferir_seo.py nap fichas.json
  python3 conferir_seo.py nota notas.json
  python3 conferir_seo.py --testar

Saída: linhas OK / AVISO / FALTA. Código: 0 só OK, 1 há AVISO, 2 há FALTA, 3 erro de uso.
"""
import json, re, sys, unicodedata
from html.parser import HTMLParser

PESOS = {"perfil": 25, "avaliacoes": 20, "pagina": 20, "nap": 15, "schema": 10, "ia": 10}
FAIXAS = ((80, "forte: manter e medir"), (60, "bom com buracos: a lista resolve"),
          (40, "fraco: perfil e avaliações primeiro"), (0, "começa do perfil da empresa"))

# Robôs (base viva, parte B, 26/11/2026). tipo: busca = decide a citação ou a busca; treino = só treino.
ROBOS = {
    "Googlebot": "busca", "Bingbot": "busca", "OAI-SearchBot": "busca", "Claude-SearchBot": "busca",
    "PerplexityBot": "busca", "Applebot": "busca",
    "GPTBot": "treino", "ClaudeBot": "treino", "Google-Extended": "treino", "CCBot": "treino",
    "Applebot-Extended": "treino", "Bytespider": "treino",
}

TIPOS_LOCAIS = {"LocalBusiness", "Psychologist", "Dentist", "Physician", "MedicalClinic", "MedicalBusiness",
                "Bakery", "Restaurant", "Store", "ProfessionalService", "HomeAndConstructionBusiness",
                "AutomotiveBusiness", "LegalService", "Attorney", "HealthAndBeautyBusiness", "FoodEstablishment",
                "ElectronicsStore", "ComputerStore", "Organization"}

FONE_RE = re.compile(r'(?:\+?55\s?)?\(?\d{2}\)?\s?9?\d{4}[-\s]?\d{4}')
END_RE = re.compile(r'\b(rua|r\.|avenida|av\.|alameda|travessa|rodovia|estrada|praça)\s+\w+', re.I)


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s or '') if unicodedata.category(c) != 'Mn').lower()


class Leitor(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.title = ''; self.meta = {}; self.links = {}; self.h1 = []; self.lang = None
        self.imgs = 0; self.sem_alt = 0; self.tel = False; self.jsonld = []; self.texto = []
        self._em = None; self._buf = []

    def handle_starttag(self, tag, attrs):
        a = {k.lower(): (v or '') for k, v in attrs}
        if tag == 'html': self.lang = a.get('lang')
        elif tag == 'meta':
            k = (a.get('name') or a.get('property') or '').lower()
            if k: self.meta[k] = a.get('content', '')
        elif tag == 'link' and a.get('rel'):
            self.links[a['rel'].lower()] = a.get('href', '')
        elif tag == 'a' and re.match(r'(tel:|https?://(wa\.me|api\.whatsapp\.com)/)', a.get('href', '').strip(), re.I):
            self.tel = True
        elif tag == 'img':
            self.imgs += 1
            if not a.get('alt', '').strip() and a.get('role') != 'presentation': self.sem_alt += 1
        elif tag in ('title', 'h1') or (tag == 'script' and a.get('type', '').lower() == 'application/ld+json'):
            self._em = 'jsonld' if tag == 'script' else tag; self._buf = []
        elif tag in ('script', 'style'):
            self._em = 'ignorar'; self._buf = []

    def handle_endtag(self, tag):
        if self._em and tag in ('title', 'h1', 'script', 'style'):
            t = ''.join(self._buf).strip()
            if self._em == 'title': self.title = t
            elif self._em == 'h1': self.h1.append(re.sub(r'\s+', ' ', t))
            elif self._em == 'jsonld': self.jsonld.append(t)
            self._em = None

    def handle_data(self, d):
        if self._em: self._buf.append(d)
        if self._em != 'jsonld' and self._em != 'ignorar': self.texto.append(d)


def tipos_jsonld(blocos):
    tipos, itens, erros = set(), [], 0
    def andar(o):
        if isinstance(o, dict):
            t = o.get('@type')
            for x in (t if isinstance(t, list) else [t]):
                if isinstance(x, str): tipos.add(x)
            if t: itens.append(o)
            for v in o.values(): andar(v)
        elif isinstance(o, list):
            for v in o: andar(v)
    for b in blocos:
        try: andar(json.loads(b))
        except ValueError: erros += 1
    return tipos, itens, erros


def so_digitos(s):
    d = re.sub(r'\D', '', s or '')
    return d[2:] if d.startswith('55') and len(d) > 11 else d


def conferir_pagina(html, cidade=None):
    L = Leitor(); L.feed(html)
    out = []
    def r(n, m): out.append((n, m))
    t = L.title
    if not t: r('FALTA', 'sem <title>')
    elif not (10 <= len(t) <= 65): r('AVISO', f'título com {len(t)} caracteres (bom: 10 a 65): "{t}"')
    else: r('OK', f'título: "{t}"')
    d = L.meta.get('description', '')
    if not d: r('FALTA', 'sem meta description')
    elif not (50 <= len(d) <= 165): r('AVISO', f'descrição com {len(d)} caracteres (bom: 50 a 165)')
    else: r('OK', 'descrição')
    if len(L.h1) == 1: r('OK', f'um h1: "{L.h1[0]}"')
    elif not L.h1: r('FALTA', 'sem h1')
    else: r('AVISO', f'{len(L.h1)} h1 (bom: um)')
    r('OK' if L.lang else 'AVISO', f'lang="{L.lang}"' if L.lang else 'sem lang no <html>')
    r('OK' if 'viewport' in L.meta else 'FALTA', 'viewport' if 'viewport' in L.meta else 'sem meta viewport (celular)')
    r('OK' if L.links.get('canonical') else 'AVISO', 'canonical' if L.links.get('canonical') else 'sem link canonical')
    if 'noindex' in L.meta.get('robots', '').lower(): r('FALTA', 'meta robots noindex: a página não entra no Google')
    og = [k for k in ('og:title', 'og:description', 'og:image') if k in L.meta]
    r('OK' if len(og) == 3 else 'AVISO', 'Open Graph completo' if len(og) == 3 else f'Open Graph incompleto ({len(og)} de 3)')
    if L.sem_alt: r('AVISO', f'{L.sem_alt} de {L.imgs} imagens sem alt')
    texto = ' '.join(L.texto)
    fones = FONE_RE.findall(texto)
    r('OK' if fones else 'FALTA', f'telefone visível: {fones[0].strip()}' if fones else 'telefone não está no texto (em imagem não conta)')
    r('OK' if L.tel else 'AVISO', 'link de ligar ou WhatsApp (um toque no celular)' if L.tel else 'sem link tel: nem WhatsApp: no celular não dá para ligar com um toque')
    r('OK' if END_RE.search(texto) else 'AVISO', 'endereço visível' if END_RE.search(texto) else 'endereço não achado no texto (ok se só atende online ou vai até o cliente)')
    if cidade:
        c = sem_acento(cidade)
        r('OK' if c in sem_acento(t) else 'AVISO', f'cidade no título' if c in sem_acento(t) else f'"{cidade}" fora do título')
        r('OK' if any(c in sem_acento(h) for h in L.h1) else 'AVISO', 'cidade no h1' if any(c in sem_acento(h) for h in L.h1) else f'"{cidade}" fora do h1')
    tipos, itens, erros = tipos_jsonld(L.jsonld)
    if erros: r('FALTA', f'{erros} bloco(s) JSON-LD com erro de sintaxe')
    locais = tipos & TIPOS_LOCAIS
    if not L.jsonld: r('FALTA', 'sem schema JSON-LD')
    elif not locais: r('AVISO', f'schema sem tipo de negócio local (achei: {", ".join(sorted(tipos)) or "nenhum"})')
    else:
        r('OK', f'schema: {", ".join(sorted(locais))}')
        neg = next(i for i in itens if set(i.get('@type') if isinstance(i.get('@type'), list) else [i.get('@type')]) & TIPOS_LOCAIS)
        for campo in ('name', 'address', 'telephone'):
            if not neg.get(campo): r('FALTA', f'schema sem {campo}')
        if not neg.get('openingHoursSpecification') and not neg.get('openingHours'): r('AVISO', 'schema sem horário')
        if not neg.get('sameAs'): r('AVISO', 'schema sem sameAs (links dos perfis)')
        tel = so_digitos(str(neg.get('telephone', '')))
        if tel and fones and tel not in {so_digitos(f) for f in fones}:
            r('FALTA', 'telefone do schema diferente do telefone da página')
    return out


def conferir_robots(txt):
    grupos, atuais, novo = {}, [], True
    sitemap = False
    for linha in txt.splitlines():
        l = linha.split('#', 1)[0].strip()
        if not l or ':' not in l: continue
        k, v = [x.strip() for x in l.split(':', 1)]; k = k.lower()
        if k == 'sitemap': sitemap = True; continue
        if k == 'user-agent':
            if novo: atuais = []
            atuais.append(v.lower()); grupos.setdefault(v.lower(), []); novo = False
        elif k in ('allow', 'disallow'):
            for a in atuais: grupos[a].append((k, v))
            novo = True
    out = []
    def bloqueado(robo):
        regras = grupos.get(robo.lower(), grupos.get('*'))
        if regras is None: return None
        dis = [v for k, v in regras if k == 'disallow' and v == '/']
        allow_raiz = [v for k, v in regras if k == 'allow' and v == '/']
        return bool(dis) and not allow_raiz
    for robo, tipo in ROBOS.items():
        b = bloqueado(robo)
        proprio = robo.lower() in grupos
        if b is None: out.append(('OK', f'{robo} ({tipo}): sem regra, liberado'))
        elif b and tipo == 'busca': out.append(('FALTA', f'{robo} ({tipo}): bloqueado{"" if proprio else " pelo *"}; tira o negócio dessa busca'))
        elif b: out.append(('AVISO', f'{robo} ({tipo}): bloqueado{"" if proprio else " pelo *"} (decisão do Matheus: só treino)'))
        else: out.append(('OK', f'{robo} ({tipo}): liberado'))
    out.append(('OK', 'linha Sitemap') if sitemap else ('AVISO', 'sem linha Sitemap no robots.txt'))
    return out


ABREV = {'r': 'rua', 'av': 'avenida', 'al': 'alameda', 'tv': 'travessa', 'pca': 'praca', 'n': '', 'no': '', 'nº': ''}

def norm_end(s):
    s = sem_acento(s).replace('º', ' ').replace('°', ' ')
    ps = re.findall(r'[a-z0-9]+', s)
    return ' '.join(ABREV.get(p, p) for p in ps if ABREV.get(p, p))

def norm_nome(s):
    return ' '.join(re.findall(r'[a-z0-9]+', sem_acento(s)))


def conferir_nap(fichas):
    out = []
    if not isinstance(fichas, list) or len(fichas) < 2:
        return [('FALTA', 'nap: dê uma lista com pelo menos 2 lugares ({"onde","nome","endereco","telefone"})')]
    base = fichas[0]
    for campo, f in (('nome', norm_nome), ('endereco', norm_end), ('telefone', so_digitos)):
        ref = f(base.get(campo, ''))
        difs = [x.get('onde', '?') for x in fichas[1:] if x.get(campo) and f(x.get(campo, '')) != ref]
        faltam = [x.get('onde', '?') for x in fichas[1:] if not x.get(campo)]
        if difs: out.append(('FALTA', f'{campo} diferente de "{base.get("onde","?")}" em: {", ".join(difs)}'))
        else: out.append(('OK', f'{campo} igual em todos os lugares com {campo}'))
        if faltam: out.append(('AVISO', f'{campo} ausente em: {", ".join(faltam)}'))
    return out


def calcular_nota(notas):
    faltam = [k for k in PESOS if k not in notas]
    usadas = {k: v for k, v in notas.items() if k in PESOS}
    for k, v in usadas.items():
        if not isinstance(v, (int, float)) or not 0 <= v <= 5:
            raise ValueError(f'nota de {k} fora de 0 a 5: {v}')
    peso_total = sum(PESOS[k] for k in usadas)
    if not peso_total: raise ValueError('nenhuma dimensão conhecida')
    pontos = sum(v / 5 * PESOS[k] for k, v in usadas.items())
    nota = round(pontos * 100 / peso_total)
    faixa = next(t for lim, t in FAIXAS if nota >= lim)
    perda = sorted(usadas, key=lambda k: -(5 - usadas[k]) * PESOS[k])
    return nota, faixa, perda[:2], faltam


def imprimir(out):
    for n, m in out: print(f'{n:6} {m}')
    ns = {n for n, _ in out}
    return 2 if 'FALTA' in ns else 1 if 'AVISO' in ns else 0


EXEMPLO_HTML = """<!doctype html><html lang="pt-BR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>Psicóloga infantil em Londrina | Consultório Exemplo</title>
<meta name="description" content="Psicóloga infantil e de adolescentes em Londrina, no centro. Primeira conversa para entender o que a criança precisa.">
<link rel="canonical" href="https://exemplo.com.br/">
<meta property="og:title" content="x"><meta property="og:description" content="x"><meta property="og:image" content="x.jpg">
<script type="application/ld+json">{"@context":"https://schema.org","@type":"Psychologist","name":"Consultório Exemplo",
"address":{"@type":"PostalAddress","streetAddress":"Rua Exemplo, 100","addressLocality":"Londrina"},
"telephone":"+55 43 99999-0000","openingHours":"Mo-Fr 08:00-18:00","sameAs":["https://instagram.com/exemplo"]}</script>
</head><body><h1>Psicóloga infantil em Londrina</h1><p>Rua Exemplo, 100, Centro. Telefone <a href="tel:+5543999990000">(43) 99999-0000</a>.</p>
<img src="a.jpg" alt="Sala de atendimento"></body></html>"""


def testar():
    falhas = 0
    def ok(cond, nome):
        nonlocal falhas
        if not cond: falhas += 1; print('FALHA', nome)
    o = dict((m.split(':')[0], n) for n, m in conferir_pagina(EXEMPLO_HTML, 'Londrina'))
    niveis = {n for n, _ in conferir_pagina(EXEMPLO_HTML, 'Londrina')}
    ok(niveis == {'OK'}, 'página exemplo só OK')
    ruim = '<html><head><title>Home</title><meta name="robots" content="noindex"></head><body><h1>a</h1><h1>b</h1><img src=x></body></html>'
    rr = conferir_pagina(ruim, 'Londrina'); txt = ' '.join(m for _, m in rr)
    ok(any(n == 'FALTA' and 'noindex' in m for n, m in rr), 'noindex é FALTA')
    ok(any(n == 'AVISO' and '2 h1' in m for n, m in rr), 'dois h1 é AVISO')
    ok(any(n == 'FALTA' and 'viewport' in m for n, m in rr), 'sem viewport é FALTA')
    ok(any(n == 'FALTA' and 'telefone' in m for n, m in rr), 'sem telefone é FALTA')
    ok(any(n == 'FALTA' and 'JSON-LD' in m for n, m in rr), 'sem schema é FALTA')
    ok(any('1 de 1 imagens sem alt' in m for _, m in rr), 'imagem sem alt contada')
    ok(any(n == 'AVISO' and 'fora do título' in m for n, m in rr), 'cidade fora do título')
    tel_dif = EXEMPLO_HTML.replace('"+55 43 99999-0000"', '"+55 43 98888-1111"')
    ok(any(n == 'FALTA' and 'schema diferente' in m for n, m in conferir_pagina(tel_dif)), 'telefone do schema diferente')
    quebrado = EXEMPLO_HTML.replace('"@context"', '@context')
    ok(any(n == 'FALTA' and 'sintaxe' in m for n, m in conferir_pagina(quebrado)), 'JSON-LD quebrado')
    sem_local = EXEMPLO_HTML.replace('"Psychologist"', '"WebSite"')
    ok(any(n == 'AVISO' and 'sem tipo de negócio local' in m for n, m in conferir_pagina(sem_local)), 'schema sem tipo local')
    ok(any(n == 'AVISO' and 'tel:' in m for n, m in rr), 'sem link de ligar é AVISO')
    ok(any(n == 'OK' and 'WhatsApp' in m for n, m in conferir_pagina(EXEMPLO_HTML.replace('tel:+5543999990000', 'https://wa.me/5543999990000'))), 'link do WhatsApp conta')
    ok(any('Rua' in m or 'endereço visível' in m for _, m in conferir_pagina(EXEMPLO_HTML)), 'endereço visível')
    # robots
    r1 = dict((m.split(' (')[0], n) for n, m in conferir_robots('User-agent: *\nDisallow:\nSitemap: https://x/s.xml'))
    ok(all(v == 'OK' for v in r1.values()), 'robots liberado só OK')
    r2 = conferir_robots('User-agent: GPTBot\nDisallow: /\n\nUser-agent: OAI-SearchBot\nDisallow: /\n')
    ok(any(n == 'AVISO' and m.startswith('GPTBot') for n, m in r2), 'GPTBot bloqueado é AVISO (treino)')
    ok(any(n == 'FALTA' and m.startswith('OAI-SearchBot') for n, m in r2), 'OAI-SearchBot bloqueado é FALTA (busca)')
    ok(any(n == 'AVISO' and 'Sitemap' in m for n, m in r2), 'sem Sitemap é AVISO')
    r3 = conferir_robots('User-agent: *\nDisallow: /\n')
    ok(any(n == 'FALTA' and m.startswith('Googlebot') and 'pelo *' in m for n, m in r3), 'Disallow / no * bloqueia Googlebot')
    r4 = conferir_robots('User-agent: ClaudeBot\nUser-agent: GPTBot\nDisallow: /\n')
    ok(sum(1 for n, m in r4 if n == 'AVISO' and ('ClaudeBot' in m or 'GPTBot' in m)) == 2, 'grupo com dois user-agents')
    r5 = conferir_robots('User-agent: Googlebot\nDisallow: /admin\n')
    ok(any(n == 'OK' and m.startswith('Googlebot') for n, m in r5), 'Disallow parcial não bloqueia')
    # nap
    f = [{"onde": "site", "nome": "Consultório Exemplo", "endereco": "Rua Exemplo, nº 100", "telefone": "(43) 99999-0000"},
         {"onde": "google", "nome": "consultorio exemplo", "endereco": "R. Exemplo 100", "telefone": "+55 43 99999-0000"},
         {"onde": "instagram", "nome": "Consultório Exemplo", "telefone": "43 98888-1111"}]
    nap = conferir_nap(f)
    ok(any(n == 'OK' and m.startswith('nome') for n, m in nap), 'nome normalizado igual')
    ok(any(n == 'OK' and m.startswith('endereco') for n, m in nap), 'R. = Rua, nº ignorado')
    ok(any(n == 'FALTA' and m.startswith('telefone') and 'instagram' in m for n, m in nap), 'telefone diferente no Instagram')
    ok(any(n == 'AVISO' and 'endereco ausente em: instagram' in m for n, m in nap), 'endereço ausente é AVISO')
    ok(conferir_nap([f[0]])[0][0] == 'FALTA', 'nap com um lugar só')
    # nota
    n, faixa, perda, faltam = calcular_nota({"perfil": 5, "avaliacoes": 5, "pagina": 5, "nap": 5, "schema": 5, "ia": 5})
    ok(n == 100 and faixa.startswith('forte'), 'nota 100')
    n, faixa, perda, faltam = calcular_nota({"perfil": 1, "avaliacoes": 2, "pagina": 2, "nap": 3, "schema": 0, "ia": 1})
    ok(n == 32, f'nota exemplo 32 (deu {n})')
    ok(perda[0] == 'perfil', 'o que mais pesa é o perfil')
    ok(faixa.startswith('começa'), 'faixa abaixo de 40')
    n, faixa, perda, faltam = calcular_nota({"pagina": 4, "schema": 3, "ia": 2})
    ok(faltam == ['perfil', 'avaliacoes', 'nap'] and n == 65, f'nota só com as que valem (deu {n})')
    try: calcular_nota({"perfil": 7}); ok(False, 'nota acima de 5 recusada')
    except ValueError: pass
    try: calcular_nota({"outra": 3}); ok(False, 'dimensão desconhecida recusada')
    except ValueError: pass
    ok(abs(sum(PESOS.values()) - 100) < 1e-9, 'pesos somam 100')
    ok(so_digitos('+55 (43) 99999-0000') == '43999990000', 'telefone sem 55')
    print(f'{falhas} falha(s)')
    return 1 if falhas else 0


def main(argv):
    if not argv or argv[0] in ('-h', '--help'):
        print(__doc__); return 3
    if argv[0] == '--testar': return testar()
    cmd = argv[0]
    try:
        if cmd == 'pagina':
            cidade = argv[argv.index('--cidade') + 1] if '--cidade' in argv else None
            return imprimir(conferir_pagina(open(argv[1], encoding='utf-8', errors='replace').read(), cidade))
        if cmd == 'robots':
            return imprimir(conferir_robots(open(argv[1], encoding='utf-8', errors='replace').read()))
        if cmd == 'nap':
            return imprimir(conferir_nap(json.load(open(argv[1], encoding='utf-8'))))
        if cmd == 'nota':
            n, faixa, perda, faltam = calcular_nota(json.load(open(argv[1], encoding='utf-8')))
            print(f'NOTA   {n} de 100 ({faixa})')
            print(f'PESA   {", ".join(perda)}')
            if faltam: print(f'FORA   {", ".join(faltam)} (não entraram na conta)')
            return 0
    except (IndexError, OSError, ValueError) as e:
        print(f'ERRO   {e}'); return 3
    print(__doc__); return 3


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
