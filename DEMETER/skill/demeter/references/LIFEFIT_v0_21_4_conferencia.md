# LifeFit v0.21.4 — Conferência pela nutrição comportamental (DEMÉTER v1.0)

Feita pelo DÉDALO v1.1 atuando como DEMÉTER, em 19/10/2026, lendo o repositório `matheuscamilored-cmd/Lifefit` (commit `33828eb`, v0.21.4) **só para leitura**: nada foi mudado no código. Não faz parte do prompt; é referência para o Thomas e para o Matheus. Cada ponto diz o arquivo, o que o código faz hoje, por que importa e a proposta. Severidade: **alta** (pode prejudicar alguém), **média** (fere uma regra do DEMÉTER sem dano provável), **baixa** (melhoria), **oportunidade** (recurso novo que a evidência sustenta).

## 1. Mapa da alimentação no código (para não redescobrir)

| O quê | Onde |
| :---- | :---- |
| Regras da IA amiga (o "prompt" da conversa) e travas de crise | `src/lib/ai/friend.ts` (`RULES`, `CRISIS`, `describeDay`) |
| O que a IA recebe sobre o dia (plano, objetivo, água...) | `src/lib/data/friend.ts` |
| "O que você comeu?" (texto, foto, busca; fome antes e saciedade depois) | `src/app/app/(main)/alimentacao/comi/page.tsx`, `src/components/food/plate-builder.tsx` |
| Quem vê números de comida | `src/lib/data/food.ts` (`showNumbers`: nunca com histórico de transtorno ou menos de 18; quem não respondeu só depois que a nutricionista liberar) |
| Foto do prato (a IA só devolve nomes e gramas; o valor sai da TACO) | `src/lib/ai/vision.ts`, `src/lib/food/photo-answer.ts` |
| Rótulo (veredito por regra; sem números para quem não vê) | `src/lib/food/label.ts` |
| Contas da primeira consulta e casos que pedem cuidado (`needsCare`) | `src/lib/consulta/nutrition.ts`, `src/lib/consulta/diet.ts` (dieta sugerida só para a nutricionista; o paciente só vê depois que ela aceitar) |
| Pergunta sobre transtorno alimentar na primeira consulta | `src/lib/consulta/questions.ts` (chave `transtorno`, opcional, "Prefiro não dizer") |
| Robô da comunidade (apoio, bloqueio, revisão; lista de sinais de transtorno) | `src/lib/moderation/robot.ts` (`APOIO`, `PESO`, `REMEDIO`, `CURA`) |
| Lembretes de refeição e de água | `src/lib/assistant/reminders.ts` |

O que já está alinhado com o DEMÉTER e deve ser mantido: números escondidos para quem tem histórico de transtorno ou menos de 18 anos; dieta sugerida só como rascunho para a nutricionista; sem déficit quando há cuidado (`needsCare`); fome e saciedade perguntadas depois de comer; "Não precisa pesar nada"; o robô da comunidade com apoio para sinais de transtorno, sem mostrar o texto; regras da comunidade sem peso, remédio e promessa de cura; a IA só sugere o que está no plano.

## 2. Pontos

