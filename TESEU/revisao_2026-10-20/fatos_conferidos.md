# TESEU · revisão de 2026-10-20 · fatos conferidos (URL aberta, o que a página diz, data, força)

Revisão geral da família de 20/10/2026, pedida pelo Matheus. Data de todas as conferências: 2026-10-20. A cota de busca na web (compartilhada entre os revisores da rodada) estava esgotada quando o TESEU começou: nenhuma busca foi feita; tudo foi por URL direta (WebFetch, `curl`, `gh api`). O que não abriu está no fim, como "não consegui abrir", e nunca como conferido.

## 1. W3C, WCAG 2.2 (repositório oficial `w3c/wcag`) [OFICIAL]

- `https://github.com/w3c/wcag/blob/main/guidelines/index.html`: título "Web Content Accessibility Guidelines (WCAG) 2.2"; registro de mudanças: "original publication on 05 October 2023" e "2024-12-12: Republished WCAG 2.2, incorporating the following errata".
- `https://github.com/w3c/wcag/blob/main/guidelines/sc/20/contrast-minimum.html`: nível AA; "contrast ratio of at least 4.5:1"; texto em escala grande "at least 3:1"; sem exigência para texto incidental e logotipo. A definição de escala grande (18 pt / 14 pt negrito) não estava na página.
- `.../guidelines/sc/21/non-text-contrast.html`: AA; 3:1 contra cores adjacentes para componentes de interface e seus estados (exceto inativos e aparência do navegador) e para objetos gráficos.
- `.../guidelines/sc/21/reflow.html`: AA; 320 px CSS (vertical) e 256 px CSS (horizontal), sem rolagem em duas direções; "320 CSS pixels is equivalent to a starting viewport width of 1280 CSS pixels wide at 400% zoom".
- `.../guidelines/sc/20/resize-text.html`: AA; "text can be resized without assistive technology up to 200 percent without loss of content or functionality".
- `.../guidelines/sc/20/use-of-color.html`: A; "Color is not used as the only visual means of conveying information".
- `.../guidelines/sc/20/keyboard.html`: A; "All functionality of the content is operable through a keyboard interface without requiring specific timings"; exceção para função que depende do caminho do movimento.
- `.../guidelines/sc/20/focus-visible.html`: AA; "the keyboard focus indicator is visible".
- `.../guidelines/sc/22/focus-not-obscured-minimum.html`: AA, novo; "the component is not entirely hidden due to author-created content".
- `.../guidelines/sc/22/target-size-minimum.html` e `.../understanding/22/target-size-minimum.html`: AA, novo; "at least 24 by 24 CSS pixels"; cinco exceções: Spacing, Equivalent, Inline, User Agent Control, Essential.
- `.../guidelines/sc/20/error-identification.html`: A; item errado identificado e erro descrito em texto.
- `.../guidelines/sc/20/error-suggestion.html`: AA; sugestão de correção quando conhecida, salvo segurança ou propósito.
- `.../guidelines/sc/22/redundant-entry.html`: A, novo; informação já dada é preenchida sozinha ou fica disponível para selecionar; exceções: essencial, segurança, informação que já não vale.
- `.../guidelines/sc/22/accessible-authentication-minimum.html`: AA, novo; sem teste cognitivo, salvo alternativa, mecanismo de ajuda, reconhecimento de objetos ou conteúdo pessoal.
- `.../guidelines/sc/20/name-role-value.html`: A; nome e função determináveis por programa; estados e valores definíveis; notificação de mudança.
- `.../guidelines/sc/20/parsing.html`: "Parsing (Obsolete and removed)"; "This criterion no longer has utility and is removed".

## 2. Google, Core Web Vitals [OFICIAL]

- `https://github.com/GoogleChrome/web-vitals/blob/main/README.md`: `rating` em `good`, `needs-improvement`, `poor`; limites de exemplo `[2500, 4000]`, `[200, 500]`, `[0.1, 0.25]`; 75º percentil.
- `.../src/onLCP.ts`: `LCPThresholds: MetricRatingThresholds = [2500, 4000]`. `.../src/onINP.ts`: `[200, 500]`. `.../src/onCLS.ts`: `[0.1, 0.25]`.
- `https://github.com/GoogleChrome/web.dev/blob/main/src/site/content/en/blog/defining-core-web-vitals-thresholds/index.md`: artigo de 2020-05-21 (atualizado 2022-07-18), era do FID (100 ms / 300 ms); página "boa" com pelo menos 75% das visitas no bom, "ruim" com pelo menos 25% no ruim; limite bom escolhido para ser alcançável. `.../blog/vitals/index.md` respondeu 404.

