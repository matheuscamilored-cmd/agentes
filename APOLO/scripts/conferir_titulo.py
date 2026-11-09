#!/usr/bin/env python3
"""Conferência de título de anúncio do APOLO (APOLO v1.0, seção 12).

Mede o que dá para medir num título antes de publicar: tamanho contra o limite do canal, a zona de ouro
(o termo principal no começo), palavra repetida, palavra de promoção, preço, contato, emoji, tudo em
maiúscula, marca de terceiro e promessa técnica que precisa de dono; mostra quais palavras do mapa
entraram; e, com os títulos das outras lojas, a parecença pela mesma régua da tela "Conferir título"
da Central de Lojas (1.64.0, src/lib/regras/lojasNovas.ts): igual, parecido demais, parecido, diferente.

Os limites e as listas vêm da parte G da base de data mais recente (APOLO/APOLO_base_AAAA_MM_DD.md, entre
os marcadores JSON_APOLO_INICIO e JSON_APOLO_FIM); sem a base, usa os padrões deste arquivo e avisa.

Uso, da raiz do repositório agentes (Python 3, sem instalar nada):
  python3 APOLO/scripts/conferir_titulo.py "Puxador de Gaveta Aurora 3 cm Kit 10 com Parafuso" --principal "puxador de gaveta"
  python3 APOLO/scripts/conferir_titulo.py "..." --canal mercadolivre --palavras "puxador,gaveta,armario,kit 10"
  python3 APOLO/scripts/conferir_titulo.py "..." --outras titulos_das_lojas.txt   (uma linha por título; "Loja;Título" também serve)
  python3 APOLO/scripts/conferir_titulo.py --testar      (roda os exemplos da base e os casos de teste do script)
Saída: o relatório e a linha RESULTADO (OK, AVISO ou ERRO). Código de saída 1 quando há ERRO.
"""
import argparse, glob, json, os, re, sys, unicodedata

AQUI = os.path.dirname(os.path.abspath(__file__))
PASTA = os.path.dirname(AQUI)

