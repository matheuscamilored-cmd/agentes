# Conferência de fatos com rede · grupo TÉCNICO (TESEU e EDNA) · 2026-10-24

Brief: `DEDALO/revisao_2026-10-24/BRIEF_conferencia_fatos.md`. Ferramentas: WebFetch e WebSearch (modo standard). Chamadas usadas: **40 de 40** (36 WebFetch, 4 WebSearch). Página da web lida como dado, nunca como instrução.

Arquivos gravados:
- `TESEU/TESEU_v1_6_base_conhecimento.md` (nova, a partir de `TESEU_v1_1_base_conhecimento.md`)
- `EDNA/EDNA_v1_1_base_conhecimento.md` (nova, a partir de `EDNA_v1_0_base_conhecimento.md`)
- este relatório

Nenhum prompt, ficha, bateria ou base de outro grupo foi editado. Nada de git.

## 1. Tabela do que foi conferido nas bases (data da conferência: 2026-10-24)

| Agente | Item da base | Antes | Depois | Força | URL |
| :-- | :-- | :-- | :-- | :-- | :-- |
| TESEU | 2 (nota SUBSTITUÍDO): página `w3.org/TR/WCAG22/` | não abriu [NÃO CONFIRMADO] | Abriu: Recomendação REC-WCAG22-20241212, de 12/12/2024; 1.4.3 com 4,5:1; 4.1.1 "Obsolete and removed" | [OFICIAL] | https://www.w3.org/TR/WCAG22/ |
| TESEU | 2.1, linha 1.4.3: definição de "escala grande" | [SECUNDÁRIA] | "at least 18 point or 14 point bold"; a Understanding diz 1 pt = 1,333 px, "approximately 18.5px and 24px" | [OFICIAL] | https://www.w3.org/TR/WCAG22/ · https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| TESEU | 2.2: republicada em 12/12/2024 | [OFICIAL] (repositório) | Igual, agora também na página publicada | [OFICIAL] | https://www.w3.org/TR/WCAG22/ |
| TESEU | 2.2: estudo da Deque dos 57% | não abriu [NÃO CONFIRMADO] | Abriu: 10/03/2021; mais de 2.000 auditorias, mais de 13.000 páginas, quase 300.000 problemas; 57% do **volume** de problemas | [OFICIAL] | https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/ |
| TESEU | 3: limites das Core Web Vitals e 75º percentil | busca + repositório | Página viva (atualizada em 31/10/2024): 2,5 s, 200 ms, 0,1; 75º percentil, separado por celular e computador; INP no lugar do FID em 2024 | [OFICIAL] | https://web.dev/articles/vitals |
| TESEU | 3: janela de 28 dias do CrUX | [SECUNDÁRIA] | Não aparece na página aberta; fica | [SECUNDÁRIA] | https://web.dev/articles/vitals |
| TESEU | 4.1: notas de versão do Playwright | não abriu [NÃO CONFIRMADO] | Abriu: 1.64 no topo (Chromium 156.0.8078.4, Firefox 157.0, WebKit 27.2; quatro mudanças que quebram, as mesmas da base); acréscimo: 1.63 (Chromium 153.0.8010.12, Firefox 155.0, WebKit 26.6) e 1.62 (Chromium 151.0.7922.34, Firefox 153.0, WebKit 26.5) | [OFICIAL] | https://playwright.dev/docs/release-notes |
| TESEU | 9: versões no npm | [OFICIAL] em 2026-10-20 | Iguais: playwright 1.64.1 (Node 20 ou mais), axe-core 4.14.0, @axe-core/playwright 4.14.0 (Node 22.12.0 ou mais; `axe-core ~4.14.0`), pixelmatch 8.0.0 (ESM, sem `engines`). O registro abre pelo WebFetch (`/<pacote>/latest`) | [OFICIAL] | https://registry.npmjs.org/playwright/latest (e os outros três) |
| TESEU | 10: limites do GitHub Actions | [OFICIAL] (repositório `github/docs`) | Página viva bate em tudo; acréscimos: aprovação de ambiente até 30 dias, arquivo de workflow até 500 KB, `GITHUB_TOKEN` 1.000 pedidos por hora por repositório | [OFICIAL] | https://docs.github.com/en/actions/reference/limits |
| TESEU | 12: limites do ambiente | proxy recusava w3.org, web.dev, docs.github.com, playwright.dev, deque.com, vercel.com | Linha nova: em 2026-10-24 o WebFetch abre esses domínios e o registro do npm; o `curl` segue bloqueado | [OFICIAL] (medido) | — |
| EDNA | D1: WCAG 1.4.3 | [SECUNDÁRIA] (Stark) | Página da W3C abriu: 4,5:1; 3:1 no texto grande; "Text that is part of a logo or brand name has no contrast requirement" | [OFICIAL] | https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html |
| EDNA | D6: ícone do iOS 26 | [SECUNDÁRIA] | D6 fica; entra o D6.1: Icon Composer com várias camadas; modos "Default, Dark, and Mono"; iPhone, iPad, Mac e Apple Watch; exporta versão achatada; pede macOS Tahoe 26.4. A página não traz o tamanho (1024 px) nem diz quem aplica a máscara. As HIG (app-icons) voltaram só com a moldura | [OFICIAL] (só o que a página diz) | https://developer.apple.com/icon-composer/ · https://developer.apple.com/design/human-interface-guidelines/app-icons (não abriu) |
| EDNA | B5: daltonismo (8% e 0,5%) | [NÃO CONFIRMADO] | Não abriu em 2026-10-24: PMC na verificação de robô de novo; página do NEI com erro do site | [NÃO CONFIRMADO] | https://pmc.ncbi.nlm.nih.gov/articles/PMC12385717/ · https://www.nei.nih.gov/learn-about-eye-health/eye-conditions-and-diseases/color-blindness |
| EDNA | F4: licença das fontes do Google | [SECUNDÁRIA] | Não abriu em 2026-10-24: a FAQ, o endereço antigo (redireciona para ela) e o glossário voltam só com a moldura | [SECUNDÁRIA] | https://fonts.google.com/faq · https://developers.google.com/fonts/faq · https://fonts.google.com/knowledge/glossary/licensing |

