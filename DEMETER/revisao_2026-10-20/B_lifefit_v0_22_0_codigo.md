# DEMÉTER · Leitura do código do LifeFit v0.22.0 (20/10/2026, só leitura)

Evidência bruta da `LIFEFIT_v0_22_0_conferencia.md`: o que cada `grep` e `sed` devolveu no clone `/home/user/Lifefit` (commit `398ee2d`). Nada foi alterado no repositório.

## Versão e diferença

- `src/lib/version.ts`, linha 5: `export const APP_VERSION = "0.22.0";`. `git log --oneline -1`: `398ee2d v0.22.0: receitas com carrossel, foto em cada etapa e regra da receita completa`.
- `git diff --stat 33828eb 398ee2d`: 23 arquivos, 916 inserções, 191 remoções: `CLAUDE.md`, `package-lock.json`, `package.json`, `src/app/admin/receitas/[id]/page.tsx`, `src/app/admin/receitas/page.tsx`, `src/app/app/(main)/alimentacao/receitas/[id]/page.tsx`, `src/app/globals.css`, `src/app/pro/receitas/[id]/page.tsx`, `src/components/food/recipe-edit-review.tsx`, `recipe-form.tsx`, `recipe-gallery.tsx`, `recipe-media-upload.tsx`, `recipe-readiness.tsx`, `src/lib/actions/recipe-admin.ts`, `src/lib/actions/recipes.ts`, `src/lib/data/food.ts`, `src/lib/data/recipe-admin.ts`, `src/lib/food/recipe-prompts.test.ts`, `src/lib/food/recipe-prompts.ts`, `src/lib/recipes.test.ts`, `src/lib/recipes.ts`, `src/lib/version.ts`, `supabase/migrations/20261019002100_fotos_das_etapas.sql`.
- `git diff 33828eb 398ee2d -- src/lib/data/food.ts`: só o import de `recipeSteps`, `stepMediaOf` e `StepMedia`, o campo `step_media` no tipo da receita, a coluna no `select` e o `stepMediaOf(...)` no retorno. `showsNumbers` e `goalsFor` não mudaram.

## Conversa com a IA (pontos 1 a 4)

- `src/lib/ai/friend.ts`: `const RULES` começa na linha 45 ("Você é o assistente do LifeFit, um app de saúde integral baseado no Método 4 Pilares..."); títulos internos em maiúsculas dentro de `RULES`: OS QUATRO PILARES, ALIMENTAÇÃO E TREINO, O QUE O APP CONSEGUE FAZER, UM ASSUNTO POR VEZ, TREINO, SAÚDE MENTAL, PRIVACIDADE E LIMITES (mais a abertura e a parte de segurança). `grep 'SINAIS COM A COMIDA'`: nenhum resultado. `<<apoio>>` nas linhas 91 (humor baixo repetido sem acompanhamento: sugerir psicólogo) e 101 (explicação da marcação). `const CRISIS` na 169; `export function isCrisis` na 194; `SAFETY_FALLBACK` na 200; `scrub` na 298; `takeMarks` na 338.
- `src/app/api/amigo/route.ts`: linha 2 importa `isCrisis` (e não `checkText`); linha 102: `const crisis = isCrisis(text);`; linha 5 importa `localReply` de `src/lib/assistant/local-reply.ts` (resposta por regra para botões e mensagens curtas; o comentário do arquivo diz "Risco à vida nunca passa por aqui").
- `checkText(` fora do `robot.ts`: `src/lib/actions/recipe-social.ts` linhas 73 (apelido) e 139 (comentário e dificuldade; linha 140: `const action = finalKind === "dificuldade" && verdict.action !== "apoio" ? "publicar" : verdict.action;`) e `src/lib/moderation/robot.test.ts`.
- `src/lib/moderation/robot.ts`: `const APOIO` nas linhas 109 a 121 (ficar ou passar sem comer; dias sem comer; parar de comer; vomitar; provocar vômito; me cortar ou machucar; querer morrer; não querer mais viver; me matar, suicídio, acabar com tudo; laxante, purgar, compulsão; odeio ou nojo do meu corpo); `const CURA` na 131 inclui "detox"; `export function checkText` na 152; `if (any(APOIO)) return { action: "apoio", rule: "apoio", severe: false };` na 162; `export function ladderFor` na 191.
- `src/lib/data/friend.ts`: linha 14 importa `GOAL_LABEL`; 51: `const goalCode = (assessment.data?.answers as { goal?: string } | undefined)?.goal;`; 58: `goal: goalCode && goalCode in GOAL_LABEL ? GOAL_LABEL[goalCode as keyof typeof GOAL_LABEL].toLowerCase() : null,`. Nenhum `showNumbers` no arquivo.
- `src/lib/data/food-context.ts`: linha 4 importa `goalsFor, photosToday, showsNumbers`; 21: `showNumbers: showsNumbers(plan, person),`; 22: `goals: goalsFor(plan, person),`.