# Padrões (os mesmos da parte G da base de 09/11/2026). A base vence quando existe.
PADRAO = {
    "canais": {
        "shopee": {"max": 120, "ouro": 50, "curto": 40, "nota": "120 é o teto de trabalho; há fonte que diz 255 [CONFERIR na tela de edição]"},
        "mercadolivre": {"max": 60, "ouro": 40, "curto": 30, "nota": "o limite depende do domínio; 60 nas fontes secundárias (TALES, base A5.1)"},
        "tiktok": {"max": 200, "min": 25, "ouro": 50, "curto": 30, "nota": "25 a 200 [SECUNDÁRIA, CONFERIR na Central do Vendedor] (ORFEU)"},
        "google": {"max": 150, "ouro": 70, "curto": 40, "nota": "Merchant Center: 1 a 150; a pessoa olha os primeiros 70 [OFICIAL]"},
        "loja": {"max": 120, "ouro": 50, "curto": 30, "nota": "loja própria: o mesmo teto de trabalho da Shopee"}
    },
    "promocao": ["promoção", "promocao", "oferta", "ofertas", "frete grátis", "frete gratis", "grátis", "gratis", "desconto",
                 "barato", "barata", "baratinho", "imperdível", "imperdivel", "queima de estoque", "liquidação", "liquidacao",
                 "o melhor", "a melhor", "melhor preço", "melhor preco", "nº 1", "nº1", "número 1", "numero 1", "top 1",
                 "mais vendido", "mais vendida", "black friday", "cupom", "brinde", "compre já", "compre ja", "aproveite",
                 "últimas unidades", "ultimas unidades", "só hoje", "so hoje", "corre"],
    "aviso": ["original", "garantia", "envio imediato", "pronta entrega", "envio rápido", "envio rapido", "lançamento",
              "lancamento", "exclusivo", "exclusiva", "100%", "premium", "luxo", "top", "perfeito", "perfeita", "incrível",
              "incrivel", "qualidade", "alta qualidade", "super", "mega", "novo", "nova"],
    "promessa": ["atóxico", "atoxico", "inquebrável", "inquebravel", "à prova d'água", "a prova d'agua", "a prova dagua",
                 "prova d'água", "impermeável", "impermeavel", "antialérgico", "antialergico", "hipoalergênico",
                 "hipoalergenico", "relaxante", "aromaterapia", "terapêutico", "terapeutico", "calmante", "medicinal",
                 "antibacteriano", "aprovado pela anvisa", "certificado", "inmetro", "resistente ao sol", "resistente ao calor",
                 "aguenta", "suporta até", "suporta ate", "seguro para crianças", "seguro para criancas", "brinquedo"],
    "marcas": ["tok&stok", "tok stok", "tokstok", "ikea", "etna", "leroy merlin", "madeiramadeira", "madeira madeira",
               "camicado", "stanley", "tramontina", "lego", "disney", "marvel", "pixar", "pokemon", "pokémon", "pikachu",
               "stitch", "barbie", "hello kitty", "harry potter", "star wars", "minecraft", "mario", "sonic", "naruto",
               "dragon ball", "one piece", "bluey", "patrulha canina", "nike", "adidas", "apple", "iphone", "samsung",
               "xiaomi", "bambu lab", "shein", "zara", "natura", "boticário", "boticario"],
    "comparacao": ["tipo", "estilo", "similar", "réplica", "replica", "inspirado", "inspirada", "compatível com",
                   "compativel com", "igual ao", "igual a", "modelo da"],
    "siglas": ["MDF", "PLA", "PETG", "ABS", "TPU", "LED", "USB", "RGB", "PVC", "EVA", "3D", "XL", "XXL", "PP", "GG", "MM", "CM", "KG"],
    "parecenca": {"igual": 0.95, "demais": 0.8, "parecido": 0.6}
}

# Régua da Central de Lojas (lojasNovas.ts, 1.64.0): palavras que não ajudam a diferenciar um título do outro.
VAZIAS = {'de', 'da', 'do', 'das', 'dos', 'para', 'pra', 'p', 'com', 'sem', 'e', 'ou', 'em', 'no', 'na', 'nos', 'nas',
          'o', 'a', 'os', 'as', 'um', 'uma', 'por', 'etc', 'x'}


def sem_acento(t):
    return ''.join(c for c in unicodedata.normalize('NFD', t) if not ('̀' <= c <= 'ͯ'))


def palavras_do_titulo(t):
    """Igual a palavrasDoTitulo da Central: sem acento, minúscula, sem plural simples e sem palavras vazias."""
    ps = re.split(r'[^0-9a-z]+', sem_acento(t).lower())
    ps = [p for p in ps if len(p) >= 2 and p not in VAZIAS]
    return [p[:-1] if (len(p) > 3 and p.endswith('s') and not p.endswith('ss')) else p for p in ps]


def parecenca(a, b):
    A, B = set(palavras_do_titulo(a)), set(palavras_do_titulo(b))
    if not A or not B:
        return 0.0
    return 2 * len(A & B) / (len(A) + len(B))


def raiz(p):
    """Para achar palavra repetida: tira também o plural com "es", "ões" e "ães" ("puxadores" = "puxador"),
    que a régua da Central não tira (base E3)."""
    if len(p) > 4 and p.endswith('es') and p[-3] in 'rzs':
        return p[:-2]
    if len(p) > 3 and (p.endswith('oes') or p.endswith('aes')):
        return p[:-3] + 'ao'
    return p


def nivel(x, lim):
    return 'igual' if x >= lim['igual'] else 'parecido demais' if x >= lim['demais'] else 'parecido' if x >= lim['parecido'] else 'diferente'