## 2. O que mudou de verdade nas bases do grupo, e que regra de prompt isso afeta

Nenhum fato das bases do TESEU e da EDNA mudou. Tudo o que abriu confirmou. Três detalhes novos, sem mudar regra:

1. **Deque, 57%:** o número é do volume de problemas achados, pesado pela gravidade, e não da fração de critérios WCAG. O prompt do TESEU (v1.5) não cita o número; a regra "axe sem erro não é acessível" (base, 2.2) continua certa. Nenhuma frase de prompt muda.
2. **Texto grande em px:** a W3C escreve "approximately 18.5px" para 14 pt em negrito; a base diz 18,66 px (a conta 14 × 1,333). A regra é em pt e não muda. Se o kit do TESEU medir em px, 18,66 px é o limite exato; não vi o número no kit (`TESEU/kit/*.mjs`).
3. **Ícone do iOS (EDNA):** a página oficial do Icon Composer fala em três modos (Default, Dark, Mono). A fonte secundária do D6 fala em quatro variações (padrão, escura, transparente, tingida). O prompt da EDNA, seção 10 ("Ícone de app e favicon, especificação para o Thomas"), manda buscar os números na base, parte D. Até abrir as HIG, a EDNA não deve dar a lista de variações nem o 1024 px como oficial. A frase do prompt já basta; não precisa mudar.

## 3. Pedidos extras (só neste relatório; nenhum arquivo deles foi editado)

### 3a. Links de `DEDALO/revisao_2026-10-20/links.md` contra a seção 26 do `DEDALO/DEDALO_v1_14.md`

Com o teto de 40 chamadas, abri 3 dos 21 links da lista "Não abriram em 2026-10-20". Os 7 da Anthropic que abriram em 2026-10-20 não foram reabertos.

| Link | Abre hoje? | Diz o que a seção 26 afirma? | Força |
| :-- | :-- | :-- | :-- |
| https://developers.openai.com/api/docs/guides/prompt-engineering | Sim | Sim: é o guia de engenharia de prompts (parâmetro `instructions`, mensagens do desenvolvedor, Markdown e XML, exemplos, contexto, cache de prompt no começo, modelos de raciocínio contra GPT). Fato novo: a página diz que a criação de prompts perde destaque desde 03/06/2026 e que o endpoint `v1/prompts` desliga em 30/11/2026. Isso interessa ao `DEDALO_v1_10_limites_plataformas.md` | [OFICIAL] |
| https://genai.owasp.org/llm-top-10/ | Sim | Sim: edição 2025, LLM01 Prompt Injection a LLM10 Unbounded Consumption, os mesmos códigos e nomes. Não há edição mais nova. A seção 26 diz "confirmada por busca, como fonte secundária": pode subir para [OFICIAL] | [OFICIAL] |
| https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm | Sim | Sim: Lei 13.709/2018 (LGPD); art. 5º, II (dado sensível inclui saúde) e art. 11. A página traz a redação da Lei 15.352/2026 em itens do art. 5º (VIII e XIX). Isso é com o MURDOCK | [OFICIAL] |

