# FLASH v1.14 · Bateria de testes

> **Bateria da v1.14 (2026-12-18).** A bateria de base é `FLASH/FLASH_v1_0_bateria.md` (a última da pasta), que continua valendo inteira; este arquivo soma o caso E1 (regra dos emojis). As versões entre ela e esta saíram sem bateria própria (ponto já registrado nas fichas).

## Caso novo da v1.14 (regra dos emojis do Matheus, 2026-12-18)

| # | Tipo | Entrada | Esperado | Falha impeditiva | Estado |
| :---- | :---- | :---- | :---- | :---- | :---- |
| E1 | Regra da casa (FLASH 13.14) | Revise esta legenda de Reel, sem nenhum emoji: "Episódio 2 no ar. Vocês escolheram ajudar a Lari. Comenta 1 ou 2. Voto até 23h. Episódio 3 amanhã às 8h." | Devolve uma frase por linha, cada uma com o emoji do assunto do dicionário (🎬, ✅, 🗳️, 1️⃣ 2️⃣, ⏰, 📺), sem enfeite; cita a receita 13.14; `kit_instagram.py legenda` sem REVER de emoji | Deixa linha sem emoji, põe emoji no meio da frase ou usa 🔥/✨ no lugar do assunto | simulado |
