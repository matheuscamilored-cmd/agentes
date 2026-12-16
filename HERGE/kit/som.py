#!/usr/bin/env python3
"""HERGÉ · som.py — sonoplastia do vídeo flat: efeitos sintetizados, trilha da série e mixagem.

  python3 HERGE/kit/som.py efeitos [--saida pasta]                      grava a biblioteca de efeitos (wav)
  python3 HERGE/kit/som.py trilha --clima curioso --duracao 32 [--bpm 104] [--tom 0] [--pausas 12.4-13.0]
                                  [--final 1] [--saida trilha.wav]
  python3 HERGE/kit/som.py mixar --eventos ev.json [--voz voz.wav] [--trilha trilha.wav] [--duracao 32]
                                  [--lufs -14] [--trilha-db -18] [--pato-db -9] [--efeitos-db -8] [--saida mix.wav]
  python3 HERGE/kit/som.py medir mix.wav                                 LUFS integrado e pico verdadeiro
  python3 HERGE/kit/som.py --testar

Tudo é sintetizado aqui (sem banco de sons, sem licença de terceiros, sem rede): cada efeito sai igual toda
vez. Regras da casa que o código cumpre: um som para cada ação visível (os eventos vêm do filmar.mjs),
nunca mais de 3 efeitos ao mesmo tempo, a trilha abaixa sozinha quando a voz fala (pato), silêncio
antes da virada quando o roteiro pede (--pausas), e o vídeo sai em -14 LUFS com pico até -1 dBTP.
"""
import json, math, os, shutil, subprocess, sys, tempfile, wave
import numpy as np

VERSAO = "HERGÉ som.py 1.0 (15/12/2026)"
SR = 48000


def t_(d):
    return np.arange(int(SR * d)) / SR


def env(d, ataque=0.003, queda=0.2):
    t = t_(d)
    e = np.exp(-t / max(1e-4, queda))
    a = np.clip(t / max(1e-4, ataque), 0, 1)
    return e * a


def seno_varredura(f0, f1, d, curva=1.0):
    t = t_(d)
    p = (t / d) ** curva
    f = f0 * (f1 / f0) ** p if f0 > 0 and f1 > 0 else f0 + (f1 - f0) * p
    fase = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(fase)


def ruido(d, semente=1):
    return np.random.default_rng(semente).uniform(-1, 1, int(SR * d))


def passa_baixa(x, corte):
    """Filtro de um polo (corte pode variar no tempo: array do tamanho de x)."""
    corte = np.broadcast_to(np.asarray(corte, dtype=float), x.shape)
    a = 1 - np.exp(-2 * np.pi * corte / SR)
    y = np.empty_like(x); s = 0.0
    for i in range(len(x)):
        s += a[i] * (x[i] - s); y[i] = s
    return y


def passa_alta(x, corte):
    return x - passa_baixa(x, corte)


def banda(x, centro, largura=0.6):
    return passa_alta(passa_baixa(x, np.asarray(centro) * (1 + largura)), np.asarray(centro) * (1 - largura / 2))


def norm(x, pico_db=-6.0):
    m = np.max(np.abs(x)) or 1
    return x / m * 10 ** (pico_db / 20)


def fade(x, ent=0.002, sai=0.01):
    n1, n2 = int(SR * ent), int(SR * sai)
    if n1: x[:n1] *= np.linspace(0, 1, n1)
    if n2: x[-n2:] *= np.linspace(1, 0, n2)
    return x


# ---------------- biblioteca de efeitos ----------------
def _whoosh(d, f0, f1, semente):
    n = ruido(d, semente)
    c = np.geomspace(f0, f1, len(n))
    y = banda(n, c, 0.9)
    e = np.sin(np.linspace(0, np.pi, len(n))) ** 1.6
    return y * e


