#!/usr/bin/env python3
"""HERGÉ · voz_kokoro.py — narração grátis de aprovação com a Kokoro 82M (modelo neural local, sem conta e sem crédito).

Grava, na pasta de saída: voz.wav (24 kHz), falas.json (o tempo exato de cada fala e o de cada palavra) e
visemas.json (a boca de cada quadro, pelo voz.py boca). Uma fala por linha do roteiro (o mesmo formato do voz.py:
`# vozes: narrador=pm_alex, vó=pf_dora`, falas "quem: texto" e [pausa 0.5]).

Uso:
  python3 HERGE/kit/voz_kokoro.py roteiro.txt [--saida .] [--modelos ~/.cache/kokoro] [--vel pm_alex=0.92,pf_dora=0.88]
  python3 HERGE/kit/voz_kokoro.py --testar

Instalar uma vez (17/12/2026, funciona na nuvem do Claude Code, onde o edge-tts não conecta: o proxy não aceita WebSocket):
  pip install kokoro-onnx soundfile
  baixar kokoro-v1.0.int8.onnx e voices-v1.0.bin das releases do kokoro-onnx no GitHub (model-files-v1.0)
  para a pasta de --modelos (padrão: $KOKORO_DIR ou ~/.cache/kokoro).
Vozes em português do Brasil: pf_dora (feminina), pm_alex e pm_santa (masculinas). Velocidade padrão 0,92.
As palavras dentro de uma fala seguem as pausas internas quando batem com a pontuação; senão, as sílabas.
"""
import json, os, re, sys

AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, AQUI)
SR = 24000
GAP = 0.22          # silêncio entre falas
VEL_PADRAO = {"pm_alex": 0.92, "pm_santa": 0.92, "pf_dora": 0.88}


def aparar(x, np):
    env = np.abs(x); idx = np.where(env > 0.012)[0]
    return x[max(0, idx[0] - 240): idx[-1] + 480] if len(idx) else x


def trechos(x, np, minpausa=0.14):
    """Trechos falados (início, fim em s) separados por pausa de pelo menos minpausa."""
    hop = SR // 100; n = len(x) // hop
    if n == 0:
        return []
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2)) for i in range(n)])
    ref = np.percentile(rms, 95); fala = rms > 0.06 * ref
    segs, i = [], 0
    while i < n:
        if fala[i]:
            j = i
            while j < n and (fala[j] or np.any(fala[j:j + int(minpausa * 100)])):
                j += 1
            segs.append((i / 100, j / 100)); i = j
        else:
            i += 1
    return segs


def palavras_da_fala(texto, segs, dur, t0, silabas):
    palavras = re.findall(r"[\wÀ-ÿ'-]+[.,!?…;:]*", texto)
    pedacos, cur = [], []
    for p in palavras:
        cur.append(p)
        if re.search(r"[.?!…:]$", p):
            pedacos.append(cur); cur = []
    if cur:
        pedacos.append(cur)
    if len(segs) != len(pedacos):
        segs = [(segs[0][0], segs[-1][1])] if segs else [(0, dur)]; pedacos = [palavras]
    out = []
    for (a, b), ped in zip(segs, pedacos):
        ss = [max(1, silabas(p)) for p in ped]; tt = a
        for p, s in zip(ped, ss):
            d = (b - a) * s / sum(ss)
            out.append({"texto": p, "t": round(t0 + tt, 3), "fim": round(t0 + tt + d, 3)}); tt += d
    return out