## 3. Playwright [OFICIAL]

- `https://github.com/microsoft/playwright/blob/main/docs/src/best-practices-js.md`: testar comportamento visível ao usuário; testes isolados; não testar terceiros (simular rede); localizadores `getByRole` com encadeamento e filtro.
- `https://github.com/microsoft/playwright/blob/main/docs/src/browsers.md`: `channel` (`chrome`, `msedge`, `chrome-beta`, `msedge-beta`, `chrome-dev`, `msedge-dev`, `chrome-canary`, `msedge-canary`), não instalados por padrão; `PLAYWRIGHT_BROWSERS_PATH`; `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD`; `chromium-headless-shell`, `--only-shell` e `--no-shell`.
- `https://github.com/microsoft/playwright/releases`: v1.64.1 (14 Oct), v1.64.0 (07 Oct: Chromium 156.0.8078.4, Firefox 157.0, WebKit 27.2; mudanças que quebram: `screen` nos descritores, iframe invisível escondido, JSX pelo tsconfig, `--update-snapshots=missing`), v1.63.0 (04 Sep). O arquivo `docs/src/release-notes-js.md` voltou só com a moldura da página (grande demais).
- `https://registry.npmjs.org/playwright`: latest 1.64.1 (2026-10-14); 1.56.1 publicada em 2025-10-17. `@playwright/test` 1.64.1; `playwright-core` 1.64.1.
- Versão instalada no kit (lida em `kit/node_modules`): playwright 1.56.1, `browsers.json` pede chromium 141.0.7390.37 (build 1194) e `chromium-headless-shell`; `playwright-core` 1.56.1 (dentro do playwright) e 1.64.1 (no topo, par do `@axe-core/playwright`).

## 4. Deque, axe-core [OFICIAL]

- `https://github.com/dequelabs/axe-core/blob/develop/README.md`: "you can find on average 57% of WCAG issues automatically"; "incomplete" pede revisão manual; Chrome e Firefox testados em todo PR; `color-contrast` limitado no JSDOM.
- `https://github.com/dequelabs/axe-core/releases`: v4.14.0 (05 Oct: `label-content-name-mismatch` por padrão; etiquetas EN 301 549 v4 em `target-size`; 20 a 40% mais rápido), v4.13.0 (05 Aug: ElementInternals; `aria-allowed-attr` marca atributo obsoleto como needs review), v4.12.1 (10 Jun), v4.12.0 (01 Jun), v4.11.0 (09 Oct 2025). O `CHANGELOG.md` voltou só com a moldura da página.
- `https://registry.npmjs.org/axe-core`: latest 4.14.0 (2026-10-05); 4.10.3 em 2025-03-05. `@axe-core/playwright`: 4.14.0 (2026-10-15), engines node >= 22.12.0, peer `axe-core ~4.14.0`; 4.10.2 em 2025-06-03.

## 5. pixelmatch e pngjs [OFICIAL]

- `https://github.com/mapbox/pixelmatch/releases`: v8.0.0 (06 Oct: OKLab e HyAB no lugar do YIQ; `windowSize`; `ignoreMask`; antisserrilhado com transparência; API igual, `threshold` 0,1, contagens mudam), v7.2.0 (29 Apr), v7.1.1 (28 Apr), v7.1.0 (21 Feb 2025). `https://registry.npmjs.org/pixelmatch`: 8.0.0 em 2026-10-06; só ESM desde a 6.0.0. `pngjs`: 7.0.0.

## 6. GitHub Actions (repositório `github/docs` e `actions/runner-images`) [OFICIAL]