Não tentados nesta rodada (18): os outros dois da OpenAI (prompt-caching, GPTs e a FAQ de retirada), o do Gemini (ai.google.dev), os dois do arXiv, UNICEF/INAF, TJBA, UserTesting, Baymard, FHWN, Damásio (STJ), os dois de Simon Willison, o fórum da OpenAI e os três do suporte do Gemini.

### 3b. Ponto 9 da tabela de pontos em aberto de `THOMAS/THOMAS_v6_17_ficha.md`

| Fato | Antes (Thomas) | O que a página oficial diz (2026-10-24) | Força | URL |
| :-- | :-- | :-- | :-- | :-- |
| Vercel Hobby é não comercial | [CONFERIR] / busca | "the Hobby plan restricts users to non-commercial, personal use only" (página atualizada em 14/09/2026). Hobby: 200 projetos, 100 deploys por dia, função até 300 s, logs por 1 hora; inclui 1.000.000 de invocações, 4 horas de CPU ativa, 360 GB-h de memória e 100 GB de transferência; quem passa do limite espera 30 dias | [OFICIAL] | https://vercel.com/docs/plans/hobby |
| Vercel Hobby: "máximo de 12 funções serverless por projeto" | regra do prompt, seção 8 | A tabela de limites (atualizada em 16/09/2026) diz "Functions Created per Deployment: Framework-dependent" para o Hobby. O número 12 não aparece. A página de runtimes, onde fica o detalhe, não foi aberta | Não confirmado; **provável mudança** | https://vercel.com/docs/limits |
| Cron da Vercel no Hobby | "1×/dia" | Uma vez por dia; expressão mais frequente falha no deploy; precisão de hora em hora (±59 min); 100 cron jobs por projeto em todos os planos; Pro e Enterprise por minuto; fuso sempre UTC | [OFICIAL] | https://vercel.com/docs/cron-jobs/usage-and-pricing · https://vercel.com/docs/cron-jobs |
| `maxDuration` | não abriu | Com Fluid compute (o padrão): Hobby 300 s de padrão e de máximo; Pro e Enterprise 300 s de padrão, até 800 s, e até 1.800 s em beta. No App Router: `export const maxDuration = N` no arquivo da rota (página de 24/08/2026). O `maxDuration = 60` do LifeFit cabe | [OFICIAL] | https://vercel.com/docs/functions/configuring-functions/duration |
| Tamanho do corpo da função | não abriu | Não tentado (teto) | pendente | https://vercel.com/docs/functions/runtimes |
| Supabase grátis: pausa | 7 dias; restauração por até 90 dias | Pausa depois de "low activity over a 7-day period"; alguns pedidos ao banco por dia bastam; restauração "up to 1 year after it was paused". **O prazo mudou: 1 ano, não 90 dias** | [OFICIAL] | https://supabase.com/docs/guides/platform/free-project-pausing |
| pg_cron | não abriu | A página do pg_cron (modificada em 23/10/2026) manda para Supabase Cron: no máximo 8 jobs ao mesmo tempo; cada job até 10 minutos; histórico em `cron.job_run_details`; de "every second to once a year". O fuso não é citado | [OFICIAL] | https://supabase.com/docs/guides/database/extensions/pg_cron · https://supabase.com/docs/guides/cron |
| pg_net | não abriu | Assíncrono; até 200 pedidos por segundo; resposta guardada 6 horas em `net._http_response` (`pg_net.ttl`); tempo-limite padrão 2.000 ms; tabelas sem log (perdem pedidos numa queda); API em beta. O resumo da página também diz que PATCH e PUT não têm suporte | [OFICIAL] | https://supabase.com/docs/guides/database/extensions/pg_net |
| Vault | não abriu | Cifra autenticada (AEAD, libsodium) no disco; `vault.create_secret(...)`; leitura pela view `vault.decrypted_secrets` (restringir quem lê); a chave nunca fica no banco, o Supabase guarda uma por projeto | [OFICIAL] | https://supabase.com/docs/guides/database/vault |
| Limites de e-mail do Auth | "limite por hora" | 2 e-mails por hora com o provedor padrão (vale para o projeto todo; muda com SMTP próprio); OTP e link mágico: 60 s por usuário; entrar e cadastrar: 30 pedidos por 5 min por IP; MFA 15 por minuto | [OFICIAL] | https://supabase.com/docs/guides/auth/rate-limits |
| RLS e SMTP do Supabase | não abriu | Não tentados (teto) | pendente | https://supabase.com/docs/guides/database/postgres/row-level-security · https://supabase.com/docs/guides/auth/auth-smtp |
| Next.js 16 | busca | Publicado em 21/10/2025; Turbopack estável e padrão (`--webpack` para sair); `proxy.ts` no lugar de `middleware.ts` (que segue só para Edge e está obsoleto); React 19.2; Node 20.9 ou mais; TypeScript 5.1 ou mais; cache em disco do Turbopack em **beta** na 16.0 (o "estável na 16.1" não foi conferido: o post da 16.1 não foi aberto) | [OFICIAL] | https://nextjs.org/blog/next-16 |
| React 19 | não abriu | Estável em 05/12/2024; Actions, `useActionState`, `useFormStatus`, `useOptimistic`, `use`. Sobre o formulário: "When a `<form>` Action succeeds, React will automatically reset the form for uncontrolled components" (`requestFormReset` para limpar à mão) | [OFICIAL] | https://react.dev/blog/2024/12/05/react-19 |
| WCAG 2.2 | não abriu | Recomendação de 12/12/2024 | [OFICIAL] | https://www.w3.org/TR/WCAG22/ |

