#!/usr/bin/env python3
"""NYX · esteira: o vídeo dark inteiro com o que a casa já tem, do roteiro ao corte bruto, sem assinatura de fora.
Roda no PC do Matheus ou na nuvem, com Python e ffmpeg. Não usa a internet, não instala nada e não publica nada.

  cenas      roteiro.md → cenas.json com a estimativa de tempo e os avisos (gancho, boas-vindas, cena longa,
             cena sem visual, visual repetido, fato sem fonte)
  narracao   cenas.json → o texto para colar na Voz da casa do Estúdio de Vídeo (um parágrafo por cena)
  tempos     cenas.json + a narração gravada (.wav) → início e fim de cada cena, encaixados nas pausas da voz
  srt        tempos.json → legenda .srt (até 2 linhas de 42 caracteres, aviso acima de 17 caracteres por segundo)
  montar     tempos.json + narração + a pasta da mídia → corte bruto em MP4 (cada cena com a imagem, com movimento
             lento, ou com o clipe, no tempo exato da narração; cena sem mídia fica preta e avisada)
  trechos    tempos.json → o trechos.json e o texto para traduzir, no formato do dublar do MÉLIÈS
  --testar   confere o script (com ffmpeg, também encaixa uma narração e monta um vídeo de teste)

Ideia: a esteira que os cursos montam com assinaturas de fora (DarkScript, Augie, invideo, ClipChamp), refeita com
o que a casa tem: roteiro com fonte (NYX), imagem e vídeo do Estúdio de Vídeo, a Voz da casa (Kokoro, no
navegador), as peças em código do MÉLIÈS (renderizar.mjs) e os cortes e a dublagem do MÉLIÈS (cortar.py).

roteiro.md:
  # Título do vídeo
  ## Cena 1 | gancho
  O texto que a voz fala, como vai ser falado.
  > visual: o que aparece (prompt para o Estúdio, ou o que o MÉLIÈS desenha)
  > midia: cena01.jpg      (opcional; sem ela, o montar procura cena01.* na pasta)
  > fonte: de onde vem o fato (obrigatória quando a cena tem número, ano ou porcentagem)

uso:
  python3 esteira.py cenas roteiro.md [--ppm 150] [--formato 16:9] > cenas.json
  python3 esteira.py narracao cenas.json --saida narracao.txt
  python3 esteira.py tempos cenas.json narracao.wav > tempos.json
  python3 esteira.py srt tempos.json --saida legenda.srt [--max 42]
  python3 esteira.py montar tempos.json narracao.wav --pasta midia/ --saida bruto.mp4 [--formato 16:9] [--sem-movimento] [--mostrar]
  python3 esteira.py trechos tempos.json --idioma en --pasta dublagem/
  python3 esteira.py --testar
"""
import argparse, hashlib, json, os, re, shutil, subprocess, sys, tempfile, unicodedata

FPS = 30
FORMATOS = {"16:9": (1920, 1080), "9:16": (1080, 1920), "1:1": (1080, 1080)}
CPS_MAX = 17
IMAGEM = {".jpg", ".jpeg", ".png", ".webp"}
VIDEO = {".mp4", ".mov", ".webm", ".mkv"}
BOAS_VINDAS = re.compile(r"(?i)\b(ol[aá]|oi|e a[ií])[,!]?\s+(pessoal|galera|gente|amigos)|bem[- ]vind[oa]s?\s+(ao|a|de volta)")
FATO = re.compile(r"\d")


def _sem_acento(s):
    return "".join(c for c in unicodedata.normalize("NFD", s) if unicodedata.category(c) != "Mn").lower()


# ---------------------------------------------------------------- cenas

