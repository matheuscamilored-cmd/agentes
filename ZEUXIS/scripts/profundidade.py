#!/usr/bin/env python3
"""ZÊUXIS · profundidade.py — prepara a foto para a câmera andar dentro dela (modelos/camera.js).

Uso:
  python3 ZEUXIS/scripts/profundidade.py mapa foto.png [outra.png ...] --modelo model.onnx [--saida pasta]
  python3 ZEUXIS/scripts/profundidade.py encaixe apagada.png acesa.png
  python3 ZEUXIS/scripts/profundidade.py ordem apagada.png acesa.png --primeiro X,Y [--saida pasta]
  python3 ZEUXIS/scripts/profundidade.py --testar

mapa     mede a distância de cada ponto da foto e grava <nome>-prof.webp (claro = perto), 1024 px no lado maior, uns 6 KB.
encaixe  mede quanto a segunda foto escorregou em relação à primeira. Até 2 px dá para trocar uma pela outra sem ninguém ver.
ordem    acha o que acendeu de uma foto para a outra e grava <nome>-ordem.webp: escuro acende primeiro, branco por último
         (o céu). Começa pelo que está mais perto de --primeiro (o ponto do assunto, em pixels da foto).

Pede numpy e opencv-python-headless; só o "mapa" pede também onnxruntime e o modelo. Instale numa pasta à parte
(python3 -m venv /tmp/prof), nunca dentro do repositório. O modelo é o Depth Anything V2 Small (Apache-2.0, 99 MB; os
tamanhos Base e Large têm licença não comercial: não use):
  https://huggingface.co/onnx-community/depth-anything-v2-small/resolve/main/onnx/model.onnx
A foto não sai do computador: a conta é feita nele, uns 3 s por foto.
"""
import argparse, os, sys, tempfile


def bibliotecas():
    try:
        import cv2, numpy
    except ImportError:
        sys.exit("falta numpy e opencv: python3 -m venv /tmp/prof && /tmp/prof/bin/pip install numpy opencv-python-headless onnxruntime")
    return cv2, numpy


def abrir(caminho):
    cv2, _ = bibliotecas()
    im = cv2.imread(caminho, cv2.IMREAD_COLOR)
    if im is None:
        sys.exit(f"não consegui abrir a foto: {caminho}")
    return im


def acabar(d, lado=1024):
    """Engorda um pouco o que está perto (a borda não rasga), alisa e reduz."""
    cv2, np = bibliotecas()
    d = (np.clip(d, 0, 1) * 255).astype("uint8")
    d = cv2.dilate(d, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5)))
    d = cv2.GaussianBlur(d, (0, 0), 1.6)
    h, w = d.shape
    k = min(1, lado / max(h, w))
    return cv2.resize(d, (round(w * k), round(h * k)), interpolation=cv2.INTER_AREA)


def medir(im, sessao):
    cv2, np = bibliotecas()
    h, w = im.shape[:2]
    k = 1036 / max(h, w)
    W, H = max(14, round(w * k / 14) * 14), max(14, round(h * k / 14) * 14)
    x = np.power(im / 255.0, 0.55)                       # clareia a foto de noite só para a medida
    x = cv2.resize(x, (W, H), interpolation=cv2.INTER_AREA)[:, :, ::-1]
    x = ((x - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]).transpose(2, 0, 1)[None].astype("float32")
    d = sessao.run(None, {sessao.get_inputs()[0].name: x})[0].squeeze()
    d = (d - d.min()) / max(1e-6, float(d.max() - d.min()))
    return cv2.resize(d, (w, h), interpolation=cv2.INTER_CUBIC)


