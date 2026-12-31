#!/usr/bin/env python3
"""Movimento a partir de desenho parado (MORFEU 14.4 e 14.5): corte entre planos, desenhos em sequencia e camadas.
Nao deforma: so anda, aproxima e troca desenho, sempre com a mesma escala na largura e na altura. Nao gasta credito.

  movimento.py luz entrada.png saida.png --foco x,y,rx,ry,forca [--foco ...] [--fora 0.23]
  movimento.py ver plano.json folha.jpg          primeiro e ultimo quadro de cada plano, com os avisos
  movimento.py montar plano.json saida.mp4       video mudo + saida.marcas.json (o quadro de cada batida, para o TRITAO)
  movimento.py --testar                          conferencias sem rede

Precisa de numpy, Pillow e ffmpeg. Molde: modelos/plano_movimento.json."""
import json, os, subprocess, sys, tempfile
from functools import lru_cache
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

FORA = .23                          # quanto da luz sobra fora dos focos (medido no teste aprovado)
FALHA = (.72, .9, .66, .95)         # a lampada falha: 4 quadros
TIPOS = ('plano', 'camadas', 'sequencia', 'preto')
ZOOM_MAX = 1.55                     # acima disso o desenho de 941x1672 perde o traco em 1080x1920


def focar(im, focos, fora=FORA):
    """Escurece tudo e deixa a luz nos focos (x, y, raio x, raio y, forca; de 0 a 1 no quadro). So luz e cor."""
    x = np.asarray(im.convert('RGB'), np.float32) / 255
    h, w = x.shape[:2]
    Y, X = np.mgrid[0:h, 0:w].astype(np.float32)
    X /= w; Y /= h
    escuro = np.ones((h, w), np.float32)
    for cx, cy, rx, ry, f in focos:
        t = np.clip((1.75 - np.sqrt(((X - cx) / rx) ** 2 + ((Y - cy) / ry) ** 2)) / 1.05, 0, 1)
        escuro *= 1 - np.clip(t * t * (3 - 2 * t) * f, 0, 1)
    m = (1 - escuro)[..., None]
    y = x ** (1 + .25 * (1 - m)) * (fora + (1 - fora) * m) * (1 + (1 - m) * np.float32([-.10, -.02, .08]))
    return Image.fromarray((np.clip(y, 0, 1) * 255).round().astype('uint8'))


def media(q, r):
    """Media dos vizinhos ate r, nos dois lados."""
    for eixo in (0, 1):
        c = np.cumsum(np.pad(q, [(r + 1, r) if e == eixo else (0, 0) for e in range(q.ndim)], mode='edge'), axis=eixo, dtype=np.float64)
        n = q.shape[eixo]
        q = (np.take(c, range(2 * r + 1, 2 * r + 1 + n), eixo) - np.take(c, range(n), eixo)) / (2 * r + 1)
    return q


