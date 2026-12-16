#!/usr/bin/env python3
"""HERGÉ · voz.py — voz-guia de graça, tempo das falas e bocas (visemas) para o motor flat.

  python3 HERGE/kit/voz.py guia roteiro.txt [--voz br4] [--vel 145] [--pausa 0.22] [--saida pasta]
      Voz-guia sintética (espeak-ng + MBROLA, sem custo, sem rede) para cronometrar o animatic.
      Grava voz_guia.wav, falas.json (frases e palavras com tempo) e visemas.json (boca por quadro).
  python3 HERGE/kit/voz.py boca voz.wav roteiro.txt [--fps 30] [--saida pasta]
      Para a voz de verdade (ElevenLabs, gravação): acha as pausas, encaixa as falas do roteiro,
      reparte as palavras pelas sílabas e tira a boca pela energia e pelo brilho do som.
  python3 HERGE/kit/voz.py --testar

Roteiro: uma fala por linha; linha com # é comentário; [pausa 0.6] numa linha sozinha dá silêncio extra.
Diálogo: "# vozes: narrador=br3, duda=br1, bia=br4" no topo e "Duda: texto" na linha (falas.json ganha "quem").
Bocas (padrão das animações 2D): X calada, A m/b/p, B dentes (s, i, t, d...), C e, D a, E o, F u, G f/v.
Instalar no Ubuntu (uma vez): apt-get install espeak-ng mbrola mbrola-br4 (ou br1/br3).
"""
import json, math, os, re, shutil, subprocess, sys, tempfile, wave
import numpy as np

VERSAO = "HERGÉ voz.py 1.0 (15/12/2026)"
SR = 48000

FONEMA_BOCA = {
    "p": "A", "b": "A", "m": "A",
    "f": "G", "v": "G",
    "a": "D", "an": "D", "a~": "D", "6": "C", "6~": "C",
    "e": "C", "ee": "C", "E": "C", "en": "C", "@": "C", "e~": "C",
    "i": "B", "y": "B", "in": "B", "i~": "B", "j": "B",
    "o": "E", "O": "E", "on": "E", "o~": "E", "oo": "E",
    "u": "F", "un": "F", "u~": "F", "w": "F",
    "_": "X",
}
VOGAIS = "aeiouáéíóúâêôãõàüy"


def silabas(palavra):
    p = palavra.lower()
    grupos = re.findall(r"[aeiouáéíóúâêôãõàüy]+", p)
    n = 0
    for g in grupos:
        # ditongos contam 1; hiatos com acento contam 2 (aproximação boa para repartir o tempo)
        n += 1 + sum(1 for c in g[1:] if c in "áéíóú")
    return max(1, n) + (0.5 if re.search(r"\d", p) else 0)


def ler_vozes(arq):
    """Comentário "# vozes: narrador=br3, duda=br1, bia=br4" diz quem fala com qual voz-guia."""
    for ln in open(arq, encoding="utf-8"):
        m = re.match(r"^#\s*vozes\s*:\s*(.+)$", ln.strip(), re.I)
        if m:
            return {k.strip().lower(): v.strip() for k, v in (p.split("=") for p in m.group(1).split(",") if "=" in p)}
    return {}


def ler_roteiro(arq):
    vozes = ler_vozes(arq)
    falas = []
    for ln in open(arq, encoding="utf-8"):
        ln = ln.strip()
        if not ln or ln.startswith("#"):
            continue
        m = re.match(r"^\[pausa\s+([\d.]+)\]$", ln)
        if m:
            falas.append({"pausa": float(m.group(1))})
            continue
        q = re.match(r"^([\wÀ-ÿ]+)\s*:\s*(.+)$", ln)
        if q and q.group(1).lower() in vozes:
            falas.append({"texto": q.group(2).strip(), "quem": q.group(1).lower()})
            continue
        falas.append({"texto": ln, "quem": "narrador"})
    return falas