def efeito(nome):
    if nome == "pop":
        x = seno_varredura(950, 330, 0.09, 0.6) * env(0.09, 0.001, 0.035)
        x += 0.15 * passa_alta(ruido(0.09, 3), 2000) * env(0.09, 0.0005, 0.006)
    elif nome == "pop2":
        x = seno_varredura(600, 1100, 0.08, 0.7) * env(0.08, 0.001, 0.03)
    elif nome == "chicote":
        x = _whoosh(0.32, 300, 3500, 5)
    elif nome == "deslizar":
        x = 0.7 * _whoosh(0.25, 500, 2200, 6)
    elif nome == "iris":
        x = _whoosh(0.35, 2600, 400, 7)
    elif nome == "risco":
        n = ruido(0.4, 8); mod = 0.5 + 0.5 * np.sin(2 * np.pi * 18 * t_(0.4))
        x = banda(n, 3000, 0.8) * mod * env(0.4, 0.01, 0.3)
    elif nome == "carimbo":
        x = seno_varredura(140, 55, 0.25, 0.5) * env(0.25, 0.001, 0.09)
        x += 0.5 * passa_baixa(ruido(0.25, 9), 1800) * env(0.25, 0.0005, 0.03)
    elif nome == "impacto":
        x = seno_varredura(95, 38, 0.6, 0.5) * env(0.6, 0.001, 0.22)
        x += 0.35 * passa_baixa(ruido(0.6, 10), 900) * env(0.6, 0.001, 0.08)
    elif nome == "pulo":
        t = t_(0.28); f = 280 + 700 * (t / 0.28) ** 0.7 + 25 * np.sin(2 * np.pi * 30 * t)
        x = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(0.28, 0.004, 0.15)
    elif nome == "susto":
        t = t_(0.35)
        x = (np.tanh(3 * np.sin(2 * np.pi * 740 * t)) + 0.7 * np.tanh(3 * np.sin(2 * np.pi * 1110 * t))) * env(0.35, 0.002, 0.12)
        x = passa_baixa(x, 5000)
    elif nome == "passo":
        x = passa_baixa(ruido(0.07, 11), 500) * env(0.07, 0.001, 0.02)
    elif nome == "corte":
        x = 0.4 * _whoosh(0.12, 1500, 4000, 12)
    elif nome == "ding":
        t = t_(1.3); x = (np.sin(2 * np.pi * 1318.5 * t) + 0.3 * np.sin(2 * np.pi * 2637 * t) + 0.1 * np.sin(2 * np.pi * 3955 * t)) * env(1.3, 0.002, 0.45)
    elif nome == "plim":
        x = np.zeros(int(SR * 0.7))
        for i, f in enumerate([1046.5, 1318.5, 1568.0, 2093.0]):
            s = np.sin(2 * np.pi * f * t_(0.4)) * env(0.4, 0.002, 0.12); a = int(SR * 0.06 * i); x[a:a + len(s)] += s
    elif nome == "queda":
        x = seno_varredura(1400, 280, 0.7, 1.4) * env(0.7, 0.02, 0.5)
    elif nome == "mergulho":
        x = 0.5 * _whoosh(0.6, 200, 1200, 13)
        rng = np.random.default_rng(14)
        for _ in range(9):
            a = int(rng.uniform(0.05, 0.5) * SR); f = rng.uniform(500, 1300)
            b = seno_varredura(f, f * 1.8, 0.06) * env(0.06, 0.001, 0.025); x[a:a + len(b)] += 0.6 * b
    elif nome == "glup":
        x = np.zeros(int(SR * 0.4))
        for a, f0, f1 in [(0.0, 260, 140), (0.16, 200, 110)]:
            s = seno_varredura(f0, f1, 0.13, 0.8) * env(0.13, 0.004, 0.05); i = int(SR * a); x[i:i + len(s)] += s
    elif nome == "ronco":
        t = t_(0.9); f = 75 + 15 * np.sin(2 * np.pi * 1.3 * t)
        serra = (np.cumsum(f) / SR) % 1 * 2 - 1
        x = passa_baixa(serra, 400) * (0.6 + 0.4 * np.sin(2 * np.pi * 9 * t)) * env(0.9, 0.05, 0.5)
    elif nome == "acerto":
        x = np.zeros(int(SR * 0.6))
        for i, f in enumerate([880, 1318.5]):
            s = np.sin(2 * np.pi * f * t_(0.4)) * env(0.4, 0.002, 0.14); a = int(SR * 0.11 * i); x[a:a + len(s)] += s
    elif nome == "erro":
        x = np.zeros(int(SR * 0.6))
        for i, f in enumerate([220, 185]):
            t = t_(0.25); s = np.tanh(2 * np.sin(2 * np.pi * f * t)) * env(0.25, 0.003, 0.12); a = int(SR * 0.16 * i); x[a:a + len(s)] += s
        x = passa_baixa(x, 2500)
    elif nome == "subida":
        d = 1.5; x = (0.6 * banda(ruido(d, 15), np.geomspace(300, 4000, int(SR * d)), 0.7) + 0.4 * seno_varredura(200, 1200, d, 1.5)) * np.linspace(0, 1, int(SR * d)) ** 2
    elif nome == "tique":
        x = passa_alta(ruido(0.03, 16), 3000) * env(0.03, 0.0003, 0.004)
    elif nome == "mastigar":
        x = np.zeros(int(SR * 0.5))
        for i in range(3):
            s = passa_baixa(ruido(0.08, 20 + i), 900) * env(0.08, 0.003, 0.03); a = int(SR * 0.15 * i); x[a:a + len(s)] += s
    elif nome == "bolha":
        x = seno_varredura(400, 1500, 0.12, 0.5) * env(0.12, 0.002, 0.05)
    elif nome == "zum":
        t = t_(0.6); x = passa_baixa(np.sign(np.sin(2 * np.pi * 110 * t)), 900) * env(0.6, 0.02, 0.3)
    else:
        raise KeyError(nome)
    return norm(fade(x.astype(np.float64)), -6.0)


