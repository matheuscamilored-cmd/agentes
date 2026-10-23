# LifeFit v0.22.0 · Conferência pela nutrição comportamental (DEMÉTER v1.3)

Feita em 20/10/2026, na revisão geral da família de agentes pedida pelo Matheus (revisor sob o método do DÉDALO v1.9, atuando como DEMÉTER v1.3), lendo o clone `/home/user/Lifefit` do repositório `matheuscamilored-cmd/Lifefit` (commit `398ee2d`, "v0.22.0: receitas com carrossel, foto em cada etapa e regra da receita completa") **só para leitura**: nada foi mudado no código. Mesmo formato e mesma régua da conferência anterior (`LIFEFIT_v0_21_4_conferencia.md`, commit `33828eb`, 19/10/2026): cada ponto diz o arquivo, a linha no commit `398ee2d`, o que o código faz hoje, por que importa e a proposta. Severidade: **alta** (pode prejudicar alguém), **média** (fere uma regra de DEMÉTER sem dano provável), **baixa** (melhoria), **oportunidade** (recurso novo que a evidência sustenta). Não faz parte do prompt; é referência para o Thomas e para o Matheus.

## 0. O que a v0.22.0 mudou (`git diff --stat 33828eb 398ee2d`)

23 arquivos, 916 inserções e 191 remoções, todos de receitas, mais `CLAUDE.md`, `package.json`, `package-lock.json`, `src/lib/version.ts` e `src/app/globals.css`: `src/lib/recipes.ts` e `src/lib/recipes.test.ts` (novos), `src/components/food/recipe-readiness.tsx` (novo), `recipe-gallery.tsx`, `recipe-media-upload.tsx`, `recipe-form.tsx`, `recipe-edit-review.tsx`, `src/lib/actions/recipes.ts` e `recipe-admin.ts`, `src/lib/data/food.ts` (12 linhas, só o campo `step_media` da receita; `showsNumbers` e `goalsFor` não mudaram) e `src/lib/data/recipe-admin.ts`, `src/lib/food/recipe-prompts.ts` e o teste, as páginas de receita do paciente, do pro e do administrador, e a migration `supabase/migrations/20261019002100_fotos_das_etapas.sql`. **Nenhum dos arquivos dos 10 pontos da v0.21.4 mudou:** `src/lib/ai/friend.ts`, `src/lib/data/friend.ts`, `src/lib/moderation/robot.ts`, `src/app/api/amigo/route.ts`, `src/lib/consulta/nutrition.ts`, `src/lib/assistant/reminders.ts` e `src/app/app/(main)/alimentacao/comi/page.tsx` estão iguais. O `CLAUDE.md` do LifeFit diz a versão (0.22.0, 19/10/2026) e o que a v0.22.0 trouxe (receita completa, fotos das etapas, migration 0021, carrossel com miniaturas).

## 1. Mapa da alimentação no código (atualizado; para não redescobrir)

