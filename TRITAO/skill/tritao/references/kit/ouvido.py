#!/usr/bin/env python3
"""Ouvido de máquina do TRITÃO: diz quanto um som parece com uma frase (CLAP, LAION, Apache-2.0).

Opcional. O tritao.py funciona sem ele. Precisa de `pip install onnxruntime "tokenizers<1"` e do modelo
(244 MB, grátis, de huggingface.co/Xenova/clap-htsat-unfused), que `python3 ouvido.py baixar` busca uma vez.
Não substitui o ouvido de gente: serve para jogar fora o arquivo trocado e ordenar os candidatos.

    python3 ouvido.py baixar
    python3 ouvido.py nota "a wooden door creaking open" a.wav b.wav     (frase sempre em inglês)
"""
import json, os, subprocess, sys, urllib.request
from pathlib import Path
import numpy as np

PASTA = Path(os.environ.get("TRITAO_OUVIDO", Path.home() / ".tritao" / "ouvido"))
BASE = "https://huggingface.co/Xenova/clap-htsat-unfused/resolve/main/"
ARQ = ["tokenizer.json", "onnx/audio_model.onnx", "onnx/text_model_quantized.onnx"]
SR, N, SALTO, MELS, SEG = 48000, 1024, 480, 64, 10
_s = {}


def tem():
    if not all((PASTA / a).exists() for a in ARQ):
        return False
    try:
        import onnxruntime, tokenizers  # noqa: F401
        return True
    except ImportError:
        return False


def baixar():
    for a in ARQ:
        d = PASTA / a
        if not d.exists():
            d.parent.mkdir(parents=True, exist_ok=True)
            print("baixando", a)
            urllib.request.urlretrieve(BASE + a, str(d) + ".parte")
            os.replace(str(d) + ".parte", d)
    print("ouvido pronto em", PASTA)


def _banco():
    """Banco de filtros mel (escala e norma Slaney), 50 a 14000 Hz, igual ao do treino."""
    def hz_mel(f):
        f = np.asarray(f, float)
        return np.where(f >= 1000, 15 + np.log(np.maximum(f, 1e-9) / 1000) * 27 / np.log(6.4), f * 3 / 200)
    def mel_hz(m):
        return np.where(m >= 15, 1000 * np.exp(np.log(6.4) / 27 * (m - 15)), m * 200 / 3)
    c = mel_hz(np.linspace(hz_mel(50), hz_mel(14000), MELS + 2))
    f = np.linspace(0, SR / 2, N // 2 + 1)
    d = np.diff(c)
    r = c[:, None] - f[None, :]
    b = np.maximum(0, np.minimum(-r[:-2] / d[:-1, None], r[2:] / d[1:, None]))
    return b * (2 / (c[2:] - c[:-2]))[:, None]


def _mel(x):
    alvo = SR * SEG
    if len(x) > alvo:                                      # pega o trecho mais forte de 10 s
        e = np.convolve(np.abs(x[::480]), np.ones(1000), "valid")
        i = int(e.argmax()) * 480
        x = x[i:i + alvo]
    if len(x) < alvo:
        x = np.tile(x, max(1, alvo // max(1, len(x))))
        x = np.pad(x, (0, alvo - len(x)))
    x = np.pad(x.astype("f8"), N // 2, mode="reflect")
    q = np.lib.stride_tricks.sliding_window_view(x, N)[::SALTO]
    p = np.abs(np.fft.rfft(q * (0.5 - 0.5 * np.cos(2 * np.pi * np.arange(N) / N)))) ** 2
    return (10 * np.log10(np.maximum(1e-10, p @ _banco().T))).astype("f4")


def _sessao():
    if not _s:
        import onnxruntime as ort
        from tokenizers import Tokenizer
        o = ort.SessionOptions(); o.log_severity_level = 3
        _s["a"] = ort.InferenceSession(str(PASTA / ARQ[1]), o)
        _s["t"] = ort.InferenceSession(str(PASTA / ARQ[2]), o)
        _s["k"] = Tokenizer.from_file(str(PASTA / ARQ[0]))
        if not hasattr(_s["k"], "encode"):                  # a versão 1.0 do tokenizers tirou o encode (31/12/2026)
            raise SystemExit('tokenizers novo demais: pip install "tokenizers<1"')
    return _s


def _norma(v):
    return v / np.linalg.norm(v, axis=-1, keepdims=True)


def som(arquivo):
    b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(arquivo), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"],
                       capture_output=True, check=True).stdout
    x = np.frombuffer(b, "<f4")
    s = _sessao()["a"]
    return _norma(s.run(None, {s.get_inputs()[0].name: _mel(x)[None, None]})[0][0])


def frase(textos):
    k, s = _sessao()["k"], _sessao()["t"]
    saida = []
    for t in textos:
        i = np.array([k.encode(t).ids], "i8")
        d = {"input_ids": i, "attention_mask": np.ones_like(i)}
        saida.append(s.run(None, {e.name: d[e.name] for e in s.get_inputs()})[0][0])
    return _norma(np.array(saida))


def notas(texto, arquivos):
    q = frase([texto])[0]
    return [float(som(a) @ q) for a in arquivos]


if __name__ == "__main__":
    if sys.argv[1:2] == ["baixar"]:
        baixar()
    elif sys.argv[1:2] == ["nota"] and len(sys.argv) > 3:
        for n, a in sorted(zip(notas(sys.argv[2], sys.argv[3:]), sys.argv[3:]), reverse=True):
            print(f"{n:6.3f}  {a}")
    else:
        print(__doc__)