EFEITOS = ["pop", "pop2", "chicote", "deslizar", "iris", "risco", "carimbo", "impacto", "pulo", "susto", "passo", "corte", "ding", "plim", "queda", "mergulho", "glup", "ronco", "acerto", "erro", "subida", "tique", "mastigar", "bolha", "zum"]


# ---------------- trilha ----------------
CLIMAS = {
    # escala (semitons a partir do tom), acordes (graus), instrumento, bpm padrão, percussão
    "curioso": {"escala": [0, 2, 4, 7, 9], "acordes": [0, 7, 9, 5], "menor": [False, False, True, False], "inst": "marimba", "bpm": 104, "perc": "leve"},
    "fofo": {"escala": [0, 2, 4, 7, 9], "acordes": [0, 5, 7, 0], "menor": [False, False, False, False], "inst": "glock", "bpm": 92, "perc": "nenhuma"},
    "tenso": {"escala": [0, 3, 5, 7, 10], "acordes": [0, 8, 3, 10], "menor": [True, False, False, False], "inst": "pulso", "bpm": 96, "perc": "relogio"},
    "animado": {"escala": [0, 2, 4, 7, 9], "acordes": [0, 9, 5, 7], "menor": [False, True, False, False], "inst": "marimba", "bpm": 118, "perc": "cheia"},
}


def nota(freq, d, inst):
    t = t_(d)
    if inst == "marimba":
        return (np.sin(2 * np.pi * freq * t) + 0.25 * np.sin(2 * np.pi * freq * 3.93 * t) * np.exp(-t / 0.05)) * env(d, 0.002, 0.28)
    if inst == "glock":
        return (np.sin(2 * np.pi * freq * 2 * t) + 0.3 * np.sin(2 * np.pi * freq * 2 * 2.76 * t) * np.exp(-t / 0.1)) * env(d, 0.001, 0.5)
    if inst == "pulso":
        return passa_baixa(np.sign(np.sin(2 * np.pi * freq * t)), 700) * env(d, 0.005, 0.12)
    if inst == "baixo":
        return (np.sin(2 * np.pi * freq * t) + 0.2 * np.sin(4 * np.pi * freq * t)) * env(d, 0.01, d * 0.6)
    if inst == "pad":
        a = np.clip(t / 0.4, 0, 1) * np.clip((d - t) / 0.4, 0, 1)
        return (np.sin(2 * np.pi * freq * t) + 0.3 * np.sin(2 * np.pi * freq * 1.003 * t)) * a
    raise KeyError(inst)


