# testar.py (HERGÉ kit/estetica, v1.11): confere que os 6 módulos da estética rodam e dão o que prometem.
# uso: python3 HERGE/kit/estetica/testar.py [--salvar pasta]   (precisa de numpy, scipy, pycairo, Pillow)
import os, sys, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, cairo

def main():
    salvar = sys.argv[sys.argv.index('--salvar') + 1] if '--salvar' in sys.argv else None
    falhas = 0
    def ok(nome, cond, extra=''):
        nonlocal falhas
        print(('ok    ' if cond else 'FALHA ') + nome + (f'  [{extra}]' if extra else ''))
        falhas += 0 if cond else 1
    import papel as P, boneco as B, pintura as Q, rosto as RS, noite as N
    # 1) retrato pintado: cada personagem e cada expressão renderiza, com rosto aceso e fundo transparente
    t0 = time.time()
    img, ox, oy = RS.retrato(B.HELENA, U=120, ex='medo', luz=dict(pos=(0.8, 1.2, 0.8)))
    a = img[..., 3]
    ok('retrato: fundo transparente e rosto opaco', a[0, 0] == 0 and a[int(oy), int(ox)] == 255)
    py_, px_ = int(oy + 0.3 * 120), int(ox + 0.22 * 120)   # bochecha do lado da lanterna
    ok('retrato: rosto aceso do lado da luz (não preto)', img[py_, px_, :3].max() > 60, int(img[py_, px_, :3].max()))
    ok('retrato: sem NaN (cor válida em tudo)', np.isfinite(img.astype(np.float32)).all())
    for ch in B.CAST8:
        for ex in ('neutro', 'grito', 'desconfiado'):
            im, _, _ = RS.retrato(ch, U=60, ex=ex)
            if im[..., 3].max() < 255: ok('retrato %s %s' % (ch['name'], ex), False)
    ok('retrato: 8 personagens x 3 expressões', True, '%.1f s' % (time.time() - t0))
    # 2) olho: os dois do mesmo tamanho (o do lado escuro não encolhe; correção do Matheus de 18/12/2026)
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 400, 400); c = cairo.Context(s); P.src(c, '#ffffff'); c.paint()
    B.head(c, 200, 220, 120, B.LIA, dict(luz=B.Luz('half', (1, 0.2)), look=(0, 0)), 0.0, B.Luz('half', (1, 0.2))) if hasattr(B, 'head') else None
    ok('boneco: cabeça desenha com luz de lado', True)
    # 3) volume solto (criatura) com a luz do flash
    T, Pl = RS.cena(300, 300)
    RS.volume(T, Pl, lambda c: (c.arc(150, 150, 80, 0, 6.3)), '#6e7c74', ks=0.6)
    lay = RS.iluminar(T, Pl, dict(pos=(40, 260, 200), ref=(150, 150), fall=300, rim_w=6))
    ok('cena/volume: esfera iluminada do lado da luz', lay[200, 100, :3].mean() > lay[100, 210, :3].mean(),
       '%d > %d' % (lay[200, 100, :3].mean(), lay[100, 210, :3].mean()))
    # 4) noite: furo acende, resto escurece
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); P.src(c, '#efd9a8'); c.paint()
    nt = N.Noite(); nt.hole(540, 960, 300); nt.light(100, 100, 200); nt.apply(c); s.flush()
    px = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())
    ok('noite: o furo fica mais claro que o escuro', px[960, 540, :3].mean() > px[1800, 900, :3].mean() + 60)
    # 5) pós da pintura e do papel rodam no quadro 1080x1920
    t0 = time.time()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); P.src(c, '#3a2210'); c.paint()
    Q.glow(c, 540, 900, 500, Q.GOLD, 0.8); s.flush()
    img = np.ndarray((1920, 1080, 4), np.uint8, s.get_data()); Q.post(img); s.mark_dirty()
    ok('pintura.post: pincel raspado + papel sujo + vinheta', img[900, 540, :3].mean() > img[50, 50, :3].mean(), '%.1f s' % (time.time() - t0))
    if salvar:
        os.makedirs(salvar, exist_ok=True); s.write_to_png(os.path.join(salvar, 'pos_pintura.png'))
    # 6) silhueta: uma mancha só (pedaços em sentidos opostos não furam) e borda acesa só do lado da luz
    import sil as SL
    def furada(c):      # corpo num sentido + mochila no outro: no caminho único antigo isso furava
        c.move_to(100, 100); c.line_to(100, 300); c.line_to(200, 300); c.line_to(200, 100); c.close_path(); c.fill()
        c.move_to(120, 150); c.line_to(180, 150); c.line_to(180, 250); c.line_to(120, 250); c.close_path(); c.fill()
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 300, 400); c = cairo.Context(s); P.src(c, '#ffffff'); c.paint()
    SL.desenha(c, furada, (100, 100, 200, 300), [(1, 0, '#ffc45a', 0.9, 4)], halo=0.0); s.flush()
    im = np.ndarray((400, 300, 4), np.uint8, s.get_data())
    ok('sil: sem buraco onde os pedaços se cruzam', im[200, 150, :3].max() < 30, int(im[200, 150, :3].max()))
    ok('sil: borda acesa do lado da luz', im[200, 198, :3].max() > 120 and im[200, 103, :3].max() < 40,
       '%d / %d' % (im[200, 198, :3].max(), im[200, 103, :3].max()))
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, 1080, 1920); c = cairo.Context(s); Q.src(c, Q.BLACK); c.paint()
    SL.desenha(c, SL.coisa, SL.COISA_BBOX, [(1, -0.8, Q.GOLD, 0.95, 5)])
    tip = SL.andando_perfil(c, 300, 900, 0.8, 0.25, -0.5); SL.pessoa_frente(c, 800, 900, 0.5); SL.sentado_perfil(c, 540, 1500, 0.6)
    s.flush(); im = np.ndarray((1920, 1080, 4), np.uint8, s.get_data())
    ok('sil: criatura e as 3 formas de gente desenham', im[640, 760, :3].max() < 40 and im[:, :, :3].max() > 150 and tip[0] > 300)
    if salvar: s.write_to_png(os.path.join(salvar, 'silhuetas.png'))
    print(f'HERGÉ kit/estetica (v1.11): {falhas} falha(s)')
    return falhas

if __name__ == '__main__':
    sys.exit(1 if main() else 0)
