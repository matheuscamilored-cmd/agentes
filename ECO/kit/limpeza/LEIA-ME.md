# Limpeza: tirar chiado e craquelado da voz (ECO, seção 15)

Nasceu em 01/01/2027, no vídeo de terror em que o Matheus ouviu *"um chiado por trás do áudio. Um craquelar"*. **Estado: aprovado de ouvido, no jeito "gravada limpa".** No mesmo dia ele ouviu a mesma fala em três versões e escolheu a 3: *"Acho que a 3 tá melhor mesmo (...) pra gente usar assim todos os que a gente fizer. Sem esse chiado, só se a gente for amador."*

## O padrão: amostra limpa, fala sem filtro

1. `python3 limpa.py medir amostra.wav`. Com `vogal` em −27 dB ou menos e `estalos` 0, está pronta.
2. Se não, `python3 limpa.py amostra.wav amostra_limpa.wav`, **uma vez por voz**. A original fica guardada. Faça o mesmo com a fala-guia de cada emoção, com o texto ao lado.
3. Grave toda fala nova **a partir da amostra limpa**. O VoxCPM2 copia o chiado da amostra e ainda aumenta; sem ele na amostra, a fala nasce limpa.
4. Meça a fala. Não passe filtro nela.

| Mesma frase, mesma semente | `vogal` | `esse` | `estalos` |
| :---- | :---- | :---- | :---- |
| Amostra de antes (duas gravações) | −11,8 e −12,9 dB | +9,4 e +8,5 dB | 5 e 10 |
| **Amostra limpa** | **−33,1 e −37,3 dB** | **−5,1 e −8,7 dB** | **0 e 0** |

O timbre ficou parecido com o original como antes (0,79 e 0,84; antes, 0,77 e 0,88). A atuação pode mudar um pouco: ouça as falas-chave. Ele ouviu **uma** fala, de **uma** voz; nas outras vale a medida e o ouvido dele.

**Filtrar a fala pronta** (abaixo) é reserva, para gravação que não dá para refazer. Foi a versão 2, que ele ouviu e não escolheu; não disse o que achou dela.

## A ferramenta

- `python3 limpa.py medir fala.wav` mede sem mexer.
- `python3 limpa.py fala.wav fala_limpa.wav` limpa. A original fica, o tempo não muda e a boca já feita continua valendo.
- Uma fala por vez, **antes** de mixar. Instale `numpy scipy soundfile`.
- **Sussurro:** nele o ar é a voz. Sem aviso, a ferramenta mede a corda vocal e para. Com `--sussurro`, tira só estalo, grave e agudo extremos.

## O que se descobriu

1. **O chiado estava dentro da voz**, de 4,5 a 9,5 mil Hz, por baixo das vogais. A amostra da voz já trazia, e a fala gerada copiou. Na pausa ele quase some (−84 dB antes de limpar), então **medir só a pausa não acha**: meça atrás da vogal.
2. **O craquelado eram estalinhos** acima de 15 mil Hz, 53 em 30 falas, e mais três efeitos de biblioteca sujos. O rachado grave do narrador é dele, e ficou.
3. **O S espirrava** até 13 dB acima da vogal.
4. **A mixagem piorava:** passar de mono para estéreo com `-ac 2`, no ffmpeg, tira 3 dB, e o limitador trabalhava 3 dB a mais. Use `pan=stereo|c0=c0|c1=c0`.

| Medida | Antes | Depois | Vozes limpas da casa |
| :---- | :---- | :---- | :---- |
| `vogal`: agudo atrás da vogal | −10 a −28 dB | −32 a −34 dB | −27 a −36 dB |
| `esse`: S contra a vogal | até +13 dB | −3 a −10 dB | −5 a −15 dB |
| `estalos` nas 30 falas | 53 | 0 | 0 |

No vídeo inteiro: agudo atrás da vogal de −22,3 para −33,3 dB, e amostras no teto do limitador de 3.235 para 858.

## Cuidados ao filtrar uma fala pronta

- **Se a voz parecer abafada,** suba de 3 a 4 dB os tetos do meio em `ALVO` (as faixas de 4,5 a 8,5 mil Hz) antes de mexer no resto.
- Confira o começo das falas com T, P e K, e leia de volta com o Whisper.
- **Efeito de biblioteca com fundo sujo** é com o TRITÃO: outro arquivo primeiro; depois o `limpa: true` da pista.