def trilha(clima="curioso", duracao=30.0, bpm=None, tom=0, pausas=(), final=True, semente=1):
    C = CLIMAS[clima]
    bpm = bpm or C["bpm"]
    seg_bt = 60.0 / bpm
    n = int(SR * (duracao + 2))
    mel, bai, pad, per = np.zeros(n), np.zeros(n), np.zeros(n), np.zeros(n)
    base = 261.63 * 2 ** (tom / 12)  # dó 4
    rng = np.random.default_rng(semente)
    compasso = 4 * seg_bt
    ncomp = int(math.ceil(duracao / compasso)) + 1
    padrao = [0, 2, 4, 2, 1, 3, 4, 2]  # arpejo nas colcheias, sobre as notas do acorde
    for c in range(ncomp):
        grau = C["acordes"][c % 4]; menor = C["menor"][c % 4]
        acorde = [grau, grau + (3 if menor else 4), grau + 7, grau + 12, grau + (15 if menor else 16)]
        t0 = c * compasso
        # baixo: tônica nas batidas 1 e 3
        for b in (0, 2):
            i = int((t0 + b * seg_bt) * SR); s = nota(base / 4 * 2 ** (grau / 12), seg_bt * 1.8, "baixo"); bai[i:i + len(s)] += s[: max(0, min(len(s), n - i))]
        # acorde de fundo
        for a in acorde[:3]:
            i = int(t0 * SR); s = nota(base / 2 * 2 ** (a / 12), compasso, "pad"); pad[i:i + len(s)] += s[: max(0, min(len(s), n - i))] * 0.25
        # melodia: arpejo com variação leve e com semente (sempre igual)
        if C["inst"] != "pulso":
            for k in range(8):
                if rng.random() < 0.12:
                    continue
                a = acorde[padrao[(k + c) % 8] % len(acorde)]
                i = int((t0 + k * seg_bt / 2) * SR); s = nota(base * 2 ** (a / 12), seg_bt * 1.2, C["inst"]); mel[i:i + len(s)] += s[: max(0, min(len(s), n - i))] * (0.9 if k % 2 == 0 else 0.7)
        else:
            for k in range(16):
                i = int((t0 + k * seg_bt / 4) * SR); s = nota(base / 2 * 2 ** (grau / 12), seg_bt / 4, "pulso"); mel[i:i + len(s)] += s[: max(0, min(len(s), n - i))] * (1.0 if k % 4 == 0 else 0.6)
        # percussão
        for b in range(8):
            tb = t0 + b * seg_bt / 2; i = int(tb * SR)
            if C["perc"] in ("leve", "cheia"):
                hat = passa_alta(ruido(0.04, 100 + b + c * 8), 7000) * env(0.04, 0.0005, 0.012)
                per[i:i + len(hat)] += hat[: max(0, min(len(hat), n - i))] * (0.35 if b % 2 else 0.2)
                if b in (0, 4):
                    k_ = seno_varredura(130, 45, 0.18, 0.4) * env(0.18, 0.001, 0.07); per[i:i + len(k_)] += k_[: max(0, min(len(k_), n - i))] * (0.9 if C["perc"] == "cheia" else 0.6)
                if C["perc"] == "cheia" and b in (2, 6):
                    sn = banda(ruido(0.12, 300 + c), 2000, 1.0) * env(0.12, 0.001, 0.04); per[i:i + len(sn)] += sn[: max(0, min(len(sn), n - i))] * 0.5
            elif C["perc"] == "relogio" and b % 2 == 0:
                tk = passa_alta(ruido(0.02, 200 + b), 4000) * env(0.02, 0.0002, 0.004); per[i:i + len(tk)] += tk[: max(0, min(len(tk), n - i))] * 0.5
    x = 0.55 * mel / max(1e-9, np.max(np.abs(mel))) + 0.5 * bai / max(1e-9, np.max(np.abs(bai))) + 0.25 * pad / max(1e-9, np.max(np.abs(pad))) + 0.35 * per / max(1e-9, np.max(np.abs(per)) or 1)
    x = x[: int(SR * duracao)]
    # pausas pedidas pelo roteiro (silêncio antes da virada), com rampa curta
    for a, b in pausas:
        ia, ib = int(a * SR), int(b * SR)
        r = int(0.06 * SR)
        x[ia:ib] = 0
        if ia - r > 0: x[ia - r:ia] *= np.linspace(1, 0, r)
        if ib + r < len(x): x[ib:ib + r] *= np.linspace(0, 1, r)
    if final:
        r = int(1.2 * SR); x[-r:] *= np.linspace(1, 0, r) ** 2
    return norm(x, -3.0)


# ---------------- mixagem ----------------
def ler_audio(arq):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("não consegui ler " + arq)
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float64) / 32768.0


def gravar(arq, x):
    with wave.open(arq, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes())


def envoltoria(x, ataque=0.03, soltura=0.3):
    # seguidor de envoltória em blocos de 10 ms (rápido e suficiente para o pato)
    bl = SR // 100
    nb = int(math.ceil(len(x) / bl))
    r = np.array([np.sqrt(np.mean(x[i * bl:(i + 1) * bl] ** 2)) if i * bl < len(x) else 0 for i in range(nb)])
    ref = np.percentile(r[r > 0], 90) if np.any(r > 0) else 1
    alvo = np.clip(r / max(1e-9, ref) * 2.5, 0, 1)
    e = np.zeros(nb); s = 0.0
    ka, ks = 1 - math.exp(-0.01 / ataque), 1 - math.exp(-0.01 / soltura)
    for i in range(nb):
        s += (ka if alvo[i] > s else ks) * (alvo[i] - s); e[i] = s
    return np.repeat(e, bl)[: len(x)]


