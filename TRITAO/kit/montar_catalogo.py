#!/usr/bin/env python3
"""Monta catalogo/fsd50k_cc0.csv.gz a partir da ficha oficial do FSD50K (só o que é CC0).

Só precisa rodar de novo se a base mudar. Baixe antes, de huggingface.co/datasets/Fhrozen/FSD50k
(resolve/main/...): dev.csv, eval.csv, {dev,eval}_clips_info_FSD50K.json, pp_pnp_ratings_FSD50K.json,
e gere tam.json = {id: [dev|eval, bytes]} pela lista de arquivos da API (?recursive=true).

    python3 montar_catalogo.py <pasta das fichas> <saida.csv.gz>
"""
import csv, gzip, html, io, json, re, sys
from pathlib import Path

SINTETICO = re.compile(r"\b(synth\w*|sfxr|bfxr|8-?bit|chiptune|generated|csound|supercollider|vst|oscillator|"
                       r"computer-?generated|fm-?synthesis|modular|pure-?data|electronic)\b", re.I)


def limpar(t, n):
    t = html.unescape(re.sub(r"<[^>]+>", " ", t or ""))
    t = re.sub(r"https?://\S+|\S+@\S+", " ", t)
    t = re.sub(r"\s+", " ", t).strip()
    return t[:n].rsplit(" ", 1)[0] if len(t) > n else t


def main(pasta, saida):
    p = Path(pasta)
    notas = json.loads((p / "pp_pnp_ratings_FSD50K.json").read_text())
    tam = json.loads((p / "tam.json").read_text())
    linhas = []
    for parte in ("dev", "eval"):
        rot = {r["fname"]: r["labels"] for r in csv.DictReader(open(p / f"{parte}.csv"))}
        ficha = json.loads((p / f"{parte}_clips_info_FSD50K.json").read_text())
        for i, f in ficha.items():
            if "publicdomain/zero" not in f["license"]:
                continue
            # nota humana: PP (1.0) = o som do rotulo aparece claro e na frente; so existe na parte dev
            medias = [sum(x for x in v if x >= 0) / max(1, len([x for x in v if x >= 0]))
                      for v in notas.get(i, {}).values()]
            nota = f"{max(medias):.2f}" if medias else ""
            texto = " ".join([f["title"], f["description"], " ".join(f["tags"])])
            linhas.append([i, parte, f"{max(0, (tam[i][1] - 44) / 88200):.2f}" if i in tam else "",
                           rot.get(i, "").replace(",", "|"), nota,
                           "s" if SINTETICO.search(texto) else "", limpar(f["title"], 90), f["uploader"],
                           "|".join(f["tags"])[:160], limpar(f["description"], 140)])
    linhas.sort(key=lambda r: int(r[0]))
    b = io.StringIO()
    w = csv.writer(b, lineterminator="\n")
    w.writerow("id parte seg rotulos nota sintetico titulo autor etiquetas descricao".split())
    w.writerows(linhas)
    with open(saida, "wb") as bruto, gzip.GzipFile(fileobj=bruto, mode="wb", mtime=0, compresslevel=9) as g:
        g.write(b.getvalue().encode())
    print(len(linhas), "sons CC0;", sum(1 for r in linhas if r[5]), "com sinal de som feito em sintetizador;",
          Path(saida).stat().st_size // 1024, "KB")


if __name__ == "__main__":
    main(*sys.argv[1:3])