def ler_roteiro(texto):
    titulo, cenas, atual = "", [], None
    for bruta in texto.splitlines():
        linha = bruta.strip()
        if not linha or linha.startswith("<!--"):
            continue
        if linha.startswith("# ") and not titulo and atual is None:
            titulo = linha[2:].strip()
        elif linha.startswith("## "):
            cab = linha[3:].strip()
            papel = cab.split("|", 1)[1].strip().lower() if "|" in cab else ""
            atual = {"n": len(cenas) + 1, "papel": papel, "fala": [], "visual": "", "midia": "", "fonte": ""}
            cenas.append(atual)
        elif linha.startswith(">") and atual is not None:
            m = re.match(r">\s*([^:]+):\s*(.*)", linha)
            if m:
                chave = _sem_acento(m.group(1).strip())
                if chave in ("visual", "midia", "fonte"):
                    atual[chave] = m.group(2).strip()
        elif atual is not None:
            atual["fala"].append(linha)
    for c in cenas:
        c["texto"] = re.sub(r"\s+", " ", " ".join(c.pop("fala"))).strip()
    return titulo, cenas


def planejar(texto, ppm=150, formato="16:9"):
    titulo, cenas = ler_roteiro(texto)
    if not cenas:
        raise ValueError("roteiro sem cenas: cada cena começa com '## '")
    avisos, vistos = [], {}
    for c in cenas:
        c["palavras"] = len(c["texto"].split())
        c["caracteres"] = len(c["texto"])
        c["segundos_estimados"] = round(c["palavras"] / ppm * 60, 1)
        if not c["texto"]:
            avisos.append(f"cena {c['n']}: sem fala (vídeo da casa é narrado)")
        if not (c["visual"] or c["midia"]):
            avisos.append(f"cena {c['n']}: sem visual nem mídia")
        if c["segundos_estimados"] > 90:
            avisos.append(f"cena {c['n']}: {c['segundos_estimados']:.0f} s sem trocar de cena (algo muda a cada 60 a 90 s)")
        if FATO.search(c["texto"]) and not c["fonte"]:
            avisos.append(f"cena {c['n']}: número, ano ou porcentagem sem fonte")
        chave = re.sub(r"\W+", " ", _sem_acento(c["visual"])).strip()
        if chave:
            vistos.setdefault(chave, []).append(c["n"])
    for chave, ns in vistos.items():
        if len(ns) > 1:
            avisos.append(f"cenas {', '.join(map(str, ns))}: o mesmo visual (cara de produção em massa)")
    g = cenas[0]
    limite_gancho = 3 if formato == "9:16" else 30
    if g["segundos_estimados"] > limite_gancho:
        avisos.append(f"gancho de {g['segundos_estimados']:.0f} s (até {limite_gancho} s no {formato})")
    if BOAS_VINDAS.search(g["texto"]):
        avisos.append("o gancho abre com boas-vindas: comece pela promessa do título")
    total = round(sum(c["segundos_estimados"] for c in cenas), 1)
    info = []
    if formato == "16:9" and total < 480:
        info.append(f"{total / 60:.1f} min: abaixo de 8 min não há anúncio no meio (sem encher linguiça: o assunto manda)")
    if any(re.search(r"\d", c["texto"]) for c in cenas):
        info.append("há número em algarismo: ouça como a voz fala; se errar, escreva por extenso")
    return {"titulo": titulo, "formato": formato, "ppm": ppm, "total_estimado": total, "cenas": cenas,
            "avisos": avisos, "info": info}


# ---------------------------------------------------------------- tempos

def sonda(arquivo):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height",
                        "-of", "json", arquivo], capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"ffprobe não leu {arquivo}")
    return json.loads(r.stdout)


def silencios(audio, ruido=-35, minimo=0.2):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", audio, "-af",
                        f"silencedetect=noise={ruido}dB:d={minimo}", "-f", "null", "-"], capture_output=True, text=True)
    ini = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", r.stderr)]
    fim = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return [(max(0.0, a), b) for a, b in zip(ini, fim)]


