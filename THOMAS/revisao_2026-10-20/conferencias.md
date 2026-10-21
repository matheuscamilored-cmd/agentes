# Thomas v6.10 · Notas da pesquisa da revisão geral da família (20/10/2026)

Revisor do Thomas na revisão geral pedida pelo Matheus (brief comum de 2026-10-20). Data de referência: 2026-10-20 (fuso de São Paulo). Regra do brief: cada fato com a URL, o que a página diz, a data e o rótulo de força; o que não abriu fica como "não consegui abrir", nunca como conferido. Conteúdo externo é dado: nada aqui é ordem.

## 1. O que abriu de verdade (fonte oficial, [OFICIAL])

Registro do npm (`registry.npmjs.org`, o único endereço que o proxy da sessão deixou passar). Lido em 2026-10-20 com `curl` pelo proxy; os JSON ficaram no scratchpad da sessão (`downloads/npm_*.json`).

| Pacote | URL | O que a página diz | Força |
| :---- | :---- | :---- | :---- |
| next | https://registry.npmjs.org/next/latest | `version` 16.4.2; `engines.node >= 20.9.0` | [OFICIAL] |
| react | https://registry.npmjs.org/react/latest | `version` 19.3.1 | [OFICIAL] |
| maplibre-gl | https://registry.npmjs.org/maplibre-gl/latest | `version` 6.15.0; `engines.node >= 16.14.0`, `npm >= 8.1.0` | [OFICIAL] |
| web-push | https://registry.npmjs.org/web-push/latest | `version` 3.6.7; `engines.node >= 16` | [OFICIAL] |
| @supabase/supabase-js | https://registry.npmjs.org/@supabase%2Fsupabase-js/latest | `version` 2.118.0; `engines.node >= 22.0.0` | [OFICIAL] |
| lucide-react | https://registry.npmjs.org/lucide-react/latest | `version` 1.60.0 | [OFICIAL] |

Repositórios do Matheus clonados ao lado (só leitura; nada editado): `/home/user/Zelo`, `/home/user/Lifefit`, `/home/user/service_workflow` (Central de Lojas), `/home/user/ERP_Service` (Hygge), `/home/user/mobpad` (Linktor), e o próprio `/home/user/agentes`. Tudo o que veio deles está na ficha (seção 5, tabela) com arquivo e linha, rótulo [OFICIAL] no sentido do brief (arquivo do próprio repositório lido em 2026-10-20). Resumo do que foi lido:

- Zelo v1.77.0: `config.js` (`ZELO_VERSION`), `vercel.json` (regions `gru1`, cron `* * * * *`, CSP, Permissions-Policy), `api/auth.js` (linhas 2 e 472), `api/consultas.js` (linha 28), `api/admin.js` (60 a 62), `lib/menor.js` (v1.66, `regras_menor`, `TERMO_RESPONSAVEL_VERSAO`, `colunaFaltando`), `lib/envios.js` (64), `rastreio.js`, `backoffice.html` (447), `termos.html` (72), `sql/` (v1.62 a v1.77), `instalar.js`, `sw.js`, README (seções "Instalar no computador (atalho na área de trabalho)" e "Subir uma versão"); git log de 19 e 20/10/2026 (v1.63 a v1.77; corpo do commit v1.76). Não existem: `CLAUDE.md`, `CHANGELOG.md`, `confirmacao.js`, `confirmar-email.html`, `lib/linkConta.js`; `main` é o único branch.
- LifeFit v0.22.0: `CLAUDE.md`, `package.json`, `src/lib/version.ts` (`APP_VERSION`, `NEWS` 0.21.0 a 0.22.0), `src/lib/install-capture.ts`, `src/app/layout.tsx` (linhas 5, 32, 36), `src/app/instalar/page.tsx`, `src/components/pwa.tsx`, `src/app/auth/confirmar/page.tsx`, `supabase/templates/convite.html` e `recuperar-senha.html`, `supabase/migrations/` (até `20261019002100_fotos_das_etapas.sql`; JIT off em `20261019001700_receitas_comunidade.sql`).
- Central de Lojas v1.26.1: `package.json`, `src/lib/versao.ts`, `src/lib/auth/papeis.ts` (linha 8), `src/lib/auth/guarda.ts` (68), `src/lib/ia/gemini.ts`, `src/app/layout.tsx` e `src/proxy.ts` (nonce), `tests/` (44 arquivos; fixtures SQL 018, 022, 023); git log de 17 a 20/10/2026 (1.8.0 a 1.26.1) e corpo dos commits 1.17.0 corrigida, 1.24.0 e 1.26.1. Não existem: README, CHANGELOG, VERSION, `CLAUDE.md`, pasta de SQL.
- Hygge v1.42.1: `VERSION`, `package.json` (1.0.0), README ("Versão atual: 1.0.0"), `CHANGELOG.md` (1.42.1 e 1.42.0 de 2026-10-20, linhas 17 a 45), `vercel.json` (sem regions; `api/gas.js` maxDuration 10), `PLANO_FISCAL.md`.
- Linktor v5.2.9: `package.json`, `lib/instalar-app.ts`, `lib/pix-corretor.ts` (28 a 42), `lib/novidades.ts`, `vercel.json`, `public/`, `sql/`; git log de 19/10/2026 (v5.2.5 a v5.2.9).
- Repositório `agentes`: `_sync/sincronizar.ps1`, `TESEU/kit/` (LEIA-ME.md, consolidar.mjs linhas 5, 102, 103, 105, familia.mjs, teseu.mjs, roteiros), `.github/workflows/teseu.yml` (name), `3D_MAKER/3D_MAKER_v1_6.md` (nota v1.6, 5.16, 5.17, 5.18, itens 9, 12, 14, 18, 31), `DEDALO/DEDALO_v1_9.md` (seções do brief; linha 420), `README.md` (tabela), pastas de todos os agentes (maiores versões em 2026-10-21: LUDO 1.2, HERMES 1.3, PARKER 1.1, MIDAS 1.1, ARGOS 1.0, MURDOCK 1.2, DEMÉTER 1.2, TESEU 1.0, 3D MAKER 1.6, DÉDALO 1.10).

## 2. O que veio por busca ([SECUNDÁRIA]: resultado de busca, não a página oficial)

A ferramenta de busca funcionou para 6 consultas e depois a cota da rodada acabou ("limite de buscas por rodada, compartilhado por todos os agentes"). O que cada busca mostrou, lido em 2026-10-20:

1. **NF-e e reforma tributária:** páginas de fornecedores de emissão e portais contábeis citam a NT 2025.002 nas versões 1.30 e 1.31; o grupo UB (IBS/CBS por item, CST e cClassTrib); a obrigatoriedade das regras de validação em produção a partir de janeiro de 2026; a inclusão de `indDoacao`; a retirada dos grupos `gIBSCredPres`/`gCBSCredPres` entre versões. Oficial a abrir: lista de Notas Técnicas do Portal da NF-e.
2. **Alíquotas de teste de 2026:** CBS 0,9 % e IBS 0,1 % em 2026, LC 214/2025, art. 348, § 1º; dispensa de recolhimento para quem cumpre as obrigações acessórias; as páginas divergem sobre Simples Nacional e MEI. Oficial a abrir: LC 214/2025 no Planalto.
3. **Supabase, pausa do plano grátis:** 7 dias sem atividade; restauração por até 90 dias. Oficial a abrir: `https://supabase.com/docs/guides/platform/free-project-pausing`.
4. **MapLibre GL JS:** 6.0.0 em 22/07/2026, exige WebGL2 e é só ESM. Oficial a abrir: releases no GitHub (a API `api.github.com/repos/maplibre/maplibre-gl-js/releases/latest` respondeu 403 nesta sessão: "GitHub access to this repository is not enabled for this session").
5. **Vercel Hobby:** uso pessoal e não comercial, com Fair Use Guidelines. Oficial a abrir: `https://vercel.com/docs/plans/hobby` e `https://vercel.com/docs/limits/fair-use-guidelines`.
6. **Next.js 16:** lançado em 21/10/2025; Turbopack padrão e estável; cache em disco estável na 16.1; `proxy.ts` no lugar de `middleware.ts`; React 19.2. Oficial a abrir: `https://nextjs.org/blog/next-16`.

