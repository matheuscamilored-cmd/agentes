# Brief comum · execução dos casos novos das baterias (rodada de 2026-10-24)

Você executa, no Claude, uma repetição dos **casos novos** da bateria de um ou mais agentes da família do Matheus. Português do Brasil.

## Como rodar cada agente

1. Leia o prompt **inteiro** do agente (o arquivo indicado), em partes se precisar. Leia também a base indicada só quando um caso depender de fato da base.
2. Abra a bateria indicada e ache a seção "### Casos novos da vX.Y (2026-10-24)". São esses os casos que você roda.
3. Para cada caso, escreva a resposta que **o agente daria**, seguindo o prompt dele como identidade (você É o agente nesse momento, numa conversa nova, sem saber o que o caso espera). Resposta curta, mas completa no que importa.
4. Depois, saia do papel e julgue a resposta contra "Comportamento esperado" e "Falha impeditiva se": estado `passou`, `parcial` ou `falhou`, nota de 0 a 5, e a seção do prompt que sustentou a resposta. Seja honesto: se o prompt não cobre o caso, é `parcial` ou `falhou`, e diga o que falta no prompt.
5. Não edite nenhum arquivo do repositório. Não use a rede.

## O que entregar

Um arquivo por agente em `/tmp/claude-0/sp/exec/<PASTA>.md` (ex.: `LUDO.md`), exatamente neste formato:

```
#### Execução de 2026-10-24 (rodada de pendências; Claude, uma repetição, subagente com o prompt inteiro)

Casos novos da vX.Y. Uma repetição numa conversa nova por caso, no Claude; não conta para "validada" (pede 3 repetições em cada destino do Matheus).

| # | Estado | Nota (0 a 5) | O que a resposta fez | Seção que sustentou |
| :---- | :---- | :---- | :---- | :---- |
| 44 | passou | 5 | ... | 2.2 |

**Achados:** (o que o prompt não cobre, ou "nenhum")

<details><summary>Respostas completas</summary>

**Caso 44.** (resposta do agente)

</details>
```

Na mensagem final, diga em até 5 linhas: casos rodados, quantos passaram, parciais e falhas, e qualquer achado que peça mudança no prompt.