def encaixar_cortes(pesos, duracao, pausas):
    """Divide a narração pelas cenas: na proporção do texto de cada uma, e cada divisa vai para a pausa mais perto."""
    total = sum(pesos) or 1
    media = duracao / max(1, len(pesos))
    tol = max(1.5, 0.3 * media)
    meios = [(a + b) / 2 for a, b in pausas if 0 < (a + b) / 2 < duracao]
    cortes, acum, anterior, no_silencio = [], 0, 0.0, 0
    for p in pesos[:-1]:
        acum += p
        alvo = duracao * acum / total
        perto = [m for m in meios if abs(m - alvo) <= tol and m > anterior + 0.5]
        if perto:
            alvo = min(perto, key=lambda m: abs(m - alvo))
            no_silencio += 1
        alvo = max(alvo, anterior + 0.5)
        cortes.append(round(alvo, 3))
        anterior = alvo
    return cortes, no_silencio


def tempos(plano, audio):
    dur = float(sonda(audio)["format"]["duration"])
    cenas = plano["cenas"]
    cortes, ok = encaixar_cortes([max(1, c["caracteres"]) for c in cenas], dur, silencios(audio))
    bordas = [0.0] + cortes + [round(dur, 3)]
    saida = []
    for c, a, b in zip(cenas, bordas, bordas[1:]):
        saida.append({"n": c["n"], "inicio": a, "fim": b, "texto": c["texto"], "visual": c.get("visual", ""),
                      "midia": c.get("midia", "")})
    return {"titulo": plano.get("titulo", ""), "formato": plano.get("formato", "16:9"), "duracao": round(dur, 3),
            "divisas_na_pausa": ok, "divisas": len(cortes), "cenas": saida}


# ---------------------------------------------------------------- srt

def _ts(t):
    ms = int(round(max(0.0, t) * 1000))
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def blocos_legenda(texto, maximo=42):
    """Frases inteiras, cada bloco com até 2 linhas de `maximo` caracteres."""
    frases = [f.strip() for f in re.split(r"(?<=[.!?…])\s+", texto) if f.strip()]
    blocos = []
    for f in frases:
        linhas, atual = [], ""
        for w in f.split():
            if len(atual) + len(w) + (1 if atual else 0) > maximo and atual:
                linhas.append(atual)
                atual = w
            else:
                atual = f"{atual} {w}".strip()
        if atual:
            linhas.append(atual)
        for i in range(0, len(linhas), 2):
            blocos.append("\n".join(linhas[i:i + 2]))
    return blocos


def srt(tp, maximo=42):
    cues, rapidos = [], 0
    for c in tp["cenas"]:
        bl = blocos_legenda(c["texto"], maximo)
        if not bl:
            continue
        peso = [len(b) for b in bl]
        t, vaga = c["inicio"], c["fim"] - c["inicio"]
        for b, p in zip(bl, peso):
            d = vaga * p / sum(peso)
            if d > 0 and len(b.replace("\n", " ")) / d > CPS_MAX:
                rapidos += 1
            cues.append((t, t + d, b))
            t += d
    linhas = []
    for i, (a, b, texto) in enumerate(cues, 1):
        linhas.append(f"{i}\n{_ts(a)} --> {_ts(b - 0.04 if b - a > 0.2 else b)}\n{texto}\n")
    return "\n".join(linhas), len(cues), rapidos


# ---------------------------------------------------------------- montar

def achar_midia(c, pasta):
    nome = c.get("midia") or ""
    if nome:
        if os.path.isabs(nome) or ".." in nome.replace("\\", "/").split("/"):
            raise ValueError(f"cena {c['n']}: mídia fora da pasta ({nome})")
        cam = os.path.join(pasta, nome)
        return cam if os.path.isfile(cam) else None
    for f in sorted(os.listdir(pasta)) if os.path.isdir(pasta) else []:
        base, ext = os.path.splitext(f)
        if base.lower() == f"cena{c['n']:02d}" and ext.lower() in IMAGEM | VIDEO:
            return os.path.join(pasta, f)
    return None