def medir(arq):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", arq, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True)
    txt = r.stderr
    import re
    I = re.findall(r"I:\s+(-?[\d.]+) LUFS", txt)
    TP = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", txt)
    return {"lufs": float(I[-1]) if I else None, "pico_dbtp": float(TP[-1]) if TP else None}


def mixar(eventos, voz=None, trilha_arq=None, duracao=None, lufs=-14.0, trilha_db=-18.0, pato_db=-9.0, efeitos_db=-8.0, saida="mix.wav", max_simultaneos=3):
    ev = json.load(open(eventos)) if isinstance(eventos, str) else eventos
    dur = duracao or ev.get("duracao") or 30
    n = int(SR * dur)
    mix = np.zeros(n)
    rel = {"efeitos": 0, "efeitos_cortados": 0, "por_som": {}}
    v = np.zeros(n)
    if voz:
        vv = ler_audio(voz)[:n]; v[: len(vv)] = vv
        v = v / max(1e-9, np.max(np.abs(v))) * 0.9
    efx = np.zeros(n)
    cache = {}
    ativos = []  # (fim, nome) para limitar sons ao mesmo tempo
    for e in sorted(ev.get("eventos", []), key=lambda z: z["t"]):
        nome = e["som"]
        if nome in ("nenhum", None):
            continue
        if nome not in cache:
            try:
                cache[nome] = efeito(nome)
            except KeyError:
                rel.setdefault("desconhecidos", []).append(nome); continue
        s = cache[nome] * float(e.get("vol", 1.0))
        t0 = max(0.0, float(e["t"]))
        ativos = [a for a in ativos if a[0] > t0]
        if len(ativos) >= max_simultaneos:
            rel["efeitos_cortados"] += 1; continue
        i = int(t0 * SR)
        if i >= n:
            continue
        m = min(len(s), n - i)
        efx[i:i + m] += s[:m]
        ativos.append((t0 + len(s) / SR * 0.5, nome))
        rel["efeitos"] += 1; rel["por_som"][nome] = rel["por_som"].get(nome, 0) + 1
    mus = np.zeros(n)
    if trilha_arq:
        mm = ler_audio(trilha_arq)[:n]; mus[: len(mm)] = mm
        mus = mus / max(1e-9, np.max(np.abs(mus)))
        g = 10 ** (trilha_db / 20)
        if voz:
            e = envoltoria(v)
            pato = 1 - (1 - 10 ** (pato_db / 20)) * e
            mus = mus * g * pato
        else:
            mus = mus * g
    mix = v + efx * 10 ** (efeitos_db / 20) + mus
    tmp = tempfile.mkdtemp(prefix="herge-mix-")
    try:
        bruto = os.path.join(tmp, "bruto.wav"); gravar(bruto, mix / max(1.0, np.max(np.abs(mix))))
        # loudnorm em duas passadas: mede, depois aplica linear (sem bombear)
        r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", bruto, "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True)
        js = r.stderr[r.stderr.rfind("{"): r.stderr.rfind("}") + 1]
        m = json.loads(js)
        filtro = (f"loudnorm=I={lufs}:TP=-1.5:LRA=11:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}"
                  f":measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true,alimiter=limit=0.84:level=false,aresample={SR}")
        r2 = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", bruto, "-af", filtro, "-ar", str(SR), "-ac", "2", saida], capture_output=True, text=True)
        if r2.returncode != 0:
            raise SystemExit("mixagem falhou: " + r2.stderr[:300])
        # acerto fino: o loudnorm linear às vezes para antes do alvo; sobe (ou desce) o que falta sem passar de -1,2 dBTP
        med = medir(saida)
        if med["lufs"] is not None and med["pico_dbtp"] is not None:
            ganho = min(lufs - med["lufs"], -1.2 - med["pico_dbtp"])
            if abs(ganho) > 0.2:
                fino = os.path.join(tmp, "fino.wav"); shutil.copy(saida, fino)
                subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", fino, "-af", f"volume={ganho:.2f}dB,alimiter=limit=0.84:level=false,aresample={SR}", "-ar", str(SR), "-ac", "2", saida], capture_output=True)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    rel.update(medir(saida)); rel["saida"] = saida; rel["duracao"] = dur
    return rel