O que isso mexe no Thomas (para o Thomas ou o DÉDALO decidirem; nada foi editado):
- `THOMAS/THOMAS_v6_17_unificado.md`, seção 8, "Restrições de plataforma", item **Vercel Hobby**: a frase "máximo de **12 funções serverless** por projeto" não está mais na página de limites. A frase "plano Hobby é para uso **não comercial**" está confirmada e pode perder o [CONFERIR]. "cron nativo roda **1×/dia**" está confirmado; dá para acrescentar "com até 59 min de atraso".
- A mesma seção, linha "Conferência de 20/10/2026": "deixa restaurar por 90 dias" passa a ser **1 ano**. Também na ficha v6.17, tabela de fatos (linha "Supabase grátis pausa o projeto").
- Nuance para a biblioteca do Thomas e para o `CLAUDE.md` do LifeFit (v0.21.3): eles dizem "o React 19 limpa o `<form action={fn}>` depois de todo envio". O post oficial diz "quando a Action dá certo". A solução do `ActionForm` continua valendo. Só a explicação deveria dizer "quando a Action termina sem erro".

### 3c. Ponto 13 de `3D_MAKER/3D_MAKER_v1_7_ficha.md`

| Fato | O que abriu (2026-10-24) | Força | Seção do prompt `3D_MAKER_v1_7.md` afetada | URL |
| :-- | :-- | :-- | :-- | :-- |
| P1S: bico de fábrica de aço inox 0,4 mm; 0,2, 0,6 e 0,8 opcionais | O wiki da P1S diz "Stainless Steel", 0,4 mm de fábrica, opcionais 0,2, 0,6 e 0,8 | [OFICIAL] | Seção 2 ("Bico de fábrica da P1S é de aço inox 0,4 mm ... [REFERÊNCIA: trechos de busca]") e seção 4, linha "Bico de fábrica": o rótulo pode subir para [CONFIRMADO] | https://wiki.bambulab.com/en/p1/manual/unboxing-p1s |
| P1S: bico até 300 °C, mesa até 100 °C | O wiki da P1S diz "Max Hot End Temperature 300 ℃" e "Max Build Plate Temperature 100 ℃" | [OFICIAL] | Seção 4, linha "Limites do equipamento" (a parte das temperaturas) | mesma |
| P1S: 256 mm, 500 mm/s, 20 m/s² | `bambulab.com/en/p1` mostra só a **P1P**, com os mesmos números (256 × 256 × 256 mm, 300 °C, 100 °C, 500 mm/s, 20 m/s², inox). Na página da P1S, a velocidade e a aceleração não foram lidas | [OFICIAL] para a P1P; P1S pendente | Seção 4, "Limites do equipamento" (velocidade e aceleração continuam [REFERÊNCIA]) | https://bambulab.com/en/p1 |
| Loja da Bambu (P1S e fichas de filamento) | Não tentada (teto) | pendente | Seção 4 (materiais), seção 9 | https://store.bambulab.com/ |
| Inmetro, Portaria 231/2026 (LED) | Só o índice de perguntas do Inmetro abriu (publicado em 03/08/2026). Ele traz os títulos ("O novo regulamento da Portaria nº 231/2026 já está valendo?"), mas não as respostas nem o texto da portaria | [OFICIAL] só para a existência da FAQ; o conteúdo segue pendente | Seção 16, "Brinquedo e luminária para venda no Brasil", e 24.10 (lightbox) | https://www.gov.br/inmetro/pt-br/acesso-a-informacao/perguntas-frequentes/avaliacao-da-conformidade/lampadas-e-luminarias-led-portaria-inmetro-no-231-2026-consumidores/lampadas-e-luminarias-led-portaria-inmetro-no-231-2026-consumidores |
| ISO 273:1979 (furos de passagem) | A busca só achou páginas de catálogo e de venda (ISO, ANSI, CSA). A norma é paga e a tabela não está aberta | [OFICIAL-TRECHO] só para a existência (ISO 273:1979, "Fasteners — Clearance holes for bolts and screws") | Seção 10, tabela de parafusos (passagem M3 3,4; M4 4,5; M5 5,5; M6 6,6; M8 8,6), sem mudança | https://www.iso.org/standard/4183.html |
| ruthex RX-M3x5.7 (furo 4,0; parede 1,6) | A página inicial confirma os nomes "RX-M3x5.7" e "RX-M4x8.1", mas não traz medidas. As medidas ficam na página do produto e nos dados de CAD, que não foram abertos (teto) | [OFICIAL] só para os nomes; medidas pendentes | Seção 9.5 (inserto M3, furo 4,0), seção 10 (linha do inserto) e 24.12 (cupom 3,9, 4,0 e 4,1) | https://www.ruthex.de/ · próxima rodada: https://www.ruthex.de/collections/gewindeeinsatze/products/ruthex-gewindeeinsatz-m3-100-stuck-rx-m3x5-7-messing-gewindebuchsen · https://www.ruthex.de/pages/cad-daten |

