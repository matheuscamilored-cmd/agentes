#!/usr/bin/env python3
"""firme.py ENTRADA.wav SAIDA.wav [0.4]   |   firme.py medir fala.wav [...]   |   firme.py --testar

Tira da voz o tremor que o gerador já trouxe (ECO 9.2.7; regra do Matheus, 02/01/2027: "zero nada tremendo").
Alisa só o sobe e desce RÁPIDO do tom; a melodia da frase fica. Força de 0 (não mexe) a 1 (alisa tudo).
O choro aprovado usou 0.4. Acima de 0.7 ainda não foi ouvido por ele.

Medida em semitons, na voz jovem da casa: calma 0,77; choro aprovado 0,9; choro que ele achou trêmulo demais 1,69.
EM REVISÃO (02/01/2027): remonta a voz, e é suspeito do "eco robotizado" que ele ouviu (ECO 9.2.5). Prefira a tomada sem tremor.
A medida só avisa: quem decide é o ouvido dele. Uma fala por vez, antes do pausa.py.
--faixa 50 300 para narrador grave (padrão 140 750, mulher jovem).

Pede numpy, soundfile, praat-parselmouth (GPL: roda como programa separado) e o ffmpeg.
"""
import os, sys, tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pausa import SR, ler


def linha(x, fmin, fmax):
    """o tom em semitons, só onde há voz, com o erro de oitava trazido de volta"""
    import numpy as np
    import parselmouth as pm
    p = pm.Sound(x, SR).to_pitch_ac(time_step=.005, pitch_floor=fmin, pitch_ceiling=fmax)
    f = p.selected_array['frequency']
    v = f > 0
    if v.sum() < 20:
        raise SystemExit('RECUSADO: quase não há voz com corda aqui (sussurro não passa no firme.py)')
    s = 12 * np.log2(f[v] / 100)
    q = np.pad(s, 30, 'symmetric') if len(s) >= 30 else np.pad(s, 30, 'edge')
    base = np.median(np.lib.stride_tricks.sliding_window_view(q, 61), axis=1)
    return p.xs()[v], s - 12 * np.round((s - base) / 12)


def liso(t, s, largura=.045):
    import numpy as np
    return np.array([np.average(s, weights=np.exp(-.5 * ((t - a) / largura) ** 2)) for a in t])


def tremor(x, fmin=140, fmax=750):
    import numpy as np
    t, s = linha(x, fmin, fmax)
    return float(np.std(s - liso(t, s)))


def firmar(x, k, fmin=140, fmax=750):
    import numpy as np
    import parselmouth as pm
    from parselmouth.praat import call
    t, s = linha(x, fmin, fmax)
    d = (liso(t, s) - s) * k
    m = call(pm.Sound(x, SR), 'To Manipulation', .005, fmin, fmax)
    p = call(m, 'Extract pitch tier')
    n = call(p, 'Get number of points')
    pontos = [(call(p, 'Get time from index', i + 1), call(p, 'Get value at index', i + 1)) for i in range(n)]
    call(p, 'Remove points between', 0, len(x) / SR + 1)
    for a, b in pontos:
        call(p, 'Add point', a, b * 2 ** (np.interp(a, t, d) / 12))
    call([p, m], 'Replace pitch tier')
    y = call(m, 'Get resynthesis (overlap-add)').values[0][:len(x)]
    return np.r_[y, np.zeros(len(x) - len(y))]


def testar():
    import numpy as np
    t = np.arange(2 * SR) / SR
    def voz(treme):
        st = 2 * np.sin(2 * np.pi * .5 * t) + treme * np.sin(2 * np.pi * 7 * t)
        fase = 2 * np.pi * np.cumsum(250 * 2 ** (st / 12)) / SR
        return sum(np.sin(k * fase) / k for k in range(1, 9)) * .1
    ruim, calma = voz(1.5), voz(0)
    a, c = tremor(ruim), tremor(calma)
    assert a > .8 > .2 > c, (a, c)
    y = firmar(ruim, .8)
    assert len(y) == len(ruim) and tremor(y) < a * .5, (a, tremor(y))
    t1, s1 = linha(calma, 140, 750)
    t2, s2 = linha(y, 140, 750)
    assert np.abs(np.interp(t1, t2, liso(t2, s2)) - s1)[40:-40].max() < .8, 'mexeu na melodia da frase'
    print('firme.py: 3 de 3 conferências passaram')


if __name__ == '__main__':
    a, faixa = sys.argv[1:], (140, 750)
    if '--faixa' in a:
        i = a.index('--faixa')
        faixa = (float(a[i + 1]), float(a[i + 2]))
        del a[i:i + 3]
    if a == ['--testar']:
        testar()
    elif len(a) > 1 and a[0] == 'medir':
        for w in a[1:]:
            print(w, 'tremor', round(tremor(ler(w), *faixa), 2), 'semitom')
    elif len(a) in (2, 3):
        import soundfile as sf
        x = ler(a[0])
        y = firmar(x, float(a[2]) if len(a) == 3 else .4, *faixa)
        sf.write(a[1], y, SR, subtype='FLOAT')
        print(a[1], 'tremor', round(tremor(x, *faixa), 2), '->', round(tremor(y, *faixa), 2), 'semitom')
    else:
        raise SystemExit(__doc__)
