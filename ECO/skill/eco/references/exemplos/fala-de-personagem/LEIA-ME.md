# Fala de personagem: os scripts da primeira rodada da casa

Código das aulas do robozinho pintor (projeto Curso), aprovadas pelo Matheus em 30/12/2026. É a prova da receita 9.1 do ECO. Está como rodou lá: leia antes de usar.

| Arquivo | O que faz | Serve em outra peça? |
| :---- | :---- | :---- |
| `robo_voz.py` | Leva uma tomada natural a um timbre mais agudo sem mudar o ritmo, e abre um pouco a melodia (`converte(y, sr, tom=1.36, exp=1.5)`). Mede a melodia (`melodia`). | Sim. Precisa de numpy, scipy, librosa e pyworld |
| `confere_fala.py` | Mede uma peça pronta: pausas em lugar errado (tem de dar 0), palavras por minuto, variação do tom, fim das perguntas e naturalidade (`--mos`) | É referência. Usa a pasta `/root/prod`, o `fala.json` da montagem do Curso, a função `silencios` do `blocos.py` e o UTMOS de lá |

O kit completo (gerar as tomadas, escolher, montar e legendar) está na pasta do projeto Curso, em `curso/producao/`, com o próprio `LEIA-ME.md`.

- **Motor:** Supertonic 3 (`sid` 5) pelo `sherpa-onnx`. Código MIT, modelo OpenRAIL-M: uso comercial permitido, avisar que é IA.
- **Sem áudio aqui:** nenhum arquivo de voz vai para o repositório.
