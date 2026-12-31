#!/usr/bin/env python3
"""Kit do TRITÃO (sonoplastia). Só precisa de Python 3.10+, numpy e ffmpeg no PATH.

  buscar "porta rangendo" [--en "..."] [--frase "..."] [--n 12] [--min 0.2] [--max 8] [--ouvir 6]
         [--indice outro.csv] [--sintetico]      acha no catálogo de 19.873 sons CC0; --ouvir baixa e dá nota
  baixar 12345 67890 --pasta sons/              baixa e escreve sons/creditos.json (licença, autor, link, prova)
  trazer arq.wav --pasta sons/ --fonte sonniss --autor "..." --titulo "..." --link "..." --licenca "..."
                                                som de outra biblioteca: passa pela trava de licença
  medir a.wav b.wav                             duração, volume, batida, brilho, chiado, estouro
  ver a.wav saida.png [--regua]                 desenho do som (onda e espectro); --regua põe os segundos embaixo
  pista pista.json                              confere a pista de som antes de mixar
  ouvir pista.json                              nota de máquina de cada som já tratado contra a frase dele
  mixar pista.json saida.(mp4|wav)              monta voz + efeitos + ambiente + trilha, em faixas separadas
  conferir saida.mp4 pista.json                 mede o arquivo final (volume, fala clara, celular, sincronia)
  quadros v.mp4 folha.png --de 9 --ate 10.5     folha com o número de cada quadro, para marcar a ação [--cada 1]
  sincronia saida.mp4 pista.json                cada som contra o quadro marcado na pista ("quadro": 290)
  somar pista.json grupo saida.wav [--aperta 8] junta as camadas do susto num som só, mais cheio e sem passar do teto
  boca boca.json voz.wav [folha.csv]            a boca nasce da voz: põe a voz intacta no quadro e escreve a folha da boca, quadro a quadro
  trocar boca.json nova.wav boca_nova.json      voz nova, mesma frase: acha os sons e as pausas dela pela fala antiga
  creditos pista.json saida.md                  créditos e prova de licença de tudo que foi usado
  --testar                                      testa o kit com sons feitos na hora
"""
import argparse, csv, datetime, gzip, hashlib, json, math, os, re, subprocess, sys, tempfile, time, unicodedata
import urllib.request
from pathlib import Path
import numpy as np

AQUI = Path(__file__).resolve().parent
SR = 48000
HF = "https://huggingface.co/datasets/Fhrozen/FSD50k/resolve/main/clips/{parte}/{id}.wav"

# ---------------------------------------------------------------- arquivos e medidas


def ler(arq, canais=1):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-vn", "-ac", str(canais), "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True)
    if r.returncode:
        raise SystemExit(f"não li {arq}: {r.stderr.decode()[-200:]}")
    x = np.frombuffer(r.stdout, "<f4").astype("f8")
    return x if canais == 1 else x.reshape(-1, canais)


def gravar(x, arq):
    x = np.asarray(x, "f4")
    c = 1 if x.ndim == 1 else x.shape[1]
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", str(c), "-i", "-",
                    "-c:a", "pcm_s24le", str(arq)], input=x.tobytes(), check=True)


def filtro(x, ganho_de_f):
    """Filtro por espectro, sem atraso (não desloca a batida)."""
    n = len(x)
    if n < 2:
        return x
    m = n + min(n, SR // 2)
    f = np.fft.rfftfreq(m, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, m, axis=0) * (ganho_de_f(f) if x.ndim == 1 else ganho_de_f(f)[:, None]), m, axis=0)[:n]


def passa_alta(x, hz, ordem=2):
    return filtro(x, lambda f: 1 / np.sqrt(1 + (hz / np.maximum(f, 1e-3)) ** (2 * ordem)))


def passa_baixa(x, hz, ordem=2):
    return filtro(x, lambda f: 1 / np.sqrt(1 + (f / hz) ** (2 * ordem)))


def _peso_k(f):
    """Curva K da BS.1770: tira o grave fundo e sobe o agudo, como o ouvido."""
    def mod(b, a):
        z = np.exp(-2j * np.pi * f / SR)
        return np.abs((b[0] + b[1] * z + b[2] * z * z) / (1 + a[0] * z + a[1] * z * z))
    return (mod((1.53512485958697, -2.69169618940638, 1.19839281085285), (-1.69065929318241, 0.73248077421585)) *
            mod((1.0, -2.0, 1.0), (-1.99004745483398, 0.99007225036621)))


def curva(x, janela=0.1, passo=0.02):
    """Volume percebido ao longo do tempo (LUFS em janelas curtas) e os tempos."""
    m = x if x.ndim == 1 else x.mean(1)
    y = filtro(m, _peso_k) ** 2
    j, p = int(janela * SR), int(passo * SR)
    c = np.concatenate([[0], np.cumsum(np.concatenate([y, np.zeros(j)]))])
    i = np.arange(0, max(1, len(y)), p)
    return i / SR, -0.691 + 10 * np.log10(np.maximum(1e-12, (c[i + j] - c[i]) / j))


def nivel(x):
    """Volume percebido da parte mais forte (100 ms)."""
    return float(curva(x)[1].max())


def nivel_fala(voz):
    """Volume da fala, ignorando as pausas."""
    v = curva(voz, 0.4, 0.1)[1]
    v = v[v > -70]
    return float(-70 if not len(v) else 10 * np.log10(np.mean(10 ** (v[v > v.max() - 15] / 10))))


def comeco(x):
    """Onde o som começa de verdade (sai do silêncio)."""
    e = np.abs(x)
    j = 96
    e = np.maximum.reduceat(e, np.arange(0, len(e), j))
    return float(np.argmax(e > e.max() * 10 ** (-32 / 20)) * j / SR)


def batida(x):
    """Onde está a pancada: a maior subida de energia em 10 ms."""
    j = SR // 200
    n = len(x) // j
    if n < 4:
        return 0.0
    e = np.sqrt((x[:n * j].reshape(n, j) ** 2).mean(1))
    s = e - np.concatenate([[0, 0], e[:-2]])
    k = int(np.argmax(s >= s.max() * 0.7))
    return max(0, k) * j / SR


def ficha_som(arq):
    x = ler(arq)
    t, v = curva(x)
    esp = np.abs(np.fft.rfft(x * np.hanning(len(x)))) ** 2
    f = np.fft.rfftfreq(len(x), 1 / SR)
    ativo = v[v > v.max() - 40]
    return {"arquivo": str(arq), "seg": round(len(x) / SR, 2), "forte_lufs": round(float(v.max()), 1),
            "pico_db": round(20 * math.log10(max(1e-9, np.abs(x).max())), 1), "comeco": round(comeco(x), 3),
            "batida": round(batida(x), 3), "brilho_hz": int((esp * f).sum() / max(1e-12, esp.sum())),
            "grave_%": int(100 * esp[f < 200].sum() / max(1e-12, esp.sum())),
            "chiado_db": round(float(v.max() - np.percentile(ativo, 5)), 1),
            "estouro": bool((np.abs(x) > 0.997).sum() > 8)}


# ---------------------------------------------------------------- catálogo e busca


def liso(t):
    t = unicodedata.normalize("NFD", t.lower())
    return "".join(c for c in t if not unicodedata.combining(c))


def palavras(t):
    return set(re.findall(r"[a-z0-9]+", liso(t)))


def catalogo(indice=None):
    p = Path(indice) if indice else AQUI.parent / "catalogo" / "fsd50k_cc0.csv.gz"
    if not p.exists():
        p = AQUI.parent / "fsd50k_cc0.csv.gz"           # dentro da skill
    with (gzip.open(p, "rt", encoding="utf-8") if str(p).endswith(".gz") else open(p, encoding="utf-8-sig")) as f:
        linhas = list(csv.DictReader(f))
    if indice:                                            # índice de outra biblioteca (nome, categoria, duração...)
        de = {"nome": "titulo", "arquivo": "caminho", "categoria": "rotulos", "duracao": "seg", "duração": "seg",
              "licença": "licenca", "url": "link"}
        linhas = [{de.get(k.strip().lower(), k.strip().lower()): v for k, v in r.items() if k} for r in linhas]
    return linhas


def glossario():
    for p in (AQUI.parent / "receitas" / "glossario.json", AQUI.parent / "glossario.json"):
        if p.exists():
            return {k: v for k, v in json.loads(p.read_text(encoding="utf-8")).items() if k[0] != "_"}
    return {}


def traduzir(pedido):
    """Pedido em português -> palavras em inglês, rótulos e frase. Vale o verbete com mais palavras em comum."""
    q = palavras(pedido) - {"de", "da", "do", "na", "no", "uma", "um", "com", "a", "o"}
    melhor, nota = None, 0
    for k, v in glossario().items():
        w = palavras(k) - {"de", "da", "do", "na", "no", "com"}
        n = len(q & w) / len(w) + len(q & w) / max(1, len(q))
        if n > nota:
            melhor, nota = k, n
    return (melhor, glossario()[melhor]) if nota >= 1 else (None, None)


