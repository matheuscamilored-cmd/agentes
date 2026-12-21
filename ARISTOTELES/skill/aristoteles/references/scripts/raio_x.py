#!/usr/bin/env python3
"""ARISTÓTELES · raio_x.py — mede um vídeo de referência e o nosso na MESMA régua, lado a lado.

  python3 ARISTOTELES/scripts/raio_x.py --ref ref1.mp4 [--ref-texto ref1.srt] [--ref ref2.mp4 --ref-texto ref2.srt ...]
                                        --nosso nosso.mp4 [--nosso-texto roteiro.txt | falas.json] [--json]
  python3 ARISTOTELES/scripts/raio_x.py --ref-texto ref.srt --ref-duracao 95 --nosso-texto roteiro.txt --nosso-duracao 123
  python3 ARISTOTELES/scripts/raio_x.py --testar

Mede, com o ffmpeg e sem rede: duração, cortes por minuto e o plano mais comum (mediana), o primeiro corte, a parte
em silêncio e quantas pausas, e, com o texto (legenda .srt/.vtt, roteiro da casa ou falas.json do HERGÉ): palavras
por minuto, palavras do gancho, "você" na 1ª fala, quantas perguntas, e se o fim pede algo (voto, seguir, comentar).

Com 2 ou mais referências, cada medida ganha uma leitura: PADRÃO (as referências concordam, perto da mediana: é
técnica, vale estudar) ou CASO ÚNICO (só uma faz assim: não é regra). A última coluna diz quanto o nosso está longe
da mediana das referências.

Regra que não muda: o raio-x tira a TÉCNICA (ritmo, duração, densidade de fala, onde fica a virada), nunca a obra
(personagem, frase, trilha, marca, cor de outro canal). Vídeo de referência vem de quem tem direito de baixar
(o Matheus); este script não baixa nada. Para vídeo flat da casa, o portão continua sendo o conferir.py do HERGÉ.

Ideia de origem, reescrita: zenstory-ai/drama-skills (MIT, short-drama-breakdown: medir a referência e separar o que
se repete do que é de um só) e VincFreitas/projeto-canais (PolyForm Shield 1.0.0, só a ideia: copiar a técnica,
nunca a obra).
"""
import json
import os
import re
import subprocess
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import _roteiro as R  # noqa: E402

CENA = 0.18            # limiar de mudança de cena do ffmpeg (0 a 1); 0,25 perdia o corte verde → roxo (mesma luz), medido no --testar
SILENCIO_DB = -35
SILENCIO_MIN_S = 0.4
PADRAO_FAIXA = 0.20    # as referências a até 20% da mediana delas = PADRÃO
PEDIDOS = re.compile(r"\b(comenta|comente|segue|siga|manda|mande|salva|salve|vota|vote|escolhe|escolha|decide|decida|"
                     r"um ou dois|1 ou 2|inscreve|compartilha)\b")


def _ff(args, timeout=600):
    return subprocess.run(args, capture_output=True, text=True, timeout=timeout, errors="replace")