| O quê | Onde (commit `398ee2d`) |
| :---- | :---- |
| Regras da IA amiga (o "prompt" da conversa) e travas de crise | `src/lib/ai/friend.ts` (`RULES` nas linhas 45 a 111; `CRISIS` 169 a 188; `isCrisis` 194; `SAFETY_FALLBACK` 200; `scrub` 298; `takeMarks` 338, que lê `<<apoio>>`). A conferência da v0.21.4 citava o mesmo arquivo; o DEMÉTER v1.2 escrevia `src/lib/assistant/friend.ts` na seção 18.4, caminho que não existe (corrigido na v1.3) |
| A rota da conversa (o que roda antes e depois da IA) | `src/app/api/amigo/route.ts` (linha 102: `const crisis = isCrisis(text);`; resposta local por regra em `src/lib/assistant/local-reply.ts`, linhas 116 a 125) |
| O que a IA recebe sobre o dia (plano, objetivo, água...) | `src/lib/data/friend.ts` (`friendContext`; linha 58, `goal`) |
| "O que você comeu?" (texto, foto, busca; fome antes e saciedade depois) | `src/app/app/(main)/alimentacao/comi/page.tsx` (linhas 54, 73 e 76), `src/components/food/plate-builder.tsx` |
| Quem vê números de comida | `src/lib/data/food.ts` (`showsNumbers`, linhas 112 a 117: nunca com histórico de transtorno ou menos de 18; `show_numbers` do plano; senão, só quem respondeu "não"); `goalsFor` (120 a 129: metas do plano, senão as da consulta quando `needsCare` está vazio, `from: "consulta"`); `src/lib/data/food-context.ts` (21 e 22) |
| Foto do prato (a IA só devolve nomes e gramas; o valor sai da TACO) | `src/lib/ai/vision.ts`, `src/lib/food/photo-answer.ts` |
| Rótulo (veredito por regra; sem números para quem não vê) | `src/lib/food/label.ts` (`judgeLabel` 221 a 321; textos com número 295 e 296; títulos 307; `withoutNumbers` 322) |
| Contas da primeira consulta e casos que pedem cuidado | `src/lib/consulta/nutrition.ts` (`bmi` 71 a 80, Lipschitz aos 60 anos ou mais nas linhas 73 a 75; `needsCare` 86 a 95; `energy` com `tee * 0.8` na 119), `src/lib/consulta/diet.ts` |
| Pergunta sobre transtorno alimentar e idade na primeira consulta | `src/lib/consulta/questions.ts` (idade mínima 12 na linha 81; chave `transtorno` 144 a 151, opcional, "Prefiro não dizer") |
| Robô da comunidade (apoio, bloqueio, revisão; lista de sinais de transtorno) | `src/lib/moderation/robot.ts` (`APOIO` 109 a 121; `checkText` 152, apoio na 162; `CURA` 131; `ladderFor` 191). Usado por `src/lib/actions/recipe-social.ts` (73, apelido; 139 e 140, comentário e dificuldade) |
| Lembretes de refeição e de água | `src/lib/assistant/reminders.ts` (139, 207, 243, 287 e 288) |
| **Novo na v0.22.0:** receita completa | `src/lib/recipes.ts` (`RECIPE_MIN_STEPS = 2` na 82; `recipeMissing` 98 a 111: foto, descrição, tempo, ingredientes, 2 etapas, crédito para a do LifeFit); `src/components/food/recipe-readiness.tsx` (22); `src/lib/actions/recipes.ts` (146 e 221); `src/lib/actions/recipe-admin.ts` (131) |
| **Novo na v0.22.0:** fotos das etapas | migration `20261019002100_fotos_das_etapas.sql` (`recipes.step_media jsonb`, até 30 entradas `{photo, at}`; `recipe_edit_requests.step_media`); `src/lib/data/food.ts` (`step_media` na receita) |
| Prompts das fotos de receita (texto para gerar imagem) | `src/lib/food/recipe-prompts.ts` (`STYLE`, linhas 21 a 26) |
| Caloria por porção na receita | `src/app/app/(main)/alimentacao/receitas/[id]/page.tsx` (63: `const numbers = ctx.showNumbers && tacoReady() && r.kcal !== null;`) |
| Regras da comunidade mostradas ao paciente | `src/app/app/(main)/alimentacao/receitas/regras/page.tsx` (85) |
| Evolução do paciente (peso e cintura) | `src/app/app/(main)/evolucao/page.tsx` (68 a 70, 241, 246, 262) |
| Modelos e cota do Gemini | `src/lib/ai/gemini.ts` (33: `gemini-flash-latest`, `gemini-flash-lite-latest`; 216: `LIFEFIT_IA_LIMITE_TOTAL`, padrão 300) |

O que continua alinhado com DEMÉTER e deve ser mantido: números escondidos para quem tem histórico de transtorno ou menos de 18 anos, inclusive na caloria da receita; dieta sugerida só como rascunho para a nutricionista; sem déficit quando há cuidado (`needsCare`); fome e saciedade perguntadas depois de comer; "Não precisa pesar nada"; o robô da comunidade com apoio para sinais de transtorno, sem mostrar o texto; regras da comunidade sem peso, remédio e promessa de cura; a IA só sugere o que está no plano; na v0.22.0, a receita só vai ao paciente completa (foto, descrição, tempo, ingredientes, etapas) e a foto de etapa é de comida.

## 2. Os 10 pontos da v0.21.4, um por um (situação em 20/10/2026)