def testar():
    falhas = 0
    def ok(nome, cond):
        nonlocal falhas
        print(("ok   " if cond else "FALHA ") + nome)
        if not cond:
            falhas += 1
    tmp = tempfile.mkdtemp(prefix="herge-som-teste-")
    try:
        todos = {k: efeito(k) for k in EFEITOS}
        ok(f"{len(EFEITOS)} efeitos sintetizados, todos com pico de -6 dB", all(abs(20 * math.log10(np.max(np.abs(x))) + 6) < 0.2 for x in todos.values()))
        ok("mesmo efeito, mesmo som", np.array_equal(efeito("chicote"), efeito("chicote")))
        tr = trilha("curioso", 8, pausas=[(4.0, 4.6)])
        ok("trilha com silêncio na pausa pedida", np.max(np.abs(tr[int(4.1 * SR):int(4.5 * SR)])) < 1e-6)
        ok("trilha do tamanho pedido", abs(len(tr) / SR - 8) < 0.01)
        gravar(os.path.join(tmp, "tr.wav"), tr)
        voz = np.zeros(SR * 8); voz[SR * 2:SR * 5] = 0.5 * np.sin(2 * np.pi * 200 * np.arange(SR * 3) / SR)
        gravar(os.path.join(tmp, "voz.wav"), voz)
        ev = {"duracao": 8, "eventos": [{"t": 0.5, "som": "pop"}, {"t": 0.5, "som": "pop"}, {"t": 0.5, "som": "pop"}, {"t": 0.5, "som": "pop"}, {"t": 6, "som": "ding"}, {"t": 7, "som": "naoexiste"}]}
        r = mixar(ev, voz=os.path.join(tmp, "voz.wav"), trilha_arq=os.path.join(tmp, "tr.wav"), saida=os.path.join(tmp, "mix.wav"))
        ok("loudness em -14 LUFS (±1)", r["lufs"] is not None and abs(r["lufs"] + 14) <= 1.0)
        ok("pico verdadeiro até -1 dBTP", r["pico_dbtp"] is not None and r["pico_dbtp"] <= -0.9)
        ok("no máximo 3 efeitos ao mesmo tempo", r["efeitos_cortados"] == 1)
        ok("som desconhecido avisado, sem quebrar", r.get("desconhecidos") == ["naoexiste"])
        e = envoltoria(voz)
        ok("pato: trilha abaixa quando a voz fala", e[int(3 * SR)] > 0.8 and e[int(1 * SR)] < 0.05)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{VERSAO}: {falhas} falha(s)")
    sys.exit(1 if falhas else 0)


def main():
    a = sys.argv[1:]
    if "--testar" in a:
        return testar()
    opc, pos, i = {}, [], 0
    while i < len(a):
        if a[i].startswith("--"):
            opc[a[i][2:]] = a[i + 1]; i += 2
        else:
            pos.append(a[i]); i += 1
    cmd = pos[0] if pos else ""
    if cmd == "efeitos":
        pasta = opc.get("saida", "efeitos"); os.makedirs(pasta, exist_ok=True)
        for k in EFEITOS:
            gravar(os.path.join(pasta, k + ".wav"), efeito(k))
        print(json.dumps({"pasta": pasta, "efeitos": EFEITOS}, ensure_ascii=False))
    elif cmd == "trilha":
        pausas = []
        for p in (opc.get("pausas") or "").split(","):
            if "-" in p:
                a_, b_ = p.split("-"); pausas.append((float(a_), float(b_)))
        x = trilha(opc.get("clima", "curioso"), float(opc.get("duracao", 30)), int(opc["bpm"]) if "bpm" in opc else None, int(opc.get("tom", 0)), pausas, opc.get("final", "1") == "1")
        gravar(opc.get("saida", "trilha.wav"), x)
        print(json.dumps({"saida": opc.get("saida", "trilha.wav"), "clima": opc.get("clima", "curioso")}, ensure_ascii=False))
    elif cmd == "mixar":
        r = mixar(opc["eventos"], voz=opc.get("voz"), trilha_arq=opc.get("trilha"), duracao=float(opc["duracao"]) if "duracao" in opc else None,
                  lufs=float(opc.get("lufs", -14)), trilha_db=float(opc.get("trilha-db", -18)), pato_db=float(opc.get("pato-db", -9)),
                  efeitos_db=float(opc.get("efeitos-db", -8)), saida=opc.get("saida", "mix.wav"))
        print(json.dumps(r, ensure_ascii=False, indent=1))
    elif cmd == "medir" and len(pos) > 1:
        print(json.dumps(medir(pos[1])))
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
