# Relatório do TESEU · Central dos Agentes

- **Quando:** 20/10/2026, 13:42:13 (horário de São Paulo)
- **Onde:** http://127.0.0.1:59910 · versão PAINEL/central-dos-agentes.html do repositório
- **Como:** navegador Chromium automático (Playwright), como um usuário: toque no celular (390 px), mouse no computador (1440 px). Aparelhos: celular, computador. Temas: claro.
- **Veredito do teste:** LIBERAR SÓ DEPOIS de corrigir os graves (S2).
- **Resumo:** Central dos Agentes: 8/8 jornadas passaram · S1 0 · S2 1 · S3 4 · S4 1 · barrados pela guarda 0

## Jornadas

| Jornada | Aparelho | Tema | Resultado | Onde parou |
| :-- | :-- | :-- | :-- | :-- |
| Visão geral | celular | claro | passou | — |
| Abrir um agente e ver as abas | celular | claro | passou | — |
| Buscar ponto em aberto | celular | claro | passou | — |
| Usuário curioso | celular | claro | passou | — |
| Visão geral | computador | claro | passou | — |
| Abrir um agente e ver as abas | computador | claro | passou | — |
| Buscar ponto em aberto | computador | claro | passou | — |
| Usuário curioso | computador | claro | passou | — |

## Achados (do mais grave ao mais leve)

### T01 · S2 · grave · Acessibilidade: Buttons must have discernible text

