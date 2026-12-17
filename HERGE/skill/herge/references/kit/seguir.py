#!/usr/bin/env python3
"""HERGÉ · seguir.py — versão do Instagram que faz a pessoa SEGUIR (série + pedido de seguir).

Por quê: no Instagram o Reel vai quase todo para quem não te segue; o que vira seguidor é a promessa de
continuação (série com "parte 2"), o selo "PARTE 1" logo no 1º quadro (metade assiste sem som) e UM pedido de
seguir, falado e mostrado, ligado ao próximo episódio. O pedido entra ANTES da última fala, para o laço do fim
(última fala que emenda na 1ª) continuar funcionando.

  python3 HERGE/kit/seguir.py inserir --base PASTA --cta cta.mp3 --palavras palavras.json --texto "Me segue: ..." --saida PASTA_IG [--serie "nome"]
      Corta a voz entre a penúltima e a última fala e põe a fala de seguir no meio. Grava na PASTA_IG:
      voz_final.wav, falas.json (com a fala nova), falas_montar.json (sem ela, com os tempos já empurrados),
      visemas.json, roteiro.txt e seguir.json. palavras.json = [["Me", 0.21, 0.24], ...] (tempos da ElevenLabs).
      Com --serie, o roteiro declara "# serie: nome · parte 1" e "# final: laço": o conferir.py 1.3 confere o
      cartão (8.15); o aviso de prazo fica até o Matheus confirmar o dia da parte 2 (prazo só verdadeiro).
  FALAS_MONTAR=falas_montar.json python3 montar.py      (na PASTA_IG: o montar.py do vídeo, sem mudar nada)
  python3 HERGE/kit/seguir.py plano --ep episodio.json --quem ana --proxima "lipedema ou celulite?" [--parte 1] [--selo-x -330 --selo-y -700]
      Abre espaço no episódio para a fala de seguir (plano com o botão "Seguir" que a mão aperta, PARTE 2 e o
      tema da próxima) e põe o selo "PARTE 1" no 1º plano. Depois: eventos, som.py mixar, filmar, conferir.
  python3 HERGE/kit/seguir.py --testar
"""
import json, os, re, shutil, subprocess, sys, tempfile, wave
import numpy as np

VERSAO = "HERGÉ seguir.py 1.0 (16/12/2026, HERGÉ v1.4)"
SR, FPS = 48000, 30
AQUI = os.path.dirname(os.path.abspath(__file__))


def ler_wav(arq):
    """Qualquer áudio (mp3, wav) vira mono 48 kHz float, pelo ffmpeg."""
    tmp = tempfile.mktemp(suffix=".wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", arq, "-ac", "1", "-ar", str(SR), "-sample_fmt", "s16", tmp], check=True)
    w = wave.open(tmp); x = np.frombuffer(w.readframes(w.getnframes()), dtype=np.int16).astype(np.float32) / 32768; w.close(); os.remove(tmp)
    return x