- `https://github.com/github/docs/blob/main/content/actions/reference/limits.md`: execução 35 dias; job 6 horas (hospedado) e 5 dias (self-hosted); fila self-hosted 24 h; jobs simultâneos Free 20 (5 macOS), Pro 40, Team 60, Enterprise 500 (50); matriz 256; 50 re-execuções; 500 execuções por 10 s; 1.500 eventos de API por 10 s.
- `https://github.com/github/docs/blob/main/data/reusables/billing/actions-included-quotas.md`: Free 500 MB e 2.000 min; Pro 1 GB e 3.000; Free para organizações 500 MB e 2.000; Team 2 GB e 3.000; Enterprise Cloud 50 GB e 50.000; cache 10 GB.
- `https://github.com/github/docs/blob/main/content/billing/concepts/product-billing/github-actions.md`: grátis em repositório público com executor padrão; executor maior sempre cobrado; Linux US$ 0,006 por minuto.
- `https://github.com/github/docs/blob/main/content/actions/reference/workflows-and-actions/events-that-trigger-workflows.md`: "Scheduled workflows will only run on the default branch"; repositório público desativa a agenda após 60 dias sem atividade; crontab guru para conferir a sintaxe. `.../data/reusables/actions/schedule-delay.md`: atraso em carga alta, "High load times include the start of every hour", jobs podem ser descartados. UTC não aparece em texto (fica [SECUNDÁRIA]).
- `https://github.com/github/docs/blob/main/data/reusables/actions/artifact-log-retention-statement.md`: logs e artefatos guardados por 90 dias por padrão, configurável.
- `https://github.com/actions/runner-images/blob/main/README.md`: `ubuntu-latest` = Ubuntu 24.04; existem `ubuntu-26.04`, `ubuntu-24.04`, `ubuntu-22.04` (x64 e arm64) e `ubuntu-slim`.
- `gh api repos/matheuscamilored-cmd/agentes/actions/runs`: execução 39462358106 do "TESEU · teste de telas" concluída com sucesso em 2026-10-20T17:00:20Z (job 17:00:23 a 17:02:18); artefato `teseu-relatorios-3`, 5.733.762 bytes, expira 2026-11-19; execuções anteriores das 16:35 e 16:41 falharam (construção do workflow).

## 7. Registro dos repositórios do Matheus (`gh api repos/matheuscamilored-cmd/<repo>`, campo `homepage`) [OFICIAL para o registro]

- `Lifefit`: `https://lifefit-rho.vercel.app` (privado; último push 2026-10-19). `Zelo`: `https://zelo-red.vercel.app`. `ERP_Service`: `https://erp-service-tau.vercel.app`. `service_workflow`: `https://service-workflow.vercel.app`. `agentes`: sem homepage. `mobpad`: a API respondeu que caminhos de repositório com id numérico não são aceitos (provável repositório renomeado); sem registro. `deployments` devolveu 403; `environments` foi bloqueado pelo proxy.

## 8. Não consegui abrir (tentativa em 2026-10-20; fica [NÃO CONFIRMADO]; lista para a próxima rodada)

`https://lifefit.vercel.app/` (curl: proxy 403; WebFetch: ENOTFOUND), `https://lifefit-rho.vercel.app/`, `https://agendazelo.com.br/`, `https://erp-service-tau.vercel.app/`, `https://vercel.com/docs/errors/DEPLOYMENT_NOT_FOUND`, `https://www.w3.org/TR/WCAG22/`, `https://www.w3.org/WAI/WCAG22/Understanding/target-size-minimum.html`, `https://www.w3.org/WAI/standards-guidelines/wcag/new-in-22/`, `https://w3c.github.io/wcag/guidelines/22/`, `https://web.dev/articles/vitals`, `https://web.dev/articles/defining-core-web-vitals-thresholds`, `https://docs.github.com/en/actions/reference/limits`, `https://docs.github.com/en/billing/managing-billing-for-your-products/managing-billing-for-github-actions/about-billing-for-github-actions`, `https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows`, `https://playwright.dev/docs/best-practices`, `https://playwright.dev/docs/release-notes`, `https://playwright.dev/docs/browsers`, `https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/`, `https://www.satisfice.com/download/heuristic-test-strategy-model`. Também sem conferir: livros de Whittaker e Kaner e o syllabus do ISTQB (não há página aberta).