def medir_video(cam):
    # Thomas (v6.50): só arquivo local. Caminho absoluto com "file:" na frente, para um nome que começa com "-"
    # não virar opção do ffprobe e um "http:" ou "concat:" não abrir rede nem outro arquivo.
    if not os.path.isfile(cam):
        raise SystemExit(f"vídeo não encontrado: {cam}")
    cam = "file:" + os.path.abspath(cam)
    dur = float(_ff(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", cam]).stdout.strip() or 0)
    r = _ff(["ffmpeg", "-hide_banner", "-nostats", "-i", cam, "-an", "-vf",
             "fps=10,scale=160:-2,select='gt(scene,%s)',metadata=print" % CENA, "-f", "null", "-"])
    cortes = [float(m.group(1)) for m in re.finditer(r"pts_time:([0-9.]+)", r.stderr)]
    pontos = [0.0] + cortes + [dur]
    planos = sorted(b - a for a, b in zip(pontos, pontos[1:]) if b - a > 0.05)
    s = _ff(["ffmpeg", "-hide_banner", "-nostats", "-i", cam, "-vn", "-af",
             "silencedetect=noise=%ddB:d=%s" % (SILENCIO_DB, SILENCIO_MIN_S), "-f", "null", "-"])
    sil = [float(x) for x in re.findall(r"silence_duration: ([0-9.]+)", s.stderr)]
    tem_audio = "Audio:" in s.stderr
    return {"duracao_s": round(dur, 1), "cortes": len(cortes), "cortes_por_min": round(len(cortes) / dur * 60, 1) if dur else 0,
            "plano_mediano_s": round(planos[len(planos) // 2], 2) if planos else None,
            "primeiro_corte_s": round(cortes[0], 2) if cortes else None,
            "silencio_pct": round(sum(sil) / dur * 100, 1) if dur and tem_audio else None, "pausas": len(sil) if tem_audio else None}


def medir_texto(cam, duracao):
    if cam.endswith(".json"):
        with open(cam, encoding="utf-8") as f:
            d = json.load(f)
        lista = d.get("falas", d) if isinstance(d, dict) else d
        linhas = [{"texto": x.get("texto", ""), "ini": x.get("t"), "fim": x.get("fim")} for x in lista]
    else:
        linhas = R.ler_arquivo(cam)["linhas"]
    txt = [l["texto"] for l in linhas]
    pw = sum(len(R.palavras(t)) for t in txt)
    primeira = txt[0] if txt else ""
    fim = R.sem_acento(" ".join(txt[-3:]))
    fala_s = sum((l["fim"] or 0) - (l["ini"] or 0) for l in linhas if l.get("ini") is not None and l.get("fim") is not None)
    return {"palavras": pw, "palavras_por_min": round(pw / duracao * 60) if duracao else None,
            "fala_pct": round(fala_s / duracao * 100, 1) if duracao and fala_s else None,
            "gancho_palavras": len(R.palavras(primeira)), "voce_no_gancho": bool(re.search(r"\b(voce|seu|sua|te|repara|olha)\b", R.sem_acento(primeira))),
            "perguntas": sum(t.count("?") for t in txt), "fim_pede": bool(PEDIDOS.search(fim))}


def medir(video=None, texto=None, duracao=None):
    m = medir_video(video) if video else {"duracao_s": duracao}
    dur = m.get("duracao_s") or duracao
    if texto:
        m.update(medir_texto(texto, dur))
    return m


METRICAS = [("duracao_s", "duração (s)"), ("cortes_por_min", "cortes por minuto"), ("plano_mediano_s", "plano mais comum (s)"),
            ("primeiro_corte_s", "primeiro corte (s)"), ("silencio_pct", "silêncio (% do tempo)"), ("pausas", "pausas"),
            ("palavras_por_min", "palavras por minuto"), ("fala_pct", "fala (% do tempo)"), ("gancho_palavras", "palavras do gancho"),
            ("voce_no_gancho", "\"você\" no gancho"), ("perguntas", "perguntas"), ("fim_pede", "o fim pede algo")]


def comparar(refs, nosso):
    linhas = []
    for k, nome in METRICAS:
        vals = [r.get(k) for r in refs]
        if all(v is None for v in vals) and nosso.get(k) is None:
            continue
        num = [float(v) for v in vals if isinstance(v, (int, float)) and not isinstance(v, bool)]
        leitura, dist = "", ""
        if len(num) >= 2:
            med = sorted(num)[len(num) // 2]
            perto = all(abs(v - med) <= PADRAO_FAIXA * max(abs(med), 1e-9) for v in num)
            leitura = "PADRÃO" if perto else "CASO ÚNICO"
        elif len(num) == 1:
            med = num[0]
            leitura = "uma referência só"
        else:
            med = None
            bools = [v for v in vals if isinstance(v, bool)]
            if len(bools) >= 2:
                leitura = "PADRÃO" if len(set(bools)) == 1 else "CASO ÚNICO"
        n = nosso.get(k)
        if med not in (None, 0) and isinstance(n, (int, float)) and not isinstance(n, bool):
            dist = "%+.0f%%" % ((n - med) / med * 100)
        linhas.append({"medida": nome, "refs": vals, "nosso": n, "leitura": leitura, "nosso_x_mediana": dist})
    return linhas


def imprimir(linhas, nrefs):
    print("ARISTÓTELES · raio_x · %d referência(s) x o nosso (técnica, nunca a obra)" % nrefs)
    cab = ["medida"] + ["ref %d" % (i + 1) for i in range(nrefs)] + ["nosso", "leitura", "nosso x mediana"]
    print("  " + " | ".join(cab))
    fmt = lambda v: "-" if v is None else ("sim" if v is True else ("não" if v is False else str(v)))
    for l in linhas:
        print("  " + " | ".join([l["medida"]] + [fmt(v) for v in l["refs"]] + [fmt(l["nosso"]), l["leitura"], l["nosso_x_mediana"]]))


def testar():
    import tempfile
    ok, total = 0, 0
    def conf(c, nome):
        nonlocal ok, total
        total += 1
        if c:
            ok += 1
        else:
            print("FALHOU: %s" % nome)
    with tempfile.TemporaryDirectory() as tmp:
        def video(nome, n_planos, s_plano):
            cores = ["red", "blue", "white", "black", "green", "purple", "yellow", "navy"]
            entradas, filtro = [], ""
            for i in range(n_planos):
                entradas += ["-f", "lavfi", "-i", "color=c=%s:s=160x284:r=10:d=%s" % (cores[i % len(cores)], s_plano)]
            filtro = "".join("[%d:v]" % i for i in range(n_planos)) + "concat=n=%d:v=1:a=0[v]" % n_planos
            dur = n_planos * s_plano
            entradas += ["-f", "lavfi", "-i", "sine=f=440:d=%s" % dur]
            af = "[%d:a]volume=enable='between(t,2,3)':volume=0[a]" % n_planos
            cam = os.path.join(tmp, nome)
            r = _ff(["ffmpeg", "-y", "-v", "error"] + entradas + ["-filter_complex", filtro + ";" + af, "-map", "[v]", "-map", "[a]",
                                                                  "-c:v", "libx264", "-preset", "ultrafast", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", cam])
            return cam if r.returncode == 0 else None
        a = video("a.mp4", 6, 2)
        b = video("b.mp4", 4, 3)
        conf(a and b, "o ffmpeg gerou os vídeos de teste")
        if a and b:
            ma, mb = medir_video(a), medir_video(b)
            conf(ma["cortes"] == 5 and abs(ma["duracao_s"] - 12) < 0.3, "conta 5 cortes em 12 s")
            conf(abs(ma["plano_mediano_s"] - 2) < 0.2, "plano mais comum de 2 s")
            conf(ma["silencio_pct"] and 5 < ma["silencio_pct"] < 12, "acha o silêncio de 1 s")
            conf(mb["cortes"] == 3, "conta 3 cortes no outro")
        with open(os.path.join(tmp, "r.txt"), "w", encoding="utf-8") as f:
            f.write("Repara nos óculos da vó. Quantas cabeças você conta?\nTrês.\nVocê desliga ou fica? Um ou dois.\n")
        mt = medir_texto(os.path.join(tmp, "r.txt"), 60)
        conf(mt["gancho_palavras"] == 9 and mt["voce_no_gancho"] and mt["fim_pede"] and mt["perguntas"] == 2, "texto: gancho, você, perguntas e pedido")
        refs = [{"palavras_por_min": 150, "fim_pede": True}, {"palavras_por_min": 155, "fim_pede": True}, {"palavras_por_min": 148, "fim_pede": True}]
        l = comparar(refs, {"palavras_por_min": 210, "fim_pede": False})
        conf(l[0]["leitura"] == "PADRÃO" and l[0]["nosso_x_mediana"] == "+40%", "PADRÃO e distância da mediana")
        l = comparar([{"cortes_por_min": 10}, {"cortes_por_min": 40}], {"cortes_por_min": 20})
        conf(l[0]["leitura"] == "CASO ÚNICO", "CASO ÚNICO quando as referências discordam")
    print("raio_x --testar: %d de %d" % (ok, total))
    return ok == total


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--testar":
        return 0 if testar() else 1
    refs, atual, nosso = [], None, {}
    i = 0
    while i < len(a):
        x = a[i]
        if x == "--ref":
            atual = {"video": a[i + 1]}; refs.append(atual); i += 2
        elif x == "--ref-texto":
            if atual is None or "texto" in atual:
                atual = {}; refs.append(atual)
            atual["texto"] = a[i + 1]; i += 2
        elif x == "--ref-duracao":
            atual["duracao"] = float(a[i + 1]); i += 2
        elif x == "--nosso":
            nosso["video"] = a[i + 1]; i += 2
        elif x == "--nosso-texto":
            nosso["texto"] = a[i + 1]; i += 2
        elif x == "--nosso-duracao":
            nosso["duracao"] = float(a[i + 1]); i += 2
        elif x == "--json":
            i += 1
        else:
            print("opção desconhecida: %s" % x); return 2
    mr = [medir(r.get("video"), r.get("texto"), r.get("duracao")) for r in refs]
    mn = medir(nosso.get("video"), nosso.get("texto"), nosso.get("duracao"))
    linhas = comparar(mr, mn)
    if "--json" in a:
        print(json.dumps({"referencias": mr, "nosso": mn, "comparacao": linhas}, ensure_ascii=False, indent=1))
    else:
        imprimir(linhas, len(mr))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