def gravar_wav(arq, x):
    w = wave.open(arq, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()


def empurrar(f, d):
    g = dict(f); g["t"] = round(f["t"] + d, 3); g["fim"] = round(f["fim"] + d, 3)
    g["palavras"] = [dict(p, t=round(p["t"] + d, 3), fim=round(p["fim"] + d, 3)) for p in f.get("palavras", [])]
    return g


def inserir(base, cta, palavras, texto, saida, antes=None, folga=0.22, serie=None):
    os.makedirs(saida, exist_ok=True)
    FJ = json.load(open(os.path.join(base, "falas.json"), encoding="utf-8")); F = FJ["falas"]
    k = len(F) - 1 if antes is None else int(antes)
    fim_ant, ini_prox = F[k - 1]["fim"], F[k]["t"]
    c = round((fim_ant + min((ini_prox - fim_ant) / 2, 0.3)) * FPS) / FPS          # corte num quadro inteiro
    voz = ler_wav(os.path.join(base, "voz_final.wav"))
    pal = json.load(open(palavras, encoding="utf-8")) if isinstance(palavras, str) else palavras
    pal = [p for p in pal if not p[0].startswith("[")]
    a = ler_wav(cta); w0, w1 = max(0.0, pal[0][1] - 0.06), min(len(a) / SR, pal[-1][2] + 0.14)
    trecho = a[int(w0 * SR):int(w1 * SR)]
    n_seg = int(round((folga + len(trecho) / SR + folga) * FPS)) * SR // FPS                 # múltiplo de 1 quadro
    seg = np.zeros(n_seg, dtype=np.float32); i0 = int(folga * SR); seg[i0:i0 + len(trecho)] = trecho[:n_seg - i0]
    d = round(n_seg / SR, 4)
    ic = int(round(c * SR))
    gravar_wav(os.path.join(saida, "voz_final.wav"), np.concatenate([voz[:ic], seg, voz[ic:]]))
    t_cta = lambda t: round(c + folga + (t - w0), 3)
    nova = {"t": t_cta(pal[0][1]), "fim": t_cta(pal[-1][2]), "texto": texto, "quem": F[k - 1].get("quem", "narrador"), "seguir": True,
            "palavras": [{"texto": p[0], "t": t_cta(p[1]), "fim": t_cta(p[2])} for p in pal]}
    depois = [empurrar(f, d) for f in F[k:]]
    meta = {kk: vv for kk, vv in FJ.items() if kk != "falas"}
    meta["duracao"] = round(FJ.get("duracao", F[-1]["fim"]) + d, 3)
    meta["fonte"] = (FJ.get("fonte", "") + "; fala de seguir inserida por seguir.py (16/12/2026)").strip("; ")
    json.dump(dict(meta, falas=F[:k] + [nova] + depois), open(os.path.join(saida, "falas.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(dict(meta, falas=F[:k] + depois), open(os.path.join(saida, "falas_montar.json"), "w"), ensure_ascii=False, indent=1)
    # bocas: as do trecho novo saem do próprio áudio (voz.py boca), encaixadas no quadro do corte
    V = json.load(open(os.path.join(base, "visemas.json"))); v = V["v"]
    tmp = tempfile.mkdtemp()
    try:
        gravar_wav(os.path.join(tmp, "seg.wav"), seg); open(os.path.join(tmp, "r.txt"), "w").write(texto + "\n")
        subprocess.run([sys.executable, os.path.join(AQUI, "voz.py"), "boca", os.path.join(tmp, "seg.wav"), os.path.join(tmp, "r.txt"), "--saida", tmp],
                       check=True, stdout=subprocess.DEVNULL)
        vs = json.load(open(os.path.join(tmp, "visemas.json")))["v"]
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    nq = int(round(d * FPS)); vs = (vs + "X" * nq)[:nq]; qc = int(round(c * FPS))
    json.dump(dict(V, v=v[:qc] + vs + v[qc:]), open(os.path.join(saida, "visemas.json"), "w"))
    # roteiro: a fala nova entra antes da fala k
    rot = os.path.join(base, "roteiro.txt")
    if os.path.exists(rot):
        linhas = open(rot, encoding="utf-8").read().splitlines()
        alvo = F[k]["texto"].strip()
        pos = next((i for i, l in enumerate(linhas) if l.strip() == alvo), len(linhas))
        linhas.insert(pos, texto)
        linhas.insert(1, "# formato: Instagram, versão de seguir (seguir.py)")
        if serie:
            linhas.insert(2, "# serie: %s · parte 1" % serie)
            if not any(re.match(r"^#\s*final\s*:", l.strip()) for l in linhas):
                linhas.insert(3, "# final: laço")
        open(os.path.join(saida, "roteiro.txt"), "w", encoding="utf-8").write("\n".join(linhas) + "\n")
    info = {"versao": VERSAO, "corte": c, "d": d, "fala": nova, "indice": k}
    json.dump(info, open(os.path.join(saida, "seguir.json"), "w"), ensure_ascii=False, indent=1)
    return info


def _t(fala, txt):
    for p in fala["palavras"]:
        if p["texto"].lower().strip(",.?!:…").startswith(txt): return p["t"]
    return None


def plano(ep_arq, quem="ana", proxima="", parte=1, y=520, escala=1.9, cena="quarto", selo_x=-330, selo_y=-700):
    pasta = os.path.dirname(os.path.abspath(ep_arq))
    info = json.load(open(os.path.join(pasta, "seguir.json"), encoding="utf-8")); fala = info["fala"]
    ep = json.load(open(ep_arq, encoding="utf-8"))
    t0 = round(fala["t"] - 0.12, 3)
    alvo = next(p for p in ep["planos"] if p["inicio"] < t0 < p["fim"])
    t1 = alvo["fim"]; alvo["fim"] = t0
    t_me = _t(fala, "me") or fala["t"]; t_seg = _t(fala, "segue") or t_me + 0.3
    t_par = _t(fala, "parte") or t_seg + 0.5; t_doi = _t(fala, "dois") or t_par + 0.3
    fim_doi = next((p["fim"] for p in fala["palavras"] if p["texto"].lower().startswith("dois")), t_doi + 0.35)
    t_tap = round(fim_doi + 0.05, 3)   # o botão fica 1,5 s à vista ("Me segue: na parte dois") e a mão aperta no fim do "dois"
    txt = lambda t, s, x, yy, tam, cor, ef="pop", **k: dict({"tipo": "texto", "texto": s, "x": x, "y": yy, "tamanho": tam, "cor": cor, "entrada": {"t": t, "efeito": ef}}, **k)
    mais = [{"tipo": "linha", "pontos": [[-150, 0], [-106, 0]], "largura": 13, "cor": "papel", "traco": False},
            {"tipo": "linha", "pontos": [[-128, -22], [-128, 22]], "largura": 13, "cor": "papel", "traco": False}]
    botao = {"tipo": "grupo", "x": 190, "y": 40, "ate": t_tap, "entrada": {"t": round(t_me + 0.05, 3), "efeito": "pop"}, "som": "pop", "itens": [
        {"tipo": "ret", "x": 0, "y": 0, "l": 440, "a": 150, "raio": 75, "cor": "azul"}] + mais + [
        {"tipo": "texto", "texto": "Seguir", "x": 34, "y": 4, "tamanho": 78, "cor": "papel"}]}
    seguindo = {"tipo": "grupo", "x": 190, "y": 40, "de": t_tap, "entrada": {"t": t_tap, "efeito": "pop"}, "som": "acerto", "itens": [
        {"tipo": "ret", "x": 0, "y": 0, "l": 440, "a": 150, "raio": 75, "cor": "papel"},
        {"tipo": "linha", "pontos": [[-182, 2], [-156, 28], [-118, -26]], "largura": 15, "cor": "apoio1", "traco": False},
        {"tipo": "texto", "texto": "Seguindo", "x": 42, "y": 4, "tamanho": 70, "cor": "azul"}]}
    mao = {"tipo": "prefab", "nome": "mao", "x": 300, "y": 150, "escala": 0.75, "giro": -25, "cor": "pele2", "de": round(t_tap - 0.4, 3),
           "mov": [{"t": round(t_tap - 0.4, 3), "x": 560, "y": 420}, {"t": t_tap, "x": 300, "y": 150, "curva": "sai"}, {"t": round(t_tap + 0.5, 3), "x": 330, "y": 190}],
           "saida": {"t": round(t_tap + 0.7, 3), "dur": 0.25, "efeito": "encolher"}, "som": "nenhum"}
    itens = [{"tipo": "personagem", "quem": quem, "x": -250, "y": y, "escala": escala, "vista": 0.35, "entrada": {"t": round(t0 + 0.02, 3), "efeito": "pop"}, "som": "nenhum",
              "expr": [{"t": 0, "e": "feliz"}, {"t": t_tap, "e": "muito_feliz"}], "poses": [{"t": t0, "pose": "acenar"}, {"t": round(t_seg - 0.1, 3), "pose": "apontar"}]},
             botao, seguindo, mao,
             txt(t_par, "PARTE %d" % (parte + 1), 0, -600, 130, "destaque", "carimbo"),
             {"tipo": "prefab", "nome": "brilho", "x": -420, "y": -680, "escala": 0.6, "cor": "apoio2", "girar": 60, "entrada": {"t": t_doi, "efeito": "pop"}, "som": "nenhum"},
             {"tipo": "prefab", "nome": "brilho", "x": 420, "y": -540, "escala": 0.5, "cor": "apoio2", "girar": 60, "entrada": {"t": round(t_doi + 0.12, 3), "efeito": "pop"}, "som": "nenhum"}]
    if proxima:
        itens.append(txt(round(t_tap + 0.3, 3), proxima, 0, -440, min(72, int(1560 / max(1, len(proxima)))), "papel"))  # cabe na largura
    novo = {"inicio": t0, "fim": t1, "cena": cena, "entrada": {"tipo": "chicote", "dur": 0.3}, "seguir": True,
            "camera": [{"t": t0, "zoom": 1.0, "x": 0, "y": 0}, {"t": t1, "zoom": 1.05, "x": 0, "y": 0}], "camadas": [{"prof": 1, "itens": itens}]}
    ep["planos"].insert(ep["planos"].index(alvo) + 1, novo)
    # selo "PARTE 1" no 1º plano (já no 1º quadro: é a capa e o aviso de que tem continuação)
    p0 = ep["planos"][0]
    p0["camadas"].append({"hud": True, "itens": [{"tipo": "grupo", "x": selo_x, "y": selo_y, "saida": {"t": round(p0["fim"] - 0.3, 3), "dur": 0.25, "efeito": "encolher"}, "itens": [
        {"tipo": "ret", "x": 0, "y": 0, "l": 340, "a": 118, "raio": 59, "cor": "tinta"},
        {"tipo": "texto", "texto": "PARTE %d" % parte, "x": 0, "y": 4, "tamanho": 76, "cor": "apoio2"}]}]})
    ep["nome"] = ep.get("nome", "") + " · Instagram (seguir)"
    ep["falas"] = "falas.json"
    json.dump(ep, open(ep_arq, "w"), ensure_ascii=False, indent=1)
    return {"plano": [t0, t1], "toque": t_tap, "planos": len(ep["planos"])}


def testar():
    falhas = 0
    def ok(nome, cond):
        nonlocal falhas
        print(("ok    " if cond else "FALHA ") + nome); falhas += 0 if cond else 1
    tmp = tempfile.mkdtemp()
    try:
        b, s = os.path.join(tmp, "b"), os.path.join(tmp, "s"); os.makedirs(b)
        t = np.arange(int(3.0 * SR)) / SR; x = np.zeros_like(t, dtype=np.float32)
        x[int(0.2 * SR):int(1.2 * SR)] = 0.3 * np.sin(2 * np.pi * 220 * t[:int(1.0 * SR)]); x[int(1.8 * SR):int(2.8 * SR)] = 0.3 * np.sin(2 * np.pi * 330 * t[:int(1.0 * SR)])
        gravar_wav(os.path.join(b, "voz_final.wav"), x)
        F = [{"t": 0.2, "fim": 1.2, "texto": "Primeira fala.", "palavras": [{"texto": "Primeira", "t": 0.2, "fim": 0.7}, {"texto": "fala.", "t": 0.7, "fim": 1.2}]},
             {"t": 1.8, "fim": 2.8, "texto": "Última fala:", "palavras": [{"texto": "Última", "t": 1.8, "fim": 2.3}, {"texto": "fala:", "t": 2.3, "fim": 2.8}]}]
        json.dump({"falas": F, "duracao": 3.0}, open(os.path.join(b, "falas.json"), "w"))
        json.dump({"fps": 30, "v": "X" * 90}, open(os.path.join(b, "visemas.json"), "w"))
        open(os.path.join(b, "roteiro.txt"), "w").write("# t\nPrimeira fala.\nÚltima fala:\n")
        c = 0.4 * np.sin(2 * np.pi * 260 * np.arange(int(1.5 * SR)) / SR).astype(np.float32); gravar_wav(os.path.join(b, "cta.wav"), c)
        i = inserir(b, os.path.join(b, "cta.wav"), [["[warmly]", 0, 0.05], ["Me", 0.1, 0.4], ["segue:", 0.5, 1.4]], "Me segue:", s)
        f2 = json.load(open(os.path.join(s, "falas.json")))["falas"]; fm = json.load(open(os.path.join(s, "falas_montar.json")))["falas"]
        ok("fala de seguir entra antes da última", len(f2) == 3 and f2[1]["texto"] == "Me segue:" and f2[2]["texto"] == "Última fala:")
        ok("a última fala anda o tamanho do trecho", abs(f2[2]["t"] - (1.8 + i["d"])) < 1e-3)
        ok("falas_montar.json sem a fala nova", len(fm) == 2 and abs(fm[1]["t"] - f2[2]["t"]) < 1e-3)
        ok("trecho tem quadros inteiros", abs(i["d"] * FPS - round(i["d"] * FPS)) < 1e-6)
        v2 = json.load(open(os.path.join(s, "visemas.json")))["v"]
        ok("bocas crescem o mesmo tanto", len(v2) == 90 + round(i["d"] * FPS))
        w = wave.open(os.path.join(s, "voz_final.wav")); dur = w.getnframes() / SR; w.close()
        ok("voz cresce o mesmo tanto", abs(dur - (3.0 + i["d"])) < 1e-3)
        ok("roteiro ganha a fala na ordem", open(os.path.join(s, "roteiro.txt")).read().splitlines()[-2:] == ["Me segue:", "Última fala:"])
        s2 = os.path.join(tmp, "s2")
        inserir(b, os.path.join(b, "cta.wav"), [["Me", 0.1, 0.4], ["segue:", 0.5, 1.4]], "Me segue:", s2, serie="teste")
        r2 = open(os.path.join(s2, "roteiro.txt"), encoding="utf-8").read().splitlines()
        ok("--serie declara a série e o final no roteiro", "# serie: teste · parte 1" in r2 and "# final: laço" in r2)
        ep = {"planos": [{"inicio": 0, "fim": f2[2]["t"] - 0.12, "camadas": [{"prof": 1, "itens": []}]}, {"inicio": f2[2]["t"] - 0.12, "fim": 4.5, "camadas": [{"prof": 1, "itens": []}]}]}
        json.dump(ep, open(os.path.join(s, "episodio.json"), "w"))
        r = plano(os.path.join(s, "episodio.json"), proxima="tema")
        e2 = json.load(open(os.path.join(s, "episodio.json")))
        ok("plano de seguir no meio, sem buraco", len(e2["planos"]) == 3 and e2["planos"][0]["fim"] == e2["planos"][1]["inicio"] and e2["planos"][1]["fim"] == e2["planos"][2]["inicio"])
        ok("selo PARTE 1 no 1º plano", any(c.get("hud") for c in e2["planos"][0]["camadas"]))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    print(f"{VERSAO}: {falhas} falha(s)"); sys.exit(1 if falhas else 0)


def main():
    a = sys.argv[1:]
    if "--testar" in a: return testar()
    opc, pos, i = {}, [], 0
    while i < len(a):
        if a[i].startswith("--"): opc[a[i][2:]] = a[i + 1]; i += 2
        else: pos.append(a[i]); i += 1
    if pos[:1] == ["inserir"]:
        print(json.dumps(inserir(opc["base"], opc["cta"], opc["palavras"], opc["texto"], opc["saida"], opc.get("antes"), serie=opc.get("serie")), ensure_ascii=False))
    elif pos[:1] == ["plano"]:
        print(json.dumps(plano(opc["ep"], opc.get("quem", "ana"), opc.get("proxima", ""), int(opc.get("parte", 1)), float(opc.get("y", 520)), float(opc.get("escala", 1.9)), opc.get("cena", "quarto"), float(opc.get("selo-x", -330)), float(opc.get("selo-y", -700))), ensure_ascii=False))
    else:
        print(__doc__); sys.exit(1)


if __name__ == "__main__":
    main()