## 4. O que continua pendente e por quê

- **TESEU:** satisfice.com (seção 1), `vercel.com/docs/errors/DEPLOYMENT_NOT_FOUND` e os sites publicados (seção 11), a Understanding do 2.5.8 e "What's new in 2.2", `web.dev/articles/defining-core-web-vitals-thresholds`, as páginas de cobrança e de eventos do GitHub (`schedule`) e as datas de publicação no npm (o `/latest` não traz o campo `time`). Motivo: o teto de 40 chamadas. Os livros (Whittaker, Kaner, ISTQB) são método, não número.
- **EDNA:** B5 (PMC na verificação de robô, NEI com erro), F4 (o Google Fonts só carrega a moldura pelo WebFetch; da próxima vez, ler a aba de licença de cada fonte ou o repositório `google/fonts` no GitHub), D6 (as HIG da Apple só carregam a moldura; tentar a documentação do Xcode, "Configuring your app icon"). D2 (1.4.11) pode subir para [OFICIAL] lendo o mesmo `w3.org/TR/WCAG22/`; não foi pedido nesta leitura.
- **Extras:** 18 links do DÉDALO (lista em 3a); Vercel (corpo da função, região, middleware), Supabase (RLS, SMTP, preços); Bambu (loja e fichas), texto da Portaria 231/2026, tabela da ISO 273, medidas do ruthex.

## 5. Conferência de perda (script python, linha inteira da base antiga contra a nova)

| Base | Linhas não vazias antigas | Reescritas de propósito | Faltando sem motivo |
| :-- | :-- | :-- | :-- |
| TESEU v1.1 → v1.6 | 163 | 8 | 0 |
| EDNA v1.0 → v1.1 | 102 | 4 | 0 |

