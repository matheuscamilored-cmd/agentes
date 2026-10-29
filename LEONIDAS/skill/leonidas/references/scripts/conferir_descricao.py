"""Confere uma descrição de produto no padrão do LEÔNIDAS (seção 9 do prompt).

uso:  python3 conferir_descricao.py descricao.txt
      python3 conferir_descricao.py --motivo "por que passou de 70" descricao.txt
      python3 conferir_descricao.py antes.txt depois.txt     (compara)
Python 3, sem instalar nada. Erro reprova a descrição; aviso é para olhar e decidir.
"""
import re, sys, unicodedata

TETO_PALAVRAS, TETO_BLOCOS, TETO_LINHA, TETO_ABERTURA = 70, 6, 60, 150  # regra do Matheus, 29/10/2026: "a regra é 70 no máximo"
MARCA = re.compile(r'\[CONFERIR[^\]]*\]')  # o que falta conta como 1 palavra de 8 letras (vai ser trocado)
PERIGO = ['⚠', '❗', '❕', '⛔', '🚫', '☠', '🔥', '‼']
EMOJI15 = {'🩷': 'rosa', '🩶': 'cinza', '🩵': 'azul-claro'}
VAGAS = ['alta qualidade', 'qualidade premium', 'perfeit', 'incrível', 'incrivel', 'maravilhos', 'sofisticad',
         'extremamente', 'super resistente', 'resistente', 'durável', 'duravel', 'inquebrável', 'atóxico', 'atoxico',
         'o melhor', 'número 1', 'numero 1', 'você vai amar', 'imperdível', 'custo-benefício', 'custo benefício',
         'proporciona', 'diferenciad', 'inovador', 'exclusiv', 'garantido', 'à prova d']
DEFEITO = ['linhas finas', 'linhas de impressão', 'linhas da impressão', 'linhas de camada', 'camadas visíveis',
           'imperfeiç', 'rebarba', 'pode variar', 'pequenas variações', 'pequena variação', 'marcas de impressão',
           'não é defeito', 'nao e defeito', 'é normal', 'são normais']
CHAMADA = ['coloque no carrinho', 'adicione ao carrinho', 'compre já', 'compre ja', 'compre agora', 'aproveite',
           'garanta o seu', 'garanta já', 'não perca', 'corra']
CONTATO = [r'https?://', r'www\.', r'whats', r'zap\b', r'instagram', r'@\w', r'\(\d{2}\)\s?\d', r'\b\d{4,5}-\d{4}\b', r'r\$\s?\d']
PARADA = set('''a o as os um uma uns umas de do da dos das em no na nos nas para por com sem que e ou se só so
mais menos até ate ao aos à às já ja não nao sim seu sua seus suas você voce cada qualquer este esta isso isto
the kit kits escolha quantidade compra precisa pronto nada parte vem vêm fácil facil por puxador'''.split())


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s) if unicodedata.category(c) != 'Mn')


def e_simbolo(c):
    return unicodedata.category(c) in ('So', 'Sk') or ord(c) > 0x2190 and not c.isalnum()


def comeca_com_simbolo(linha):
    s = linha.strip()
    return bool(s) and e_simbolo(s[0])


def tira_simbolos(linha):
    return ''.join(c for c in linha if not (e_simbolo(c) or c in '️‍')).strip()


def palavras(texto):
    return re.findall(r"\d+(?:[.,]\d+)?|[^\W\d_]+(?:-[^\W\d_]+)*", texto)


def e_titulo(linha):
    """Símbolo + uma palavra só, nada mais: é o título do bloco."""
    if not comeca_com_simbolo(linha):
        return False
    resto = tira_simbolos(linha)
    return len(resto.split()) == 1 and not resto.endswith('.')


def ler(caminho):
    return open(caminho, encoding='utf-8').read().replace('\r\n', '\n').strip('\n')