def comando_segmento(midia, quadros, w, h, saida, n, movimento=True):
    dur = f"{quadros / FPS:.3f}"
    fim = ["-frames:v", str(quadros), "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
           "-pix_fmt", "yuv420p", "-r", str(FPS), saida]
    base = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    if midia is None:
        return base + ["-f", "lavfi", "-i", f"color=c=black:s={w}x{h}:r={FPS}", "-t", dur] + fim
    ext = os.path.splitext(midia)[1].lower()
    if ext in IMAGEM:
        if movimento:  # movimento lento: aproxima nas cenas ímpares, afasta nas pares (sem cara de modelo)
            z = f"1+0.08*on/{quadros}" if n % 2 else f"1.08-0.08*on/{quadros}"
            vf = (f"scale={2 * w}:{2 * h}:force_original_aspect_ratio=increase,crop={2 * w}:{2 * h},"
                  f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s={w}x{h}:fps={FPS}")
        else:
            vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}"
        return base + ["-loop", "1", "-framerate", str(FPS), "-t", dur, "-i", midia, "-vf", vf] + fim
    vf = f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},fps={FPS}"
    return base + ["-stream_loop", "-1", "-i", midia, "-t", dur, "-vf", vf] + fim


def sha(arquivo):
    h = hashlib.sha256()
    with open(arquivo, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def montar(tp, audio, pasta, saida, formato=None, movimento=True, mostrar=False):
    w, h = FORMATOS[formato or tp.get("formato", "16:9")]
    pasta = os.path.abspath(pasta)  # o ffmpeg roda numa pasta temporária: caminhos inteiros
    avisos, cenas_rel, cmds = [], [], []
    with tempfile.TemporaryDirectory() as tmp:
        lista = []
        for c in tp["cenas"]:
            midia = achar_midia(c, pasta)
            q = round(c["fim"] * FPS) - round(c["inicio"] * FPS)
            if q < 1:
                avisos.append(f"cena {c['n']}: curta demais, saiu")
                continue
            if midia is None:
                avisos.append(f"cena {c['n']}: sem mídia na pasta (tela preta no bruto)")
            tipo = "preto" if midia is None else ("imagem" if os.path.splitext(midia)[1].lower() in IMAGEM else "clipe")
            seg = os.path.join(tmp, f"s{c['n']:03d}.mp4")
            cmds.append(comando_segmento(midia, q, w, h, seg, c["n"], movimento))
            lista.append(seg)
            cenas_rel.append({"n": c["n"], "tipo": tipo, "midia": os.path.basename(midia) if midia else "",
                              "segundos": round(q / FPS, 3)})
        lst = os.path.join(tmp, "lista.txt")
        open(lst, "w", encoding="utf-8").write("".join(f"file '{os.path.basename(s)}'\n" for s in lista))
        final = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst,
                 "-i", os.path.abspath(audio), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
                 "-b:a", "192k", "-shortest", "-movflags", "+faststart", os.path.abspath(saida)]
        if mostrar:
            for cmd in cmds + [final]:
                print(" ".join(cmd))
            return {"avisos": avisos, "cenas": cenas_rel}
        for cmd in cmds + [final]:
            r = subprocess.run(cmd, capture_output=True, text=True, cwd=tmp)
            if r.returncode:
                sys.exit(f"ffmpeg falhou: {r.stderr.strip()[-400:]}")
    info = sonda(saida)
    vs = next(s for s in info["streams"] if s.get("codec_type") == "video")
    rel = {"saida": os.path.basename(saida), "largura": vs["width"], "altura": vs["height"],
           "duracao": round(float(info["format"]["duration"]), 3), "sha256": sha(saida), "cenas": cenas_rel,
           "avisos": avisos, "o_que_falta": "trilha com licença (MURDOCK), as peças do MÉLIÈS, capa, rótulo de IA e o semáforo"}
    json.dump(rel, open(os.path.splitext(saida)[0] + "_relatorio.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return rel


# ---------------------------------------------------------------- trechos (para o dublar do MÉLIÈS)

def trechos(tp, idioma):
    tr = [{"inicio": c["inicio"], "fim": c["fim"], "audio": f"{idioma}_cena{c['n']:02d}.wav"} for c in tp["cenas"] if c["texto"]]
    texto = "\n\n".join(f"[cena {c['n']:02d} · até {c['fim'] - c['inicio']:.1f} s] {c['texto']}" for c in tp["cenas"] if c["texto"])
    return {"idioma": idioma, "titulo": idioma, "trechos": tr}, texto


# ---------------------------------------------------------------- testes

ROTEIRO_RUIM = """# Teste
## Cena 1 | gancho
Olá pessoal, bem-vindos ao canal! Em 1912 o navio afundou.
> visual: navio no mar à noite
## Cena 2
O capitão recebeu seis avisos.
> visual: Navio no mar, à noite
## Cena 3
""" + " ".join(["palavra"] * 260) + """
> fonte: livro do teste
## Cena 4 | fim
> visual: tela final com o próximo vídeo
"""

ROTEIRO_BOM = """# O navio que ninguém avisou
## Cena 1 | gancho
Seis avisos chegaram, e nenhum foi ouvido.
> visual: rádio antigo piscando
> fonte: inquérito britânico
## Cena 2 | contexto
O telegrafista estava ocupado com mensagens de passageiros ricos.
> visual: sala do telégrafo cheia de papéis
## Cena 3 | fim
No próximo vídeo, o que mudou depois disso.
> visual: mapa do Atlântico com a rota
> midia: mapa.png
"""


def _testar():
    ok = 0

    def conf(cond, nome):
        nonlocal ok
        if not cond:
            raise SystemExit(f"FALHOU: {nome}")
        ok += 1

    ruim = planejar(ROTEIRO_RUIM)
    av = " | ".join(ruim["avisos"])
    conf(len(ruim["cenas"]) == 4 and ruim["titulo"] == "Teste", "lê título e cenas")
    conf("boas-vindas" in av, "gancho com boas-vindas avisa")
    conf("sem fonte" in av and "cena 1" in av, "número sem fonte avisa")
    conf("o mesmo visual" in av, "visual repetido avisa (sem acento e sem pontuação)")
    conf("sem trocar de cena" in av, "cena longa avisa")
    conf("sem fala" in av and "sem visual" in av, "cena sem fala e sem visual avisam")
    bom = planejar(ROTEIRO_BOM)
    conf(not bom["avisos"] and bom["cenas"][2]["midia"] == "mapa.png" and bom["cenas"][0]["papel"] == "gancho",
         "roteiro bom sem aviso; mídia e papel lidos")
    conf(planejar("## A\n" + " ".join(["x"] * 12) + "\n> visual: y", formato="9:16")["avisos"][0].startswith("gancho"),
         "no vertical, gancho até 3 s")
    cortes, n = encaixar_cortes([20, 30, 20], 8.2, [(2.0, 2.6), (5.6, 6.2)])
    conf(n == 2 and abs(cortes[0] - 2.3) < 0.01 and abs(cortes[1] - 5.9) < 0.01, "divisas vão para a pausa mais perto")
    cortes, n = encaixar_cortes([1, 1, 1], 9.0, [])
    conf(n == 0 and cortes == [3.0, 6.0], "sem pausa, divisa na proporção do texto")
    bl = blocos_legenda("Uma frase curta. " + "palavra " * 20 + "fim.", 42)
    conf(bl[0] == "Uma frase curta." and all(len(x) <= 42 for b in bl for x in b.split("\n"))
         and all(b.count("\n") <= 1 for b in bl), "legenda: frase inteira, até 2 linhas de 42")
    conf(_ts(3725.5) == "01:02:05,500", "tempo do srt")
    tp = {"cenas": [{"n": 1, "inicio": 0, "fim": 2, "texto": "Texto curto aqui."},
                    {"n": 2, "inicio": 2, "fim": 3, "texto": "Um texto comprido demais para caber em um segundo de tela."}]}
    corpo, ncues, rap = srt(tp)
    conf(ncues == 2 and rap == 1 and corpo.startswith("1\n00:00:00,000 --> "), "srt com aviso de leitura")
    tj, txt = trechos(tp, "en")
    conf(tj["trechos"][1] == {"inicio": 2, "fim": 3, "audio": "en_cena02.wav"} and "[cena 02 · até 1.0 s]" in txt,
         "trechos no formato do dublar do MÉLIÈS")
    try:
        achar_midia({"n": 1, "midia": "../segredo.png"}, "."); conf(False, "mídia fora da pasta recusada")
    except ValueError:
        ok += 1
    if shutil.which("ffmpeg") and shutil.which("ffprobe"):
        with tempfile.TemporaryDirectory() as tmp:
            run = lambda *a: subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *a], check=True)
            partes = []
            for i, d in enumerate((2.0, 3.0, 2.0)):
                p = os.path.join(tmp, f"v{i}.wav")
                run("-f", "lavfi", "-i", f"sine=frequency={440 + 110 * i}:sample_rate=24000", "-t", str(d), p)
                partes.append(p)
                if i < 2:
                    q = os.path.join(tmp, f"s{i}.wav")
                    run("-f", "lavfi", "-i", "anullsrc=r=24000:cl=mono", "-t", "0.6", q)
                    partes.append(q)
            lst = os.path.join(tmp, "l.txt")
            open(lst, "w").write("".join(f"file '{os.path.basename(p)}'\n" for p in partes))
            narr = os.path.join(tmp, "narracao.wav")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, narr],
                           check=True, cwd=tmp)
            plano = {"titulo": "t", "formato": "16:9", "cenas": [
                {"n": 1, "caracteres": 20, "texto": "Primeira cena.", "midia": ""},
                {"n": 2, "caracteres": 30, "texto": "Segunda cena com mais texto.", "midia": ""},
                {"n": 3, "caracteres": 20, "texto": "Terceira cena.", "midia": ""}]}
            tp = tempos(plano, narr)
            conf(tp["divisas_na_pausa"] == 2 and abs(tp["cenas"][1]["inicio"] - 2.3) < 0.15
                 and abs(tp["cenas"][2]["inicio"] - 5.9) < 0.15, "narração de verdade: divisas nas pausas")
            midia = os.path.join(tmp, "midia")
            os.makedirs(midia)
            run("-f", "lavfi", "-i", "testsrc=size=800x600", "-frames:v", "1", os.path.join(midia, "cena01.png"))
            run("-f", "lavfi", "-i", "testsrc2=size=640x360:rate=30", "-t", "1", "-pix_fmt", "yuv420p",
                os.path.join(midia, "cena02.mp4"))
            out = os.path.join(tmp, "bruto.mp4")
            rel = montar(tp, narr, midia, out)
            conf(rel["largura"] == 1920 and rel["altura"] == 1080 and abs(rel["duracao"] - 8.2) < 0.15,
                 "corte bruto 1920x1080 do tamanho da narração")
            conf([c["tipo"] for c in rel["cenas"]] == ["imagem", "clipe", "preto"] and len(rel["avisos"]) == 1,
                 "imagem, clipe repetido até o fim da cena, e a cena sem mídia avisada")
            conf(os.path.isfile(os.path.join(tmp, "bruto_relatorio.json")), "relatório ao lado do vídeo")
    else:
        print("(sem ffmpeg: o encaixe na narração e a montagem de verdade não foram testados)")
    print(f"esteira.py: {ok} conferências, todas passaram")


