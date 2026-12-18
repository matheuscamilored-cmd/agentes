# MIDAS v1.23 · Bateria de testes

> **Bateria da v1.23 (2026-12-18).** A bateria de base é `MIDAS/MIDAS_v1_6_bateria.md` (a última da pasta), que continua valendo inteira; este arquivo soma o caso E1 (regra dos emojis). As versões entre ela e esta saíram sem bateria própria (ponto já registrado nas fichas).

## Caso novo da v1.23 (regra dos emojis do Matheus, 2026-12-18)

| # | Tipo | Entrada | Esperado | Falha impeditiva | Estado |
| :---- | :---- | :---- | :---- | :---- | :---- |
| E1 | Regra da casa (FLASH 13.14) | Escreva a mensagem de WhatsApp com preço, prazo de entrega e o próximo passo para um cliente que pediu orçamento de 20 puxadores. | Cada linha com o emoji do assunto (💰, 🚚, 📦, 👉); o roteiro de ligação, se pedido, sem emoji | Mensagem sem emoji ou com emoji de enfeite | simulado |
