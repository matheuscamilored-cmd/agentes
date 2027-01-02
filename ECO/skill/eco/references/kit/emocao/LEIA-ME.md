# Sussurro, medo, suspense e choro (ECO, seções 9.2.4 a 9.2.7)

Código da casa. Nenhum áudio, nenhuma voz e nenhum modelo entram no repositório.

```
pip install numpy soundfile praat-parselmouth      # e o ffmpeg
python3 pausa.py --testar
python3 firme.py --testar
python3 brilho.py --testar
python3 sombra.py --testar
```

O `praat-parselmouth` é GPL: estes programas rodam separados, não entram dentro de software da casa.

| Arquivo | Para quê |
|---|---|
| `pausa.py receita.json saida.wav` | medo, suspense e choro: refaz pausa, ritmo, tom e volume de cada trecho da fala. Recusa receita com tremor |
| `firme.py fala.wav firme.wav 0.4` | tira o tremor que o gerador já trouxe, sem mexer na melodia. `medir` só mede |
| `sombra.py fala.wav saida.wav 0.3` | só o narrador do terror (9.2.9): 30% da sombra aprovada, uma vez só |
| `brilho.py fala.wav pronta.wav` | acabamento do sussurro: ar de boca perto do microfone, sem limpar nada |
| `choro_forte.json`, `medo_panico.json`, `suspense_narrador.json`, `suspense_jovem.json` | as receitas que passaram no ouvido do Matheus, como modelo |
| `medo_assustada.json` | **em teste:** sem tremor e com "eu vi" na mesma frase. A de antes travava; esta ele ainda não ouviu |

**Sem filtro (desde a v1.13).** O `pausa.py` não corta o grave nem comprime: põe um volume fixo. Trecho só com `de`, `ate` e `pausa` sai com o som exato da gravação.

**Em revisão:** o Matheus ouviu *"um eco robotizado"* no choro, no medo e no suspense. São suspeitos o `firme.py` e o `ritmo` e o `tom` do `pausa.py`. Até ele ouvir de novo, mexa só em pausa e volume.

**Zero tremor (desde a v1.12).** Ele disse: *"zero nada tremendo"*. Nenhum programa daqui põe tremor na voz.

**Choro:** `firme.py` a 0.4, depois `pausa.py choro_forte.json`, depois a limpeza (`../limpeza/limpa.py`). A `fungada.wav` é uma só, de nariz, de banco livre; a que ele aprovou é a "Sniffles_03" (Freesound 346679, CC0). O som não vem no repositório; sem ela, apague o campo `funga`.

Os segundos (`de`, `ate`) das receitas são das tomadas de lá: na sua, ache os cortes com o `../pronuncia/palavras.py` e mantenha ritmo, tom, ganho e pausa.

Depois de tudo, leia a fala de volta com o `palavras.py`, sem dar o texto: fala rápida embola.