def narrar(rot, saida=".", modelos=None, vel=None):
    import numpy as np, soundfile as sf
    import voz as V
    from kokoro_onnx import Kokoro
    modelos = os.path.expanduser(modelos or os.environ.get("KOKORO_DIR", "~/.cache/kokoro"))
    K = Kokoro(os.path.join(modelos, "kokoro-v1.0.int8.onnx"), os.path.join(modelos, "voices-v1.0.bin"))
    vel = dict(VEL_PADRAO, **(vel or {}))
    vozes = V.ler_vozes(rot); falas = V.ler_roteiro(rot)
    audio = [np.zeros(int(SR * 0.15), np.float32)]; t = 0.15; out = []
    for f in falas:
        if "pausa" in f:
            audio.append(np.zeros(int(SR * f["pausa"]), np.float32)); t += f["pausa"]; continue
        vz = vozes.get(f["quem"], "pm_alex")
        x, sr = K.create(f["texto"], voice=vz, speed=vel.get(vz, 0.92), lang="pt-br")
        assert sr == SR, sr
        x = aparar(np.asarray(x, np.float32), np); dur = len(x) / SR
        pal = palavras_da_fala(f["texto"], trechos(x, np), dur, t, V.silabas)
        out.append({"t": round(t, 3), "fim": round(t + dur, 3), "texto": f["texto"], "quem": f["quem"], "palavras": pal})
        audio += [x, np.zeros(int(SR * GAP), np.float32)]; t += dur + GAP
    audio.append(np.zeros(int(SR * 0.3), np.float32)); t += 0.3
    y = np.concatenate(audio); y = y / max(1e-6, float(np.max(np.abs(y)))) * 0.7
    os.makedirs(saida, exist_ok=True)
    wav = os.path.join(saida, "voz.wav")
    sf.write(wav, y, SR)
    V.boca(wav, rot, 30, saida)
    nomes = ", ".join(sorted(set(vozes.values()) or {"pm_alex"}))
    json.dump({"falas": out, "duracao": round(t, 3), "fonte": f"kokoro 82M ({nomes}), grátis e local"},
              open(os.path.join(saida, "falas.json"), "w"), ensure_ascii=False, indent=1)
    return {"voz": wav, "duracao": round(t, 2), "falas": len(out)}


def testar():
    import numpy as np
    falhas = 0
    def ok(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome); falhas += 0 if cond else 1
    # duas frases com uma pausa no meio: cada frase ganha o seu trecho
    x = np.concatenate([np.ones(SR // 2, np.float32) * 0.3 * np.sin(np.arange(SR // 2) / 3),
                        np.zeros(SR // 4, np.float32),
                        np.ones(SR // 2, np.float32) * 0.3 * np.sin(np.arange(SR // 2) / 3)])
    segs = trechos(x, np)
    ok("acha 2 trechos separados por 0,25 s", len(segs) == 2)
    pal = palavras_da_fala("Você vira. A TV aparece.", segs, len(x) / SR, 10.0, lambda p: len(re.findall(r"[aeiouáéíóúâêôãõ]", p.lower())))
    ok("5 palavras com tempo", len(pal) == 5)
    ok("a 2ª frase começa no 2º trecho", abs(pal[2]["t"] - (10.0 + segs[1][0])) < 0.02)
    ok("palavras em ordem e sem buraco dentro do trecho", all(pal[i]["fim"] <= pal[i + 1]["t"] + 1e-6 for i in range(4)))
    pal2 = palavras_da_fala("Uma frase só, sem pausa", [(0.0, 1.0), (1.2, 2.0)], 2.0, 0.0, lambda p: 1)
    ok("trechos que não batem com a pontuação: a fala inteira por sílabas", len(pal2) == 5 and pal2[0]["t"] == 0.0 and pal2[-1]["fim"] == 2.0)
    print(f"{falhas} falha(s)")
    return falhas


def main():
    a = sys.argv[1:]
    if "--testar" in a:
        sys.exit(1 if testar() else 0)
    if not a or a[0].startswith("--"):
        print(__doc__); sys.exit(1)
    opc = {a[i][2:]: a[i + 1] for i in range(1, len(a) - 1) if a[i].startswith("--")}
    vel = {k: float(v) for k, v in (p.split("=") for p in opc["vel"].split(","))} if "vel" in opc else None
    print(json.dumps(narrar(a[0], opc.get("saida", "."), opc.get("modelos"), vel), ensure_ascii=False))


if __name__ == "__main__":
    main()
