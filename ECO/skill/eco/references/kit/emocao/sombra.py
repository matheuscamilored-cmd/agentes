#!/usr/bin/env python3
"""sombra.py FALA.wav SAIDA.wav [0.3]   |   sombra.py --testar

O som do NARRADOR DO TERROR aprovado de ouvido em 02/01/2027 (ECO 9.2.9). Só dele: nenhuma outra voz leva sombra.
Soma 70% da voz limpa com 30% da mesma voz passada pelo caminho antigo (corte do grave, limpador e compressor),
alinhadas no tempo para não virar eco, no mesmo volume.

UMA VEZ SÓ, dentro do arquivo da fala. A mixagem não põe de novo. Anote no nome do arquivo que a sombra já está lá.

Pede numpy, scipy, soundfile, praat-parselmouth (GPL: roda como programa separado) e o ffmpeg.
"""
import os, subprocess, sys, tempfile

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [AQUI, os.path.join(AQUI, '..', 'limpeza')]
from pausa import SR, ler, volume


def filtro(x, tipo, corte, ordem=3):
    from scipy.signal import butter, sosfiltfilt
    return sosfiltfilt(butter(ordem, corte, tipo, fs=SR, output='sos'), x)


def tom(x):
    import numpy as np
    import parselmouth as pm
    from scipy.signal import resample_poly
    f = pm.Sound(resample_poly(x, 1, 3), SR // 3).to_pitch_ac(time_step=.01, pitch_floor=45, pitch_ceiling=300).selected_array['frequency']
    if not (f > 0).any():
        raise SystemExit('RECUSADO: não achei voz com corda aqui (sussurro não leva sombra)')
    return float(np.median(f[f > 0]))


def forca(x):
    """força média só dos pedaços de 0,1 s em que há fala"""
    import numpy as np
    r = np.array([np.sqrt(np.mean(x[k:k + 4800] ** 2)) for k in range(0, max(1, len(x) - 4800), 4800)])
    return np.sqrt(np.mean(r[r > .2 * r.max()] ** 2))


def antiga(x, corte):
    import numpy as np
    import soundfile as sf
    from scipy.signal import correlate
    from limpa import limpa
    o = np.asarray(limpa(x.astype('float32'), SR), 'float64')
    o = filtro(filtro(o, 'high', corte * .93, 2), 'bandpass', [corte, 16000])
    o = o / forca(filtro(o, 'bandpass', [200, 16000])) * .075 * 10 ** (3.5 / 20)
    with tempfile.TemporaryDirectory() as d:
        a, b = os.path.join(d, 'a.wav'), os.path.join(d, 'b.wav')
        sf.write(a, o, SR, subtype='FLOAT')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', a, '-af',
                        'acompressor=threshold=-16dB:ratio=2.6:attack=12:release=140:makeup=1.5,'
                        'alimiter=limit=0.84:attack=6:release=120:level=disabled', '-c:a', 'pcm_f32le', b], check=True)
        y = sf.read(b)[0]
    y = np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]
    c = correlate(y, x, 'full', method='fft')
    n = len(x) - 1
    atraso = int(np.argmax(c[n - 2400:n + 2401])) - 2400      # sem alinhar, a soma vira eco
    return np.roll(y, -atraso)


def por(x, quanto=.3):
    import numpy as np
    corte = float(np.clip(tom(x), 80, 108))                   # o corte acompanha o tom da fala
    y = antiga(x, corte)
    meio = [200, 8000]
    y *= forca(filtro(x, 'bandpass', meio)) / forca(filtro(y, 'bandpass', meio))
    o = (1 - quanto) * x + quanto * y
    o *= 10 ** ((volume(x) - volume(o)) / 20)                 # sai no volume em que entrou
    return o * min(1, .89 / np.abs(o).max())


def testar():
    import numpy as np
    t = np.arange(3 * SR) / SR
    fala = np.clip(np.sin(2 * np.pi * .8 * t) * 4, 0, 1)
    x = sum(np.sin(2 * np.pi * 95 * k * t) / k ** 1.2 for k in range(1, 40)) * .08 * fala
    o = por(x)
    grave = lambda z: 20 * np.log10(np.std(filtro(z, 'bandpass', [80, 110])))
    assert len(o) == len(x), 'a duração mudou'
    assert abs(volume(o) - volume(x)) < .3, 'o volume mudou'
    assert np.corrcoef(o, x)[0, 1] > .97, 'não é mais a mesma voz, ou ficou desalinhada'
    assert -4 < grave(o) - grave(x) < -.2, f'grave {grave(o) - grave(x):.1f} dB'
    assert np.abs(por(x, 0) - x).max() < .01, 'com zero de sombra devia sair igual'
    print('sombra.py: 5 de 5 conferências passaram')


if __name__ == '__main__':
    a = sys.argv[1:]
    if a == ['--testar']:
        testar()
    elif len(a) in (2, 3):
        import soundfile as sf
        q = float(a[2]) if len(a) == 3 else .3
        if not 0 <= q <= .5:
            raise SystemExit('RECUSADO: a sombra vai de 0 a 0.5 (a aprovada é 0.3)')
        sf.write(a[1], por(ler(a[0]), q), SR, subtype='PCM_24')
        print(a[1], f'sombra de {q:.0%}, uma vez só: não ponha de novo na mixagem')
    else:
        raise SystemExit(__doc__)