def encaixe(a, b, lado=300):
    """Maior escorregão entre as duas fotos, em pixels, medido em quadrados espalhados."""
    cv2, np = bibliotecas()
    if a.shape != b.shape:
        return None
    borda = lambda im: cv2.Laplacian(cv2.GaussianBlur(np.sqrt(cv2.cvtColor(im, cv2.COLOR_BGR2GRAY).astype("float32")), (0, 0), 1.5), cv2.CV_32F)
    ga, gb = borda(a), borda(b)
    h, w = ga.shape
    lado = min(lado, h, w)
    pior = 0.0
    for y in range(0, h - lado + 1, lado):
        for x in range(0, w - lado + 1, lado):
            pa, pb = ga[y:y + lado, x:x + lado], gb[y:y + lado, x:x + lado]
            if pa.std() < 0.05:                          # céu liso não tem o que medir
                continue
            (dx, dy), certeza = cv2.phaseCorrelate(pa, pb)
            if certeza > 0.05:
                pior = max(pior, (dx * dx + dy * dy) ** 0.5)
    return pior


def ordem(a, b, primeiro, minimo=350):
    """Mapa da ordem em que cada luz acende. Devolve (mapa 0..1, quantas luzes)."""
    cv2, np = bibliotecas()
    A, B = a.astype("float32"), b.astype("float32")
    quente = np.clip((B[:, :, 2] - B[:, :, 0]) - (A[:, :, 2] - A[:, :, 0]), 0, 255)
    m = cv2.dilate((cv2.GaussianBlur(quente, (0, 0), 3) > 38).astype("uint8"), np.ones((9, 9), "uint8"))
    n, rot, dados, centros = cv2.connectedComponentsWithStats(m)
    luzes = [i for i in range(1, n) if dados[i][4] > minimo]
    if not luzes:
        return np.ones(m.shape, "float32"), 0
    luzes.sort(key=lambda i: float(np.hypot(centros[i][0] - primeiro[0], centros[i][1] - primeiro[1])))
    valor, livre = np.ones(m.shape, "float32"), np.ones(m.shape, "uint8")
    for k, i in enumerate(luzes):
        valor[rot == i] = 0.06 + 0.72 * (k / max(1, len(luzes) - 1))
        livre[rot == i] = 0
    dist, dono = cv2.distanceTransformWithLabels(livre, cv2.DIST_L2, 5, labelType=cv2.DIST_LABEL_PIXEL)
    tabela = np.ones(int(dono.max()) + 1, "float32")
    tabela[dono[livre == 0]] = valor[livre == 0]
    f = np.clip((dist - 26) / 70, 0, 1)                  # em volta de cada luz o clarão acende junto; longe, por último
    f = f * f * (3 - 2 * f)
    return cv2.GaussianBlur((tabela[dono] * (1 - f) + f).astype("float32"), (0, 0), 7), len(luzes)


def gravar(im, pasta, foto, fim):
    cv2, _ = bibliotecas()
    os.makedirs(pasta, exist_ok=True)
    destino = os.path.join(pasta, os.path.splitext(os.path.basename(foto))[0] + fim)
    if not cv2.imwrite(destino, im, [cv2.IMWRITE_WEBP_QUALITY, 90]):
        sys.exit(f"não consegui gravar {destino}")
    print(f"{destino}  {im.shape[1]} x {im.shape[0]}  {os.path.getsize(destino) // 1024 or 1} KB")
    return destino