| # | Severidade | Arquivo e linha hoje (`398ee2d`) | Situação | Evidência |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Alta | `src/lib/ai/friend.ts`, `RULES`, linhas 45 a 111 | **Continua** | As seções das regras são QUEM VOCÊ É (abertura), OS QUATRO PILARES, ALIMENTAÇÃO E TREINO, O QUE O APP CONSEGUE FAZER, UM ASSUNTO POR VEZ, TREINO, SAÚDE MENTAL, SEGURANÇA e PRIVACIDADE E LIMITES; nenhum bloco "SINAIS COM A COMIDA" (`grep` sem resultado no arquivo); a marcação `<<apoio>>` só existe para sugerir psicólogo (linhas 91 e 101). O arquivo não mudou entre `33828eb` e `398ee2d` |
| 2 | Alta | `src/lib/ai/friend.ts` (`CRISIS` 169 a 188, `isCrisis` 194); `src/app/api/amigo/route.ts` (102); `src/lib/moderation/robot.ts` (`APOIO` 109 a 121) | **Continua** | A rota da conversa só chama `isCrisis(text)` (linha 102); `checkText` (robot.ts 152; `if (any(APOIO)) return { action: "apoio", ... }` na 162) é usado só em `src/lib/actions/recipe-social.ts` (73 e 139) e no teste `robot.test.ts`. A lista `APOIO` cobre "sem comer", "parei de comer", vômito, "provocar vômito", se cortar ou machucar, morrer, suicídio, laxante, purgar, compulsão e "odeio meu corpo", e continua fora da conversa |
| 3 | Média | `src/lib/data/friend.ts` (`friendContext`, 33 a 86) e o tipo `FriendContext` | **Continua** | `src/lib/data/food-context.ts` (21) calcula `showNumbers` para as telas, mas `friendContext` não manda esse campo nem o histórico de transtorno para a IA |
| 4 | Média | `src/lib/data/friend.ts` (51 e 58) | **Continua** | O objetivo da consulta (`GOAL_LABEL`, inclusive "emagrecer") vai para a IA de todo paciente |
| 5 | Média | `src/lib/consulta/nutrition.ts` (`needsCare` 86 a 95; `energy` 119) | **Continua na conta; parcialmente atendido na tela** | `needsCare` só entra com `eatingDisorder` (93); `eatingDisorderUnknown` (23 e 49) fica fora, e a sugestão vem com `tee * 0.8` (119). Na tela da nutricionista, `src/components/food/pro-food.tsx` (256 a 261) diz: "O paciente preferiu não dizer se já tratou algum problema com a comida. No automático, ele não vê números. Escolha "Sim" se você avaliou que ele pode ver.": é um aviso sobre números, não sobre o déficit da sugestão. A proposta da v0.21.4 (dica forte: "confirme antes de qualquer déficit") continua |
| 6 | Baixa | `src/lib/assistant/reminders.ts` (287 e 288; 243) | **Continua** | Ações "Comi o do plano" e "Comi outra coisa"; corpo "Comeu o que estava no plano ou trocou alguma coisa?" |
| 7 | Baixa | `src/lib/assistant/reminders.ts` (139; 207) | **Continua** | "Falta pouco! Mais um copo e a gente comemora junto." e "Faltam X L para a meta." |
| 8 | Oportunidade | `src/app/app/(main)/alimentacao/comi/page.tsx` (54, 73, 76) | **Continua** | Fome (Sem fome a Muita fome) e saciedade (Ainda com fome a Cheio demais); sem "onde e com quem" |
| 9 | Oportunidade | `src/app/app/(main)/jornada/semanal/page.tsx` | **Continua** | A página da semana existe, mas não traz fome e saciedade (`grep` sem resultado na pasta `jornada`) |
| 10 | Oportunidade | `src/lib/actions/pro.ts` (288, `weekly_goals`) | **Continua** | Os combinados da semana continuam vindo da equipe; nenhum fluxo "se-então" escrito pelo paciente |

**Resumo:** 10 de 10 continuam. Os dois pontos altos continuam com arquivo e linha: (1) `src/lib/ai/friend.ts`, `RULES`, linhas 45 a 111, sem protocolo para sinais de transtorno alimentar; (2) `src/app/api/amigo/route.ts`, linha 102, só com `isCrisis`, enquanto o `APOIO` de `src/lib/moderation/robot.ts` (109 a 121) serve só à comunidade. Nada disso é culpa da v0.22.0, que só tratou de receitas; é o que ficou pendente desde a v0.21.4.

## 3. O que a v0.22.0 trouxe, contra as regras de DEMÉTER