| # | Severidade | Arquivo | Hoje | Por que importa | Proposta (para o Thomas, com o OK do Matheus) |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 1 | Alta | `src/lib/ai/friend.ts` (`RULES`) | As regras da IA não têm um protocolo para sinais de transtorno alimentar (vomitar, laxante, ficar sem comer de propósito, compensar com exercício, compulsão com culpa). A seção "SAÚDE MENTAL" cobre tristeza e ansiedade; "SEGURANÇA" cobre suicídio e emergência | Sem regra, a IA pode responder a "comi demais, vou ficar sem jantar" com uma dica de "equilíbrio" que reforça a restrição; o erro mais grave conhecido de robô de alimentação é esse (caso Tessa, base B9) | Um bloco "SINAIS COM A COMIDA" nas `RULES`, com o protocolo da seção 13 do DEMÉTER: acolher, não dar conselho de comida, peso ou exercício naquela conversa, perguntar se já falou com a nutricionista ou um psicólogo, usar `<<apoio>>`. Texto pronto no fim deste arquivo (anexo A) |
| 2 | Alta | `src/lib/ai/friend.ts` (`CRISIS`) e `src/lib/moderation/robot.ts` (`APOIO`) | A conversa só tem a lista de crise (suicídio, se machucar, dor no peito). A lista de sinais de transtorno existe no robô da comunidade, mas a conversa não a usa | A IA pode falhar ou estar sem cota (plano grátis); a regra no código é a barreira, o texto é só orientação | Reaproveitar os padrões de transtorno do `APOIO` na conversa: quando a mensagem do paciente bater, a resposta de reserva acolhe e mostra o caminho de apoio, mesmo sem IA. Avisar a equipe é decisão do Matheus, porque a conversa é só do paciente: a proposta é a IA perguntar "quer que eu avise a sua nutricionista que você quer conversar sobre isso?" e só avisar com o sim, sem o texto da conversa. Testes com frases que devem disparar ("passei o dia sem comer de propósito", "vomitei depois do almoço") e que não devem ("estou sem comer desde cedo porque a reunião atrasou", "meu filho vomitou ontem") |
| 3 | Média | `src/lib/data/friend.ts` e `FriendContext` | A IA não sabe se a pessoa vê números de comida (`showNumbers`), nem se ela tem histórico de transtorno | Quem não vê números pode perguntar "quantas calorias tem um pão?" e a IA responder: as regras proíbem inventar dieta e calorias do plano, mas não dizem para não falar número nenhum | Passar um campo `semNumeros` no contexto e uma regra: "Se a pessoa não vê números de comida, nunca diga calorias, gramas como meta, macros ou peso; fale de fome, saciedade, rotina e do que está no plano" |
| 4 | Média | `src/lib/data/friend.ts` (`goal`) | O objetivo "emagrecer" vai para a IA de todo paciente, inclusive de quem tem histórico de transtorno ou menos de 18 anos | A IA lê "objetivo: emagrecer" e tende a puxar o assunto para perder peso | Não mandar o objetivo de peso quando `needsCare` tiver motivo (ou quando não houver números), e trocar por "cuidar da saúde" |
| 5 | Média | `src/lib/consulta/nutrition.ts` (`needsCare`, `energy`) | Quem não respondeu à pergunta de transtorno (`eatingDisorderUnknown`) não entra em `needsCare`: a sugestão para a nutricionista pode vir com déficit de 20% | A nutricionista decide, mas a sugestão já chega com déficit para uma pessoa cujo risco ninguém conhece | Uma dica forte na tela da nutricionista: "Não respondeu sobre transtorno alimentar: confirme antes de qualquer déficit" (sem mudar a conta) |
| 6 | Baixa | `src/lib/assistant/reminders.ts` (lembrete de refeição) | As ações da notificação são "Comi o do plano" e "Comi outra coisa"; o título usa o nome da refeição do plano | Na tela bloqueada, "do plano" indica que a pessoa segue um plano alimentar; é pouco, mas a regra da casa é notificação sem dado de saúde | Trocar por "Já comi" e "Contar o que comi". Para paciente com histórico de transtorno, a nutricionista escolhe se os lembretes de refeição ficam ligados (um lembrete de comer ajuda a regularidade de alguns e vira cobrança para outros) |
| 7 | Baixa | `src/lib/assistant/reminders.ts` (`GOTA_PHRASES`) | "Falta pouco! Mais um copo e a gente comemora junto." e "Faltam X L para a meta" | Água não é número de comida, mas meta de volume para quem não vê números merece a mesma pergunta à nutricionista | Manter; para quem não vê números, a nutricionista decide se mostra o volume ou só "beba um copo" |
| 8 | Oportunidade | `src/app/app/(main)/alimentacao/comi/page.tsx` | Pergunta fome antes e saciedade depois | A evidência de comer com atenção e de análise de gatilhos (base B1 e B3) sugere que o contexto ajuda a nutricionista a entender o comportamento | Uma terceira pergunta opcional, só às vezes (não em toda refeição, para não cansar): "Onde e com quem você comeu?" ou "Como você estava?", com botões ("com pressa", "com fome demais", "com companhia", "na frente da tela", "tranquilo"). O padrão vai para a nutricionista, nunca vira nota |
| 9 | Oportunidade | Resumo da semana do paciente | Não achei um resumo para o paciente de fome e saciedade | Ver o próprio padrão ("nesta semana, 4 refeições você terminou 'na medida'") é feedback sobre a ação, sem número de comida | Um cartão semanal com a constância de anotar e os sinais de fome e saciedade, sem julgamento; para quem não vê números, só isso |
| 10 | Oportunidade | Conversa | Os combinados da semana (`weekly_goals`) vêm da equipe | Plano "se-então" escrito pelo próprio paciente aumenta a chance de fazer (base B3) | Depois que a nutricionista combinar uma meta, a IA ou um fluxo por regra ajuda a pessoa a escrever "se acontecer..., eu vou..." para ela |

## 3. O que não foi conferido

- As telas não foram abertas no navegador; a leitura foi do código.
- O texto exato que a IA responde não foi testado (sem chave do Gemini aqui).
- A lista de palavras do `APOIO` não foi testada contra frases reais de pacientes.

## Anexo A — Bloco proposto para as `RULES` da IA (texto para o Thomas colar, depois do OK do Matheus)

```
SINAIS COM A COMIDA
- Se a pessoa contar que vomitou de propósito, usou laxante ou diurético, ficou muitas horas ou dias sem comer de propósito, quer "compensar" o que comeu com treino ou jejum, comeu muito escondido com muita culpa, ou disse que odeia o corpo: acolha com calma e sem julgar. Nessa conversa não dê nenhum conselho de comida, de peso ou de exercício, nem "coma normalmente". Pergunte com delicadeza se ela já falou disso com a nutricionista ou com um psicólogo, e se gostaria de ajuda para isso, e use a marcação <<apoio>>.
- Se houver desmaio, vômito com sangue ou risco à vida, siga a SEGURANÇA (CVV 188, SAMU 192).
- Se a pessoa não vê números de comida (veja em O QUE VOCÊ SABE SOBRE HOJE), nunca diga calorias, gramas como meta, macros ou peso, nem quando ela pedir; fale de fome, saciedade, rotina e do que está no plano, e pergunte se quer levar a dúvida para a nutricionista.
- Nunca chame comida de besteira, porcaria, lixo ou pecado, e nunca fale em compensar, queimar ou pagar o que comeu.
```