def testar():
    cv2, np = bibliotecas()
    sorte = np.random.default_rng(7)
    noite = cv2.GaussianBlur(sorte.integers(0, 90, (600, 900, 3)).astype("uint8"), (0, 0), 1.2)
    acesa = noite.copy()
    for x, y in ((200, 300), (500, 300), (800, 300)):
        cv2.rectangle(acesa, (x - 25, y - 25), (x + 25, y + 25), (40, 170, 250), -1)
    corrida = np.roll(noite, 9, axis=1)
    mapa, n = ordem(noite, acesa, (180, 300))
    vazio, zero = ordem(noite, noite, (0, 0))

    class Falsa:                                         # no lugar do modelo: metade direita perto
        def get_inputs(self):
            return [type("E", (), {"name": "x"})]

        def run(self, _, e):
            h, w = e["x"].shape[2:]
            d = np.zeros((1, h, w), "float32"); d[:, :, w // 2:] = 5
            return [d]

    d = medir(noite, Falsa())
    pronto = acabar(d)
    with tempfile.TemporaryDirectory() as t:
        saiu = gravar(pronto, t, "/x/cidade.png", "-prof.webp")
        volta = cv2.imread(saiu, 0)
        casos = [
            ("foto igual encaixa", encaixe(noite, noite) < 0.5),
            ("escorregão de 9 px aparece", abs(encaixe(noite, corrida) - 9) < 1),
            ("tamanhos diferentes não encaixam", encaixe(noite, noite[:500]) is None),
            ("acha as três luzes", n == 3),
            ("a mais perto do assunto acende primeiro", mapa[300, 200] < mapa[300, 500] < mapa[300, 800]),
            ("longe das luzes acende por último", mapa[40, 40] > 0.95),
            ("sem diferença, nada acende antes", zero == 0 and float(vazio.min()) == 1.0),
            ("profundidade no tamanho da foto, de 0 a 1", d.shape == noite.shape[:2] and d[300, 100] < 0.1 and d[300, 800] > 0.9),
            ("mapa gravado e legível", volta is not None and volta.shape == pronto.shape and volta[300, 800] > 200 > 60 > volta[300, 100]),
        ]
    for nome, ok in casos:
        print(("ok    " if ok else "FALHA ") + nome)
    certos = sum(bool(ok) for _, ok in casos)
    print(f"{certos} de {len(casos)} testes passaram")
    sys.exit(0 if certos == len(casos) else 1)


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("acao", nargs="?", choices=("mapa", "encaixe", "ordem"))
    p.add_argument("fotos", nargs="*")
    p.add_argument("--modelo"); p.add_argument("--saida", default="."); p.add_argument("--primeiro")
    p.add_argument("--testar", action="store_true")
    o = p.parse_args()
    if o.testar:
        testar()
    if not o.acao or not o.fotos:
        p.error("diga a ação (mapa, encaixe ou ordem) e a foto")
    if o.acao == "mapa":
        if not o.modelo or not os.path.isfile(o.modelo):
            sys.exit("falta o modelo: baixe o model.onnx (endereço no topo deste arquivo) e passe em --modelo")
        try:
            import onnxruntime
        except ImportError:
            sys.exit("falta onnxruntime: /tmp/prof/bin/pip install onnxruntime")
        s = onnxruntime.InferenceSession(o.modelo, providers=["CPUExecutionProvider"])
        for f in o.fotos:
            gravar(acabar(medir(abrir(f), s)), o.saida, f, "-prof.webp")
        return
    if len(o.fotos) != 2:
        p.error("passe duas fotos: a apagada e a acesa")
    a, b = map(abrir, o.fotos)
    e = encaixe(a, b)
    if e is None:
        sys.exit("FALHA: as duas fotos têm tamanhos diferentes")
    print(f"encaixe: {e:.1f} px no pior trecho" + ("" if e <= 2 else "  FALHA: peça de novo com a mesma câmera e o mesmo enquadramento"))
    if o.acao == "ordem":
        try:
            x, y = (float(v) for v in o.primeiro.split(","))
        except (AttributeError, ValueError):
            p.error("--primeiro X,Y é o ponto do assunto na foto, em pixels")
        cv2, _ = bibliotecas()
        m, n = ordem(a, b, (x, y))
        print(f"{n} luzes, da mais perto para a mais longe do assunto")
        gravar(cv2.resize((m * 255).astype("uint8"), None, fx=0.5, fy=0.5, interpolation=cv2.INTER_AREA), o.saida, o.fotos[0], "-ordem.webp")
    sys.exit(0 if e <= 2 else 1)


if __name__ == "__main__":
    main()