- **Tipo:** acessibilidade · **Onde:** Visão geral, passo "Print "visao-geral"" · celular · claro (9 vezes)
- **Telas:** Visão geral → Print "visao-geral" · Visão geral → Print "visao-geral-fim" · Abrir um agente e ver as abas → Print "argos-resumo" · Abrir um agente e ver as abas → Print "argos-pontos" · Abrir um agente e ver as abas → Print "argos-testes" · Abrir um agente e ver as abas → Print "argos-arquivos" · Abrir um agente e ver as abas → Print "argos-conversa" · Buscar ponto em aberto → Print "busca-bateria" e mais 1
- **Endereço:** http://127.0.0.1:59910/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Esperar aparecer "DÉDALO"
- **Esperado:** Regra button-name do axe-core (https://dequeuniversity.com/rules/axe/4.10/button-name?application=playwright)
- **Obtido:** .home — Element does not have inner text that is visible to screen readers
- **Print:** `prints/visao-geral-01-visao-geral-celular-claro.png`

### T02 · S3 · médio · Botão ou link sem nome (leitor de tela diz só "botão")

- **Tipo:** acessibilidade · **Onde:** Visão geral, passo "Print "visao-geral"" · celular · claro (9 vezes)
- **Telas:** Visão geral → Print "visao-geral" · Visão geral → Print "visao-geral-fim" · Abrir um agente e ver as abas → Print "argos-resumo" · Abrir um agente e ver as abas → Print "argos-pontos" · Abrir um agente e ver as abas → Print "argos-testes" · Abrir um agente e ver as abas → Print "argos-arquivos" · Abrir um agente e ver as abas → Print "argos-conversa" · Buscar ponto em aberto → Print "busca-bateria" e mais 1
- **Endereço:** http://127.0.0.1:59910/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Esperar aparecer "DÉDALO"
- **Esperado:** Todo botão com texto ou aria-label.
- **Obtido:** button.ag.home
- **Print:** `prints/visao-geral-01-visao-geral-celular-claro.png`

### T03 · S3 · médio · Acessibilidade: Elements must meet minimum color contrast ratio thresholds

- **Tipo:** acessibilidade · **Onde:** Visão geral, passo "Print "visao-geral"" · celular · claro, computador · claro (18 vezes)
- **Telas:** Visão geral → Print "visao-geral" · Visão geral → Print "visao-geral-fim" · Abrir um agente e ver as abas → Print "argos-resumo" · Abrir um agente e ver as abas → Print "argos-pontos" · Abrir um agente e ver as abas → Print "argos-testes" · Abrir um agente e ver as abas → Print "argos-arquivos" · Abrir um agente e ver as abas → Print "argos-conversa" · Buscar ponto em aberto → Print "busca-bateria" e mais 1
- **Endereço:** http://127.0.0.1:59910/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Esperar aparecer "DÉDALO"
- **Esperado:** Regra color-contrast do axe-core (https://dequeuniversity.com/rules/axe/4.10/color-contrast?application=playwright)
- **Obtido:** .acard[data-go="dedalo"] > .stats:nth-child(3) > .c-warn.chip — Element has insufficient color contrast of 4.46 (foreground color: #a35d00, background color: #f6efe6, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1; .acard[data-go="dedalo"] > .stats:nth-child(4) > .c-ok.chip — Element has insufficient color contrast of 4.37 (foreground color: #17803f, background color: #e8f2ec, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1; .acard[data-go="dedalo"] > .stats:nth-child(4) > .c-warn.chip — Element has insufficient color contrast of 4.46 (foreground color: #a35d00, background color: #f6efe6, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1; .acard[data-go="ludo"] > .stats:nth-child(3) > .c-warn.chip — Element has insufficient color contrast of 4.46 (foreground color: #a35d00, background color: #f6efe6, font size: 9.0pt (12px), font weight: normal). Expected contrast ratio of 4.5:1
- **Print:** `prints/visao-geral-01-visao-geral-celular-claro.png`

### T04 · S3 · médio · Acessibilidade: Scrollable region must have keyboard access

- **Tipo:** acessibilidade · **Onde:** Visão geral, passo "Print "visao-geral"" · celular · claro (6 vezes)
- **Telas:** Visão geral → Print "visao-geral" · Visão geral → Print "visao-geral-fim" · Abrir um agente e ver as abas → Print "argos-resumo" · Abrir um agente e ver as abas → Print "argos-pontos" · Abrir um agente e ver as abas → Print "argos-conversa" · Buscar ponto em aberto → Print "busca-bateria"
- **Endereço:** http://127.0.0.1:59910/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Esperar aparecer "DÉDALO"
- **Esperado:** Regra scrollable-region-focusable do axe-core (https://dequeuniversity.com/rules/axe/4.10/scrollable-region-focusable?application=playwright)
- **Obtido:** #geralTbl > .tbl — Element should have focusable content; section:nth-child(4) > .tbl — Element should have focusable content; #log — Element should have focusable content
- **Print:** `prints/visao-geral-01-visao-geral-celular-claro.png`

### T05 · S3 · médio · Acessibilidade: Elements must only use permitted ARIA attributes

- **Tipo:** acessibilidade · **Onde:** Abrir um agente e ver as abas, passo "Print "argos-testes"" · celular · claro, computador · claro (2 vezes)
- **Endereço:** http://127.0.0.1:59910/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Tocar em button.ag[data-go="argos"], button.acard[data-go="argos"]
  3. Conferir {"texto":"ARGOS"}
  4. Tocar em tab "Pontos em aberto"
  5. Tocar em tab "Testes"
- **Esperado:** Regra aria-prohibited-attr do axe-core (https://dequeuniversity.com/rules/axe/4.10/aria-prohibited-attr?application=playwright)
- **Obtido:** .bar — aria-label attribute cannot be used on a div with no valid role attribute.
- **Print:** `prints/abrir-um-agente-e-ver-as-abas-03-argos-testes-celular-claro.png`

### T06 · S4 · leve · 6 alvo(s) de toque menores que 44 px no celular

- **Tipo:** toque · **Onde:** Visão geral, passo "Print "visao-geral"" · celular · claro (9 vezes)
- **Telas:** Visão geral → Print "visao-geral" · Visão geral → Print "visao-geral-fim" · Abrir um agente e ver as abas → Print "argos-resumo" · Abrir um agente e ver as abas → Print "argos-pontos" · Abrir um agente e ver as abas → Print "argos-testes" · Abrir um agente e ver as abas → Print "argos-arquivos" · Abrir um agente e ver as abas → Print "argos-conversa" · Buscar ponto em aberto → Print "busca-bateria" e mais 1
- **Endereço:** http://127.0.0.1:59910/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Esperar aparecer "DÉDALO"
- **Esperado:** Botões e links com pelo menos 44 x 44 px no celular (dedo de idoso).
- **Obtido:** select#fAg "Agente" 143x33 px; select#fResp "Responsável" 279x33 px; button "Em aberto" 84x32 px; button "Fechados" 81x32 px; button "Todos" 60x32 px; input#fQ 297x37 px; button.btn.primary "Conversar com ARGOS" 189x37 px; button#clr "Nova conversa" 139x37 px; button#cp "Copiar apresentação" 177x37 px; a.btn "Abrir o Claude" 114x37 px; select#pResp "Responsável" 223x33 px; input#pQ 297x37 px; button "Todos" 59x32 px; button "Passou" 67x32 px; button "Parcial" 65x32 px; button.btn.primary "Conversar com DÉDALO" 195x37 px; select#pResp "Responsável" 170x33 px
- **Print:** `prints/visao-geral-01-visao-geral-celular-claro.png`

## Barrado pela guarda (o teste não fez de propósito)

Nada foi barrado.

## O que este teste não cobre

- Pagamento, envio de mensagem, e-mail, publicação e exclusão de verdade (a guarda corta).
- Entrega real de notificação, e-mail e SMS; Safari e iPhone (o motor é o Chromium).
- Opinião de especialista (comunicação comercial, marca, motivação, lei): isso vem da rodada com a família (`familia.mjs`).

## Explorador (toques automáticos)

38 elementos vistos; 38 tocados sem erro; 0 com erro.

---
Arquivos desta rodada: `prints/` (todas as telas), `achados.json` (para o Thomas e para a consolidação), `dossie.json` (texto visível de cada tela, para a família de agentes).