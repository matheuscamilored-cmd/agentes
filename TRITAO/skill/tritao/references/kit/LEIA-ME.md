# Kit do TRITÃO

**Precisa:** Python 3.10 ou mais novo, `numpy` e `ffmpeg` no PATH. O ouvido de máquina é opcional: `pip install onnxruntime tokenizers` e `python3 ouvido.py baixar` (244 MB, uma vez, em `~/.tritao/ouvido`; outra pasta pela variável `TRITAO_OUVIDO`).

```
python3 tritao.py --testar
python3 tritao.py buscar "porta rangendo" --ouvir 9 --max 6
python3 tritao.py buscar "couro" --en "leather creak glove" --frase "leather creaking"
python3 tritao.py trazer passo.wav --fonte bigsoundbank --autor "Joseph Sardin" --licenca "CC0 1.0" --link https://...
python3 tritao.py ver sons/398746.wav desenho.png
python3 tritao.py pista pista.json
python3 tritao.py ouvir pista.json
python3 tritao.py mixar pista.json saida/episodio.mp4
python3 tritao.py conferir saida/episodio.mp4 pista.json
python3 tritao.py creditos pista.json CREDITOS.md
```

- `t` é o segundo do vídeo em que o som acontece; `alinhar` diz qual ponto do som cai nele.
- `nivel` é em dB contra a **fala** (não contra o máximo do arquivo): −6 fica atrás da voz, +4 é susto.
- Todos os caminhos da pista são relativos à pasta da pista.
- `mixar` para se a pista tiver erro (`--forcar` só para teste, nunca para entregar).
- `--indice arquivo.csv` busca em outra biblioteca: colunas nome, categoria, duração, autor, licença, link.
- Os arquivos de som ficam na pasta do projeto, nunca no repositório.