def tapar(im, masc):
    """Fundo sem o personagem: preenche o buraco com a cor em volta. So a beirada aparece, quando as camadas andam."""
    m = np.asarray(masc.filter(ImageFilter.MaxFilter(9)), np.float32) / 255
    a, v = np.asarray(im, np.float32) / 255, 1 - (m > .05)
    p = max(4, min(im.size) // 200)
    pequeno = lambda q: np.asarray(Image.fromarray((q * 255).astype('uint8')).resize((im.width // p, im.height // p), Image.BOX), np.float32) / 255
    cor, peso = pequeno(a * v[..., None]), pequeno(v.astype(np.float32))
    soma, tot = np.zeros_like(cor), np.zeros_like(peso)
    for r, k in ((1, 1), (3, .05), (9, .003), (27, .0002), (81, .00001)):
        soma += k * media(cor, r); tot += k * media(peso, r)
    cheio = Image.fromarray((np.clip(soma / (tot[..., None] + 1e-9), 0, 1) * 255).astype('uint8')).resize(im.size, Image.BICUBIC)
    borda = Image.fromarray(((1 - v) * 255).astype('uint8')).filter(ImageFilter.GaussianBlur(3))
    return Image.composite(cheio, im, borda)


@lru_cache(maxsize=64)
def abrir(caminho, espelho=False, focos=(), cinza=False):
    im = Image.open(caminho).convert('L' if cinza else 'RGB')
    if espelho: im = im.transpose(Image.Transpose.FLIP_LEFT_RIGHT)
    return focar(im, focos) if focos else im


@lru_cache(maxsize=16)
def fundo_de(caminho, masc, focos=()):
    return tapar(abrir(caminho, focos=focos), abrir(masc, cinza=True))


def camera(im, quadro, z, centro=(.5, .5), dx=0, dy=0):
    """Enquadra com UMA escala para os dois lados: por construcao, nada estica nem entorta."""
    W, H = quadro
    s = max(W / im.width, H / im.height) * z
    x = min(max(centro[0] * im.width * s - W / 2, 0), im.width * s - W) + dx
    y = min(max(centro[1] * im.height * s - H / 2, 0), im.height * s - H) + dy
    if x < 0 or y < 0 or x > im.width * s - W or y > im.height * s - H:      # a tremida passou da borda: repete o ultimo ponto
        b = int(max(abs(dx), abs(dy)) / s) + 2
        im = Image.fromarray(np.pad(np.asarray(im), [(b, b), (b, b)] + [(0, 0)] * (len(im.getbands()) > 1), mode='edge')); x += b * s; y += b * s
    return im.transform((W, H), Image.Transform.AFFINE, (1 / s, 0, x / s, 0, 1 / s, y / s), Image.BICUBIC)


L = lambda par, t: par[0] + (par[1] - par[0]) * t
rapido = lambda t: 1 - (1 - t) ** 3


def quadro_do_plano(p, i, n, quadro, pasta):
    """O quadro i do plano p, que tem n quadros."""
    t, onde = i / max(1, n - 1), lambda a: os.path.join(pasta, a)
    focos = tuple(tuple(f) for f in p.get('focos', ()))
    dx, dy = (p.get('tremida', []) + [(0, 0)] * n)[i]
    centro = tuple(p.get('centro', (.5, .5)))
    if p['tipo'] == 'preto': return Image.new('RGB', quadro)
    if p['tipo'] == 'camadas':
        im, m = abrir(onde(p['imagem']), focos=focos), abrir(onde(p['mascara']), cinza=True)
        b = abrir(onde(p['fundo'])).resize(im.size) if p.get('fundo') else fundo_de(onde(p['imagem']), onde(p['mascara']), focos)
        zf = L(p.get('zoom_frente', (1.03, 1.09)), t)
        if p.get('chegada'): zf = L(p['zoom_frente'], rapido(min(1, i / p['chegada']))) * (1 + .03 * t)
        frente = camera(im, quadro, zf, centro, dx, dy)
        return Image.composite(frente, camera(b, quadro, L(p.get('zoom_fundo', (1.10, 1.05)), t), centro, dx, dy), camera(m, quadro, zf, centro, dx, dy))
    if p['tipo'] == 'sequencia':
        k, j = divmod(i, p['quadros_por_desenho'])
        d = p['desenhos'][k % len(p['desenhos'])]
        d = d if isinstance(d, dict) else {'imagem': d}
        vezes = n // p['quadros_por_desenho']
        z = p.get('zoom', (1, 1))
        z = z[0] * (z[1] / z[0]) ** (k / max(1, vezes - 1)) * (1 + p.get('avanco', 0) * j / p['quadros_por_desenho'])
        bat = (list(p.get('batida', [])) + [0] * n)[j]
        return camera(abrir(onde(d['imagem']), d.get('espelho', False), focos), quadro, z, tuple(d.get('centro', centro)), dx, dy + bat)
    return camera(abrir(onde(p['imagem']), p.get('espelho', False), focos), quadro, L(p.get('zoom', (1, 1.03)), t), centro, dx, dy)


def tamanho(p): return p['quadros'] if p['tipo'] != 'sequencia' else p['quadros_por_desenho'] * p.get('vezes', len(p['desenhos']))


def conferir(plano, pasta):
    """Devolve (erros, avisos). As regras sao as da 14.4."""
    er, av, fps = [], [], plano.get('fps', 30)
    ps = plano.get('planos') or []
    if not ps: er.append('o plano nao tem nenhum plano')
    for k, p in enumerate(ps):
        nome = p.get('nome', f'plano {k + 1}')
        if p.get('tipo') not in TIPOS: er.append(f'{nome}: tipo desconhecido ({p.get("tipo")}); use {", ".join(TIPOS)}'); continue
        if p['tipo'] == 'sequencia' and (not p.get('desenhos') or not p.get('quadros_por_desenho')): er.append(f'{nome}: falta desenhos ou quadros_por_desenho'); continue
        if p['tipo'] != 'sequencia' and p.get('quadros', 0) < 1: er.append(f'{nome}: falta quadros'); continue
        pede = [d if isinstance(d, str) else d.get('imagem', '') for d in p.get('desenhos', [])] + [p[c] for c in ('imagem', 'mascara', 'fundo') if p.get(c)]
        falta = {'plano': ('imagem',), 'camadas': ('imagem', 'mascara')}.get(p['tipo'], ())
        er += [f'{nome}: falta {c}' for c in falta if not p.get(c)] + [f'{nome}: nao achei {a}' for a in pede if not os.path.isfile(os.path.join(pasta, a))]
        z = [v for c in ('zoom', 'zoom_frente', 'zoom_fundo') for v in p.get(c, ())]
        if any(v < 1 for v in z): er.append(f'{nome}: zoom abaixo de 1 mostra a borda do desenho')
        if any(v > ZOOM_MAX for v in z): av.append(f'{nome}: zoom de {max(z):.2f} perde o traco; peca um desenho proprio do detalhe')
        s = tamanho(p) / fps
        if p['tipo'] in ('plano', 'camadas') and s > 4: av.append(f'{nome}: {s:.1f} s no mesmo desenho; corte para outro plano ou desenhe outra fase')
    if len(ps) > 3:
        s = [p for p in ps if p.get('tipo') == 'plano']
        if len(s) == len(ps): av.append('so ha plano simples: falta um desenho em sequencia ou uma camada, senao vira slide com zoom')
    return er, av


def marcas(plano):
    """Quadro em que cada plano comeca; na sequencia, o quadro de cada batida."""
    r, q = {}, 0
    for k, p in enumerate(plano['planos']):
        nome = p.get('nome', f'plano{k + 1}')
        r[nome] = q
        if p['tipo'] == 'sequencia': r[nome + '_batidas'] = [q + j for j in range(0, tamanho(p), p['quadros_por_desenho'])]
        q += tamanho(p)
    r['fim'] = q
    return r


def poeira(im, k, n):
    """n graos leves na frente, que sobem devagar e so aparecem onde ha luz."""
    W, H = im.size
    r = np.random.default_rng(5).random((n, 4))
    g = Image.new('L', im.size); d = ImageDraw.Draw(g); u = W / 1080
    for x, y, b, t in r:
        b, t = .3 + .7 * b, (1 + 1.4 * t) * u
        x, y = (x * W + k * b * 1.1 * u) % W, (y * H - k * b * .7 * u) % H
        d.ellipse((x - t, y - t, x + t, y + t), fill=int(38 * b))
    a = np.asarray(im, np.float32); g = np.asarray(g.filter(ImageFilter.GaussianBlur(1.3 * u)), np.float32)[..., None]
    return Image.fromarray(np.clip(a + g * np.float32([1, .93, .72]) * np.clip(a.mean(2, keepdims=True) / 60, 0, 1), 0, 255).astype('uint8'))


def fazer(a):
    p, i, n, quadro, pasta, k, graos = a
    im = quadro_do_plano(p, i, n, quadro, pasta)
    if graos and p['tipo'] != 'preto': im = poeira(im, k, graos)
    for c in p.get('falha', []):
        if 0 <= i - c < len(FALHA): im = im.point(lambda v, f=FALHA[i - c]: v * f)
    return im.tobytes()


def montar(plano, pasta, saida, processos=None):
    from multiprocessing import Pool
    quadro, fps = tuple(plano.get('quadro', (1080, 1920))), plano.get('fps', 30)
    lista = [(p, i, tamanho(p), quadro, pasta) for p in plano['planos'] for i in range(tamanho(p))]
    lista = [x + (k, plano.get('poeira', 0)) for k, x in enumerate(lista)]
    f = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{quadro[0]}x{quadro[1]}', '-r', str(fps), '-i', '-',
                          '-c:v', 'libx264', '-crf', '17', '-preset', 'veryfast', '-pix_fmt', 'yuv420p', '-movflags', '+faststart', saida], stdin=subprocess.PIPE)
    with Pool(processos) as pool:
        for b in pool.imap(fazer, lista, chunksize=4): f.stdin.write(b)
    f.stdin.close()
    if f.wait(): raise SystemExit('o ffmpeg falhou')
    m = marcas(plano)
    with open(os.path.splitext(saida)[0] + '.marcas.json', 'w', encoding='utf8') as g: json.dump(m, g, ensure_ascii=False, indent=1)
    return m


def folha(plano, pasta, saida):
    quadro = tuple(plano.get('quadro', (1080, 1920)))
    q = (180, round(180 * quadro[1] / quadro[0]))
    ps = plano['planos']; col = min(8, len(ps)); lin = -(-len(ps) // col)
    F = Image.new('RGB', (col * (q[0] + 4), lin * (2 * q[1] + 26)), (40, 40, 40)); d = ImageDraw.Draw(F)
    for k, p in enumerate(ps):
        x, y, n = (k % col) * (q[0] + 4), (k // col) * (2 * q[1] + 26), tamanho(p)
        d.text((x + 3, y + 3), f"{k + 1} {p.get('nome', '')} {n / plano.get('fps', 30):.2f}s", fill=(255, 255, 255))
        for j, i in enumerate((0, n - 1)): F.paste(quadro_do_plano(p, i, n, quadro, pasta).resize(q), (x, y + 18 + j * (q[1] + 2)))
    F.save(saida, quality=88)


def testar():
    ok = [0, 0]
    def c(nome, v):
        ok[0 if v else 1] += 1
        if not v: print('FALHOU:', nome)
    with tempfile.TemporaryDirectory() as t:
        w, h = 180, 320
        base = Image.new('RGB', (w, h), (120, 110, 100)); d = ImageDraw.Draw(base)
        for y in range(0, h, 20): d.line((0, y, w, y), fill=(90, 80, 70))
        m = Image.new('L', (w, h)); ImageDraw.Draw(m).ellipse((50, 90, 130, 170), fill=255)
        im = base.copy(); im.paste((230, 40, 40), mask=m)
        for n, i in (('a.png', im), ('m.png', m), ('b.png', base)): i.save(os.path.join(t, n))
        esc = np.asarray(focar(im, [(.5, .4, .2, .15, 1)]), int); a = np.asarray(im, int)
        c('luz: o foco fica igual', abs(esc[130, 90] - a[130, 90]).max() <= 2)
        c('luz: fora do foco sobra perto de 23%', .12 < esc[300, 10].sum() / a[300, 10].sum() < .26)
        c('luz: a sombra fica mais fria', esc[310, 10, 2] / a[310, 10, 2] > esc[310, 10, 0] / a[310, 10, 0])
        b = np.asarray(tapar(im, m), int)
        c('fundo: o personagem some', b[130, 90, 0] - b[130, 90, 1] < 40)
        c('fundo: longe dele nada muda', (b[250:] == a[250:]).all())
        def redondo(z, **k):
            q = np.asarray(camera(im, (216, 384), z, **k), int); v = (q[..., 0] > 180) & (q[..., 1] < 90); y, x = np.where(v); return np.ptp(x), np.ptp(y)
        for z in (1, 1.25, 1.5):
            x, y = redondo(z); c(f'camera: o circulo continua circulo em {z}', abs(x - y) <= 2)
        c('camera: a tremida nao mostra borda preta', np.asarray(camera(base, (216, 384), 1, dx=-9, dy=9)).min() > 40)
        c('camera: aproximar aumenta', redondo(1.5)[0] > redondo(1)[0] * 1.4)
        plano = {'quadro': [108, 192], 'fps': 30, 'poeira': 12, 'planos': [
            {'nome': 'geral', 'tipo': 'camadas', 'imagem': 'a.png', 'mascara': 'm.png', 'quadros': 6},
            {'nome': 'corrida', 'tipo': 'sequencia', 'desenhos': ['a.png', {'imagem': 'a.png', 'espelho': True}], 'quadros_por_desenho': 4, 'vezes': 3, 'zoom': [1, 1.4], 'batida': [3, -2]},
            {'nome': 'escuro', 'tipo': 'preto', 'quadros': 5},
            {'nome': 'rosto', 'tipo': 'camadas', 'imagem': 'a.png', 'mascara': 'm.png', 'fundo': 'b.png', 'quadros': 6, 'zoom_frente': [1, 1.1], 'chegada': 3, 'tremida': [[0, 2], [-1, -1]], 'falha': [1]}]}
        c('plano bom passa sem erro e sem aviso', conferir(plano, t) == ([], []))
        s = os.path.join(t, 's.mp4'); mk = montar(plano, t, s, 2)
        c('marcas: comeco de cada plano', (mk['geral'], mk['corrida'], mk['escuro'], mk['rosto'], mk['fim']) == (0, 6, 18, 23, 29))
        c('marcas: uma batida por desenho', mk['corrida_batidas'] == [6, 10, 14])
        r = subprocess.run(['ffmpeg', '-v', 'error', '-i', s, '-f', 'rawvideo', '-pix_fmt', 'gray', '-'], capture_output=True).stdout
        q = np.frombuffer(r, np.uint8).reshape(-1, 192, 108)
        c('video: 29 quadros', len(q) == 29); c('video: o escuro e preto', q[19:22].max() < 20); c('video: o rosto volta aceso', q[24].mean() > 40)
        c('video: a frente anda diferente do fundo', np.abs(np.asarray(quadro_do_plano(plano['planos'][0], 0, 6, (108, 192), t), int) - np.asarray(quadro_do_plano(plano['planos'][0], 5, 6, (108, 192), t), int)).mean() > .5)
        f = os.path.join(t, 'f.jpg'); folha(plano, t, f); c('folha: grava', Image.open(f).width > 700)
        ruim = lambda **k: conferir({'planos': [dict({'nome': 'x', 'tipo': 'plano', 'imagem': 'a.png', 'quadros': 30}, **k)]}, t)
        c('erro: imagem que nao existe', ruim(imagem='z.png')[0]); c('erro: tipo desconhecido', ruim(tipo='esticar')[0]); c('erro: camada sem mascara', ruim(tipo='camadas')[0])
        c('erro: zoom abaixo de 1', ruim(zoom=[.9, 1])[0]); c('aviso: zoom demais', ruim(zoom=[1.5, 1.8])[1]); c('aviso: plano comprido', ruim(quadros=150)[1])
        c('aviso: so slide com zoom', conferir({'planos': [{'tipo': 'plano', 'imagem': 'a.png', 'quadros': 30}] * 4}, t)[1])
    print(f'{sum(ok)} conferencias, {ok[1]} falhas'); return ok[1]


def main(a):
    if a[:1] == ['--testar']: return testar()
    if len(a) >= 3 and a[0] == 'luz':
        focos, fora = [], FORA
        for k, v in zip(a[3::2], a[4::2]):
            if k == '--foco': focos.append(tuple(float(x) for x in v.split(',')))
            elif k == '--fora': fora = float(v)
        if not focos or any(len(f) != 5 for f in focos): raise SystemExit('diga ao menos um --foco x,y,rx,ry,forca')
        focar(Image.open(a[1]), focos, fora).save(a[2]); return 0
    if len(a) == 3 and a[0] in ('ver', 'montar'):
        with open(a[1], encoding='utf8') as g: plano = json.load(g)
        pasta = os.path.join(os.path.dirname(os.path.abspath(a[1])), plano.get('pasta', '.'))
        er, av = conferir(plano, pasta)
        for x in er: print('ERRO:', x)
        for x in av: print('AVISO:', x)
        if er: return 1
        n = marcas(plano)['fim']; k = sum(p.get('vezes', len(p['desenhos'])) if p['tipo'] == 'sequencia' else p['tipo'] != 'preto' for p in plano['planos'])
        print(f"{k} planos em {n / plano.get('fps', 30):.1f} s, um corte a cada {n / plano.get('fps', 30) / max(1, k):.2f} s")
        folha(plano, pasta, a[2]) if a[0] == 'ver' else montar(plano, pasta, a[2]); return 0
    print(__doc__); return 2


if __name__ == '__main__': sys.exit(main(sys.argv[1:]))