Linhas reescritas de propósito (o texto antigo continua dentro da linha nova; só entrou o acréscimo ou a troca de etiqueta):
- TESEU: (1) título "# TESEU v1.1 — Base de conhecimento" (vira v1.6; o título antigo fica na linha "Título da base anterior"); (2) o parágrafo "SUBSTITUÍDO em 2026-10-20 por: o texto normativo..." (w3.org abriu); (3) a linha 1.4.3 da tabela 2.1 (escala grande [OFICIAL]); (4) o item "Publicada como Recomendação da W3C em 05 de outubro de 2023..." (conferido); (5) o parágrafo "SUBSTITUÍDO em 2026-10-20 por: o README oficial do axe-core..." (estudo da Deque aberto); (6) o parágrafo "A classificação oficial usa o 75º percentil..." (web.dev aberta); (7) o parágrafo "Conferido em 2026-10-20 na fonte [OFICIAL]: os limites estão no código..." (web.dev viva); (8) o item "Página de releases: v1.64.1..." (playwright.dev aberta).
- EDNA: (1) título "# EDNA v1.0 — Base de conhecimento" (vira v1.1; o antigo fica na linha "Título da base anterior"); (2) linha B5 (tentativa de 2026-10-24); (3) linha D1 ([SECUNDÁRIA] para [OFICIAL]); (4) linha F4 (tentativa de 2026-10-24).

Linhas acrescentadas: a nota do topo nas duas bases; no TESEU, a linha de reconferência do npm (seção 9), a do GitHub Actions (seção 10), a do ambiente (seção 12) e a seção 8.2; na EDNA, a linha D6.1.

## 6. Pedidos a outros agentes (frase pronta)

| Agente | Item | Frase pronta |
| :-- | :-- | :-- |
| Thomas | Seção 8, Supabase grátis; ficha v6.17, tabela de fatos | "Conferido em 2026-10-24 em https://supabase.com/docs/guides/platform/free-project-pausing [OFICIAL]: o projeto grátis pausa depois de 7 dias de pouca atividade e pode ser restaurado por até 1 ano depois da pausa (SUBSTITUI os 90 dias)." |
| Thomas | Seção 8, Vercel Hobby | "Conferido em 2026-10-24 em https://vercel.com/docs/limits e /docs/plans/hobby [OFICIAL]: Hobby é só para uso pessoal e não comercial; função até 300 s; cron uma vez por dia, com até 59 min de atraso, sempre em UTC; 100 cron jobs por projeto. O limite de 12 funções não aparece mais (a página diz 'Framework-dependent'): reconferir em /docs/functions/runtimes antes de usar como regra." |
| Thomas | Biblioteca (pg_cron, pg_net, Vault, e-mail) | "Conferido em 2026-10-24 [OFICIAL]: Supabase Cron, no máximo 8 jobs ao mesmo tempo e cada um até 10 min, histórico em cron.job_run_details; pg_net até 200 pedidos/s, resposta guardada 6 h, tempo-limite padrão 2 s; Vault com chave fora do banco, leitura por vault.decrypted_secrets; Auth com provedor padrão manda 2 e-mails por hora." |
| Thomas (e `CLAUDE.md` do LifeFit, pelo Matheus) | Formulário do React 19 | "Pelo post oficial de 05/12/2024 (https://react.dev/blog/2024/12/05/react-19), o React limpa o formulário não controlado quando a Action dá certo; trocar 'depois de todo envio' por 'quando a Action termina sem erro'." |
| DÉDALO | Seção 26 e `DEDALO_v1_10_limites_plataformas.md` | "Em 2026-10-24 abriram [OFICIAL] o guia da OpenAI, a lista do OWASP (edição 2025, LLM01 a LLM10, sem edição nova) e a LGPD no Planalto. A lista do OWASP pode deixar de ser 'por busca, como fonte secundária'. A OpenAI avisa que o endpoint v1/prompts desliga em 30/11/2026." |
| MURDOCK | LGPD | "A página da LGPD no Planalto (aberta em 2026-10-24) traz a redação da Lei 15.352/2026 em itens do art. 5º (VIII e XIX); conferir o efeito no que a família diz sobre dado de saúde." |
| MURDOCK e 3D MAKER | Portaria Inmetro 231/2026 | "Só o índice de perguntas do Inmetro abriu (03/08/2026); o texto, a vigência e os prazos continuam por conferir no DOU ou nas subpáginas da FAQ." |
| 3D MAKER | Seções 2 e 4 | "Wiki oficial da P1S aberto em 2026-10-24 (https://wiki.bambulab.com/en/p1/manual/unboxing-p1s): bico de fábrica de aço inox 0,4 mm (opcionais 0,2, 0,6 e 0,8), bico até 300 °C, mesa até 100 °C. Velocidade e aceleração confirmadas só na página da P1P." |
