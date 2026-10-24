# Relatório do TESEU · Central dos Agentes

- **Quando:** 23/10/2026, 21:27:07 (horário de São Paulo)
- **Onde:** http://127.0.0.1:38335 · versão PAINEL/central-dos-agentes.html do repositório
- **Como:** navegador Chromium automático (Playwright), como um usuário: toque no celular (390 px), mouse no computador (1440 px). Aparelhos: celular, computador. Temas: claro, escuro.
- **Veredito do teste:** PODE LIBERAR do ponto de vista do teste (sobram itens médios ou leves).
- **Resumo:** Central dos Agentes: 16/16 jornadas passaram · S1 0 · S2 0 · S3 0 · S4 1 · barrados pela guarda 0

## Jornadas

| Jornada | Aparelho | Tema | Resultado | Onde parou |
| :-- | :-- | :-- | :-- | :-- |
| Visão geral | celular | claro | passou | — |
| Abrir um agente e ver as abas | celular | claro | passou | — |
| Buscar ponto em aberto | celular | claro | passou | — |
| Usuário curioso | celular | claro | passou | — |
| Visão geral | celular | escuro | passou | — |
| Abrir um agente e ver as abas | celular | escuro | passou | — |
| Buscar ponto em aberto | celular | escuro | passou | — |
| Usuário curioso | celular | escuro | passou | — |
| Visão geral | computador | claro | passou | — |
| Abrir um agente e ver as abas | computador | claro | passou | — |
| Buscar ponto em aberto | computador | claro | passou | — |
| Usuário curioso | computador | claro | passou | — |
| Visão geral | computador | escuro | passou | — |
| Abrir um agente e ver as abas | computador | escuro | passou | — |
| Buscar ponto em aberto | computador | escuro | passou | — |
| Usuário curioso | computador | escuro | passou | — |

## Achados (do mais grave ao mais leve)

### T01 · S4 · leve · 6 alvo(s) de toque menores que 44 px no celular

- **Tipo:** toque · **Onde:** Visão geral, passo "Print "visao-geral"" · celular · claro, celular · escuro (18 vezes)
- **Telas:** Visão geral → Print "visao-geral" · Visão geral → Print "visao-geral-fim" · Abrir um agente e ver as abas → Print "argos-resumo" · Abrir um agente e ver as abas → Print "argos-pontos" · Abrir um agente e ver as abas → Print "argos-testes" · Abrir um agente e ver as abas → Print "argos-arquivos" · Abrir um agente e ver as abas → Print "argos-conversa" · Buscar ponto em aberto → Print "busca-bateria" e mais 1
- **Endereço:** http://127.0.0.1:38335/central-dos-agentes.html
- **Como repetir:**
  1. Abrir /central-dos-agentes.html
  2. Esperar aparecer "DÉDALO"
- **Esperado:** Botões e links com pelo menos 44 x 44 px no celular (dedo de idoso).
- **Obtido:** select#fAg "Agente" 143x33 px; select#fResp "Responsável" 342x33 px; button "Em aberto" 84x32 px; button "Fechados" 81x32 px; button "Todos" 60x32 px; input#fQ 297x37 px; button.btn.primary "Conversar com ARGOS" 189x37 px; button#clr "Nova conversa" 139x37 px; button#cp "Copiar apresentação" 177x37 px; a.btn "Abrir o Claude" 114x37 px; select#pResp "Responsável" 342x33 px; input#pQ 297x37 px; button "Todos" 59x32 px; button "Passou" 67x32 px; button "Parcial" 65x32 px; button.btn.primary "Conversar com DÉDALO" 195x37 px
- **Print:** `prints/visao-geral-01-visao-geral-celular-claro.png`

## Barrado pela guarda (o teste não fez de propósito)

Nada foi barrado.

## O que este teste não cobre

- Pagamento, envio de mensagem, e-mail, publicação e exclusão de verdade (a guarda corta).
- Entrega real de notificação, e-mail e SMS; Safari e iPhone (o motor é o Chromium).
- Opinião de especialista (comunicação comercial, marca, motivação, lei): isso vem da rodada com a família (`familia.mjs`).

## Explorador (toques automáticos)

98 elementos vistos; 98 tocados sem erro; 0 com erro.

---
Arquivos desta rodada: `prints/` (todas as telas), `achados.json` (para o Thomas e para a consolidação), `dossie.json` (texto visível de cada tela, para a família de agentes).