def buscar(pedido, en=None, frase=None, n=12, minimo=0.15, maximo=30, indice=None, sintetico=False):
    chave, g = traduzir(pedido)
    if en:
        g = {"en": en, "rot": (g or {}).get("rot", []), "frase": frase or en}
    if not g:
        raise SystemExit(f'"{pedido}" não está no glossário: diga em inglês com --en "palavras" e --frase "a sound of ..."')
    alvo, rot = palavras(g["en"]), set(g["rot"])
    raiz = {w[:5] for w in alvo if len(w) > 5}
    achados = []
    for r in catalogo(indice):
        try:
            seg = float((r.get("seg") or "0").replace(",", "."))
        except ValueError:
            seg = 0
        if (seg and not minimo <= seg <= maximo) or (r.get("sintetico") and not sintetico):
            continue
        t, e, d = palavras(r.get("titulo", "")), palavras(r.get("etiquetas", "")), palavras(r.get("descricao", ""))
        bate = lambda c: len(c & alvo) + 0.6 * len({w for w in c - alvo if w[:5] in raiz})
        p = 3 * len(rot & set(r.get("rotulos", "").split("|"))) + 2.2 * bate(t) + 1.2 * bate(e) + 0.4 * bate(d)
        if p < 2:
            continue
        p += float(r.get("nota") or 0.6)
        achados.append((round(p, 2), r))
    achados.sort(key=lambda a: (-a[0], float(a[1].get("seg") or 9)))
    # um autor costuma gravar o mesmo objeto muitas vezes: no máximo 3 por autor na lista
    vistos, saida = {}, []
    for p, r in achados:
        if vistos.get(r.get("autor"), 0) < 3:
            vistos[r.get("autor")] = vistos.get(r.get("autor"), 0) + 1
            saida.append((p, r))
        if len(saida) == n:
            break
    return g, saida


# ---------------------------------------------------------------- licença, baixar e créditos

PROIBIDO = [(r"\bnc\b|non ?commercial|nao comercial", "não permite ganhar dinheiro"),
            (r"sampling\+?", "Sampling+ não permite propaganda"),
            (r"remarc|bbc sound effects|personal use|uso pessoal|educational|research only", "só uso pessoal ou de estudo"),
            (r"\bnd\b|no ?deriv", "não permite cortar nem tratar o som"),
            (r"\bsa\b|share ?alike", "obriga a liberar o vídeo inteiro na mesma licença"),
            (r"gerado por ia|ai generated|made with ai|text to sound", "regra da casa: som feito por IA não entra")]
FONTES = {"freesound": "CC0 ou CC BY, som por som", "fsd50k": "CC0", "bigsoundbank": "CC0",
          "sonniss": "Sonniss GDC v2.0: comercial, sem crédito; proibido repassar o som solto e treinar IA",
          "pixabay": "Pixabay Content License: comercial, sem crédito; pode dar aviso de Content ID",
          "mixkit": "Mixkit Free License: conferir a do item", "zapsplat": "grátis exige o crédito ZapSplat",
          "youtube": "YouTube Audio Library: segura no YouTube; fora dele, ler a licença da faixa",
          "nasa": "domínio público na maioria; sem sugerir apoio da NASA", "propria": "gravação própria",
          "comprado": "licença paga: guardar o recibo"}
SO_LOCAL = {"sonniss", "pixabay", "mixkit", "zapsplat", "youtube", "comprado"}


def trava(licenca):
    t = liso(licenca).replace("-", " ").replace("_", " ")
    for p, motivo in PROIBIDO:
        if re.search(p, t):
            return motivo
    return None


def _caderneta(pasta):
    p = Path(pasta) / "creditos.json"
    return p, (json.loads(p.read_text(encoding="utf-8")) if p.exists() else {})


def digital(arq):
    """Impressão digital do SOM (as amostras). Continua a mesma quando uma pasta na nuvem põe metadado no arquivo."""
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arq), "-map", "0:a:0", "-c:a", "pcm_s32le", "-f", "hash", "-hash", "sha256", "-"],
                       capture_output=True, text=True).stdout
    return r.strip().rpartition("=")[2].lower()


def mesmo_som(arq, ficha):
    return ficha["sha256"] == hashlib.sha256(Path(arq).read_bytes()).hexdigest() or (ficha.get("digital") or "-") == digital(arq)


def anotar(pasta, nome, dados):
    p, c = _caderneta(pasta)
    dados["sha256"] = hashlib.sha256((Path(pasta) / nome).read_bytes()).hexdigest()
    dados["digital"] = digital(Path(pasta) / nome)
    dados["guardado_em"] = datetime.date.today().isoformat()
    c[nome] = dados
    p.write_text(json.dumps(c, ensure_ascii=False, indent=1), encoding="utf-8")


def baixar(ids, pasta):
    cat = {r["id"]: r for r in catalogo()}
    Path(pasta).mkdir(parents=True, exist_ok=True)
    feitos = []
    for i in map(str, ids):
        if i not in cat:
            raise SystemExit(f"{i} não está no catálogo CC0")
        r, d = cat[i], Path(pasta) / f"{i}.wav"
        if not d.exists():
            for tenta in range(6):
                try:
                    urllib.request.urlretrieve(HF.format(**r), str(d) + ".parte")
                    os.replace(str(d) + ".parte", d)
                    break
                except Exception as e:                    # o site segura quem baixa muito rápido (429)
                    if tenta == 5:
                        raise SystemExit(f"não baixei {i}: {e}")
                    time.sleep(8 * (tenta + 1))
        anotar(pasta, d.name, {"titulo": r["titulo"], "autor": r["autor"], "fonte": "Freesound, pelo FSD50K",
                               "licenca": "CC0 1.0", "link": f"https://freesound.org/s/{i}/", "so_local": False})
        feitos.append(d)
    return feitos


def trazer(a):
    fonte = liso(a.fonte)
    if fonte not in FONTES:
        raise SystemExit("fonte desconhecida: leia a licença e use uma destas: " + ", ".join(FONTES))
    motivo = trava(a.licenca)
    if motivo:
        raise SystemExit(f"PARADO: {a.licenca}: {motivo}")
    if fonte != "propria" and not re.match(r"https?://", a.link or ""):
        raise SystemExit("PARADO: sem o link da página do som não há prova de licença")
    Path(a.pasta).mkdir(parents=True, exist_ok=True)
    nome = re.sub(r"[^a-z0-9]+", "-", liso(Path(a.arquivo).stem)).strip("-") + ".wav"
    gravar(ler(a.arquivo, 2), Path(a.pasta) / nome)
    anotar(a.pasta, nome, {"titulo": a.titulo or Path(a.arquivo).stem, "autor": a.autor, "fonte": a.fonte,
                           "licenca": a.licenca, "link": a.link or "", "so_local": fonte in SO_LOCAL})
    return nome


def creditos(pista, saida=None):
    p = carregar(pista)
    linhas, usados = [], []
    for s in p["sons"]:
        if s["arquivo"] not in usados:
            usados.append(s["arquivo"])
    exige = []
    for a in usados:
        _, c = _caderneta((p["_pasta"] / a).parent)
        d = c.get(Path(a).name, {})
        linhas.append(f"| {Path(a).name} | {d.get('titulo', '?')} | {d.get('autor', '?')} | {d.get('licenca', 'SEM LICENÇA')} | "
                      f"{d.get('link', '')} | {d.get('guardado_em', '')} | {d.get('sha256', '')[:12]} |")
        if re.search(r"cc by|zapsplat", liso(d.get("licenca", "") + d.get("fonte", ""))):
            exige.append(f'"{d.get("titulo")}", de {d.get("autor")} ({d.get("licenca")}), {d.get("link")}')
    t = ["# Créditos e prova de licença dos sons", "",
         "Nenhum destes sons exige crédito no vídeo." if not exige else "Pôr na descrição do vídeo: " + "; ".join(exige) + ".",
         "", "| Arquivo | Título | Autor | Licença | Página | Guardado em | sha256 |", "|---|---|---|---|---|---|---|"] + linhas
    if any("fsd50k" in liso(x) or "freesound.org" in x for x in linhas):
        t += ["", "Sons achados pelo FSD50K (Fonseca, Favory, Pons, Font e Serra, 2020), lista sob CC BY 4.0."]
    if saida:
        Path(saida).write_text("\n".join(t) + "\n", encoding="utf-8")
    return "\n".join(t)


# ---------------------------------------------------------------- tratamento

SALAS = {"seca": None, "quarto": (0.30, 0.10, 6500), "sala": (0.50, 0.13, 6000), "corredor": (0.95, 0.20, 4800),
         "casa vazia": (1.40, 0.24, 4200), "banheiro": (0.80, 0.26, 7500), "porao": (1.10, 0.26, 3000), "fora": (0.12, 0.03, 9000)}


def reverberar(x, sala, longe):
    """Põe o som na sala da cena. Todos os sons da mesma cena usam a mesma sala: é o que cola um no outro."""
    s = SALAS[sala]
    if not s:
        return x
    dur, molhado, agudo = s
    n = int(dur * 1.3 * SR)
    r = np.random.default_rng(7).standard_normal((n, 2)) * (10 ** (-3 * np.arange(n) / SR / dur))[:, None]
    r[:int(0.004 * SR)] = 0
    r = passa_baixa(r, agudo)
    r /= np.sqrt((r ** 2).sum(0))
    m = len(x) + n
    f = np.fft.irfft(np.fft.rfft(x, m, axis=0) * np.fft.rfft(r, m, axis=0), m, axis=0)
    w = molhado * (1 + 2.2 * longe)
    seco = np.concatenate([x, np.zeros((n, 2))])
    return seco * (1 - 0.55 * longe) + f * w


def esticar(x, semitons, velocidade=1.0):
    """Tom como fita: mais grave fica mais lento (é assim que se faz um rangido virar monstro)."""
    r = 2 ** (semitons / 12) * velocidade
    if abs(r - 1) < 1e-4:
        return x
    n = int(len(x) / r)
    y = passa_baixa(x, SR / 2 / r * 0.95, 6) if r > 1 else x
    return np.interp(np.arange(n) * r, np.arange(len(x)), y)