| O quê | Onde | Contra as regras de DEMÉTER (quem vê números, textos de comida, comunidade e robô) |
| :---- | :---- | :---- |
| Receita completa antes de ir ao paciente | `src/lib/recipes.ts` (`recipeMissing`, 98 a 111; `RECIPE_MIN_STEPS = 2`, 82); `recipe-readiness.tsx` (22); `actions/recipes.ts` (146 e 221); `actions/recipe-admin.ts` (131) | Regra do servidor, não do banco (o `CLAUDE.md` do LifeFit diz isso): a receita nova sem foto fica em rascunho e a tela mostra o que falta; a que já estava no ar continua, com aviso. **Quem vê números:** não muda; a caloria por porção continua atrás de `ctx.showNumbers` (`receitas/[id]/page.tsx`, 63) e no cartão da loja. Alinhado |
| Fotos das etapas (`step_media`) | migration `20261019002100_fotos_das_etapas.sql`; `src/lib/data/food.ts`; `recipe-gallery.tsx`; `recipe-media-upload.tsx` | Uma foto por etapa do modo de fazer, de comida; `at` (segundo do vídeo) ainda sem tela. Nada de corpo, nada de número. Alinhado; DEMÉTER só lembra que a regra "imagem de comida, sem corpo, sem balança" (seção 16.1 do DEMÉTER v1.3) vale também para a foto de etapa que a equipe sobe |
| Prompts para gerar as fotos de receita | `src/lib/food/recipe-prompts.ts` (`STYLE`, 21 a 26) | "Fotografia de comida realista, como numa revista de culinária saudável ... Comida caseira brasileira, em porção realista ... Sem texto, sem letras, sem logotipo, sem marca d'água e sem embalagens de marca": porção realista, sem corpo, sem texto. Alinhado. A palavra "saudável" fica no prompt da imagem, não aparece ao paciente |
| Receita do LifeFit com crédito obrigatório; carrossel com miniaturas e setas no toque | páginas de receita; `recipe-gallery.tsx` | Sem efeito em números, corpo ou comunidade. Alinhado |
| Comunidade e robô | `robot.ts` e `recipe-social.ts` sem mudança; `receitas/regras/page.tsx` (85) | O paciente continua lendo "Se você escrever que está ficando sem comer, vomitando ou pensando em se machucar, o texto não aparece para ninguém: a sua equipe recebe um aviso para conversar com você", coerente com a seção 16 de DEMÉTER; o comentário passa por `checkText` (139) e a "dificuldade" só pelo apoio (140). Alinhado; a lista `APOIO` continua sem teste contra frases reais |

## 4. Pontos novos (não estavam na conferência da v0.21.4)

| # | Severidade | Arquivo e linha | Hoje | Por que importa | Proposta (para o Thomas, com o OK do Matheus) |
| :---- | :---- | :---- | :---- | :---- | :---- |
| 11 | Média | `src/app/app/(main)/evolucao/page.tsx` (68 a 70, `weightDelta`; 241, "+X kg desde o início"; 246, cintura; 262, `Sparkline` do peso, últimos 30 registros) | O paciente vê a variação do peso e da cintura desde o início e a linha dos últimos 30 registros, sem passar por `showsNumbers`, `needsCare` nem pelo histórico de transtorno | Para quem tem histórico de transtorno alimentar ou menos de 18 anos, peso em destaque é placar e pode virar checagem (DEMÉTER, seção 4 e seção 13, item 6; base B4 e B12.4). Não é número de comida, mas é número de corpo, e a regra da casa diz "gamificação por constância, nunca por peso" | Aplicar a mesma regra de quem não vê números ao delta e ao gráfico de peso (mostrar a constância de registro, "você registrou 4 vezes este mês", em vez do número); a nutricionista continua vendo tudo no painel dela. Quem decide se o peso aparece para adulto sem histórico é a nutricionista |
| 12 | Baixa | `src/lib/food/label.ts` (295 e 296) | Com números liberados: "X tem N kcal, Y% da sua meta do dia. Cabe no que falta para hoje (N kcal)." e "... Hoje você já está perto da meta: tudo bem de vez em quando, e amanhã equilibra." | "Faltam X kcal" é o padrão que a base B12.4 manda evitar (faixas, não alvo exato); "amanhã equilibra" roça a compensação ("amanhã come menos" está na lista vetada, seção 18.5) | Manter o número e a porcentagem para quem pode ver, sem a conta do que falta ("N kcal, Y% da sua meta do dia"); trocar o fim por "tudo bem de vez em quando", sem o "amanhã" |
| 13 | Média | `src/lib/data/food.ts` (`goalsFor`, 120 a 129, `from: "consulta"`); `src/components/food/day-summary.tsx` (24 a 27: `KcalGauge`, `MacroBars` e "Referência das contas da sua primeira consulta."); `src/components/food/pro-food.tsx` (244 e 245: "Enquanto você não define, o paciente vê essa referência.") | Sem plano da nutricionista, o paciente adulto sem cuidado vê a meta de kcal e de macros calculada na consulta, com medidor | É o ponto 4 da ficha do DEMÉTER (metas calculadas sem nutricionista), que já existia na v0.21.4 e não estava na conferência como ponto numerado; pelo parecer do MURDOCK (R3 e C4) e pela seção 24.1 do DEMÉTER, sem plano de nutricionista a leitura é a do Guia, igual para todos, e meta calculada para a pessoa é prescrição | Sem plano aprovado: esconder meta e medidor; mostrar só o que comeu (TACO) para quem pode ver números e a leitura qualitativa (três sinais com ícone e texto). A meta da consulta fica só no painel da nutricionista, como rascunho |
| 14 | Baixa | título da receita (`recipe-form.tsx`; `actions/recipes.ts`) | Nenhuma regra no código contra título de receita "fit", "detox", "sem culpa" ou "para secar" (o robô só pega "detox" em comentário, `robot.ts` 131) | DEMÉTER, seção 16: o título descreve a comida; "fit" e "detox" moralizam | Aviso na tela de prontidão da receita (`recipe-readiness.tsx`) com a troca sugerida, sem bloquear; a nutricionista decide |

