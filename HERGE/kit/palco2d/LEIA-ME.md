# Palco 2D em Skia (HERGÉ v1.17, seção 8.27)

O motor do estilo 2D que o Matheus aprovou em 29/12/2026: contorno escuro grosso, luz de recorte colorida, noite roxa com luz
quente, rosto que reage, boca que mexe na fala, textura de papel e legenda grande com a palavra da vez colorida. Foi com ele que
saíram 11 vídeos de terror de cerca de 1min45. Tudo desenhado por código: sem gerador de imagem, sem crédito, sem 3D.

## Preparar

```
pip install skia-python numpy          # voz.py pede também: edge-tts soundfile
apt-get install libegl1 libgles2       # na nuvem (sem isso o skia não abre)
```

As fontes saem de `../fontes/` (Lilita One e Barlow Condensed 800). Se houver `~/.fonts/BarlowCondensed-Black.ttf`, ela é usada.

## Um episódio

`PALCO_RAIZ` é a pasta que guarda os episódios (padrão: a pasta atual). Cada episódio é uma pasta com `cenas.py` e `linha.json`.

1. `voz.py roteiro.txt epNN/` grava a narração grátis e cria `linha.json` (tempo de cada palavra e força da voz, que move a boca).
   Outra voz (ECO, Chatterbox, ElevenLabs): monte o mesmo `linha.json` com os tempos dela.
2. `epNN/cenas.py`: cada cena é uma função `sNN(c, t, l)`. Copie `exemplo/cenas.py`.
3. `python3 ver.py epNN folha.png 1 5 9` mostra quadros soltos. Olhar antes de gerar.
4. `python3 fiscal.py epNN` (braço torto, osso esticado, pulo) e `python3 fura_manga.py epNN` (manga que pisca).
5. `python3 render.py epNN` gera tudo; `python3 render.py epNN 3 7` refaz só essas cenas (`idx.py epNN s03` diz o número).
   Sai sem som. Medido numa nuvem de 4 núcleos: cerca de 10 min para 1min45. Variável `NUCLEOS` muda quantos usa.
6. `bash tira.sh epNN tira.png "12.5:8"` mostra 12 quadros SEGUIDOS (é assim que se vê movimento errado).
7. Som pelo `../som.py`; capa por `capa.py` (função `capa`, com `nome='serie_ep01'` para o arquivo não se repetir) ou pelo `../capa.py`.

Teste sem voz nem rede: `cd HERGE/kit/palco2d && python3 exemplo/fazer_linha.py && python3 ver.py exemplo folha.png 0.5 3.4 5.6`
(`exemplo/folha_exemplo.jpg` mostra o que deve sair).

## O que tem dentro

| Arquivo | O que é |
| :---- | :---- |
| `palco.py` | tinta, luz, câmera, fundo, grão, legenda |
| `gente.py` | nove pessoas prontas (`VOCE`, `VO`, `PRIMA`, `NAMO`, `TIO`, `TIA`, `MAE`, `PAI`, `AVO`), `pessoa(...)` para criar outra, expressões, mãos, `anda` e `pisa` |
| `sinistro.py`, `monstro.py` | o rosto que dá medo (`sinistro=dict(barba=0)` na pessoa; nunca `dict()` vazio, que não liga), a cara da coisa, dedos longos |
| `cenario.py`, `cena.py` | parede, janela, corredor, quadro, celular, cartão de voto, botão de seguir |
| `MOVIMENTO_PALCO.md` | receitas de braço, passo e corrida; ler antes de animar gente |

Limites: personagem quase sempre de frente; de lado, use `../movimento/`. A classe `Ep` casa a fala com a boca pelo id da fala.