def base_mais_nova():
    fs = glob.glob(os.path.join(PASTA, 'APOLO_base_*.md'))
    def chave(f):
        m = re.search(r'_base_(\d{4})_(\d{2})_(\d{2})(?:_([a-z]))?\.md$', f)
        return (m.group(1), m.group(2), m.group(3), m.group(4) or '') if m else ('0',)
    return max(fs, key=chave) if fs else None


def carregar_config(caminho=None):
    caminho = caminho or base_mais_nova()
    if caminho and os.path.exists(caminho):
        t = open(caminho, encoding='utf-8').read()
        m = re.search(r'<!-- JSON_APOLO_INICIO -->\s*```json\s*(.*?)```\s*<!-- JSON_APOLO_FIM -->', t, re.S)
        if m:
            cfg = json.loads(m.group(1))
            for k, v in PADRAO.items():
                cfg.setdefault(k, v)
            return cfg, os.path.basename(caminho)
    return PADRAO, None


def termo_presente(termo, texto_norm, plural=False):
    """O termo (já normalizado) aparece no texto normalizado, como palavra inteira.
    Com plural=True, cada palavra do termo vale também no plural ("puxador" acha "Puxadores") e as palavras de
    ligação não contam ("puxador de gaveta" acha "Puxador para Gaveta")."""
    t = sem_acento(termo).lower().strip()
    if plural:
        # As palavras de ligação não contam ("puxador de gaveta" = "puxador para gaveta"), como na régua da Central.
        partes = [re.escape(w) + r'(?:e?s)?' for w in re.split(r'[\s-]+', t) if w and w not in VAZIAS]
        lig = '|'.join(sorted(VAZIAS, key=len, reverse=True))
        padrao = r'(?:[\s-]+(?:' + lig + r'))*[\s-]+'
        padrao = padrao.join(partes) if partes else re.escape(t)
    else:
        padrao = re.escape(t)
    return re.search(r'(?<![0-9a-z])' + padrao + r'(?![0-9a-z])', texto_norm) is not None


def emojis(titulo):
    achados = []
    for c in titulo:
        cat = unicodedata.category(c)
        if ord(c) >= 0x2190 and cat in ('So', 'Sk', 'Cn', 'Co', 'Cs') or 0x1F000 <= ord(c) <= 0x1FFFF or c in '‍️':
            achados.append(c)
    return achados


