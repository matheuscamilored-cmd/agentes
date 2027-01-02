# Sussurro, medo e suspense aprovados (ECO v1.11, seções 9.2.4 a 9.2.7)

Código da casa. Nenhum áudio, nenhuma voz e nenhum modelo entram no repositório.

```
pip install numpy soundfile praat-parselmouth      # e o ffmpeg
python3 pausa.py --testar
python3 brilho.py --testar
```

O `praat-parselmouth` é GPL: estes programas rodam separados, não entram dentro de software da casa.

| Arquivo | Para quê |
|---|---|
| `pausa.py receita.json saida.wav` | medo e suspense: refaz pausa, ritmo, tom e volume de cada trecho da fala |
| `brilho.py fala.wav pronta.wav` | acabamento do sussurro: ar de boca perto do microfone, sem limpar nada |
| `medo_panico.json`, `suspense_narrador.json`, `suspense_jovem.json`, `medo_assustada.json` | as receitas que passaram no ouvido do Matheus, como modelo |

Os segundos (`de`, `ate`) das receitas são das tomadas de lá: na sua, ache os cortes com o `../pronuncia/palavras.py` e mantenha ritmo, tom, ganho e pausa.

Depois de tudo, leia a fala de volta com o `palavras.py`, sem dar o texto: fala rápida embola.
