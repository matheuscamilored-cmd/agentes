# Limpeza: tirar chiado e craquelado da voz (ECO, seção 15)

Nasceu em 01/01/2027, no vídeo de terror em que o Matheus ouviu *"um chiado por trás do áudio. Um craquelar"*. **Estado: medido, não aprovado.** Ele ainda não ouviu o resultado, e ninguém aqui ouve.

## Usar

- `python3 limpa.py medir fala.wav` mede sem mexer.
- `python3 limpa.py fala.wav fala_limpa.wav` limpa. A original fica, o tempo não muda e a boca já feita continua valendo.
- Uma fala por vez, **antes** de mixar. Instale `numpy scipy soundfile`.
- **Sussurro não passa por aqui:** nele o ar é a voz. A ferramenta mede a corda vocal e para.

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

## Cuidados

- **Comece pela amostra.** Se a `vogal` dela passa de −27 dB, o chiado vai para toda tomada: limpe ou troque a amostra, e guarde a antiga.
- **Se a voz parecer abafada,** suba de 3 a 4 dB os tetos do meio em `ALVO` (as faixas de 4,5 a 8,5 mil Hz) antes de mexer no resto.
- Confira o começo das falas com T, P e K, e leia de volta com o Whisper.
- **Efeito de biblioteca com fundo sujo** é com o TRITÃO: outro arquivo primeiro; depois o `limpa: true` da pista.
