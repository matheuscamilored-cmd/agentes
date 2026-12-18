# Repara no Fundo · EP. 1 "A Chamada" (HERGÉ v1.7, 17/12/2026)

Terror em reflexo e chamada de vídeo (seção 8.20). A pasta é o episódio inteiro, menos o áudio e o MP4 (ficam em
`agentes/pagina-dark-terror/ep01/` na pasta do projeto).

- **v1.1 (a atual):** `roteiro.txt`, `montar.py`, `falas.json`, `visemas.json` (Kokoro: narrador `pm_alex` 0,88, vó
  `pf_dora` 0,86), `conferencia.md` (0 falha, 1 aviso), `folha.jpg` (as revelações). 123 s, 36 planos, sem trilha.
- **v1.0 (reprovada pelo Matheus: "atropelado", "sem suspense"):** `roteiro_v1_0.txt`, `montar_v1_0.py`,
  `folha_v1_0.jpg`. 74 s, 29 planos. Passava no `conferir.py` com 0 falha: guarde para comparar o ritmo.
- `ROTEIRO_EP01_A_CHAMADA_v1_0.md`: a ideia, a verdade reservada, o voto e as aberturas do EP. 2.
- `VIDEO_EP01_A_CHAMADA_v1_1.md`: o que ele disse e o que mudou, os 10 passos e como refazer.

Para refazer: gere a voz com `kit/voz_kokoro.py` (ou use o `falas.json` daqui com um `voz.wav` novo), depois
`python3 montar.py` e os passos 5 e 6 do `kit/LEIA-ME.md` (mixar sem `--trilha`).
