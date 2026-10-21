# Relatório do TESEU · LifeFit

- **Quando:** 20/10/2026, 13:45:04 (horário de São Paulo)
- **Onde:** https://lifefit.vercel.app · versão site publicado
- **Como:** navegador Chromium automático (Playwright), como um usuário: toque no celular (390 px), mouse no computador (1440 px). Aparelhos: celular, computador. Temas: claro, escuro.
- **Veredito do teste:** NÃO LIBERAR: há jornada quebrada ou defeito que bloqueia o uso.
- **Resumo:** LifeFit: 12/20 jornadas passaram (4 sem conta de teste) · S1 0 · S2 1 · S3 9 · S4 1 · barrados pela guarda 0

## Jornadas

| Jornada | Aparelho | Tema | Resultado | Onde parou |
| :-- | :-- | :-- | :-- | :-- |
| Primeira visita | celular | claro | **falhou** | Conferir {"url_contem":"/entrar"}: O endereço é https://lifefit.vercel.app/, sem "/entrar" |
| Esqueci minha senha (sem enviar) | celular | claro | passou | — |
| Instalar o app | celular | claro | passou | — |
| Usuário curioso na tela de entrar | celular | claro | passou | — |
| Paciente de teste entra e vê a Conversa | celular | claro | não rodou | Conta de teste: falta TESEU_LIFEFIT_EMAIL, TESEU_LIFEFIT_SENHA (conta de teste não cadastrada) |
| Primeira visita | celular | escuro | **falhou** | Conferir {"url_contem":"/entrar"}: O endereço é https://lifefit.vercel.app/, sem "/entrar" |
| Esqueci minha senha (sem enviar) | celular | escuro | passou | — |
| Instalar o app | celular | escuro | passou | — |
| Usuário curioso na tela de entrar | celular | escuro | passou | — |
| Paciente de teste entra e vê a Conversa | celular | escuro | não rodou | Conta de teste: falta TESEU_LIFEFIT_EMAIL, TESEU_LIFEFIT_SENHA (conta de teste não cadastrada) |
| Primeira visita | computador | claro | **falhou** | Conferir {"url_contem":"/entrar"}: O endereço é https://lifefit.vercel.app/, sem "/entrar" |
| Esqueci minha senha (sem enviar) | computador | claro | passou | — |
| Instalar o app | computador | claro | passou | — |
| Usuário curioso na tela de entrar | computador | claro | passou | — |
| Paciente de teste entra e vê a Conversa | computador | claro | não rodou | Conta de teste: falta TESEU_LIFEFIT_EMAIL, TESEU_LIFEFIT_SENHA (conta de teste não cadastrada) |
| Primeira visita | computador | escuro | **falhou** | Conferir {"url_contem":"/entrar"}: O endereço é https://lifefit.vercel.app/, sem "/entrar" |
| Esqueci minha senha (sem enviar) | computador | escuro | passou | — |
| Instalar o app | computador | escuro | passou | — |
| Usuário curioso na tela de entrar | computador | escuro | passou | — |
| Paciente de teste entra e vê a Conversa | computador | escuro | não rodou | Conta de teste: falta TESEU_LIFEFIT_EMAIL, TESEU_LIFEFIT_SENHA (conta de teste não cadastrada) |

## Achados (do mais grave ao mais leve)

### T01 · S2 · grave · O esperado não aconteceu: {"url_contem":"/entrar"}

- **Tipo:** resultado · **Onde:** Primeira visita, passo "Conferir {"url_contem":"/entrar"}" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/
- **Como repetir:**
  1. Abrir /
  2. Conferir {"url_contem":"/entrar"}
- **Esperado:** Quem não entrou vai para a tela de entrar.
- **Obtido:** O endereço é https://lifefit.vercel.app/, sem "/entrar"
- **Print:** `prints/primeira-visita-01-falhou-celular-claro.png`

### T02 · S3 · médio · Resposta 404 do servidor

- **Tipo:** rede · **Onde:** Primeira visita, passo "Abrir /" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Nenhum erro.
- **Obtido:** GET https://lifefit.vercel.app/

### T03 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Primeira visita, passo "Abrir /" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Nenhum erro.
- **Obtido:** Failed to load resource: the server responded with a status of 404 ()

### T04 · S3 · médio · Resposta 404 do servidor

- **Tipo:** rede · **Onde:** Esqueci minha senha (sem enviar), passo "Abrir /recuperar-senha" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/recuperar-senha
- **Como repetir:**
  1. Abrir /recuperar-senha
- **Esperado:** Nenhum erro.
- **Obtido:** GET https://lifefit.vercel.app/recuperar-senha