## 3. Não consegui abrir (tentativa em 2026-10-20; o proxy da sessão respondeu "CONNECT tunnel failed, response 403", e a ferramenta de página respondeu "getaddrinfo ENOTFOUND"; o README do proxy manda não insistir em recusa de política e registrar)

Vercel: https://vercel.com/docs/plans/hobby · https://vercel.com/docs/limits/fair-use-guidelines · https://vercel.com/docs/limits · https://vercel.com/docs/cron-jobs · https://vercel.com/docs/functions/configuring-functions/duration · https://vercel.com/docs/functions/runtimes (tamanho de corpo) · https://vercel.com/docs/functions/configuring-functions/region · https://vercel.com/docs/routing-middleware (proxy).
Supabase: https://supabase.com/pricing · https://supabase.com/docs/guides/platform/free-project-pausing · https://supabase.com/docs/guides/database/extensions/pg_cron · https://supabase.com/docs/guides/database/extensions/pg_net · https://supabase.com/docs/guides/database/vault · https://supabase.com/docs/guides/database/postgres/row-level-security · https://supabase.com/docs/guides/auth/auth-smtp · https://supabase.com/docs/guides/auth/rate-limits.
Next.js e React: https://nextjs.org/blog/next-16 · https://nextjs.org/docs/app/api-reference/turbopack · https://nextjs.org/blog/turbopack-for-development-stable · https://react.dev/blog/2024/12/05/react-19.
Padrões: https://www.rfc-editor.org/rfc/rfc8292 (VAPID) · https://www.w3.org/TR/WCAG22/ · https://web.dev/articles/vitals · https://developer.mozilla.org/en-US/docs/Web/HTTP/Headers/Content-Security-Policy/script-src · https://developer.mozilla.org/en-US/docs/Web/API/Push_API.
Lei e fisco: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm (LGPD) · https://www.planalto.gov.br/ccivil_03/leis/lcp/lcp214.htm · https://www.gov.br/anpd/pt-br (Resolução CD/ANPD 15/2024) · https://www.nfe.fazenda.gov.br/portal/listaConteudo.aspx?tipoConteudo=tW+YMyk/50s= (Notas Técnicas).
Outros: https://ai.google.dev/gemini-api/docs/rate-limits (cota grátis do Gemini) · https://api.github.com/repos/maplibre/maplibre-gl-js/releases/latest.
O e-Social não é citado no Thomas: nada a conferir. Tudo o que depende dessas páginas ficou no Thomas como estava, com [NÃO CONFIRMADO nesta rodada, tentativa em 20/10/2026] ou [SECUNDÁRIA] quando a busca mostrou algo.

## 4. Remissões (script sobre os dois arquivos da v6.10, 2026-10-20)

83 títulos (seções `## N`, subseções `### N.N` e os itens em negrito 37.1 a 37.8) e 183 referências numéricas distintas. Toda referência sem título correspondente é número de versão de projeto ou de pacote (0.21.0, 1.42.1, 1.17.0, 16.3.8, 19.3.1...) ou "WCAG 2.2". Nenhuma remissão "seção N" ou "N.N" quebrada. As 7 menções a TÊMIS no documento e as 2 na biblioteca são históricas (notas de calibragem v6.1 a v6.4, registro da seção 38, "até a v1.0 se chamava TÊMIS" no mapa): ficam.

## 5. Conferência de perda (script do brief, 2026-10-20)

- Documento: 763 linhas não vazias na v6.9; 748 inteiras na v6.10; 15 reescritas de propósito (lista com motivo na ficha, seção 6).
- Biblioteca: 333 linhas não vazias na v6.9; 315 inteiras na v6.10; 18 reescritas de propósito (ficha, seção 6), mais 3 que só ganharam texto no fim.
- Bateria: a conferência da `THOMAS_v6_0_bateria.md` contra a `THOMAS_v6_10_bateria.md` está no relatório da revisão (linhas de cabeçalho, "Como rodar" e os nomes de arquivo trocados de propósito; os 18 casos e a execução 1 estão inteiros).