def conferir(titulo, canal='shopee', principal=None, palavras=None, outras=None, cfg=None):
    cfg = cfg or PADRAO
    regra = cfg['canais'].get(canal)
    if regra is None:
        raise SystemExit(f'canal desconhecido: {canal} (use: {", ".join(cfg["canais"])})')
    erros, avisos, infos = [], [], []
    t = titulo.strip()
    if t != titulo:
        avisos.append('espaço no começo ou no fim (some ao colar; confira)')
    if '  ' in t:
        avisos.append('espaço duplo dentro do título')
    n = len(t)
    norm = ' ' + sem_acento(t).lower() + ' '
    # 1. Tamanho
    if n == 0:
        erros.append('título vazio')
        return erros, avisos, infos
    if n > regra['max']:
        erros.append(f'{n} caracteres: passa do teto de {regra["max"]} do canal {canal} ({regra.get("nota", "")})')
    if regra.get('min') and n < regra['min']:
        erros.append(f'{n} caracteres: abaixo do mínimo de {regra["min"]} do canal {canal}')
    elif n < regra.get('curto', 0):
        avisos.append(f'{n} caracteres: curto; sobram {regra["max"] - n} para palavras com evidência do mapa (só se houver)')
    infos.append(f'tamanho: {n} de {regra["max"]} caracteres ({canal})')
    ouro = t[:regra['ouro']]
    infos.append(f'zona de ouro (primeiros {regra["ouro"]}): "{ouro}"' + ('' if n <= regra['ouro'] else ' [...]'))
    # 2. Termo principal no começo
    if principal:
        if not termo_presente(principal, ' ' + sem_acento(ouro).lower() + ' ', plural=True):
            erros.append(f'o termo principal "{principal}" não está inteiro na zona de ouro (primeiros {regra["ouro"]} caracteres)')
        else:
            p1 = palavras_do_titulo(principal)[:1]
            if p1 and palavras_do_titulo(t)[:1] != p1:
                avisos.append(f'o título não começa pelo termo principal ("{principal}"): a régua da Central pede o termo principal no início')
    else:
        avisos.append('sem --principal: a zona de ouro não foi conferida contra o termo principal')
    # 3. Palavra repetida (sem acento, sem plural simples, sem palavras vazias; número não conta)
    vistos, repetidas = set(), []
    brutas = [w for w in re.split(r'[^0-9a-z]+', sem_acento(t).lower()) if len(w) >= 2 and w not in VAZIAS]
    for p in brutas:
        if p.isdigit():
            continue
        p = raiz(p)
        p = p[:-1] if (len(p) > 3 and p.endswith('s') and not p.endswith('ss')) else p
        if p in vistos and p not in repetidas:
            repetidas.append(p)
        vistos.add(p)
    if repetidas:
        erros.append('palavra repetida: ' + ', '.join(repetidas) + ' (palavra-chave repetida no título é infração na Shopee; base A1.3)')
    # 4. Maiúsculas
    letras = [c for c in t if c.isalpha()]
    if letras and all(c.isupper() for c in letras):
        erros.append('título todo em maiúsculas')
    else:
        siglas = {s.upper() for s in cfg['siglas']}
        gritadas = [w for w in re.findall(r'[A-Za-zÀ-ÿ]{4,}', t) if w.isupper() and w.upper() not in siglas]
        if gritadas:
            avisos.append('palavra toda em maiúsculas: ' + ', '.join(gritadas))
    # 5. Emoji, símbolo, preço e contato
    em = emojis(t)
    if em:
        erros.append('emoji ou símbolo gráfico: ' + ' '.join(sorted(set(em))))
    simb = sorted(set(re.findall(r'[!|*#@$_~^<>{}\[\]=;]', t)))
    if simb:
        avisos.append('símbolo que a busca não usa: ' + ' '.join(simb))
    if re.search(r'r\$|\b\d+,\d{2}\b', norm):
        erros.append('preço no título (preço é campo da plataforma, e muda)')
    if re.search(r'whats|zap|wpp|telefone|instagram|insta\b|@|https?:|www\.|\.com\b|\(?\b\d{2}\)?\s?9?\d{4}[- ]?\d{4}\b', norm):
        erros.append('contato ou link fora da plataforma')
    # 6. Listas da base (a mesma palavra com e sem acento conta uma vez)
    achadas = []  # termo mais curto dentro de um já achado ("grátis" em "frete grátis") não conta de novo

    def unicas(lista):
        vistas, res = set(), []
        for w in sorted(lista, key=len, reverse=True):
            k = sem_acento(w).lower()
            if k in vistas or any(k in a for a in achadas):
                continue
            vistas.add(k)
            if termo_presente(w, norm):
                achadas.append(k)
                res.append(w)
        return res
    for w in unicas(cfg['promocao']):
        if termo_presente(w, norm):
            erros.append(f'palavra de promoção ou superlativo: "{w}" (promoção é ferramenta da plataforma, não título)')
    for w in unicas(cfg['marcas']):
        if termo_presente(w, norm):
            erros.append(f'marca ou personagem de terceiro: "{w}" (só com o OK escrito do MURDOCK; base A1.4)')
    for w in unicas(cfg['comparacao']):
        if termo_presente(w, norm):
            avisos.append(f'"{w}": se vier seguido de marca ou produto de outro, é marca de terceiro (MURDOCK)')
    for w in unicas(cfg['promessa']):
        if termo_presente(w, norm):
            avisos.append(f'promessa ou palavra regulada: "{w}" (só se o dono do produto provar e o MURDOCK liberar)')
    for w in unicas(cfg['aviso']):
        if termo_presente(w, norm):
            avisos.append(f'"{w}": só entra com evidência de busca e motivo verdadeiro (palavra vaga gasta espaço)')
    # 7. Mapa de palavras: o que entrou
    if palavras:
        dentro = [p for p in palavras if termo_presente(p, norm, plural=True)]
        fora = [p for p in palavras if p not in dentro]
        infos.append('palavras do mapa no título: ' + (', '.join(dentro) or 'nenhuma'))
        if fora:
            infos.append('fora do título (vão para descrição, atributo, variação ou Ads, pelo mapa): ' + ', '.join(fora))
    # 8. Parecença com as outras lojas (régua da Central)
    if outras:
        lim = cfg['parecenca']
        comp = sorted(((parecenca(t, o[1]), o) for o in outras), key=lambda x: -x[0])[:5]
        for x, (loja, ot) in comp:
            nv = nivel(x, lim)
            linha = f'{x:.2f} {nv}: {("[" + loja + "] ") if loja else ""}{ot}'
            if nv in ('igual', 'parecido demais'):
                erros.append('parecença com outra loja ' + linha + ' (reescreva com outras palavras e outra ordem)')
            elif nv == 'parecido':
                avisos.append('parecença com outra loja ' + linha + ' (pode usar, com fotos e kits próprios)')
            else:
                infos.append('parecença ' + linha)
    return erros, avisos, infos