### T05 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Esqueci minha senha (sem enviar), passo "Abrir /recuperar-senha" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/recuperar-senha
- **Como repetir:**
  1. Abrir /recuperar-senha
- **Esperado:** Nenhum erro.
- **Obtido:** Failed to load resource: the server responded with a status of 404 ()

### T06 · S3 · médio · Resposta 404 do servidor

- **Tipo:** rede · **Onde:** Instalar o app, passo "Abrir /instalar" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/instalar
- **Como repetir:**
  1. Abrir /instalar
- **Esperado:** Nenhum erro.
- **Obtido:** GET https://lifefit.vercel.app/instalar

### T07 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Instalar o app, passo "Abrir /instalar" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/instalar
- **Como repetir:**
  1. Abrir /instalar
- **Esperado:** Nenhum erro.
- **Obtido:** Failed to load resource: the server responded with a status of 404 ()

### T08 · S3 · médio · Resposta 404 do servidor

- **Tipo:** rede · **Onde:** Usuário curioso na tela de entrar, passo "Abrir /entrar" · celular · claro, celular · escuro, computador · claro, computador · escuro (8 vezes)
- **Telas:** Usuário curioso na tela de entrar → Abrir /entrar · Usuário curioso na tela de entrar → Explorar: tocar em "Copy NOT_FOUND debugging instructions to clipboard"
- **Endereço:** https://lifefit.vercel.app/entrar
- **Como repetir:**
  1. Abrir /entrar
- **Esperado:** Nenhum erro.
- **Obtido:** GET https://lifefit.vercel.app/entrar

### T09 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Usuário curioso na tela de entrar, passo "Abrir /entrar" · celular · claro, celular · escuro, computador · claro, computador · escuro (12 vezes)
- **Telas:** Usuário curioso na tela de entrar → Abrir /entrar · Usuário curioso na tela de entrar → Explorar: tocar em "Go back" · Usuário curioso na tela de entrar → Explorar: tocar em "Copy NOT_FOUND debugging instructions to clipboard"
- **Endereço:** https://lifefit.vercel.app/entrar
- **Como repetir:**
  1. Abrir /entrar
- **Esperado:** Nenhum erro.
- **Obtido:** Failed to load resource: the server responded with a status of 404 ()

### T10 · S3 · médio · Resposta 404 do servidor

- **Tipo:** rede · **Onde:** Usuário curioso na tela de entrar, passo "Explorar: tocar em "Go back"" · celular · claro, celular · escuro, computador · claro, computador · escuro (4 vezes)
- **Endereço:** https://lifefit.vercel.app/instalar
- **Como repetir:**
  1. Abrir https://lifefit.vercel.app/entrar
  2. Tocar em "Go back"
- **Esperado:** Nenhum erro.
- **Obtido:** GET https://lifefit.vercel.app/instalar
- **Print:** `prints/usuario-curioso-na-tela-de-entrar-01-explorar-go-back-celular-claro.png`

### T11 · S4 · leve · 3 alvo(s) de toque menores que 44 px no celular

- **Tipo:** toque · **Onde:** Esqueci minha senha (sem enviar), passo "Print "recuperar-senha"" · celular · claro, celular · escuro (6 vezes)
- **Telas:** Esqueci minha senha (sem enviar) → Print "recuperar-senha" · Instalar o app → Print "instalar" · Instalar o app → Print "instalar-fim"
- **Endereço:** https://lifefit.vercel.app/recuperar-senha
- **Como repetir:**
  1. Abrir /recuperar-senha
- **Esperado:** Botões e links com pelo menos 44 x 44 px no celular (dedo de idoso).
- **Obtido:** button#go-back-button "Go back" 75x32 px; a.secondary-action.view-documentation "View NOT_FOUND documentation" 119x16 px; button.secondary-action.copy-debug-prompt "Copy NOT_FOUND debugging instr" 112x16 px
- **Print:** `prints/esqueci-minha-senha-sem-enviar-01-recuperar-senha-celular-claro.png`

## Barrado pela guarda (o teste não fez de propósito)

Nada foi barrado.

## O que este teste não cobre

- Pagamento, envio de mensagem, e-mail, publicação e exclusão de verdade (a guarda corta).
- Entrega real de notificação, e-mail e SMS; Safari e iPhone (o motor é o Chromium).
- Opinião de especialista (comunicação comercial, marca, motivação, lei): isso vem da rodada com a família (`familia.mjs`).

## Explorador (toques automáticos)

16 elementos vistos; 4 tocados sem erro; 12 com erro.

---
Arquivos desta rodada: `prints/` (todas as telas), `achados.json` (para o Thomas e para a consolidação), `dossie.json` (texto visível de cada tela, para a família de agentes).