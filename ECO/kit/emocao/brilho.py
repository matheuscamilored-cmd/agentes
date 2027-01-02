#!/usr/bin/env python3
"""brilho.py ENTRADA.wav SAIDA.wav   |   brilho.py --testar

O acabamento do sussurro aprovado de ouvido em 02/01/2027 (ECO 9.2.4): o ar de quem fala com a boca perto do microfone.
Só equalização e nível (-26,5 LUFS). Não limpa nada: no sussurro o ar é a voz. Pede numpy, soundfile e o ffmpeg.
"""
import os, re, subprocess, sys, tempfile

FILTRO = 'highpass=f=140,equalizer=f=900:t=q:w=1.0:g=-3,highshelf=f=3000:g=6,highshelf=f=6500:g=4'


def lufs(caminho):
    r = subprocess.run(['ffmpeg', '-hide_banner', '-nostats', '-stream_loop', '3', '-i', caminho, '-af', 'ebur128',
                        '-f', 'null', '-'], capture_output=True, text=True).stderr     # repete: fala curta não dá medida
    return float(re.findall(r'I:\s+(-?[\d.]+) LUFS', r)[-1])


def brilho(entrada, saida, alvo=-26.5):
    import numpy as np
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        b = os.path.join(d, 'b.wav')
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', entrada, '-af', FILTRO, '-ar', '48000', '-ac', '1',
                        '-c:a', 'pcm_f32le', b], check=True)
        x, sr = sf.read(b)
        g = min(10 ** ((alvo - lufs(b)) / 20), .89 / max(1e-9, np.abs(x).max()))
        sf.write(saida, (x * g).astype('float32'), sr, subtype='PCM_24')


def testar():
    import numpy as np
    import soundfile as sf
    with tempfile.TemporaryDirectory() as d:
        e, s = os.path.join(d, 'e.wav'), os.path.join(d, 's.wav')
        sf.write(e, np.random.default_rng(1).normal(0, .02, 96000), 48000)
        brilho(e, s)
        assert abs(lufs(s) + 26.5) < .6, lufs(s)
        x, y = sf.read(e)[0], sf.read(s)[0]
        q = lambda z: (lambda f: f[8000:16000].mean() / f[700:1500].mean())(np.abs(np.fft.rfft(z[:48000])))
        assert q(y) > q(x) * 2, 'o agudo devia subir'
    print('brilho.py: 2 de 2 conferências passaram')


if __name__ == '__main__':
    if sys.argv[1:] == ['--testar']:
        testar()
    elif len(sys.argv) == 3:
        brilho(sys.argv[1], sys.argv[2])
    else:
        raise SystemExit(__doc__)
