# Kit do TRITÃO

**Precisa:** Python 3.10 ou mais novo, `numpy` e `ffmpeg` no PATH. O ouvido de máquina é opcional: `pip install onnxruntime "tokenizers<1"` e `python3 ouvido.py baixar` (244 MB, uma vez, em `~/.tritao/ouvido`; outra pasta pela variável `TRITAO_OUVIDO`).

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

# quadro a quadro e susto (v1.1); a boca nasce da voz (v1.2)
python3 tritao.py quadros video.mp4 folha.png --de 8.7 --ate 9.2
python3 tritao.py sincronia saida/episodio.mp4 pista.json
python3 tritao.py somar pista.json susto sons/susto.wav --aperta 8
python3 tritao.py ver fala.wav fala.png --regua
python3 tritao.py boca boca.json voz.wav folha.csv
python3 tritao.py trocar boca.json nova.wav boca_nova.json
```

- `t` é o segundo do vídeo em que o som acontece; `alinhar` diz qual ponto do som cai nele.
- `quadro` é o número do quadro e vale no lugar de `t` (o kit lê os quadros por segundo do vídeo). `atraso_ms` só para a camada que vem depois da batida.
- `falas: [{"de", "ate", "quadro", "texto"}]`: com `quadro`, a sincronia confere se a voz entra quando a boca abre.
- `boca.json` (v1.2): `{"fala", "video" ou "qps", "quadro", "duracao", "sala", "pontos": [{"som", "na_fala", "palavra"}], "fim": {"na_fala"}}`. `quadro` é o do primeiro som; `na_fala`, em segundos dentro do WAV da fala; `palavra`, o número da palavra (1, 2...), para a pausa cair no lugar certo. Pausa é um ponto com `"som": "pausa"`.
- `boca` não estica nem corta a voz. Ela escreve a folha da boca (`quadro, segundo, som, boca`), e a imagem do rosto é feita em cima dela. O `boca.json` da v1.1, com `quadro` em cada ponto, ainda abre: só o primeiro quadro é usado.
- `mixar --alvo -14.6` baixa um pouco o volume quando o susto pede folga no pico.
- `nivel` é em dB contra a **fala** (não contra o máximo do arquivo): −6 fica atrás da voz, +4 é susto.
- Todos os caminhos da pista são relativos à pasta da pista.
- `mixar` para se a pista tiver erro (`--forcar` só para teste, nunca para entregar).
- `--indice arquivo.csv` busca em outra biblioteca: colunas nome, categoria, duração, autor, licença, link.
- Os arquivos de som ficam na pasta do projeto, nunca no repositório.
- `pista` avisa quando a ação é de celular (acende, toca, vibra, liga, chega mensagem) e a `frase` do som não é de telefone (v1.3, regra do Matheus). Nesses sons, preencha a `frase`.
