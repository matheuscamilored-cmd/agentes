# HERGÉ · kit/boca · a boca que fala (v1.21, 31/12/2026)

Entra a voz pronta e o texto exato da fala; sai a boca certa em cada quadro. Sem placa de vídeo, sem crédito e em menos de 1 s de conta por fala. Aprovada pelo Matheus em 31/12/2026: *"Nossa, as bocas ficaram ótimas. Show."* A regra está no HERGÉ 8.32.

## Instalar e testar

```
bash instala.sh                                        # cria ~/boca-venv
~/boca-venv/bin/python som_boca.py --testar            # regras do português e da boca, sem áudio
```

O modelo de tempo (6,9 MB) vem em `modelo/` no repositório. Na skill ele não vem: baixa sozinho do Hugging Face na primeira vez.

## Desenho parado

1. **Marcar a boca, uma vez por desenho.** Um `pontos.json` com pontos `[x, y]` em pixels, da esquerda para a direita: `cima` (borda de cima da abertura), `baixo` (borda de baixo), `labio` (fim do lábio de baixo) e `queixo` (contorno do queixo). Boca fechada: `cima` é a linha da boca, `baixo` repete a linha e entra `"vao": 36` (quanto abre num "e", num rosto de uns 600 px). `MULHER14`, no `boca_desenho.py`, é um exemplo de marcação pronta.
2. **Conferir as formas antes de gravar:** `python falar.py formas desenho.png pontos.json folha.jpg`. Olhe se a pele ficou limpa, se o dente de cima não anda e se m/b/p fecha.
3. **Gravar:** `python falar.py video desenho.png pontos.json voz.wav "Texto exato." saida.mp4 --qps 30 --exagero 1.25`

Dentro de outro código:

```python
B = BocaDesenho(cv2.imread(desenho), **pontos)            # as formas novas levam ~0,5 s e ficam guardadas
S, T, C = boca_de('voz.wav', 'Texto exato.', 30, exagero=1.25)
quadro = B(**{k: float(v[i]) for k, v in C.items()})      # T[i] = segundo dentro da voz; fala=0 devolve o desenho original
```

## Rosto gritando, com as mãos em volta (EM TESTE)

O Matheus aprovou a fala comum; o grito ele ainda não viu. Mostre antes de usar em vídeo.

```python
from boca_grito import BocaGrito, GRITO04, boca_gritando
B = BocaGrito(cv2.imread(desenho), **GRITO04)             # GRITO04 é um exemplo de marcação, de outro desenho: marque o seu
S, T, C = boca_gritando('grito.wav', 'Sai daí!', 30)
quadro = B(**{k: float(v[i]) for k, v in C.items()})
```

O "a" é a boca escancarada do próprio desenho, e o resto fecha a partir dela. O queixo sobe por trás das mãos, que não mexem. Além da boca e do queixo, marca-se a parte do rosto que aparece entre as mãos (`janela`).

## Boneco 2D por código (`kit/palco2d`)

```python
sys.path[:0] = ['HERGE/kit/boca', 'HERGE/kit/palco2d']
import rosto2                                             # troca olho, boca e rosto do palco pelos aprovados
from boca_palco import BocaPalco
B = BocaPalco('fala.wav', 'Sai daí!', t0)                 # t0 = quando a voz entra no vídeo
gente(c, ..., fala=B(t))                                  # no lugar do volume da voz; o desenho não muda
```

## Motor do navegador (`flat.js`)

`python som_boca.py --flat falas.txt visemas.json --qps 24 --duracao 60`, com uma linha por fala: `segundo em que entra | voz.wav | texto`. Substitui o `visemas.json` do `voz.py`, que adivinhava a boca pelo volume. São as 8 formas do `flat.js`, então fica mais simples que nos outros dois.

## Folha da boca do TRITÃO

`python som_boca.py voz.wav "Texto exato." boca.json --qps 30 --quadro 290 --duracao 14` escreve o `boca.json` que antes era marcado à mão no espectro. Depois, `tritao.py boca boca.json voz.wav folha.csv` como sempre.

## Ajustes

- `exagero`: 1,25 no rosto que ameaça, 1,15 no boneco 2D, 1,05 no sussurro.
- O texto é o que a voz **diz**, não o que o roteiro queria. Se ela disse "Téo", escreva "Téo". Número por extenso.
- `S` traz cada som com começo e fim: serve para legenda, piscada e som.

## O que foi conferido e o que não foi

- Tempo dos sons em 4 falas da casa contra outro programa (wav2vec2 em português): mesma ordem e quase todos a até ~40 ms.
- **Limites:** rosto de frente ou quase; perfil não testado. Grito com a boca escancarada não serve no `boca_desenho.py`: é o `boca_grito.py`, em teste. O queixo desce e o resto do rosto fica parado, então olho e sobrancelha vêm de outro código. Boca que era fechada fica com o lábio um pouco mais simples enquanto fala.
- As formas em `flat.js` ainda não foram vistas pelo Matheus.

## De onde vem

O tempo vem do `lipsync-2d` 0.4.0 (Apache 2.0, licença em `modelo/`), que não foi treinado em português: por isso ele só diz **quando**, e quem diz **qual** som é o texto. A forma, o desenho e as regras são da casa. Ficaram de fora: Wav2Lip e Talking Head Anime (uso comercial proibido); MuseTalk, LatentSync, SadTalker e LivePortrait (rosto real ou placa forte, não testados); gerador de imagem desenhando cada boca (uns 8 min por imagem e o rosto inteiro treme).