## Números, metas e cuidado (pontos 5 e 13)

- `src/lib/data/food.ts`: `export function showsNumbers(plan: PlanGoals, person: Person | null): boolean {` na 112; linha 116: `return !person?.eatingDisorderUnknown;`; `export function goalsFor` na 120; linha 126: `if (t.kcal) return { kcal: t.kcal, protein: t.protein?.grams ?? null, carb: t.carbs?.grams ?? null, fat: t.fat?.grams ?? null, from: "consulta" };`.
- `src/lib/consulta/nutrition.ts`: 21 `eatingDisorder: boolean;`; 23 `eatingDisorderUnknown?: boolean;`; 48 e 49 (lidos da resposta `transtorno`); 67 comentário "Faixas usadas: adulto (OMS) ou pessoa idosa (Lipschitz, usada pelo Ministério da Saúde)"; 71 `export function bmi`; 73 a 75: `if (p.age >= 60) { const label = value < 22 ? "Baixo peso" : value <= 27 ? "Adequado" : "Sobrepeso"; return { value, label, scale: "pessoa idosa (Lipschitz, 1994)" }; }`; 86 `export function needsCare(p: Person): string[] {`; 93 `if (p.eatingDisorder) why.push("histórico de transtorno alimentar");`; 119 `target = Math.max(tee * 0.8, bmr, floor);`; 241 dicas só para `eatingDisorder`; 254 dica da pessoa idosa (1,0 a 1,2 g/kg, PROT-AGE 2013, ESPEN 2019).
- `src/components/food/day-summary.tsx`: 6 importa `KcalGauge, MacroBars`; 24 e 25 os medidores; 27: `{goals.from === "plano" ? "Metas da sua nutricionista." : goals.from === "consulta" ? "Referência das contas da sua primeira consulta." : "Sua nutricionista ainda vai definir as metas."}`.
- `src/components/food/pro-food.tsx`: 244 e 245: "... Enquanto você não define, o paciente vê essa referência."; 253: "Defina as metas com cuidado."; 258: "O paciente preferiu não dizer se já tratou algum problema com a comida. No automático, ...".
- `src/lib/consulta/questions.ts`: 81 idade de 12 a 110 anos; 144 `key: "transtorno"`; 150 `skipLabel: "Prefiro não dizer"`.

## Lembretes, "O que você comeu?", rótulo, evolução (pontos 6, 7, 8, 11, 12)

