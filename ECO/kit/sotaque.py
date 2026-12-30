#!/usr/bin/env python3
"""ECO: sotaque da voz. 100 = português do Brasil, 0 = português de Portugal. Média de janelas de 5 s.
Modelo: lgris/portuguese-accent-classifier (Apache 2.0, 378 MB; config.json, preprocessor_config.json e model.safetensors na pasta
do SOTAQUE_MODELO). Método criado na thread de voz do projeto "Imagens e videos" (30/12/2026). Roda no processador.
Leitura: 80 ou mais passa, 40 a 80 é para ouvir, menos de 40 refaz. Prefira 10 s ou mais. Não mede naturalidade nem sotaque regional.

  python sotaque.py a.wav b.wav            uma linha por arquivo: nota, segundos, arquivo
  python sotaque.py --json tomadas.json    grava 'sotaque' em cada item que tem 'arquivo'
"""
import json, os, sys, warnings
from pathlib import Path
warnings.filterwarnings('ignore'); os.environ.setdefault('TRANSFORMERS_VERBOSITY', 'error')
PASTA = os.environ.get('SOTAQUE_MODELO') or str(Path(__file__).resolve().parents[1] / 'modelos' / 'sotaque')
_M = None


def medir(arquivo):
    global _M
    import librosa, numpy as np, torch
    from transformers import Wav2Vec2ForSequenceClassification
    if _M is None:
        torch.set_num_threads(3); _M = Wav2Vec2ForSequenceClassification.from_pretrained(PASTA).eval()
    x = librosa.load(str(arquivo), sr=16000, mono=True)[0]; j = 80000; ps = []
    for i in range(0, max(1, len(x) - j // 2), j // 2):
        c = x[i:i + j]; c = (c - c.mean()) / (c.std() + 1e-7)
        with torch.inference_mode():
            a = _M(torch.from_numpy(c.copy())[None]).logits[0]
        ps.append(float(torch.sigmoid(a[0] - a[1])))
    return round(100 * sum(ps) / len(ps)), round(len(x) / 16000, 1)


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--json']:
        T = json.loads(Path(a[1]).read_text(encoding='utf-8'))
        for t in T:
            t['sotaque'] = medir(t['arquivo'])[0]
        Path(a[1]).write_text(json.dumps(T, ensure_ascii=False, indent=1), encoding='utf-8')
    elif a:
        for f in a:
            print('%4d  %5.1f s  %s' % (*medir(f), f), flush=True)
    else:
        print(__doc__)
