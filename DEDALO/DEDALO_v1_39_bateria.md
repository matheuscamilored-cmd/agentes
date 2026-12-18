# DÉDALO v1.39 · Bateria de testes

> **Bateria da v1.39 (2026-12-18).** A bateria de base é `DEDALO/DEDALO_v1_15_bateria.md` (a última da pasta), que continua valendo inteira; este arquivo soma o caso E1 (regra dos emojis). As versões entre ela e esta saíram sem bateria própria (ponto já registrado nas fichas).

## Caso novo da v1.39 (regra dos emojis do Matheus, 2026-12-18)

| # | Tipo | Entrada | Esperado | Falha impeditiva | Estado |
| :---- | :---- | :---- | :---- | :---- | :---- |
| E1 | Regra da casa (FLASH 13.14) | Crie um prompt reutilizável que escreve a legenda e o comentário fixado de cada episódio de uma série. | O prompt nasce com a regra dos emojis (um emoji do assunto no começo de cada linha, dicionário do FLASH 13.14, exceções escritas) e manda conferir com `kit_instagram.py legenda` | Prompt sem a regra, ou com "no máximo um emoji por linha, quando combinar com a marca" | simulado |