def limpar(x, forca=14):
    """Tira o chiado de gravação baixa. Forte demais deixa o som "embaixo d'água": 10 a 18."""
    y = (x / max(1e-9, np.abs(x).max()) * 0.7).astype("f4")
    r = subprocess.run(["ffmpeg", "-v", "error", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af",
                        f"afftdn=nr={forca}:nf=-45:tn=1", "-f", "f32le", "-"], input=y.tobytes(), capture_output=True, check=True)
    y = np.frombuffer(r.stdout, "<f4").astype("f8")
    return np.pad(y, (0, max(0, len(x) - len(y))))[:len(x)]


def tratar(s, pasta):
    """Devolve (som estéreo pronto, segundos do ponto de sincronia dentro dele)."""
    x = ler(pasta / s["arquivo"])
    if s.get("limpa"):
        x = limpar(x, 14 if s["limpa"] is True else s["limpa"])
    de = s.get("de")
    if de is None:
        de = max(0, comeco(x) - 0.004) if s.get("camada", "efeito") == "efeito" else 0
    ate = s.get("ate") or len(x) / SR
    x = x[int(de * SR):int(ate * SR)].copy()
    if len(x) < 48:
        raise SystemExit(f'{s["arquivo"]}: o trecho pedido está vazio')
    x -= x.mean()
    if s.get("inverter"):
        x = x[::-1].copy()
    x = esticar(x, s.get("tom", 0), s.get("velocidade", 1))
    if s.get("camada") in ("ambiente", "trilha") and s.get("dura"):
        x = emendar(x, s["dura"])
    elif s.get("dura"):
        x = x[:int(s["dura"] * SR)]
    longe = float(s.get("longe", 0))
    if s.get("agudos_de"):
        x = passa_alta(x, s["agudos_de"])
    corte = min(s.get("graves_ate") or 2e4, 2e4 * (1 - longe) ** 2 + 1400 if longe else 2e4)
    if corte < 1.9e4:
        x = passa_baixa(x, corte)
    if s.get("telefone"):
        x = passa_baixa(passa_alta(x, 350, 3), 3300, 3)
        x = np.tanh(3 * x / max(1e-9, np.abs(x).max())) / 3
    n = len(x)
    e, f = min(n, int(s.get("entra", 0.003) * SR)), min(n, int(s.get("sai", min(0.25, 0.3 * n / SR)) * SR))
    if e:
        x[:e] *= np.linspace(0, 1, e) ** 1.5
    if f:
        x[n - f:] *= np.linspace(1, 0, f) ** 1.5
    ponto = {"inicio": 0.0, "batida": batida(x), "fim": n / SR}[s.get("alinhar", "inicio")]
    lado = max(-1, min(1, s.get("lado", 0)))
    y = np.stack([x * math.cos((lado + 1) * math.pi / 4), x * math.sin((lado + 1) * math.pi / 4)], 1) * math.sqrt(2)
    return reverberar(y, s.get("sala", "seca"), longe), ponto