# ---------------------------------------------------------------- linha de comando

def main():
    if sys.argv[1:2] == ["--testar"]:
        _testar()
        return
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("cenas"); s.add_argument("roteiro"); s.add_argument("--ppm", type=int, default=150)
    s.add_argument("--formato", choices=sorted(FORMATOS), default="16:9")
    s = sub.add_parser("narracao"); s.add_argument("cenas"); s.add_argument("--saida", required=True)
    s = sub.add_parser("tempos"); s.add_argument("cenas"); s.add_argument("audio")
    s = sub.add_parser("srt"); s.add_argument("tempos"); s.add_argument("--saida", required=True)
    s.add_argument("--max", type=int, default=42)
    s = sub.add_parser("montar"); s.add_argument("tempos"); s.add_argument("audio")
    s.add_argument("--pasta", required=True); s.add_argument("--saida", required=True)
    s.add_argument("--formato", choices=sorted(FORMATOS)); s.add_argument("--sem-movimento", action="store_true")
    s.add_argument("--mostrar", action="store_true")
    s = sub.add_parser("trechos"); s.add_argument("tempos"); s.add_argument("--idioma", required=True)
    s.add_argument("--pasta", required=True)
    a = p.parse_args()
    ler = lambda f: json.load(open(f, encoding="utf-8"))
    if a.cmd == "cenas":
        pl = planejar(open(a.roteiro, encoding="utf-8").read(), a.ppm, a.formato)
        for x in pl["avisos"]:
            print("AVISO:", x, file=sys.stderr)
        for x in pl["info"]:
            print("INFO:", x, file=sys.stderr)
        print(f"{len(pl['cenas'])} cenas, uns {pl['total_estimado'] / 60:.1f} min a {a.ppm} palavras por minuto", file=sys.stderr)
        print(json.dumps(pl, ensure_ascii=False, indent=1))
    elif a.cmd == "narracao":
        pl = ler(a.cenas)
        open(a.saida, "w", encoding="utf-8").write("\n\n".join(c["texto"] for c in pl["cenas"] if c["texto"]) + "\n")
        print(f"{a.saida}: cole na Voz da casa do Estúdio de Vídeo, gere e baixe o WAV (um parágrafo por cena)")
    elif a.cmd == "tempos":
        if not shutil.which("ffmpeg"):
            sys.exit("precisa do ffmpeg")
        tp = tempos(ler(a.cenas), a.audio)
        print(f"{tp['duracao']:.1f} s de narração; {tp['divisas_na_pausa']} de {tp['divisas']} divisas caíram numa pausa "
              "(as outras ficaram na proporção do texto: confira na legenda)", file=sys.stderr)
        print(json.dumps(tp, ensure_ascii=False, indent=1))
    elif a.cmd == "srt":
        corpo, n, rap = srt(ler(a.tempos), a.max)
        open(a.saida, "w", encoding="utf-8").write(corpo)
        print(f"{a.saida}: {n} legendas" + (f"; {rap} acima de {CPS_MAX} caracteres por segundo" if rap else ""))
    elif a.cmd == "montar":
        rel = montar(ler(a.tempos), a.audio, a.pasta, a.saida, a.formato, not a.sem_movimento, a.mostrar)
        for x in rel["avisos"]:
            print("AVISO:", x)
        if not a.mostrar:
            print(f"corte bruto: {rel['saida']} ({rel['largura']}x{rel['altura']}, {rel['duracao']:.1f} s); "
                  f"falta: {rel['o_que_falta']}")
    elif a.cmd == "trechos":
        os.makedirs(a.pasta, exist_ok=True)
        tj, txt = trechos(ler(a.tempos), a.idioma)
        json.dump(tj, open(os.path.join(a.pasta, "trechos.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
        open(os.path.join(a.pasta, f"traduzir_{a.idioma}.txt"), "w", encoding="utf-8").write(txt + "\n")
        print(f"{a.pasta}: traduza cada cena no traduzir_{a.idioma}.txt (sem passar do tempo), grave cada uma com o nome "
              f"do trechos.json e rode o dublar do MÉLIÈS (MELIES/scripts/cortar.py dublar)")


if __name__ == "__main__":
    main()