- `src/lib/assistant/reminders.ts`: 139 `"Falta pouco! Mais um copo e a gente comemora junto.",`; 207 `... Faltam ${...} L para a meta.`; 243 `"Comeu o que estava no plano ou trocou alguma coisa?",`; 287 `{ action: "refeicao_ok", title: "Comi o do plano" },`; 288 `{ action: "abrir", title: "Comi outra coisa" },`.
- `src/app/app/(main)/alimentacao/comi/page.tsx`: 54 "Do jeito que você falaria para alguém, ou por uma foto do prato. Não precisa pesar nada."; 73 fome (Sem fome, Pouca, Normal, Bastante, Muita fome); 76 saciedade (Ainda com fome, Pouco satisfeito, Na medida, Bem satisfeito, Cheio demais).
- `src/lib/food/label.ts`: 221 `export function judgeLabel`; 295 `... tem ${int(kcal)} kcal, ${share}% da sua meta do dia. Cabe no que falta para hoje (${int(left)} kcal).`; 296 `... Hoje você já está perto da meta: tudo bem de vez em quando, e amanhã equilibra.`; 307 títulos ("Melhor falar com a sua nutricionista antes", "Pode entrar, com atenção", "Combina com o seu plano", "Pode fazer parte do seu dia"); 322 `export function withoutNumbers`.
- `src/app/app/(main)/evolucao/page.tsx`: 68 `const weights = series("weight_kg");`; 70 `const weightDelta = weights.length > 1 ? weights.at(-1)! - weights[0] : null;`; 241 `` `${weightDelta > 0 ? "+" : ""}${fmt(weightDelta, " kg")} desde o início` ``; 246 o mesmo para a cintura; 262 `<Sparkline values={weights.slice(-30)} label={`Peso: ...`} />`. Nenhum `showNumbers` nem `eatingDisorder` no arquivo.

## Receitas (o que a v0.22.0 trouxe; pontos 3 e 14)

- `src/lib/recipes.ts`: 82 `export const RECIPE_MIN_STEPS = 2;`; 90 texto "o modo de fazer, com pelo menos 2 etapas"; 98 `export function recipeMissing(`; 107 `if (recipeSteps(r.steps).length < RECIPE_MIN_STEPS) out.push("etapas");`. Usos: `recipe-readiness.tsx` 22; `actions/recipes.ts` 146 e 221; `actions/recipe-admin.ts` 131; testes em `recipes.test.ts` 64 a 73 (`["foto", "descricao", "tempo", "ingredientes", "etapas"]`; `["credito"]` para a do LifeFit).
- `supabase/migrations/20261019002100_fotos_das_etapas.sql` (a última das migrations; antes dela, `20261019001900_receitas_de_todas.sql` e `20261019002000_receitas_do_lifefit.sql`).
- `src/lib/food/recipe-prompts.ts`: 21 `const STYLE =`; 26 `"Sem texto, sem letras, sem logotipo, sem marca d'água e sem embalagens de marca."`; `STYLE` usado nas linhas 85, 98 e 116.
- `src/app/app/(main)/alimentacao/receitas/[id]/page.tsx`: 63 `const numbers = ctx.showNumbers && tacoReady() && r.kcal !== null;`.
- `src/app/app/(main)/alimentacao/receitas/regras/page.tsx`: 85 "Se você escrever que está ficando sem comer, vomitando ou pensando em se machucar, o texto não aparece para ninguém: a sua equipe recebe um aviso para conversar com você."
- Título "fit", "detox", "sem culpa", "para secar": `grep -rn -i` em `src/lib` e `src/components` só acha "detox" na lista `CURA` do robô (comentários), "fit" em `src/lib/places.ts` (categorias de lugar) e `mode="fit"` no mapa; nenhuma regra para título de receita.

## Semana, combinados e Gemini (pontos 9 e 10; ficha ponto 6)

- `src/app/app/(main)/jornada/`: `page.tsx` e `semanal/`; `grep -i 'fome|saciedade'` na pasta: nenhum resultado.
- `src/lib/actions/pro.ts`, 288: `supabase.from("weekly_goals").insert({ ...parsed.data, created_by: user.id, week_start: weekStartOf(todayISO()) })` (a equipe cria os combinados).
- `src/lib/ai/gemini.ts`: 33 `const DEFAULT_MODELS = ["gemini-flash-latest", "gemini-flash-lite-latest"];`; 216 `total: int(process.env.LIFEFIT_IA_LIMITE_TOTAL, 300),`.