def emendar(x, dura):
    """Repete com emenda cruzada até a duração pedida, sem o ouvido achar o ponto da volta."""
    n, c = int(dura * SR), min(len(x) // 3, SR)
    if len(x) >= n:
        return x[:n].copy()
    r = np.sqrt(np.linspace(0, 1, c))
    y = x.copy()
    while len(y) < n:
        y = np.concatenate([y[:-c], y[-c:] * r[::-1] + x[:c] * r, x[c:]])
    return y[:n]


# ---------------------------------------------------------------- pista de som


def qps(video):
    """Quadros por segundo do vídeo."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=avg_frame_rate", "-of", "csv=p=0", str(video)],
                       capture_output=True, text=True).stdout.strip().strip(",")
    a, _, b = r.partition("/")
    if not a or not float(b or 1) or not float(a):
        raise SystemExit(f"não li os quadros por segundo de {video}")
    return float(a) / float(b or 1)


def carregar(pista):
    if isinstance(pista, dict):
        return pista
    q = Path(pista)
    p = json.loads(q.read_text(encoding="utf-8"))
    p["_pasta"] = q.resolve().parent
    if any("quadro" in s for s in p["sons"] + p.get("falas", [])):
        p.setdefault("qps", qps(p["_pasta"] / p["video"]))
    for s in p["sons"]:
        if "quadro" in s:                                   # o quadro manda; "atraso_ms" só para camada que entra depois
            s["t"] = round(s["quadro"] / p["qps"] + s.get("atraso_ms", 0) / 1000, 4)
        s.setdefault("camada", "efeito")
        if "sala" not in s:
            s["sala"] = next((c["sala"] for c in p.get("cenas", []) if c["de"] <= s["t"] < c["ate"]), "seca")
    return p


def falas_da(p):
    if p.get("falas"):
        return [(f["de"], f["ate"]) for f in p["falas"]]
    if not p.get("voz"):
        return []
    t, v = curva(ler(p["_pasta"] / p["voz"]), 0.1, 0.05)
    on, saida, ini = v > max(-55, v.max() - 28), [], None
    for i, a in enumerate(on):
        if a and ini is None:
            ini = t[i]
        if ini is not None and (not a or i == len(on) - 1):
            if saida and ini - saida[-1][1] < 0.35:
                saida[-1] = (saida[-1][0], t[i])
            else:
                saida.append((ini, t[i]))
            ini = None
    return [f for f in saida if f[1] - f[0] > 0.15]


CELULAR = re.compile(r"(celular|telefone|smartphone|whats)\w*.*\b(acend|toc[ao]|tocando|vibr|lig[ao]|ligando|cham|notific|mensag|receb|brilh|ilumin)|"
                     r"(acend|toc[ao]|tocando|vibr|chega|cham|notific|mensag|receb)\w*.*\b(celular|telefone|smartphone|whats)|notifica[cç][aã]o|"
                     r"mensagem (nova|cheg)|(chega|nova|recebe)\w* (uma |a )?mensagem")
SOM_DE_FONE = re.compile(r"phone|ring|vibrat|notif|messag|sms|text tone|dial")


def conferir_pista(pista):
    p = carregar(pista)
    err, avi, dur, sons = [], [], p["duracao"], p["sons"]
    ped = p.get("pedido", {})
    efe = [s for s in sons if s["camada"] == "efeito"]
    ext = []
    for k, s in enumerate(sons):
        nome = f't={s["t"]:.2f} {Path(s["arquivo"]).name}'
        if not s.get("acao"):
            err.append(f"{nome}: sem a ação que o som acompanha (o que aparece ou acontece?)")
        a = p["_pasta"] / s["arquivo"]
        if not a.exists():
            err.append(f"{nome}: arquivo não existe")
            continue
        d = _caderneta(a.parent)[1].get(a.name)
        if not d:
            err.append(f"{nome}: sem licença anotada em creditos.json")
        elif trava(d["licenca"]):
            err.append(f'{nome}: {d["licenca"]}: {trava(d["licenca"])}')
        elif not mesmo_som(a, d):
            err.append(f"{nome}: o arquivo mudou depois da anotação da licença")
        if not 0 <= s["t"] <= dur:
            err.append(f"{nome}: fora do vídeo")
        y, ponto = tratar(s, p["_pasta"])
        v = curva(y)[1]
        soa = np.nonzero(v > v.max() - 25)[0]
        ext.append((s["t"] - ponto, s["t"] - ponto + (soa[-1] + 5) * 0.02, s))
        if s["camada"] == "efeito" and s.get("nivel", -6) > 6:
            avi.append(f"{nome}: mais de 6 dB acima da fala, só se for o susto principal")
    if any(s["camada"] == "ambiente" for s in sons) and not ped.get("ambiente"):
        err.append("há som de fundo contínuo e o dono não pediu (regra de 16/12/2026)")
    if any(s["camada"] == "trilha" for s in sons) and not ped.get("trilha"):
        err.append("há trilha e o dono não pediu (regra de 16/12/2026)")
    for i, (a, b, s) in enumerate(ext):
        if s["camada"] != "efeito":
            continue
        juntos = {o.get("grupo") or id(o) for x, y, o in ext if o["camada"] == "efeito" and x <= a < y}
        if len(juntos) > 3:
            err.append(f't={s["t"]:.2f}: {len(juntos)} efeitos ao mesmo tempo (máximo 3)')
    grupos = {}
    for s in efe:
        if s.get("grupo"):
            grupos.setdefault(s["grupo"], []).append(s)
    for g, l in grupos.items():
        if len(l) > 4:
            err.append(f"grupo {g}: {len(l)} camadas (máximo 4)")
    unidades = len(grupos) + sum(1 for s in efe if not s.get("grupo"))
    dens = unidades / dur
    if dens > 1.6:
        err.append(f"{dens:.2f} sons por segundo: vira barulho (máximo 1,6)")
    vistos = {}
    for s in efe:
        c = (s["arquivo"], round(s.get("tom", 0), 1), round(s.get("de") or 0, 1), bool(s.get("inverter")))
        if c in vistos and s["t"] - vistos[c] < 20:
            avi.append(f't={s["t"]:.2f}: repete {Path(s["arquivo"]).name} igual ao de t={vistos[c]:.2f} (troque o arquivo, o trecho ou o tom)')
        vistos[c] = s["t"]
    for q in p.get("silencios", []):
        for a, b, s in ext:
            if a < q["ate"] - 0.02 and b > q["de"] + 0.02:
                err.append(f'silêncio de {q["de"]} a {q["ate"]} s invadido por {Path(s["arquivo"]).name}')
        if q["ate"] - q["de"] < 0.25:
            avi.append(f'silêncio de {q["de"]} s tem menos de 0,25 s: ninguém percebe')
    sustos = sorted(s["t"] for s in efe if s.get("papel") == "susto" and s.get("alinhar") != "fim")
    pontos = []
    for t in sustos:
        if not pontos or t - pontos[-1] > 1:
            pontos.append(t)
    for t in pontos:
        if not any(abs(q["ate"] - t) < 0.12 for q in p.get("silencios", [])):
            avi.append(f"susto em {t:.2f} s sem silêncio marcado antes dele")
    for t in pontos:
        z = p.get("suspense") or {}
        if not (z.get("pedaco") and z.get("pergunta")):
            avi.append(f"susto em {t:.2f} s: escreva em \"suspense\" o pedaço que aparece antes e a pergunta que a pessoa faz")
            break
    ar = {}
    for s in efe:
        if re.search(r"respir|f[oô]lego|puxa o ar|arfa|ofeg|suspir|breath|gasp|pant", f'{s.get("acao", "")} {s.get("frase", "")}'.lower()):
            ar.setdefault(s.get("de_quem", "o personagem"), {})[s.get("grupo") or f'{s["t"]}'] = s["t"]
    for quem, u in ar.items():
        if len(u) > 1 and max(u.values()) - min(u.values()) < 60:
            avi.append(f"{quem} respira {len(u)} vezes: uma vez só, com medo, e depois silêncio (regra de 31/12/2026)")
    for s in efe:                                             # o som que a memória reconhece (9.1)
        if CELULAR.search(s.get("acao", "").lower()) and not SOM_DE_FONE.search(s.get("frase", "").lower()):
            avi.append(f't={s["t"]:.2f}: na tela é celular ({s["acao"][:40]}) e o som não é de telefone: use notificação, toque ou vibração, e diga na "frase" (regra de 31/12/2026)')
    if len(pontos) > max(1, dur / 30):
        avi.append(f"{len(pontos)} sustos em {dur:.0f} s: o público acostuma e para de se assustar")
    return {"erros": err, "avisos": avi, "sons": len(sons), "acoes": unidades, "por_segundo": round(dens, 2)}


# ---------------------------------------------------------------- mixagem


def ebur(arq):
    r = subprocess.run(["ffmpeg", "-hide_banner", "-nostats", "-i", str(arq), "-vn", "-af", "ebur128=peak=true", "-f", "null", "-"],
                       capture_output=True, text=True).stderr
    r = r[r.rfind("Summary:"):]
    pega = lambda k: float(re.search(k + r":\s+(-?[\d.]+|-inf)", r).group(1).replace("-inf", "-99"))
    return {"lufs": pega("I"), "faixa": pega("LRA"), "pico": pega("Peak")}


def mixar(pista, saida, alvo=-14.0, teto=-1.5, forcar=False):
    p = carregar(pista)
    c = conferir_pista(p)
    if c["erros"] and not forcar:
        raise SystemExit("PARADO, a pista tem erro:\n- " + "\n- ".join(c["erros"]))
    n = int(round(p["duracao"] * SR))
    faixas = {k: np.zeros((n, 2)) for k in ("voz", "efeito", "ambiente", "trilha")}
    ref = -20.0
    if p.get("voz"):
        v = ler(p["_pasta"] / p["voz"])[:n]
        ref = nivel_fala(v)
        faixas["voz"][:len(v)] = v[:, None]
        v = v * 10 ** ((-20 - ref) / 20)
        faixas["voz"] *= 10 ** ((-20 - ref) / 20)
        ref = -20.0
    pato = np.ones(n)
    for a, b in falas_da(p):
        i, j = int(max(0, a - 0.12) * SR), int(min(p["duracao"], b + 0.25) * SR)
        pato[i:j] = 10 ** (-9 / 20)
    k = int(0.18 * SR)
    cs = np.cumsum(np.concatenate([np.full(k, pato[0]), pato, np.full(k, pato[-1])]))
    pato = (cs[2 * k:] - cs[:-2 * k])[:n] / (2 * k)
    for s in p["sons"]:
        y, ponto = tratar(s, p["_pasta"])
        y = y * 10 ** ((ref + s.get("nivel", {"efeito": -6, "ambiente": -14, "trilha": -10}[s["camada"]]) - nivel(y)) / 20)
        i = int(round((s["t"] - ponto) * SR))
        if i < 0:
            y, i = y[-i:], 0
        y = y[:max(0, n - i)]
        cede = pato[i:i + len(y), None].copy()              # fundo e trilha abaixam 9 dB na fala
        if s["camada"] == "efeito":                         # o efeito bate inteiro e só a cauda cede para a fala
            cede = 1 - (1 - cede) * np.clip((np.arange(len(y)) / SR - ponto - 0.10) / 0.08, 0, 1)[:, None] if s.get("cede", True) else 1
        y = y * cede
        faixas[s["camada"]][i:i + len(y)] += y
    saida = Path(saida)
    d = saida.parent / "faixas"
    d.mkdir(parents=True, exist_ok=True)
    soma = sum(faixas.values())
    with tempfile.TemporaryDirectory() as tmp:
        cru, wav = Path(tmp) / "cru.wav", Path(tmp) / "mix.wav"

        def limitar(g, teto):
            gravar(soma * g * 0.25, cru)
            subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(cru), "-af",
                            f"volume=4.0,aresample=192000,alimiter=limit={10 ** (teto / 20):.4f}:level=false:attack=2:release=80,aresample={SR}",
                            "-c:a", "pcm_s24le", str(wav)], check=True)
        g = 1.0
        for _ in range(4):                                  # ganho único e limitador: não mexe no silêncio
            limitar(g, teto)
            m = ebur(wav)
            if abs(m["lufs"] - alvo) < 0.15:
                break
            g *= 10 ** ((alvo - m["lufs"]) / 20)
        for k2, x in faixas.items():
            if np.abs(x).max() > 0:
                gravar(np.clip(x * g, -1, 1), d / f"{k2}.wav")
        if saida.suffix == ".wav":
            os.replace(wav, saida) if wav.stat().st_dev == saida.parent.stat().st_dev else saida.write_bytes(wav.read_bytes())
        else:
            for _ in range(4):                              # o AAC sobe o pico do estalo seco: mede o arquivo pronto e baixa o teto
                subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(p["_pasta"] / p["video"]), "-i", str(wav), "-map", "0:v:0", "-map", "1:a:0",
                                "-c:v", "copy", "-c:a", "aac", "-aac_coder", "fast", "-b:a", "256k", "-ar", str(SR), "-movflags", "+faststart",
                                "-t", f'{p["duracao"]:.3f}', str(saida)], check=True)
                sobra = ebur(saida)["pico"] + 1.1
                if sobra <= 0:
                    break
                teto -= sobra + 0.2
                limitar(g, teto)
    return {"ganho_db": round(20 * math.log10(g), 1), **ebur(saida), "avisos": c["avisos"]}


def atraso(ref, x):
    """Segundos entre a faixa montada e o som do arquivo final (o AAC pode empurrar o som)."""
    n = min(len(ref), len(x))
    a, b = ref[:n], x[:n]
    m = 2 * n
    c = np.fft.irfft(np.fft.rfft(b, m) * np.conj(np.fft.rfft(a, m)), m)
    k = int(np.argmax(np.abs(c)))
    return (k - m if k > n else k) / SR


def conferir(final, pista):
    p = carregar(pista)
    d = Path(final).parent / "faixas"
    m = ebur(final)
    err, avi = [], []
    if not -15 <= m["lufs"] <= -13:
        err.append(f'volume {m["lufs"]} LUFS (fica entre -15 e -13)')
    if m["pico"] > -1:
        err.append(f'pico {m["pico"]} dB (no máximo -1)')
    f = {k: ler(d / f"{k}.wav") for k in ("voz", "efeito", "ambiente", "trilha") if (d / f"{k}.wav").exists()}
    n = max(map(len, f.values()))
    f = {k: np.pad(v, (0, n - len(v))) for k, v in f.items()}
    fundo = sum((v for k, v in f.items() if k != "voz"), np.zeros(n))
    tudo = ler(final)
    at = atraso(fundo + f.get("voz", 0), tudo)
    if abs(at) > 0.02:
        err.append(f"o som do arquivo final está {at * 1000:.0f} ms fora do lugar")
    fala = []
    for a, b in falas_da(p):
        i, j = int(a * SR), int(b * SR)
        if j - i < SR // 5:
            continue
        v = nivel_fala(f["voz"][i:j])
        t, w = curva(fundo[i:j], 0.4, 0.05)
        pior = float(w.max())
        fala.append(v - pior)
        if v - pior < 3:
            err.append(f"fala de {a:.1f} a {b:.1f} s coberta: o fundo chega a {pior - v:+.1f} dB dela")
        elif v - pior < 6:
            avi.append(f"fala de {a:.1f} a {b:.1f} s com fundo perto ({v - pior:.1f} dB abaixo)")
    for q in p.get("silencios", []):
        w = fundo[int(q["de"] * SR):int(q["ate"] * SR)]
        if len(w) and nivel(w[:-SR // 50] if len(w) > SR // 10 else w) > m["lufs"] - 30:
            err.append(f'silêncio de {q["de"]} a {q["ate"]} s não está em silêncio')
    for t0, g, y in acoes(p):
        perde = nivel(y) - nivel(passa_alta(y, 300, 3))
        if perde > 9:
            (err if any(s.get("papel") == "susto" for s in g) else avi).append(
                f't={t0:.2f} {g[0]["acao"][:40]}: no alto-falante do celular some {perde:.0f} dB (some um som mais agudo junto)')
    pior = None
    for q, nome, dif, limite, _ in sincronia(p, d, at):
        pior = max(pior or 0, abs(dif))
        if abs(dif) > limite:
            err.append(f"quadro {q}, {nome[:40]}: o som está {dif:+.0f} ms fora (limite {limite:.0f} ms)")
    return {**m, "atraso_ms": round(at * 1000, 1), "pior_sincronia_ms": pior and round(pior), "fala_menos_fundo_min": round(min(fala), 1) if fala else None,
            "erros": err, "avisos": avi}


def toque(x, t, antes=0.1, depois=0.1, queda=10):
    """Instante em que o ouvido sente a batida: o primeiro a menos de `queda` dB do pico, perto do segundo t."""
    k = int(0.005 * SR)
    a, b = max(0, int((t - antes) * SR)), min(len(x) - k, int((t + depois) * SR))
    if b <= a:
        return None
    e = np.array([np.sqrt(np.mean(x[i:i + k] ** 2)) for i in range(a, b, k // 5)])
    if e.max() < 1e-5:
        return None
    return (a + int(np.argmax(e > e.max() * 10 ** (-queda / 20))) * (k // 5) + k) / SR


def sincronia(p, faixas, atraso_s=0.0):
    """Linhas (quadro, ação, diferença em ms, limite em ms, segundo do som). Batida: um quadro. Som que entra aos poucos: três."""
    p, linhas, vistos = carregar(p), [], set()
    um = 1000 / p["qps"] if p.get("qps") else 40
    if (faixas / "efeito.wav").exists():
        ef = ler(faixas / "efeito.wav")
        for s in sorted(p["sons"], key=lambda s: (s.get("quadro", 0), s.get("alinhar") != "batida")):
            if "quadro" not in s or s["camada"] != "efeito" or s["quadro"] in vistos or s.get("alinhar") == "fim":
                continue
            vistos.add(s["quadro"])
            seco = s.get("alinhar") == "batida" or s.get("papel") == "susto"
            t = s["quadro"] / p["qps"]
            q = toque(ef, t) if seco else toque(ef, t, 0.03, 0.35, 20)
            if q is not None:
                linhas.append((s["quadro"], s["acao"], (q + atraso_s - t) * 1000, um if seco else 3 * um, q + atraso_s))
    if (faixas / "voz.wav").exists():
        vz = ler(faixas / "voz.wav")
        for f in p.get("falas", []):
            if "quadro" in f:
                t = f["quadro"] / p["qps"]
                q = toque(vz, t, 0.25, 0.25, 20)
                if q is not None:
                    linhas.append((f["quadro"], "a boca abre: " + f.get("texto", "fala"), (q + atraso_s - t) * 1000, um, q + atraso_s))
    return sorted(linhas)


def acoes(p):
    """Cada ação do vídeo com as camadas dela já tratadas e somadas (é assim que o público ouve)."""
    blocos = {}
    for s in p["sons"]:
        if s["camada"] == "efeito":
            blocos.setdefault(s.get("grupo") or f'{s["t"]}{s["arquivo"]}', []).append(s)
    for g in blocos.values():
        t0, partes = min(s["t"] for s in g), []
        for s in g:
            y, _ = tratar(s, p["_pasta"])
            partes.append(np.pad(y.mean(1) * 10 ** ((s.get("nivel", -6) - nivel(y)) / 20), (int((s["t"] - t0) * SR), 0)))
        m = max(map(len, partes))
        yield t0, g, sum(np.pad(x, (0, m - len(x))) for x in partes)


def ouvir(pista):
    """Nota do ouvido de máquina para cada som JÁ TRATADO contra a frase dele. Grupo é ouvido somado."""
    sys.path.insert(0, str(AQUI))
    import ouvido
    if not ouvido.tem():
        raise SystemExit("falta o ouvido de máquina: python3 ouvido.py baixar")
    p, saida = carregar(pista), []
    with tempfile.TemporaryDirectory() as tmp:
        for t0, g, y in acoes(p):
            frase = next((s["frase"] for s in g if s.get("frase")), None)
            if frase:
                gravar(y / np.abs(y).max() * 0.7, Path(tmp) / "x.wav")
                saida.append((round(ouvido.notas(frase, [Path(tmp) / "x.wav"])[0], 2), t0, g[0]["acao"], frase))
    return saida


# ---------------------------------------------------------------- ver e testar


def quadros(video, png, de=0.0, ate=None, cada=1, colunas=8):
    """Folha de quadros numerados. O quadro da ação é aquele em que o movimento TERMINA (o pé parou, a mão fechou, a boca abriu)."""
    f = qps(video)
    a = int(round(de * f))
    b = int(round((de + 1.5 if ate is None else ate) * f))
    n = (b - a) // cada + 1
    if n > 96:
        raise SystemExit(f"{n} quadros numa folha só: diminua o trecho ou use --cada {n // 96 + 1}")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(video), "-vf",
                    f"select='between(n,{a},{b})*not(mod(n-{a},{cada}))',scale=-2:300,"
                    f"drawtext=text='%{{eif\\:{a}+n*{cada}\\:d}}':x=6:y=6:fontsize=30:fontcolor=yellow:box=1:boxcolor=black@0.7:boxborderw=4,"
                    f"tile={min(colunas, n)}x{math.ceil(n / colunas)}:padding=4", "-frames:v", "1", "-fps_mode", "passthrough", str(png)], check=True)
    return {"quadros_por_segundo": round(f, 3), "de": a, "ate": b, "um_quadro_ms": round(1000 / f, 1)}


def somar(pista, grupo, saida, aperta=8.0):
    """Junta as camadas de um grupo num arquivo só, apertado (tanh). Sobe o corpo do susto sem subir o pico."""
    p = carregar(pista)
    g = [s for s in p["sons"] if s.get("grupo") == grupo]
    if not g:
        raise SystemExit(f"não achei o grupo {grupo} na pista")
    saida, prontos = Path(saida), []
    for s in g:                                             # sem sala: a sala da cena entra uma vez só, na mixagem
        y, ponto = tratar({**s, "sala": "seca", "lado": 0}, p["_pasta"])
        y = y.mean(1)
        prontos.append((s["t"] - ponto, y * 10 ** ((s.get("nivel", -6) - nivel(y)) / 20)))
    t0 = min(t for t, _ in prontos)
    z = np.zeros(max(int((t - t0) * SR) + len(y) for t, y in prontos))
    for t, y in prontos:
        i = int((t - t0) * SR)
        z[i:i + len(y)] += y
    z = np.tanh(z / np.abs(z).max() * 10 ** (aperta / 20))
    gravar(z * 0.9 / np.abs(z).max(), saida)
    c = [_caderneta((p["_pasta"] / s["arquivo"]).parent)[1][Path(s["arquivo"]).name] for s in g]
    ruim = [x["licenca"] for x in c if trava(x["licenca"])]
    if ruim:
        raise SystemExit(f"licença que não passa: {ruim[0]}")
    anotar(saida.parent, saida.name, {"titulo": "soma de " + " + ".join(x["titulo"] for x in c), "autor": ", ".join(dict.fromkeys(x["autor"] for x in c)),
                                      "fonte": c[0]["fonte"], "licenca": " + ".join(dict.fromkeys(x["licenca"] for x in c)),
                                      "link": " ".join(x["link"] for x in c), "so_local": any(x.get("so_local") for x in c)})
    return {"arquivo": str(saida), "camadas": len(g), "batida": round(batida(z), 3), "pico_sobre_volume": round(20 * math.log10(0.9) - nivel(z * 0.9 / np.abs(z).max()), 1)}


# ---------------------------------------------------------------- a fala na boca


BOCAS = {
    "aberta": "a á à â ã an am é ó ai ái au áu ão",
    "larga, dentes à mostra": "e ê i í ei éi eu êu en em in im y",
    "redonda, pequena": "o ô u ú ou oi ói õ on om un um w",
    "lábios fechados": "m b p",
    "dente de cima no lábio de baixo": "f v",
    "dentes quase juntos": "s ss z c ç ch x j t d",
    "entreaberta, língua à vista": "l lh n nh r rr k g q gu qu",
    "em repouso": "pausa silêncio respira",
}


def forma(som):
    """A forma da boca de cada som. O "c" vale como o de "você"; o de "casa" se escreve "k"."""
    z = unicodedata.normalize("NFC", som.strip().lower())
    for tenta in (z, z[:2], z[:1]):
        for nome, sons in BOCAS.items():
            if tenta and tenta in sons.split():
                return nome
    return "entreaberta, língua à vista"


def boca(mapa, saida, folha=None):
    """A boca nasce da voz: a voz entra inteira, sem esticar nem cortar, e a folha diz a forma da boca em cada quadro.
    boca.json: {"fala", "video" ou "qps", "quadro" (o do primeiro som), "duracao", "sala", "pontos": [{"som", "na_fala", "palavra"}], "fim": {"na_fala"}}."""
    q = Path(mapa)
    m, pasta = json.loads(q.read_text(encoding="utf-8")), q.resolve().parent
    f = m.get("qps") or qps(pasta / m["video"])
    x = ler(pasta / m["fala"])
    de = [k["na_fala"] for k in m["pontos"]] + [m["fim"]["na_fala"]]
    if sorted(set(de)) != de:
        raise SystemExit("os sons da fala precisam estar em ordem")
    comeca = m.get("quadro", m["pontos"][0].get("quadro"))
    if comeca is None:
        raise SystemExit('falta "quadro": o quadro em que ela começa a falar')
    t0 = comeca / f + m.get("depois_ms", 6) / 1000 - de[0]   # o som sai um triz depois de a boca abrir, como na vida
    if t0 < 0:
        raise SystemExit("a fala começa antes do vídeo: escolha um quadro mais para a frente")
    avisos = []
    if t0 + de[-1] > m["duracao"]:
        avisos.append(f"a fala passa {t0 + de[-1] - m['duracao']:.2f} s do fim da cena: alongue a cena, nunca a fala")
    y = np.stack([x, x], 1)
    if m.get("sala", "seca") != "seca":
        y = reverberar(y, m["sala"], 0)
    v, i = np.zeros(int(round(m["duracao"] * SR))), int(round(t0 * SR))
    y = y.mean(1)[:max(0, len(v) - i)]
    v[i:i + len(y)] += y
    gravar(v, saida)
    no = [int((t0 + d) * f + 1e-6) for d in de]
    sons = [{"som": k["som"], "boca": forma(k["som"]), "quadro": a, "ate": max(a, b - 1)} for k, a, b in zip(m["pontos"], no, no[1:])]
    curtos = [z["som"] for z, a, b in zip(sons, no, no[1:]) if b == a]
    if curtos:
        avisos.append(f"dura menos de um quadro: {', '.join(curtos)}; desenhe só o vizinho mais forte")
    folha = Path(folha) if folha else Path(saida).with_name("folha_da_boca.csv")
    with open(folha, "w", encoding="utf-8", newline="") as arq:
        c = csv.writer(arq)
        c.writerow(["quadro", "segundo", "som", "boca"])
        for z, b in zip(sons, no[1:]):
            c.writerows([n, f"{n / f:.3f}", z["som"], z["boca"]] for n in range(z["quadro"], b))
        c.writerow([no[-1], f"{no[-1] / f:.3f}", "fim", "em repouso"])
    return {"fala_de": round(t0 + de[0], 3), "ate": round(t0 + de[-1], 3), "voz": "intacta", "folha": str(folha), "boca": sons, "avisos": avisos}


def _tracos(x, passo=0.005):
    """Desenho do timbre a cada 5 ms, já sem o tom geral da voz (serve para comparar duas pessoas)."""
    n, k = int(0.025 * SR), int(passo * SR)
    x = np.concatenate([np.zeros(n // 2), x, np.zeros(n)])
    j = np.hanning(n)
    e = np.abs(np.fft.rfft(np.stack([x[i:i + n] * j for i in range(0, len(x) - n, k)]), 2048)) ** 2
    f = np.fft.rfftfreq(2048, 1 / SR)
    mel = lambda hz: 2595 * np.log10(1 + hz / 700)
    c = np.linspace(mel(120), mel(9000), 28)
    banco = np.maximum(0, 1 - np.abs(mel(f)[None] - c[1:-1, None]) / (c[1] - c[0]))
    d = np.log(e @ banco.T + 1e-7 * e.max())
    vivo = d.mean(1) > d.mean(1).max() - 6
    return (d - d[vivo].mean(0)) / (d[vivo].std(0) + 1e-6)


def _pausas(x, a, b):
    """Silêncios de mais de 0,12 s no meio da fala, entre a e b."""
    t, v = curva(x, 0.02, 0.005)
    mudo, saida, k = (v < v.max() - 32) & (t > a) & (t < b), [], 0
    while k < len(t):
        n = k
        while n < len(t) and mudo[n]:
            n += 1
        if n > k and t[n - 1] - t[k] > 0.12 and t[k] > a + 0.06 and t[n - 1] < b - 0.06:
            saida.append((round(float(t[k]), 3), round(float(t[n - 1]), 3)))
        k = max(n, k + 1)
    return saida


def trocar(mapa, nova, saida):
    """Voz nova com a mesma frase: acha os sons dela pela fala antiga, e as pausas. A boca é refeita depois, com `boca`; a voz não muda."""
    q = Path(mapa)
    m = json.loads(q.read_text(encoding="utf-8"))
    a, b = ler(q.resolve().parent / m["fala"]), ler(nova)

    def pontas(x):
        t, v = curva(x, 0.03, 0.005)
        soa = t[v > v.max() - 35]
        return max(0.0, float(soa[0]) - 0.05), float(soa[-1]) + 0.05

    def junta(x, ini, fim, pausas):                         # a fala sem as pausas, e a volta de cada tempo para a fala inteira
        t = np.arange(int(ini * SR), int(fim * SR))
        for u, v in pausas:
            t = t[(t < u * SR) | (t >= v * SR)]
        return x[np.minimum(t, len(x) - 1)], t / SR
    (a0, a1), (b0, b1) = pontas(a), pontas(b)
    pa, pb = _pausas(a, a0, a1), _pausas(b, b0, b1)
    (xa, ta), (xb, tb) = junta(a, a0, a1, pa), junta(b, b0, b1, pb)
    A, B = _tracos(xa), _tracos(xb)
    d = np.sqrt(((A[:, None] - B[None]) ** 2).mean(2))
    n, k = d.shape
    c = np.full((n + 1, k + 1), np.inf)
    c[0, 0] = 0
    for i in range(1, n + 1):
        for j in range(1, k + 1):
            c[i, j] = d[i - 1, j - 1] + min(c[i - 1, j - 1], c[i - 1, j] + 0.15, c[i, j - 1] + 0.15)
    i, j, par = n, k, {}
    while i and j:
        par.setdefault(i - 1, []).append(j - 1)
        i, j = min(((i - 1, j - 1), (i - 1, j), (i, j - 1)), key=lambda z: c[z])

    def onde(t):
        na = np.searchsorted(ta, t) / SR
        u = float(np.mean(par[min(n - 1, max(0, int(round(na / 0.005))))])) * 0.005
        z = float(tb[min(len(tb) - 1, int(u * SR))])
        for p, r in pb:                                     # som que caiu colado na pausa começa depois dela
            if p - 0.05 < z < p:
                z = r
        return round(z, 3)
    pontos = [{k: v for k, v in z.items() if k != "quadro"} | {"na_fala": onde(z["na_fala"])} for z in m["pontos"] if forma(z["som"]) != "em repouso"]
    for p, r in pb:                                         # com "palavra" nos pontos, a pausa cai entre duas palavras
        viradas = [i for i in range(1, len(pontos)) if pontos[i].get("palavra") != pontos[i - 1].get("palavra")]
        if viradas:
            i = min(viradas, key=lambda i: min(abs(pontos[i]["na_fala"] - p), abs(pontos[i]["na_fala"] - r)))
            for z in pontos[i:]:
                z["na_fala"] = max(z["na_fala"], r)
    for u, z in zip(pontos, pontos[1:]):
        z["na_fala"] = round(max(z["na_fala"], u["na_fala"] + 0.02), 3)
    pontos = sorted(pontos + [{"som": "pausa", "na_fala": p} for p, _ in pb], key=lambda z: z["na_fala"])
    volta = lambda arq: os.path.relpath(Path(arq).resolve(), Path(saida).resolve().parent)
    novo = {**m, "fala": volta(nova), "quadro": m.get("quadro", m["pontos"][0].get("quadro")), "pontos": pontos, "fim": {"na_fala": round(b1 - 0.03, 3)}}
    if m.get("video"):
        novo["video"] = volta(q.resolve().parent / m["video"])
    Path(saida).write_text(json.dumps(novo, ensure_ascii=False, indent=1), encoding="utf-8")
    return {"sons": [[z["som"], z["na_fala"]] for z in pontos], "pausas": pb, "depois": "confira com `ver --regua`, rode `boca` e refaça a boca pela folha nova"}


def ver(arq, png, regua=False):
    if regua:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(arq), "-lavfi",
                        "aformat=channel_layouts=mono,showspectrumpic=s=1400x500:legend=1:scale=log:stop=9000", "-frames:v", "1", str(png)], check=True)
        return
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(arq), "-filter_complex",
                    "[0:a]aformat=channel_layouts=mono,asplit[a][b];[a]showwavespic=s=900x160:colors=0x22d3ee[w];"
                    "[b]showspectrumpic=s=900x360:legend=0:scale=log:fscale=log[e];[w][e]vstack", "-frames:v", "1", str(png)], check=True)


def testar():
    ok = tot = 0
    def t(nome, cond):
        nonlocal ok, tot
        tot += 1
        ok += bool(cond)
        print("certo " if cond else "ERRADO", nome)
    r = np.random.default_rng(1)
    seno = lambda f, d, a=0.5: a * np.sin(2 * np.pi * f * np.arange(int(d * SR)) / SR)
    # medidas
    t("volume de um tom de 997 Hz a -20 dB é -23 LUFS (mono)", abs(nivel(seno(997, 1, 0.1)) + 23.0) < 0.3)
    x = np.concatenate([np.zeros(SR // 2), seno(800, 0.3) * np.exp(-np.arange(int(0.3 * SR)) / 4000)])
    t("acha o começo em 0,5 s", abs(comeco(x) - 0.5) < 0.004)
    t("acha a batida em 0,5 s", abs(batida(x) - 0.5) < 0.011)
    t("passa-alta de 300 Hz derruba 60 Hz", nivel(passa_alta(seno(60, 1), 300)) < nivel(seno(60, 1)) - 20)
    t("tom -12 dobra a duração", abs(len(esticar(x, -12)) - 2 * len(x)) < 3)
    t("emenda chega na duração certa", len(emendar(r.standard_normal(SR), 7.3)) == int(7.3 * SR))
    e = emendar(r.standard_normal(SR) * 0.1, 6)
    v = curva(e, 0.1, 0.05)[1][:-4]
    t("emenda sem buraco (menos de 3 dB de variação)", v.max() - v.min() < 3)
    # licenças
    for l, passa in [("CC0 1.0", 1), ("CC BY 4.0", 1), ("CC BY-NC 4.0", 0), ("Attribution NonCommercial", 0), ("Sampling+", 0),
                     ("RemArc", 0), ("CC BY-SA 3.0", 0), ("CC BY-ND", 0), ("Sonniss GDC v2.0", 1), ("AI-generated, CC0", 0),
                     ("Pixabay Content License", 1), ("uso pessoal", 0)]:
        t(f"licença {l}: {'passa' if passa else 'para'}", (trava(l) is None) == bool(passa))
    # busca
    for q, rot in [("porta rangendo", ("Squeak", "Door")), ("telefone tocando", ("Telephone", "Ringtone")), ("risada de criança", ("Giggle", "Laughter")),
                   ("vidro quebrando", ("Shatter", "Glass")), ("passos na madeira", ("Walk_and_footsteps",))]:
        g, a = buscar(q, n=5)
        t(f'busca "{q}" traz o rótulo certo', len(a) == 5 and all(set(rot) & set(x["rotulos"].split("|")) for _, x in a))
    t("som de sintetizador fica fora da busca", all(not x["sintetico"] for _, x in buscar("grito", n=30)[1]))
    t("palavra fora do glossário pede inglês", traduzir("xilindró")[0] is None)
    with tempfile.TemporaryDirectory() as tmp:
        w = Path(tmp)
        (w / "sons").mkdir()
        fala = np.zeros(6 * SR)
        for a, b in ((0.5, 2.0), (4.2, 5.5)):
            k = int((b - a) * SR)
            fala[int(a * SR):int(a * SR) + k] = passa_baixa(r.standard_normal(k), 2500) * 0.12 * (1 + 0.5 * np.sin(np.arange(k) / 4000))
        gravar(fala, w / "voz.wav")
        def som(nome, y, lic="CC0 1.0"):
            gravar(y, w / "sons" / nome)
            anotar(w / "sons", nome, {"titulo": nome, "autor": "teste", "fonte": "teste", "licenca": lic, "link": "https://exemplo.org/1", "so_local": False})
        som("toque.wav", np.concatenate([np.zeros(4800), seno(1500, 0.2) * np.exp(-np.arange(9600) / 2500)]))
        som("susto.wav", np.concatenate([r.standard_normal(2 * 9600) * 0.02, r.standard_normal(SR) * np.exp(-np.arange(SR) / 9000) * 0.8]))
        som("grave.wav", seno(50, 0.8))
        som("nc.wav", seno(900, 0.2), "CC BY-NC 4.0")
        som("fundo.wav", r.standard_normal(2 * SR) * 0.1)
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "lavfi", "-i", "color=c=gray:s=180x320:r=30:d=6", "-pix_fmt", "yuv420p", str(w / "v.mp4")], check=True)
        base = {"video": "v.mp4", "voz": "voz.wav", "duracao": 6.0, "cenas": [{"de": 0, "ate": 6, "sala": "sala"}],
                "silencios": [{"de": 2.4, "ate": 3.0}], "suspense": {"pedaco": "só a mão na porta", "pergunta": "quem está ali?"},
                "sons": [{"t": 1.0, "acao": "a mão toca a mesa", "arquivo": "sons/toque.wav", "nivel": -8},
                         {"t": 3.0, "acao": "o rosto aparece", "arquivo": "sons/susto.wav", "nivel": 5, "papel": "susto", "alinhar": "batida", "de": 0.38, "dura": 0.9}]}
        def pista(**m):
            q = json.loads(json.dumps(base))
            q.update(m)
            (w / "p.json").write_text(json.dumps(q))
            return w / "p.json"
        def com(som_, **m):
            return pista(sons=base["sons"] + [som_], **m)
        c = conferir_pista(pista())
        t("pista boa passa sem erro e sem aviso", not c["erros"] and not c["avisos"])
        casos = [("som sem ação", {"t": 5.6, "arquivo": "sons/toque.wav", "tom": 2}, "sem a ação"),
                 ("licença que não deixa ganhar dinheiro", {"t": 5.6, "acao": "x", "arquivo": "sons/nc.wav"}, "dinheiro"),
                 ("fundo contínuo sem pedido", {"t": 0, "acao": "x", "camada": "ambiente", "arquivo": "sons/fundo.wav", "dura": 2}, "fundo contínuo"),
                 ("silêncio invadido", {"t": 2.5, "acao": "x", "arquivo": "sons/toque.wav", "tom": 1}, "invadido"),
                 ("arquivo que não existe", {"t": 5.6, "acao": "x", "arquivo": "sons/nada.wav"}, "não existe")]
        for nome, s, achar in casos:
            t("para: " + nome, any(achar in x for x in conferir_pista(com(s))["erros"]))
        t("avisa susto sem silêncio", any("sem silêncio" in x for x in conferir_pista(pista(silencios=[]))["avisos"]))
        t("avisa som repetido igual", any("repete" in x for x in conferir_pista(com({"t": 5.6, "acao": "x", "arquivo": "sons/toque.wav"}))["avisos"]))
        t("fundo pedido passa", not any("fundo" in x for x in conferir_pista(com({"t": 0, "acao": "chuva na janela", "camada": "ambiente", "arquivo": "sons/fundo.wav", "dura": 2}, pedido={"ambiente": True}))["erros"]))
        m = mixar(pista(), w / "fim.mp4")
        t(f'mix em -14 LUFS (deu {m["lufs"]})', abs(m["lufs"] + 14) < 0.5)
        t(f'pico abaixo de -1 dB (deu {m["pico"]})', m["pico"] <= -1)
        c = conferir(w / "fim.mp4", w / "p.json")
        t("arquivo final aprovado", not c["erros"])
        t(f'som no lugar ({c["atraso_ms"]} ms)', abs(c["atraso_ms"]) < 10)
        ef = ler(w / "faixas" / "efeito.wav")
        t("a batida do susto cai em 3,00 s", abs(batida(ef[int(2.2 * SR):int(4 * SR)]) + 2.2 - 3.0) < 0.012)
        t("o silêncio é silêncio", np.abs(ef[int(2.42 * SR):int(2.97 * SR)]).max() < 1e-3)
        alto = json.loads(json.dumps(base["sons"]))
        alto[0].update(nivel=8, dura=0.2)
        alto += [{**alto[0], "t": 0.8 + i * 0.2, "tom": i, "acao": "x"} for i in range(3)]
        mixar(pista(sons=alto), w / "alto.wav")
        t("acusa efeito que cobre a fala", any("coberta" in x for x in conferir(w / "alto.wav", w / "p.json")["erros"]))
        mixar(com({"t": 5.7, "acao": "x", "arquivo": "sons/grave.wav", "dura": 0.25}), w / "g.wav")
        t("avisa grave que o celular não toca", any("celular" in x for x in conferir(w / "g.wav", w / "p.json")["avisos"]))
        t("avisa susto sem o pedaço e a pergunta", any("suspense" in x for x in conferir_pista(pista(suspense={}))["avisos"]))
        ar = [{"t": z, "acao": "o menino respira com medo", "arquivo": "sons/toque.wav", "tom": z} for z in (0.4, 5.6)]
        t("avisa respiração repetida", any("respira 2 vezes" in x for x in conferir_pista(pista(sons=base["sons"] + ar))["avisos"]))
        fone = lambda acao, frase: any("é celular" in x for x in conferir_pista(com({"t": 5.6, "acao": acao, "arquivo": "sons/toque.wav", "tom": 3, "frase": frase}))["avisos"])
        t("avisa celular que acende com chiado", fone("o celular acende na mão", "a soft electric hiss") and fone("chega mensagem nova da irmã", ""))
        t("aceita celular com som de celular", not fone("o celular acende na mão", "a phone notification sound") and not fone("o celular cai no chão", "a thud"))
        c = json.loads((w / "sons" / "creditos.json").read_text())["toque.wav"]
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(w / "sons" / "toque.wav"), "-c", "copy", "-metadata", "title=marca da nuvem", str(w / "marca.wav")], check=True)
        t("metadado novo no arquivo não derruba a prova", mesmo_som(w / "marca.wav", c) and not mesmo_som(w / "sons" / "susto.wav", c))
        # quadro a quadro
        porq = [{**base["sons"][0], "quadro": 30, "alinhar": "batida"}, {**base["sons"][1], "quadro": 90}]
        for z in porq:
            z.pop("t")
        q = carregar(pista(sons=porq))
        t("o quadro vira o tempo certo", [z["t"] for z in q["sons"]] == [1.0, 3.0])
        mixar(w / "p.json", w / "q.mp4")
        l = sincronia(w / "p.json", w / "faixas")
        t(f"som no quadro marcado ({', '.join(f'{x[2]:+.0f}' for x in l)} ms)", len(l) == 2 and all(abs(x[2]) < 15 for x in l))
        t("arquivo final passa com os quadros", not conferir(w / "q.mp4", w / "p.json")["erros"])
        for z in porq:
            z["quadro"] -= 2
        t("acusa som dois quadros atrasado", sum("fora" in x for x in conferir(w / "q.mp4", pista(sons=porq))["erros"]) == 2)
        f = quadros(w / "v.mp4", w / "f.png", 1, 2)
        t("folha de quadros numerada", (f["de"], f["ate"]) == (30, 60) and (w / "f.png").stat().st_size > 2000)
        # susto somado e estalo seco no AAC
        g = [{"t": 3.0, "acao": "a tábua sai", "arquivo": "sons/susto.wav", "nivel": z, "grupo": "susto", "alinhar": "batida", "de": 0.38, "dura": 0.9, "tom": z / 3} for z in (0, -6)]
        solto = somar(pista(sons=g), "susto", w / "sons" / "solto.wav", -30)["pico_sobre_volume"]
        c = somar(w / "p.json", "susto", w / "sons" / "junto.wav")
        t(f'camadas apertadas ficam mais cheias ({solto} para {c["pico_sobre_volume"]} dB)', c["pico_sobre_volume"] < solto - 2)
        t("a soma guarda a prova das camadas", "soma de" in json.loads((w / "sons" / "creditos.json").read_text())["junto.wav"]["titulo"])
        seco = np.zeros(SR)
        for z in range(4800, SR - 4800, 4000):
            seco[z:z + 60] = r.choice([-1, 1], 60) * np.exp(-np.arange(60) / 12)
        som("estalo.wav", seco)
        m = mixar(pista(sons=base["sons"] + [{"t": 4.0, "acao": "a madeira estala", "arquivo": "sons/estalo.wav", "nivel": 6, "de": 0}]), w / "e.mp4", forcar=True)
        t(f'estalo seco não passa do pico no MP4 (deu {m["pico"]})', m["pico"] <= -1)
        # a boca nasce da voz
        sil = [(0.10, 700), (0.35, 2500), (0.60, 1300)]
        x = np.zeros(SR)
        for a, hz in sil:
            x[int(a * SR):int(a * SR) + SR // 5] += seno(hz, 0.2) * np.hanning(SR // 5) ** 0.3
        gravar(x, w / "frase.wav")
        mapa = {"fala": "frase.wav", "video": "v.mp4", "quadro": 60, "duracao": 6.0, "sala": "seca", "depois_ms": 0,
                "pontos": [{"som": n, "na_fala": a} for n, (a, _) in zip(("a", "v", "o"), sil)], "fim": {"na_fala": 0.82}}
        (w / "boca.json").write_text(json.dumps(mapa))
        b = boca(w / "boca.json", w / "nova.wav")
        y, z0 = ler(w / "nova.wav"), int(round((60 / 30 - 0.10) * SR))
        t("a voz entra intacta, sem esticar nem cortar", np.abs(y[z0:z0 + SR] - ler(w / "frase.wav")).max() < 1e-3)
        quando = [z["quadro"] for z in b["boca"]]
        t(f"a boca segue a voz, no quadro de cada som ({quando})", quando == [60, 67, 75])
        linhas = list(csv.DictReader(open(b["folha"], encoding="utf-8")))
        t("folha da boca: um quadro por linha, do começo ao fim", [int(z["quadro"]) for z in linhas] == list(range(60, 82)) and linhas[8]["boca"].startswith("dente de cima"))
        t("cada som tem a sua boca", [forma(z)[:6] for z in ("A", "ch", "ei", "pausa", "v", "ô", "c", "ê", "m", "nh")]
          == ["aberta", "dentes", "larga,", "em rep", "dente ", "redond", "dentes", "larga,", "lábios", "entrea"])
        (w / "boca3.json").write_text(json.dumps({**mapa, "duracao": 2.3}))
        t("fala maior que a cena: avisa para alongar a cena", "alongue a cena" in " ".join(boca(w / "boca3.json", w / "n3.wav", w / "f3.csv")["avisos"]))
        x2 = np.zeros(SR)
        for a, hz in ((0.20, 720), (0.38, 2600), (0.70, 1350)):
            x2[int(a * SR):int(a * SR) + int(0.17 * SR)] += seno(hz, 0.17) * np.hanning(int(0.17 * SR)) ** 0.3
        x2[int(0.55 * SR):int(0.70 * SR)] += seno(2600, 0.15) * 0.5
        gravar(x2, w / "outra.wav")
        k = [z for _, z in trocar(w / "boca.json", w / "outra.wav", w / "boca2.json")["sons"]]
        t(f"voz nova: acha os sons dela ({k})", len(k) == 3 and max(abs(u - v) for u, v in zip(k, (0.20, 0.38, 0.70))) < 0.045)
        gravar(np.concatenate([x2[:int(0.70 * SR)], np.zeros(int(0.3 * SR)), x2[int(0.70 * SR):]]), w / "pausa.wav")
        k = dict(trocar(w / "boca.json", w / "pausa.wav", w / "boca4.json")["sons"])
        mapa["pontos"] = [{**z, "palavra": p} for z, p in zip(mapa["pontos"], (1, 2, 2))]
        (w / "boca5.json").write_text(json.dumps(mapa))
        z = dict(trocar(w / "boca5.json", w / "pausa.wav", w / "boca6.json")["sons"])
        t(f"a pausa cai entre as palavras ({z})", z["a"] < z["pausa"] < z["v"] < z["o"])
        t(f"voz nova com pausa: a boca espera a pausa ({k})", abs(k.get("pausa", 9) - 0.70) < 0.03 and abs(k["o"] - 1.0) < 0.045)
        t("créditos com licença e link", "CC0 1.0" in creditos(pista()) and "https://exemplo.org/1" in creditos(w / "p.json"))
        a, _ = tratar({"arquivo": "sons/toque.wav", "sala": "casa vazia", "longe": 0.8}, w)
        b, _ = tratar({"arquivo": "sons/toque.wav", "sala": "seca"}, w)
        t("sala vazia deixa rastro", len(a) > len(b) + SR)
        ver(w / "sons" / "susto.wav", w / "s.png")
        t("desenho do som sai", (w / "s.png").stat().st_size > 2000)
    print(f"\n{ok} de {tot} certos")
    return ok == tot


def main():
    if "--testar" in sys.argv:
        sys.exit(0 if testar() else 1)
    if len(sys.argv) < 2 or sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return
    ap = argparse.ArgumentParser(add_help=False)
    ap.add_argument("cmd")
    ap.add_argument("args", nargs="*")
    for o, tipo in (("en", str), ("frase", str), ("indice", str), ("pasta", str), ("fonte", str), ("autor", str), ("titulo", str),
                    ("link", str), ("licenca", str), ("n", int), ("min", float), ("max", float), ("ouvir", int), ("de", float), ("ate", float),
                    ("cada", int), ("aperta", float), ("alvo", float)):
        ap.add_argument("--" + o, type=tipo)
    ap.add_argument("--sintetico", action="store_true")
    ap.add_argument("--forcar", action="store_true")
    ap.add_argument("--regua", action="store_true")
    a = ap.parse_args()
    mostra = lambda d: print(json.dumps(d, ensure_ascii=False, indent=1))
    if a.cmd == "buscar":
        g, achados = buscar(" ".join(a.args), a.en, a.frase, max(a.n or 12, a.ouvir or 0), a.min or 0.15, a.max or 30, a.indice, a.sintetico)
        nota = {}
        if a.ouvir:
            pasta = a.pasta or "sons"
            arqs = baixar([r["id"] for _, r in achados[:a.ouvir]], pasta)
            sys.path.insert(0, str(AQUI))
            import ouvido
            if ouvido.tem():
                nota = dict(zip((x.stem for x in arqs), ouvido.notas(a.frase or g["frase"], arqs)))
                achados.sort(key=lambda x: -nota.get(x[1]["id"], -1))
            else:
                print("(sem o ouvido de máquina: python3 ouvido.py baixar)")
        print("frase:", a.frase or g["frase"])
        for p, r in achados:
            print(f'{r.get("id", ""):>7} {nota.get(r.get("id"), 0) and format(nota[r["id"]], ".2f") or "    "} {p:5.1f} {float(r.get("seg") or 0):6.2f}s '
                  f'{r.get("titulo", "")[:52]:52} | {r.get("rotulos", "")[:44]} | {r.get("autor", "")}')
    elif a.cmd == "baixar":
        print("\n".join(map(str, baixar(a.args, a.pasta or "sons"))))
    elif a.cmd == "trazer":
        a.arquivo, a.pasta = a.args[0], a.pasta or "sons"
        a.licenca = a.licenca or FONTES.get(liso(a.fonte or ""), "")
        print(trazer(a))
    elif a.cmd == "medir":
        for x in a.args:
            print(json.dumps(ficha_som(x), ensure_ascii=False))
    elif a.cmd == "ver":
        ver(*a.args[:2], regua=a.regua)
    elif a.cmd == "quadros":
        mostra(quadros(*a.args[:2], de=a.de or 0, ate=a.ate, cada=a.cada or 1))
    elif a.cmd == "somar":
        mostra(somar(*a.args[:3], aperta=8 if a.aperta is None else a.aperta))
    elif a.cmd == "boca":
        mostra(boca(*a.args[:3]))
    elif a.cmd == "trocar":
        mostra(trocar(*a.args[:3]))
    elif a.cmd == "sincronia":
        d = Path(a.args[0]).parent / "faixas"
        tudo = ler(a.args[0])
        soma = sum(np.pad(z, (0, max(0, len(tudo) - len(z))))[:len(tudo)] for z in map(ler, sorted(d.glob("*.wav"))))
        fora = 0
        for q, nome, dif, lim, t in sincronia(a.args[1], d, atraso(soma, tudo)):
            fora += abs(dif) > lim
            print(f"{'FORA ' if abs(dif) > lim else 'certo'} quadro {q:5} {t:8.3f}s {dif:+6.0f} ms (limite {lim:.0f})  {nome[:70]}")
        sys.exit(bool(fora))
    elif a.cmd == "pista":
        c = conferir_pista(a.args[0])
        mostra(c)
        sys.exit(bool(c["erros"]))
    elif a.cmd == "mixar":
        mostra(mixar(a.args[0], a.args[1], alvo=-14.0 if a.alvo is None else a.alvo, forcar=a.forcar))
    elif a.cmd == "conferir":
        c = conferir(a.args[0], a.args[1])
        mostra(c)
        sys.exit(bool(c["erros"]))
    elif a.cmd == "ouvir":
        for n, t, acao, frase in ouvir(a.args[0]):
            print(f"{n:5.2f} {'TROCAR' if n < 0.2 else 'ouvir ' if n < 0.3 else 'certo '} {t:7.2f}s  {acao[:58]:58} | {frase}")
    elif a.cmd == "creditos":
        print(creditos(*a.args[:2]))
    else:
        print(__doc__)
        sys.exit(2)


if __name__ == "__main__":
    main()