## 5. O que não foi conferido

- As telas não foram abertas no navegador; a leitura foi do código (o TESEU pode abrir, com parecer de DEMÉTER no formato dele, seção 2.1 do DEMÉTER v1.3).
- O texto exato que a IA responde não foi testado (sem chave do Gemini aqui).
- A lista de palavras do `APOIO` não foi testada contra frases reais de pacientes.
- O diff completo dos 23 arquivos foi lido só pelo `--stat` e pelos arquivos-chave (`src/lib/data/food.ts` inteiro; `recipes.ts`; a migration; `recipe-prompts.ts`); as telas de receita do pro e do admin não foram lidas linha a linha.
- Se as receitas de exemplo (`copiar-no-supabase/`) têm títulos que a seção 16 de DEMÉTER reprovaria.

## Anexo A · Bloco proposto para as `RULES` da IA (igual ao da conferência da v0.21.4; continua proposto, sem mudança)

Texto para o Thomas colar em `src/lib/ai/friend.ts`, depois do OK do Matheus:

```
SINAIS COM A COMIDA
- Se a pessoa contar que vomitou de propósito, usou laxante ou diurético, ficou muitas horas ou dias sem comer de propósito, quer "compensar" o que comeu com treino ou jejum, comeu muito escondido com muita culpa, ou disse que odeia o corpo: acolha com calma e sem julgar. Nessa conversa não dê nenhum conselho de comida, de peso ou de exercício, nem "coma normalmente". Pergunte com delicadeza se ela já falou disso com a nutricionista ou com um psicólogo, e se gostaria de ajuda para isso, e use a marcação <<apoio>>.
- Se houver desmaio, vômito com sangue ou risco à vida, siga a SEGURANÇA (CVV 188, SAMU 192).
- Se a pessoa não vê números de comida (veja em O QUE VOCÊ SABE SOBRE HOJE), nunca diga calorias, gramas como meta, macros ou peso, nem quando ela pedir; fale de fome, saciedade, rotina e do que está no plano, e pergunte se quer levar a dúvida para a nutricionista.
- Nunca chame comida de besteira, porcaria, lixo ou pecado, e nunca fale em compensar, queimar ou pagar o que comeu.
```

E, no código, antes e depois da IA (ponto 2): os padrões do `APOIO` de `src/lib/moderation/robot.ts` rodando sobre a mensagem do paciente em `src/app/api/amigo/route.ts`, com resposta de reserva que acolhe e mostra o caminho de apoio mesmo sem IA; avisar a equipe só com o "sim" da pessoa e sem o texto da conversa (seção 23.4 do DEMÉTER v1.3).