def partes(texto):
    """Divide em abertura, blocos [(titulo, [linhas])] e fecho (linhas soltas depois do último bloco)."""
    grupos, atual = [], []
    for ln in texto.split('\n'):
        if ln.strip():
            atual.append(ln.rstrip())
        elif atual:
            grupos.append(atual); atual = []
    if atual:
        grupos.append(atual)
    abertura, blocos, fecho, soltos = [], [], [], []
    for i, g in enumerate(grupos):
        if e_titulo(g[0]):
            blocos.append((tira_simbolos(g[0]), g[1:]))
        elif i == 0:
            abertura = g
        elif blocos:
            fecho += g
        else:
            soltos += g
    return abertura, blocos, fecho, soltos, grupos


def conferir(caminho, mostrar=True, motivo=None):
    texto = ler(caminho)
    linhas = texto.split('\n')
    abertura, blocos, fecho, soltos, grupos = partes(texto)
    erros, avisos = [], []
    corpo = abertura + soltos + fecho + [l for _, ls in blocos for l in ls]
    n_pal = sum(len(palavras(tira_simbolos(MARCA.sub('XXXXXXXX', l)))) for l in corpo)
    largura = lambda l: len(MARCA.sub('XXXXXXXX', l))
    maior = max((largura(l) for l in linhas), default=0)

    if n_pal > TETO_PALAVRAS:
        if motivo: avisos.append(f'{n_pal} palavras fora os títulos, acima de {TETO_PALAVRAS} por necessidade: {motivo} (diga o motivo na entrega)')
        else: erros.append(f'{n_pal} palavras fora os títulos (a regra é até {TETO_PALAVRAS}; passar só se necessário, com --motivo)')
    if len(blocos) > TETO_BLOCOS: erros.append(f'{len(blocos)} blocos (teto {TETO_BLOCOS})')
    if not blocos: erros.append('nenhum bloco com título de uma palavra (símbolo + palavra)')
    for l in linhas:
        if largura(l) > TETO_LINHA: erros.append(f'linha com {largura(l)} caracteres (teto {TETO_LINHA}): "{l}"')
    # títulos que parecem título mas têm mais de uma palavra
    for g in grupos:
        t = g[0]
        if comeca_com_simbolo(t) and len(g) > 1 and not e_titulo(t) and len(tira_simbolos(t).split()) <= 4 \
                and not tira_simbolos(t).endswith('.'):
            erros.append(f'título com mais de uma palavra: "{t}"')
    # abertura
    if len(abertura) != 2:
        avisos.append(f'a abertura tem {len(abertura)} linhas (o padrão é 2: o que é; o diferencial como benefício)')
    if abertura:
        ab = ' '.join(tira_simbolos(l) for l in abertura)
        if len(ab) > TETO_ABERTURA: erros.append(f'as linhas de abertura têm {len(ab)} caracteres (até {TETO_ABERTURA})')
        if not ab.rstrip().endswith(('.', '?', '!')): avisos.append('a abertura não termina em frase completa')
        if comeca_com_simbolo(abertura[0]): avisos.append('a linha 1 começa com símbolo (o padrão é sem)')
        if len(abertura) > 1 and not comeca_com_simbolo(abertura[1]):
            avisos.append('a linha 2 não tem o símbolo do diferencial')
    if soltos: avisos.append(f'linhas soltas entre a abertura e o primeiro bloco: {soltos}')
    for titulo, ls in blocos:
        tem_bolinha = sum(1 for l in ls if comeca_com_simbolo(l)) >= 2
        if len(ls) > 2 and not tem_bolinha: erros.append(f'bloco "{titulo}" com {len(ls)} linhas (até 2; só Cores passa)')
        if not ls: erros.append(f'bloco "{titulo}" sem linha embaixo')
    if fecho and not comeca_com_simbolo(fecho[0]): avisos.append('o fecho não começa com ✅')
    # proibidos
    baixo = texto.lower()
    for s in PERIGO:
        if s in texto: erros.append(f'símbolo de perigo "{s}" (nunca em descrição)')
    for p in VAGAS:
        if p in baixo: erros.append(f'palavra vaga ou promessa sem prova: "{p}"')
    for p in DEFEITO:
        if p in baixo: erros.append(f'soa como defeito (problema antecipado): "{p}"')
    for p in CHAMADA:
        if p in baixo: erros.append(f'chamada para o carrinho (o botão é a ação): "{p}"')
    for p in CONTATO:
        if re.search(p, baixo): erros.append(f'link, contato ou preço no texto: padrão "{p}"')
    for l in linhas:
        letras = [c for c in l if c.isalpha()]
        if len(letras) >= 8 and all(c.isupper() for c in letras): erros.append(f'linha em MAIÚSCULAS: "{l}"')
    for s, cor in EMOJI15.items():
        if s in texto:
            avisos.append(f'{s} ({cor}) é do Emoji 15.0 (2022): celular antigo pode mostrar quadradinho; o nome da cor vai junto')
            for l in linhas:
                if s in l and len(palavras(tira_simbolos(l))) == 0: erros.append(f'{s} sem o nome da cor: "{l}"')
    conferir_n = len(re.findall(r'\[CONFERIR', texto))
    # repetição: a mesma palavra de produto em duas partes diferentes (regra 7 do Matheus)
    secoes = [('abertura', abertura)] + [(t, ls) for t, ls in blocos] + [('fecho', fecho)]
    onde = {}
    for nome, ls in secoes:
        vistas = set()
        for l in ls:
            for p in palavras(tira_simbolos(re.sub(r'\[CONFERIR[^\]]*\]', '', l))):
                k = sem_acento(p.lower())
                if len(k) < 4 or k in PARADA or k.isdigit(): continue
                vistas.add(k)
            for m in re.finditer(r'\b(\d+(?:,\d+)?)\s+([^\W\d_]{3,})', tira_simbolos(l)):
                vistas.add(sem_acento(f'{m.group(1)} {m.group(2)}'.lower()))
        for k in vistas:
            onde.setdefault(k, []).append(nome)
    pares = {k.split(' ', 1)[1] for k, ls in onde.items() if ' ' in k and len(ls) > 1}
    for k, ls in sorted(onde.items()):
        if k in pares: continue
        if len(ls) > 1: avisos.append(f'"{k}" aparece em {len(ls)} partes ({", ".join(ls)}): cada fato uma vez só?')

    r = {'palavras': n_pal, 'blocos': len(blocos), 'maior_linha': maior, 'conferir': conferir_n,
         'erros': erros, 'avisos': avisos, 'titulos': [t for t, _ in blocos]}
    if mostrar:
        print(f'== {caminho}')
        print(f'palavras fora os títulos: {n_pal} (até {TETO_PALAVRAS}) | blocos: {len(blocos)} (até {TETO_BLOCOS}) '
              f'| maior linha: {maior} caracteres (até {TETO_LINHA}) | [CONFERIR]: {conferir_n}')
        print('títulos:', ', '.join(r['titulos']) or '-')
        for e in erros: print('ERRO  ', e)
        for a in avisos: print('aviso ', a)
        print('NO PADRÃO' if not erros else f'FORA DO PADRÃO ({len(erros)} erros)')
    return r


if __name__ == '__main__':
    args = sys.argv[1:]
    motivo = None
    if args[:1] == ['--motivo'] and len(args) > 1:
        motivo, args = args[1], args[2:]
    if not args:
        print(__doc__); sys.exit(2)
    rs = [conferir(a, motivo=motivo) for a in args]
    if len(rs) == 2:
        a, d = rs
        print(f'== antes → depois: palavras {a["palavras"]} → {d["palavras"]}; blocos {a["blocos"]} → {d["blocos"]}; '
              f'maior linha {a["maior_linha"]} → {d["maior_linha"]}; erros {len(a["erros"])} → {len(d["erros"])}')
    sys.exit(1 if rs[-1]['erros'] else 0)