def ler_wav(arq):
    """Lê qualquer áudio (via ffmpeg) como mono float32 a 48 kHz."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", arq, "-f", "s16le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True)
    if r.returncode != 0:
        raise SystemExit("não consegui ler o áudio: " + r.stderr.decode()[:300])
    return np.frombuffer(r.stdout, dtype=np.int16).astype(np.float32) / 32768.0


def gravar_wav(arq, x):
    x = np.clip(x, -1, 1)
    with wave.open(arq, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def espeak(texto, voz, vel, wav=None, pho=False):
    args = ["espeak-ng", "-v", "mb-" + voz, "-s", str(vel), "-q" if pho else "", "--pho" if pho else ""]
    args = [a for a in args if a]
    if wav:
        args += ["-w", wav]
    args.append(texto)
    r = subprocess.run(args, capture_output=True, text=True)
    if r.returncode != 0:
        raise SystemExit("espeak-ng falhou (instale: apt-get install espeak-ng mbrola mbrola-" + voz + "): " + r.stderr[:200])
    return r.stdout


def ler_pho(txt):
    out = []
    for ln in txt.splitlines():
        partes = ln.split()
        if len(partes) >= 2 and re.match(r"^\d+$", partes[1]):
            out.append((partes[0], int(partes[1]) / 1000.0))
    return out


def fonemas_por_palavra(palavra, voz, vel):
    return len([f for f, d in ler_pho(espeak(palavra, voz, vel, pho=True)) if f != "_"])


def guia(roteiro, voz="br4", vel=145, pausa=0.22, saida=".", fps=30):
    falas = ler_roteiro(roteiro)
    vozes = ler_vozes(roteiro)  # uma voz-guia por personagem; quem não está na lista usa --voz
    os.makedirs(saida, exist_ok=True)
    tmp = tempfile.mkdtemp(prefix="herge-voz-")
    audio = [np.zeros(int(SR * 0.15), np.float32)]
    t = 0.15
    resultado, bocas = [], []  # bocas: lista de (t0, t1, letra)
    try:
        for i, f in enumerate(falas):
            if "pausa" in f:
                audio.append(np.zeros(int(SR * f["pausa"]), np.float32)); t += f["pausa"]; continue
            texto = f["texto"]
            vz = vozes.get(f.get("quem", "narrador"), voz)
            limpo = re.sub(r"\[[^\]]*\]", "", texto).strip()  # tiras [tom] de direção não vão para a voz-guia
            wav = os.path.join(tmp, f"{i}.wav")
            espeak(limpo, vz, vel, wav=wav)
            x = ler_wav(wav)
            # corta o silêncio do começo e do fim da frase
            env = np.abs(x)
            idx = np.where(env > 0.01)[0]
            a, b = (idx[0], idx[-1]) if len(idx) else (0, len(x))
            corte_ini = a / SR
            x = x[a:b + 1]
            dur = len(x) / SR
            pho = ler_pho(espeak(limpo, vz, vel, pho=True))
            total_pho = sum(d for _, d in pho) or dur
            k = dur / max(1e-6, total_pho - (corte_ini if pho and pho[0][0] == "_" else 0))
            # tempos dos fonemas no áudio cortado
            tt, linha = 0.0, []
            pulou_inicio = False
            for fon, d in pho:
                if fon == "_" and not pulou_inicio and not linha:
                    pulou_inicio = True
                    continue
                linha.append((fon, tt, tt + d * k))
                tt += d * k
            # como se anima: as vogais e os lábios (m/b/p, f/v) mandam; as outras consoantes pegam a
            # boca da vogal vizinha (senão a boca fica quase sempre em "dentes" e parece parada)
            letras = [FONEMA_BOCA.get(fon) for fon, _, _ in linha]
            for j, (fon, a0, a1) in enumerate(linha):
                L = letras[j]
                if L is None:
                    viz = [letras[q] for q in (j - 1, j + 1) if 0 <= q < len(letras) and letras[q] not in (None, "X", "A", "G")]
                    L = viz[0] if viz else "B"
                bocas.append((t + a0, t + a1, L))
            # palavras: encaixa a contagem de fonemas de cada palavra na sequência da frase
            palavras = [p for p in re.findall(r"[\wÀ-ÿ'-]+[.,!?…;:]*", limpo)]
            contagens = [max(1, fonemas_por_palavra(re.sub(r"[.,!?…;:]", "", p), vz, vel)) for p in palavras]
            voz_fon = [(a0, a1) for fon, a0, a1 in linha if fon != "_"]
            escala = len(voz_fon) / max(1, sum(contagens))
            pal_out, acum = [], 0.0
            for p, c in zip(palavras, contagens):
                i0 = int(round(acum)); acum += c * escala; i1 = max(i0, int(round(acum)) - 1)
                i0 = min(i0, len(voz_fon) - 1); i1 = min(i1, len(voz_fon) - 1)
                pal_out.append({"texto": p, "t": round(t + voz_fon[i0][0], 3), "fim": round(t + voz_fon[i1][1], 3)})
            resultado.append({"t": round(t, 3), "fim": round(t + dur, 3), "texto": limpo, "quem": f.get("quem", "narrador"), "palavras": pal_out})
            audio.append(x); t += dur
            audio.append(np.zeros(int(SR * pausa), np.float32)); t += pausa
        audio.append(np.zeros(int(SR * 0.3), np.float32)); t += 0.3
        y = np.concatenate(audio)
        y = y / max(1e-6, np.max(np.abs(y))) * 0.7
        gravar_wav(os.path.join(saida, "voz_guia.wav"), y)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    dur_total = len(y) / SR
    vis = visemas_de_intervalos(bocas, dur_total, fps)
    json.dump({"falas": resultado, "duracao": round(dur_total, 3), "fonte": "voz-guia " + voz}, open(os.path.join(saida, "falas.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"fps": fps, "v": vis}, open(os.path.join(saida, "visemas.json"), "w"))
    return {"wav": os.path.join(saida, "voz_guia.wav"), "duracao": round(dur_total, 2), "falas": len(resultado), "palavras": sum(len(f["palavras"]) for f in resultado)}


def visemas_de_intervalos(bocas, dur, fps):
    n = int(math.ceil(dur * fps))
    v = ["X"] * n
    for a0, a1, letra in bocas:
        for i in range(int(a0 * fps), min(n, int(math.ceil(a1 * fps)))):
            v[i] = letra
    return suavizar(v)


def suavizar(v):
    """Nenhuma boca dura menos de 2 quadros (senão a boca treme); fechamento curto vira A."""
    v = list(v)
    for i in range(1, len(v) - 1):
        if v[i] != v[i - 1] and v[i] != v[i + 1]:
            v[i] = v[i - 1]
    return "".join(v)


def boca(wav, roteiro, fps=30, saida="."):
    x = ler_wav(wav)
    dur = len(x) / SR
    hop = SR // fps
    n = int(math.ceil(len(x) / hop))
    rms, zcr, cent = np.zeros(n), np.zeros(n), np.zeros(n)
    janela = np.hanning(hop * 2)
    freqs = np.fft.rfftfreq(hop * 2, 1 / SR)
    for i in range(n):
        seg = x[i * hop:i * hop + hop * 2]
        if len(seg) < hop * 2:
            seg = np.pad(seg, (0, hop * 2 - len(seg)))
        rms[i] = np.sqrt(np.mean(seg ** 2))
        zcr[i] = np.mean(np.abs(np.diff(np.sign(seg)))) / 2
        esp = np.abs(np.fft.rfft(seg * janela))
        cent[i] = np.sum(freqs * esp) / max(1e-9, np.sum(esp))
    ref = np.percentile(rms[rms > 0], 95) if np.any(rms > 0) else 1
    nivel = rms / max(1e-9, ref)
    limiar = 0.08
    fala = nivel > limiar
    # pausas de 0,18 s ou mais separam os trechos de fala
    trechos, i = [], 0
    while i < n:
        if fala[i]:
            j = i
            while j < n and (fala[j] or (j + 1 < n and np.any(fala[j:j + int(0.18 * fps)]))):
                j += 1
            trechos.append((i / fps, j / fps)); i = j
        else:
            i += 1
    # bocas por quadro
    v = []
    for i in range(n):
        if not fala[i]:
            v.append("X"); continue
        if cent[i] > 3800 and zcr[i] > 0.18:
            v.append("B")
        elif nivel[i] > 0.75:
            v.append("D")
        elif nivel[i] > 0.45:
            v.append("C" if cent[i] > 1500 else "E")
        elif nivel[i] > 0.22:
            v.append("E" if cent[i] < 1100 else "B")
        else:
            v.append("F" if cent[i] < 900 else "A")
    # queda brusca de energia no meio da fala = lábios fechando (p, b, m)
    for i in range(1, n - 1):
        if fala[i] and nivel[i] < 0.5 * nivel[i - 1] and nivel[i] < 0.5 * nivel[i + 1]:
            v[i] = "A"
    vis = suavizar(v)
    # encaixa as falas do roteiro nos trechos, pelo peso das sílabas
    falas = [f for f in ler_roteiro(roteiro) if "texto" in f]
    textos = [re.sub(r"\[[^\]]*\]", "", f["texto"]).strip() for f in falas]
    pesos = [sum(silabas(p) for p in t.split()) for t in textos]
    # junta trechos vizinhos até ficarem do tamanho das falas (fala longa pode ter pausa no meio)
    resultado = []
    if trechos:
        total_fala = sum(b - a for a, b in trechos)
        alvo = [p / sum(pesos) * total_fala for p in pesos]
        k = 0
        for fi, (txt, al) in enumerate(zip(textos, alvo)):
            if k >= len(trechos):
                break
            a0 = trechos[k][0]; acum = trechos[k][1] - trechos[k][0]; b0 = trechos[k][1]; k += 1
            restantes = len(textos) - fi - 1
            while k < len(trechos) and len(trechos) - k > restantes and acum < al * 0.8:
                acum += trechos[k][1] - trechos[k][0]; b0 = trechos[k][1]; k += 1
            palavras = re.findall(r"[\wÀ-ÿ'-]+[.,!?…;:]*", txt)
            ps = [silabas(p) for p in palavras]
            tt, pal = a0, []
            for p, s in zip(palavras, ps):
                d = (b0 - a0) * s / sum(ps)
                pal.append({"texto": p, "t": round(tt, 3), "fim": round(tt + d, 3)}); tt += d
            resultado.append({"t": round(a0, 3), "fim": round(b0, 3), "texto": txt, "quem": falas[fi].get("quem", "narrador"), "palavras": pal})
    os.makedirs(saida, exist_ok=True)
    json.dump({"falas": resultado, "duracao": round(dur, 3), "fonte": os.path.basename(wav), "trechos": len(trechos)}, open(os.path.join(saida, "falas.json"), "w"), ensure_ascii=False, indent=1)
    json.dump({"fps": fps, "v": vis}, open(os.path.join(saida, "visemas.json"), "w"))
    return {"duracao": round(dur, 2), "trechos": len(trechos), "falas_encaixadas": len(resultado), "falas_no_roteiro": len(textos)}


def testar():
    falhas = 0
    def ok(nome, cond):
        nonlocal falhas
        print(("ok   " if cond else "FALHA ") + nome)
        if not cond:
            falhas += 1
    tmp = tempfile.mkdtemp(prefix="herge-voz-teste-")
    try:
        rot = os.path.join(tmp, "r.txt")
        open(rot, "w").write("# teste\nSe você engolir um chiclete...\n[pausa 0.4]\nele não fica sete anos na sua barriga.\n")
        ok("sílabas: chiclete = 3, você = 2", silabas("chiclete") == 3 and silabas("você") == 2)
        tem_espeak = shutil.which("espeak-ng") is not None
        if tem_espeak:
            r = guia(rot, saida=tmp)
            f = json.load(open(os.path.join(tmp, "falas.json")))
            v = json.load(open(os.path.join(tmp, "visemas.json")))
            ok("voz-guia gravada com 2 falas", r["falas"] == 2 and os.path.getsize(r["wav"]) > 10000)
            pal = [p for fl in f["falas"] for p in fl["palavras"]]
            ok("palavras em ordem e dentro da fala", all(p["t"] <= p["fim"] for p in pal) and all(pal[i]["t"] <= pal[i + 1]["t"] for i in range(len(pal) - 1)))
            ok("pausa do roteiro respeitada (>= 0,4 s entre as falas)", f["falas"][1]["t"] - f["falas"][0]["fim"] >= 0.4)
            ok("bocas: tem A (m/b/p) e abre (D ou C)", "A" in v["v"] and ("D" in v["v"] or "C" in v["v"]))
            corridas = [len(m.group(0)) for m in re.finditer(r"(.)\1*", v["v"])][1:-1]
            ok("sem boca de 1 quadro só", all(c >= 2 for c in corridas))
            r2 = boca(r["wav"], rot, saida=os.path.join(tmp, "b"))
            ok("boca pela voz pronta acha as 2 falas", r2["falas_encaixadas"] == 2)
        else:
            print("aviso: espeak-ng não instalado; testes da voz-guia pulados")
        # áudio sintético: duas rajadas com pausa
        x = np.concatenate([np.zeros(SR // 5), 0.3 * np.sin(np.arange(SR) * 2 * np.pi * 220 / SR), np.zeros(SR // 2), 0.3 * np.sin(np.arange(SR) * 2 * np.pi * 330 / SR), np.zeros(SR // 5)]).astype(np.float32)
        gravar_wav(os.path.join(tmp, "s.wav"), x)
        open(rot, "w").write("Primeira fala aqui.\nSegunda fala ali.\n")
        r3 = boca(os.path.join(tmp, "s.wav"), rot, saida=os.path.join(tmp, "c"))
        f3 = json.load(open(os.path.join(tmp, "c", "falas.json")))
        ok("pausa de 0,5 s separa 2 trechos", r3["trechos"] == 2)
        ok("segunda fala começa depois da pausa", abs(f3["falas"][1]["t"] - 1.7) < 0.1)
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{VERSAO}: {falhas} falha(s)")
    sys.exit(1 if falhas else 0)


def main():
    a = sys.argv[1:]
    if "--testar" in a:
        return testar()
    opc, pos = {}, []
    i = 0
    while i < len(a):
        if a[i].startswith("--"):
            opc[a[i][2:]] = a[i + 1]; i += 2
        else:
            pos.append(a[i]); i += 1
    if pos and pos[0] == "guia" and len(pos) >= 2:
        print(json.dumps(guia(pos[1], voz=opc.get("voz", "br4"), vel=int(opc.get("vel", 145)), pausa=float(opc.get("pausa", 0.22)), saida=opc.get("saida", "."), fps=int(opc.get("fps", 30))), ensure_ascii=False))
    elif pos and pos[0] == "boca" and len(pos) >= 3:
        print(json.dumps(boca(pos[1], pos[2], fps=int(opc.get("fps", 30)), saida=opc.get("saida", ".")), ensure_ascii=False))
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
