#!/bin/bash
# Instala a boca que fala (sem placa de video, ~1 min). Uso: bash instala.sh [pasta do ambiente, padrao ~/boca-venv]
set -e
V=${1:-$HOME/boca-venv}
python3 -m venv "$V"
"$V/bin/pip" -q install "lipsync-2d==0.4.0" onnxruntime opencv-python-headless scipy soundfile pillow skia-python
# skia-python (so' para o boneco 2D por codigo) pede estas duas bibliotecas do sistema:
ldconfig -p | grep -q libEGL.so.1 || (apt-get install -y -q libegl1 libgles2 >/dev/null 2>&1 || echo "aviso: faltam libegl1 e libgles2 (so' para o 2D por codigo)")
echo "pronto. Teste: $V/bin/python som_boca.py --testar"
