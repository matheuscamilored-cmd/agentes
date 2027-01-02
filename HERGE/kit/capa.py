#!/usr/bin/env python3
"""capa.py — capa de série e capa de destaque no padrão da casa (HERGÉ v1.8).

Uso:
  python3 capa.py nova --cena cena.png --titulo "NÃO FALA SEU *NOME*" --ep 1 [--decisao 2] \
      --serie SKINWALKER --cor "#E11D48" --saida skinwalker_ep1_capa_v1.jpg
  python3 capa.py faixa --entrada capa_v1.jpg --serie SKINWALKER --cor "#E11D48" --saida skinwalker_ep1_capa_v2.jpg
  python3 capa.py destaque --texto "COMECE AQUI" --cor "#E11D48" [--icone play|lista|voto|serie] --saida comece-aqui_destaque.jpg
  python3 capa.py cartao --entrada capa.jpg --quem "Seu Valdir (Portaria)" --msg "Não abram a porta pra ninguém hoje." \
      [--app "Grupo do prédio"] [--y 980] [--x 90] [--w 760] --saida capa_com_cartao.jpg
  python3 capa.py teste
  (na "nova", o mesmo cartão entra com --cartao "Quem|Mensagem" [--cartao-app ...] [--cartao-y ...])

Regras que o script garante (HERGÉ 8.12, regra de capa do Teus de 17/12/2026 e padrão de página de série):
  - 1080 x 1920; todo texto dentro do corte 3:4 da grade (y 240 a 1680) e longe da borda (x 60 a 1020).
  - De cima para baixo: TÍTULO chamativo do episódio (palavra entre *asteriscos* sai em vermelho),
    "EPISÓDIO N" em amarelo, "DECISÃO: N" na caixa vermelha (só se veio de votação),
    e embaixo a FAIXA DA SÉRIE: nome da série na cor fixa da série (o mesmo lugar em todo episódio).
  - Título com até 5 palavras e até 3 linhas; se não couber, o script recusa em vez de espremer.
  - CARTÃO DO MUNDO (opcional, desde o pedido do Teus de 17/12/2026, 19h03): uma mensagem, notificação ou
    avaliação de app que todo mundo reconhece (o contexto) dizendo uma coisa que foge do normal (a quebra),
    como "Seu Valdemar (Portaria): Não abram a porta pra ninguém hoje.". Quem manda + até 12 palavras, até 3
    linhas, dentro do corte e acima da faixa; nunca em cima do rosto da cena (escolha o --y olhando a cena).
  - Destaque: um sinal grande no círculo central (ícone, ou as iniciais da série na cor dela); o nome fica
    no campo de nome do destaque, que o Instagram escreve embaixo do círculo.
Sem rede, sem gerador de imagem: a cena vem do vídeo ou é desenhada em código (regra do Teus).
"""
import argparse
import os
import re
import sys

from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
FONTES = os.path.join(AQUI, 'fontes')
W, H = 1080, 1920
CORTE_Y0, CORTE_Y1 = 240, 1680      # corte 3:4 da grade
MARGEM_X = 60
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (229, 57, 53)
AMARELO = (255, 214, 92)
FAIXA_Y = 1585                        # centro da faixa da série (dentro do corte, abaixo da cena)


def fonte(peso, tam):
    return ImageFont.truetype(os.path.join(FONTES, f'BarlowCondensed-{peso}.ttf'), tam)


def cor_hex(txt):
    m = re.fullmatch(r'#?([0-9a-fA-F]{6})', txt.strip())
    if not m:
        raise SystemExit(f'cor "{txt}": use #RRGGBB')
    h = m.group(1)
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def largura(d, txt, f, stroke=0):
    x0, _, x1, _ = d.textbbox((0, 0), txt, font=f, stroke_width=stroke)
    return x1 - x0


def gradiente(im, y0, y1, alfa0, alfa1):
    """Escurece de y0 a y1 (alfa de 0 a 255), para o texto ler sobre qualquer cena."""
    cam = Image.new('L', (1, y1 - y0))
    for i in range(y1 - y0):
        cam.putpixel((0, i), int(alfa0 + (alfa1 - alfa0) * i / max(1, y1 - y0 - 1)))
    cam = cam.resize((W, y1 - y0))
    preto = Image.new('RGB', (W, y1 - y0), PRETO)
    faixa = im.crop((0, y0, W, y1))
    im.paste(Image.composite(preto, faixa, cam), (0, y0))