def ler_outras(caminho):
    outras = []
    for linha in open(caminho, encoding='utf-8'):
        linha = linha.strip()
        if not linha or linha.startswith('#'):
            continue
        if ';' in linha:
            loja, tit = linha.split(';', 1)
            outras.append((loja.strip(), tit.strip()))
        else:
            outras.append(('', linha))
    return outras


def relatorio(titulo, erros, avisos, infos):
    print(f'Título: {titulo}')
    for i in infos:
        print(f'  · {i}')
    for e in erros:
        print(f'  ERRO  {e}')
    for a in avisos:
        print(f'  AVISO {a}')
    res = 'ERRO' if erros else 'AVISO' if avisos else 'OK'
    print(f'RESULTADO: {res} ({len(erros)} erro(s), {len(avisos)} aviso(s))')
    return res


# Casos do próprio script (rodados por --testar, junto com os exemplos da parte G da base).
CASOS = [
    ('Puxador de Gaveta Aurora 3 cm Kit 10 com Parafuso Preto Branco Dourado', 'shopee', 'puxador de gaveta', 'OK'),
    ('PUXADOR DE GAVETA KIT 10', 'shopee', 'puxador de gaveta', 'ERRO'),
    ('Puxador Puxador de Gaveta Kit 10 Promoção', 'shopee', 'puxador', 'ERRO'),
    ('Puxador Tipo Tok&Stok para Gaveta', 'shopee', 'puxador', 'ERRO'),
    ('Vela Aromática Relaxante de Soja 180 g Caju', 'shopee', 'vela aromática', 'AVISO'),
    ('Kit 10 Puxadores Aurora para Gaveta e Armário 3 cm com Parafuso', 'mercadolivre', 'puxador', 'ERRO'),
    ('Puxador 🖤 Aurora', 'shopee', 'puxador', 'ERRO'),
    ('Kit 10 Puxadores Aurora para Gaveta Armário Puxador Minimalista', 'shopee', 'puxador', 'ERRO'),
    ('Puxador para Gaveta Aurora Botão 3 cm Kit 10 com Parafuso', 'shopee', 'puxador de gaveta', 'OK'),
    ('Puxador de Gaveta Aurora Chame no Whats 11 91234-5678', 'shopee', 'puxador de gaveta', 'ERRO'),
]