def quebrar_titulo(titulo, d, tam):
    """Quebra o título em linhas que cabem em 960 px; '/' força quebra. Devolve [[(palavra, destaque)]]."""
    palavras = []
    for bloco in titulo.split('/'):
        ws = [(w.strip('*'), w.startswith('*')) for w in bloco.split()]
        if ws:
            palavras.append(ws)
    f = fonte('800', tam)
    linhas = []
    for bloco in palavras:
        atual = []
        for w in bloco:
            teste = ' '.join(p for p, _ in atual + [w])
            if atual and largura(d, teste, f, 11) > W - 2 * MARGEM_X:
                linhas.append(atual)
                atual = [w]
            else:
                atual.append(w)
        if atual:
            linhas.append(atual)
    return linhas


def checar_titulo(titulo):
    limpo = titulo.replace('/', ' ').replace('*', '')
    n = len(limpo.split())
    if n == 0:
        raise ValueError('título vazio')
    if n > 5:
        raise ValueError(f'título com {n} palavras: o padrão é até 5 (lê na grade em 1 segundo)')
    return n


def escrever_texto(im, titulo, ep, decisao):
    """Título, episódio e decisão a partir de y=285. Devolve o y de baixo do bloco."""
    d = ImageDraw.Draw(im)
    for tam in (170, 150, 132):
        linhas = quebrar_titulo(titulo, d, tam)
        if len(linhas) <= 3 and all(largura(d, ' '.join(p for p, _ in l), fonte('800', tam), 11) <= W - 2 * MARGEM_X
                                    for l in linhas):
            break
    else:
        raise ValueError('título não cabe em 3 linhas: encurte')
    f = fonte('800', tam)
    y = 285
    passo = int(tam * 0.99)
    esp = largura(d, ' ', f)
    for linha in linhas:
        total = sum(largura(d, p, f, 11) for p, _ in linha) + esp * (len(linha) - 1)
        x = (W - total) // 2
        for p, dest in linha:
            d.text((x, y), p, font=f, fill=VERMELHO if dest else BRANCO, stroke_width=11, stroke_fill=PRETO)
            x += largura(d, p, f, 11) + esp
        y += passo
    y += 25
    f2 = fonte('800', 92)
    s = f'EPISÓDIO {int(ep)}'
    d.text(((W - largura(d, s, f2, 7)) // 2, y), s, font=f2, fill=AMARELO, stroke_width=7, stroke_fill=PRETO)
    y += 104
    if decisao is not None:
        f3 = fonte('800', 76)
        s = f'DECISÃO: {decisao}'
        lw = largura(d, s, f3)
        x0 = (W - lw) // 2 - 26
        d.rounded_rectangle([x0, y + 4, x0 + lw + 52, y + 104], radius=16, fill=VERMELHO)
        d.text((x0 + 26, y + 10), s, font=f3, fill=BRANCO)
        y += 112
    return y


def faixa_serie(im, serie, cor):
    """Faixa fixa da série: rótulo SÉRIE + nome, centralizada em FAIXA_Y, dentro do corte 3:4."""
    serie = serie.strip().upper()
    if not serie:
        raise ValueError('série vazia')
    gradiente(im, 1360, H, 0, 215)
    d = ImageDraw.Draw(im)
    f_rot = fonte('700', 44)
    f_nome = fonte('800', 82)
    rot = 'SÉRIE'
    w_rot = largura(d, rot, f_rot)
    w_nome = largura(d, serie, f_nome)
    alt = 112
    pad = 30
    w_total = pad + w_rot + pad + pad + w_nome + pad
    if w_total > W - 2 * MARGEM_X:
        raise ValueError(f'nome da série largo demais para a faixa ({w_total} px): use até ~16 letras')
    x0 = (W - w_total) // 2
    y0 = FAIXA_Y - alt // 2
    corte = x0 + pad + w_rot + pad
    d.rounded_rectangle([x0, y0, x0 + w_total, y0 + alt], radius=alt // 2, fill=(12, 12, 14), outline=cor, width=6)
    d.rounded_rectangle([x0, y0, corte + alt // 2, y0 + alt], radius=alt // 2, fill=cor)
    d.rectangle([corte, y0 + 6, corte + alt // 2, y0 + alt - 6], fill=(12, 12, 14))
    claro = sum(cor) / 3 > 170
    d.text((x0 + pad, FAIXA_Y - 28), rot, font=f_rot, fill=PRETO if claro else BRANCO)
    d.text((corte + pad, FAIXA_Y - 52), serie, font=f_nome, fill=BRANCO)
    return (x0, y0, x0 + w_total, y0 + alt)


CARTAO_X, CARTAO_W = 90, 760          # cartão do mundo: à esquerda, como notificação de celular
CARTAO_MAX_PALAVRAS = 12


def cartao(im, quem, msg, app=None, y=None, x=None, w=None):
    """Cartão do mundo (mensagem, notificação, avaliação de app): o contexto que todo mundo reconhece + a quebra.

    Desenha um cartão branco com o avatar (inicial de quem manda), o nome, a mensagem e, se houver, o app ou
    o grupo em cima. Devolve a caixa (x0, y0, x1, y1). Recusa mensagem longa e cartão fora do corte 3:4.
    """
    quem, msg = quem.strip(), ' '.join(msg.split())
    if not quem or not msg:
        raise ValueError('cartão: diga quem manda e a mensagem')
    n = len(msg.split())
    if n > CARTAO_MAX_PALAVRAS:
        raise ValueError(f'cartão com {n} palavras: até {CARTAO_MAX_PALAVRAS} (lê de relance na grade)')
    d = ImageDraw.Draw(im)
    f_app, f_quem, f_msg = fonte('700', 34), fonte('700', 44), fonte('700', 56)
    pad, av = 30, 76
    cx0 = CARTAO_X if x is None else int(x)
    cw = CARTAO_W if w is None else int(w)
    if cw < 440 or cx0 < MARGEM_X or cx0 + cw > W - MARGEM_X:
        raise ValueError(f'cartão de x {cx0} a {cx0 + cw}: largura de 440 px para cima, dentro de {MARGEM_X} a {W - MARGEM_X}')
    tx = cx0 + pad + av + 24
    tw = cx0 + cw - pad - tx
    linhas, atual = [], ''
    for w in msg.split():
        t = (atual + ' ' + w).strip()
        if atual and largura(d, t, f_msg) > tw:
            linhas.append(atual)
            atual = w
        else:
            atual = t
    linhas.append(atual)
    if len(linhas) > 3:
        raise ValueError('cartão com mais de 3 linhas: encurte a mensagem')
    alt = pad + (44 if app else 0) + 54 + 10 + 62 * len(linhas) + pad
    if y is None:
        y = 960
    x0, y0, x1, y1 = cx0, int(y), cx0 + cw, int(y) + alt
    if y0 < CORTE_Y0 or y1 > FAIXA_Y - 56 - 30:
        raise ValueError(f'cartão de y {y0} a {y1}: tem que caber entre {CORTE_Y0} e {FAIXA_Y - 86} (acima da faixa da série)')
    sombra = Image.new('L', im.size, 0)
    ImageDraw.Draw(sombra).rounded_rectangle([x0 + 8, y0 + 12, x1 + 8, y1 + 12], radius=30, fill=150)
    im.paste(Image.new('RGB', im.size, PRETO), (0, 0), sombra)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x0, y0, x1, y1], radius=30, fill=(248, 248, 248), outline=(205, 205, 210), width=3)
    yy = y0 + pad
    if app:
        d.text((tx, yy), app.strip(), font=f_app, fill=(120, 120, 128))
        yy += 44
    cx, cy = x0 + pad + av // 2, yy + av // 2
    d.ellipse([cx - av // 2, cy - av // 2, cx + av // 2, cy + av // 2], fill=(190, 190, 196))
    ini = quem.strip()[0].upper()
    fi = fonte('800', 46)
    bx0, by0, bx1, by1 = d.textbbox((0, 0), ini, font=fi)
    d.text((cx - (bx1 + bx0) / 2, cy - (by1 + by0) / 2), ini, font=fi, fill=(70, 70, 78))
    d.text((tx, yy), quem, font=f_quem, fill=(60, 60, 68))
    yy += 54 + 10
    for ln in linhas:
        d.text((tx, yy), ln, font=f_msg, fill=(15, 15, 18))
        yy += 62
    return (x0, y0, x1, y1)


def com_cartao(entrada, quem, msg, app, y, saida, x=None, w=None):
    im = Image.open(entrada).convert('RGB')
    if im.size != (W, H):
        raise ValueError(f'{entrada} tem {im.size}; a capa é {W}x{H}')
    cartao(im, quem, msg, app, y, x, w)
    im.save(saida, quality=92)
    return saida


def nova(cena, titulo, ep, decisao, serie, cor, saida, cartao_txt=None, cartao_app=None, cartao_y=None):
    checar_titulo(titulo)
    im = Image.open(cena).convert('RGB')
    if im.size != (W, H):
        esc = max(W / im.width, H / im.height)
        im = im.resize((round(im.width * esc), round(im.height * esc)), Image.LANCZOS)
        x = (im.width - W) // 2
        y = (im.height - H) // 2
        im = im.crop((x, y, x + W, y + H))
    gradiente(im, 0, 900, 200, 0)
    fim = escrever_texto(im, titulo, ep, decisao)
    caixa = faixa_serie(im, serie, cor)
    if fim > caixa[1] - 40:
        raise ValueError('o texto de cima encostou na faixa da série: encurte o título')
    if cartao_txt:
        if '|' not in cartao_txt:
            raise ValueError('--cartao "Quem manda|Mensagem"')
        quem, msg = cartao_txt.split('|', 1)
        c = cartao(im, quem, msg, cartao_app, cartao_y if cartao_y is not None else fim + 40)
        if c[1] < fim + 10:
            raise ValueError('o cartão encostou no título: desça o --cartao-y')
    im.save(saida, quality=92)
    return saida


def faixa(entrada, serie, cor, saida):
    im = Image.open(entrada).convert('RGB')
    if im.size != (W, H):
        raise ValueError(f'{entrada} tem {im.size}; a capa é {W}x{H}')
    faixa_serie(im, serie, cor)
    im.save(saida, quality=92)
    return saida


def icone(d, tipo, cx, cy, r, cor):
    if tipo == 'play':
        d.polygon([(cx - r * 0.45, cy - r * 0.6), (cx - r * 0.45, cy + r * 0.6), (cx + r * 0.6, cy)], fill=cor)
    elif tipo == 'lista':
        for i in range(3):
            y = cy - r * 0.5 + i * r * 0.5
            d.rounded_rectangle([cx - r * 0.6, y - r * 0.09, cx - r * 0.42, y + r * 0.09], radius=4, fill=cor)
            d.rounded_rectangle([cx - r * 0.3, y - r * 0.09, cx + r * 0.6, y + r * 0.09], radius=4, fill=cor)
    elif tipo == 'voto':
        f = fonte('800', int(r * 1.0))
        d.text((cx - r * 0.62, cy - r * 0.62), '1', font=f, fill=cor)
        d.text((cx + r * 0.12, cy - r * 0.62), '2', font=f, fill=cor)
        d.line([(cx, cy - r * 0.55), (cx, cy + r * 0.55)], fill=cor, width=8)
    elif tipo == 'serie':
        for i in range(3):
            x = cx - r * 0.62 + i * r * 0.44
            d.rounded_rectangle([x, cy - r * 0.55, x + r * 0.34, cy + r * 0.55], radius=8, outline=cor, width=8)
    else:
        raise ValueError(f'ícone "{tipo}": play, lista, voto ou serie')


def iniciais(texto):
    """SKINWALKER -> S; FESTA DO PIJAMA -> FP (sem artigos e preposições)."""
    fora = {'DA', 'DE', 'DO', 'DAS', 'DOS', 'E', 'A', 'O', 'AS', 'OS'}
    ws = [w for w in texto.split() if w not in fora] or texto.split()
    return ''.join(w[0] for w in ws[:2])


def destaque(texto, cor, ic, saida):
    """Capa de destaque: fundo escuro, anel na cor e um sinal grande no centro.

    O Instagram mostra a capa num círculo pequeno e escreve o nome do destaque embaixo; por isso a capa
    não repete o nome: leva um ícone (play, lista, voto) ou, para série, as iniciais na cor da série.
    """
    texto = texto.strip().upper()
    if not texto or len(texto) > 16:
        raise ValueError('nome do destaque: 1 a 16 letras (o limite do nome do destaque também é 16)')
    im = Image.new('RGB', (W, H), (10, 10, 12))
    d = ImageDraw.Draw(im)
    cx, cy, R = W // 2, H // 2, 470
    d.ellipse([cx - R, cy - R, cx + R, cy + R], fill=(22, 22, 26), outline=cor, width=22)
    if ic == 'serie':
        ini = iniciais(texto)
        tam = 420 if len(ini) == 1 else 340
        f = fonte('800', tam)
        x0, y0, x1, y1 = d.textbbox((0, 0), ini, font=f)
        d.text((cx - (x1 + x0) / 2, cy - (y1 + y0) / 2), ini, font=f, fill=cor)
    else:
        icone(d, ic, cx, cy, 300, cor)
    im.save(saida, quality=92)
    return saida


def teste():
    import tempfile
    ok = 0
    tmp = tempfile.mkdtemp()
    cena = os.path.join(tmp, 'cena.png')
    Image.new('RGB', (1080, 1920), (60, 70, 90)).save(cena)
    nova(cena, 'NÃO FALA SEU *NOME*', 1, None, 'SKINWALKER', (225, 29, 72), os.path.join(tmp, 'a.jpg')); ok += 1
    nova(cena, 'O MONSTRO QUE / COPIA *NOMES*', 3, 2, 'SKINWALKER', (225, 29, 72), os.path.join(tmp, 'b.jpg')); ok += 1
    for ruim in ('UM DOIS TRES QUATRO CINCO SEIS', ''):
        try:
            nova(cena, ruim, 1, None, 'X', (1, 2, 3), os.path.join(tmp, 'c.jpg'))
            raise AssertionError(f'devia recusar "{ruim}"')
        except ValueError:
            ok += 1
    try:
        faixa_serie(Image.new('RGB', (W, H)), 'UMA SERIE COM NOME LONGO DEMAIS PARA A FAIXA', (200, 0, 0))
        raise AssertionError('devia recusar série longa')
    except ValueError:
        ok += 1
    x0, y0, x1, y1 = faixa_serie(Image.new('RGB', (W, H)), 'FESTA DO PIJAMA', (244, 114, 182))
    assert CORTE_Y0 <= y0 and y1 <= CORTE_Y1 and x0 >= MARGEM_X and x1 <= W - MARGEM_X, 'faixa fora do corte'
    ok += 1
    destaque('COMECE AQUI', (225, 29, 72), 'play', os.path.join(tmp, 'd.jpg')); ok += 1
    try:
        destaque('UM TEXTO GRANDE DEMAIS', (1, 2, 3), 'play', os.path.join(tmp, 'e.jpg'))
        raise AssertionError('devia recusar destaque longo')
    except ValueError:
        ok += 1
    assert iniciais('FESTA DO PIJAMA') == 'FP' and iniciais('SKINWALKER') == 'S', 'iniciais'
    ok += 1
    assert cor_hex('#E11D48') == (225, 29, 72)
    ok += 1
    nova(cena, 'NÃO ABRA / A *PORTA*', 2, 1, 'SKINWALKER', (225, 29, 72), os.path.join(tmp, 'f.jpg'),
         'Seu Valdir (Portaria)|Não abram a porta pra ninguém hoje.', 'Grupo do prédio'); ok += 1
    try:
        cartao(Image.new('RGB', (W, H)), 'Mãe', 'uma mensagem comprida demais que ninguém lê de relance na grade do perfil', None, 900)
        raise AssertionError('devia recusar cartão longo')
    except ValueError:
        ok += 1
    try:
        cartao(Image.new('RGB', (W, H)), 'Mãe', 'Não abre a porta.', None, 1450)
        raise AssertionError('devia recusar cartão em cima da faixa')
    except ValueError:
        ok += 1
    for ruim in ('capa.jpg', 'ep01/capa_v2.jpg', 'ep01_capa.jpg', 'destaque.jpg'):
        try:
            nome_de_entrega(ruim)
        except ValueError:
            continue
        raise AssertionError(f'devia recusar o nome {ruim}')
    nome_de_entrega('skinwalker_ep1_capa_v1.jpg')
    ok += 1
    print(f'capa.py: {ok} de 14 conferências passaram')


def nome_de_entrega(saida):
    """Recusa nome que se repete de um vídeo para outro (capa.jpg, ep01_capa.jpg): ele não consegue baixar duas iguais."""
    partes = [x for x in re.split(r'[^a-z0-9]+', os.path.splitext(os.path.basename(saida))[0].lower()) if x]
    comuns = {'capa', 'capas', 'destaque', 'cover', 'thumb', 'feed', 'final', 'nova', 'saida', 'video', 'ep', 'episodio', 'celular'}
    if all(x in comuns or re.fullmatch(r'(v|ep)?\d+', x) for x in partes):
        raise ValueError(f'nome de arquivo genérico ("{os.path.basename(saida)}"): ponha o nome do vídeo, ex.: nao-fala-seu-nome_ep1_capa_v1.jpg')
    return saida


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest='cmd', required=True)
    n = sub.add_parser('nova', help='capa completa a partir de uma cena 1080x1920 sem texto')
    n.add_argument('--cena', required=True)
    n.add_argument('--titulo', required=True, help='até 5 palavras; *palavra* em vermelho; / força quebra')
    n.add_argument('--ep', required=True, type=int)
    n.add_argument('--decisao', help='número escolhido na votação que levou a este episódio')
    n.add_argument('--serie', required=True)
    n.add_argument('--cor', required=True, help='cor fixa da série, #RRGGBB')
    n.add_argument('--cartao', help='cartão do mundo: "Quem manda|Mensagem" (até 12 palavras)')
    n.add_argument('--cartao-app', help='app ou grupo em cima do cartão (ex.: "Grupo do prédio")')
    n.add_argument('--cartao-y', type=int, help='altura do topo do cartão (padrão: logo abaixo do texto)')
    n.add_argument('--saida', required=True)
    c = sub.add_parser('cartao', help='põe o cartão do mundo numa capa pronta')
    c.add_argument('--entrada', required=True)
    c.add_argument('--quem', required=True)
    c.add_argument('--msg', required=True)
    c.add_argument('--app')
    c.add_argument('--y', type=int)
    c.add_argument('--x', type=int, help='esquerda do cartão (padrão 90)')
    c.add_argument('--w', type=int, help='largura do cartão (padrão 760; use menos para não cobrir o rosto)')
    c.add_argument('--saida', required=True)
    f = sub.add_parser('faixa', help='põe a faixa da série numa capa pronta (título, episódio e decisão já em cima)')
    f.add_argument('--entrada', required=True)
    f.add_argument('--serie', required=True)
    f.add_argument('--cor', required=True)
    f.add_argument('--saida', required=True)
    d = sub.add_parser('destaque', help='capa de destaque (círculo com ícone ou iniciais da série)')
    d.add_argument('--texto', required=True, help='nome do destaque (até 16 letras); série vira iniciais')
    d.add_argument('--cor', required=True)
    d.add_argument('--icone', default='serie', choices=['play', 'lista', 'voto', 'serie'])
    d.add_argument('--saida', required=True)
    sub.add_parser('teste', help='conferências do próprio script')
    a = p.parse_args(argv)
    try:
        if a.cmd != 'teste':
            nome_de_entrega(a.saida)
        if a.cmd == 'nova':
            print(nova(a.cena, a.titulo, a.ep, a.decisao, a.serie, cor_hex(a.cor), a.saida, a.cartao, a.cartao_app, a.cartao_y))
        elif a.cmd == 'cartao':
            print(com_cartao(a.entrada, a.quem, a.msg, a.app, a.y, a.saida, a.x, a.w))
        elif a.cmd == 'faixa':
            print(faixa(a.entrada, a.serie, cor_hex(a.cor), a.saida))
        elif a.cmd == 'destaque':
            print(destaque(a.texto, cor_hex(a.cor), a.icone, a.saida))
        else:
            teste()
    except ValueError as e:
        raise SystemExit(f'RECUSADO: {e}')


if __name__ == '__main__':
    main()