def testar(cfg, nome_base):
    print(f'Base: {nome_base or "sem base (padrões do script)"}')
    falhas = 0
    exemplos = [(e['titulo'], e.get('canal', 'shopee'), e.get('principal'), e['esperado'], e.get('outras'))
                for e in cfg.get('exemplos', [])]
    for titulo, canal, principal, esperado, *resto in [c + (None,) for c in CASOS] + exemplos:
        outras = [(o.split(';', 1)[0], o.split(';', 1)[1]) if ';' in o else ('', o) for o in (resto[0] or [])]
        e, a, _ = conferir(titulo, canal, principal, None, outras, cfg)
        res = 'ERRO' if e else 'AVISO' if a else 'OK'
        ok = res == esperado
        falhas += not ok
        print(f'{"ok   " if ok else "FALHA"} esperado {esperado:5} deu {res:5} [{canal}] {titulo}')
    # A régua da Central: os mesmos números do código (lojasNovas.ts).
    # Atenção: a Central só tira o "s" do fim; "Puxadores" vira "puxadore", palavra diferente de "puxador".
    regua = [(parecenca('Puxador de Gaveta Aurora Kit 10', 'Kit 10 Aurora Puxador para Gaveta'), 'igual'),
             (parecenca('Puxador de Gaveta Aurora Kit 10', 'Kit 10 Puxadores Aurora para Gaveta'), 'parecido demais'),
             (parecenca('Puxador de Gaveta Aurora Kit 10', 'Puxador Aurora Gaveta Armário Kit 10'), 'parecido demais'),
             (parecenca('Puxador de Gaveta Aurora Kit 10', 'Puxador Minimalista para Armário de Cozinha Preto'), 'diferente')]
    for x, esperado in regua:
        nv = nivel(x, cfg['parecenca'])
        ok = nv == esperado
        falhas += not ok
        print(f'{"ok   " if ok else "FALHA"} régua da Central: {x:.2f} esperado "{esperado}" deu "{nv}"')
    print(f'{falhas} falha(s)')
    return falhas


def main():
    ap = argparse.ArgumentParser(description='Confere um título de anúncio (APOLO, seção 12).')
    ap.add_argument('titulo', nargs='?')
    ap.add_argument('--canal', default='shopee')
    ap.add_argument('--principal', help='termo principal (como o comprador chama o produto)')
    ap.add_argument('--palavras', help='palavras do mapa, separadas por vírgula, para ver quais entraram')
    ap.add_argument('--outras', help='arquivo com os títulos das outras lojas (uma linha cada; "Loja;Título" também serve)')
    ap.add_argument('--base', help='caminho de uma base específica (padrão: a de data mais recente)')
    ap.add_argument('--json', action='store_true', help='saída em JSON')
    ap.add_argument('--testar', action='store_true', help='roda os casos do script e os exemplos da base')
    args = ap.parse_args()
    cfg, nome_base = carregar_config(args.base)
    if args.testar:
        sys.exit(1 if testar(cfg, nome_base) else 0)
    if not args.titulo:
        ap.error('informe o título entre aspas (ou --testar)')
    palavras = [p.strip() for p in args.palavras.split(',')] if args.palavras else None
    outras = ler_outras(args.outras) if args.outras else None
    e, a, i = conferir(args.titulo, args.canal, args.principal, palavras, outras, cfg)
    if not nome_base:
        a.insert(0, 'base APOLO_base_*.md não achada: usei os padrões do script (podem estar velhos)')
    if args.json:
        res = 'ERRO' if e else 'AVISO' if a else 'OK'
        print(json.dumps({'titulo': args.titulo, 'canal': args.canal, 'base': nome_base, 'resultado': res,
                          'erros': e, 'avisos': a, 'info': i}, ensure_ascii=False, indent=2))
    else:
        print(f'Base: {nome_base or "padrões do script"}')
        relatorio(args.titulo, e, a, i)
    sys.exit(1 if e else 0)


if __name__ == '__main__':
    main()
