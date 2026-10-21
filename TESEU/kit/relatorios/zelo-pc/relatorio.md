# Relatório do TESEU · Zelo

- **Quando:** 20/10/2026, 13:43:45 (horário de São Paulo)
- **Onde:** https://agendazelo.com.br · versão site publicado
- **Como:** navegador Chromium automático (Playwright), como um usuário: toque no celular (390 px), mouse no computador (1440 px). Aparelhos: celular, computador. Temas: claro.
- **Veredito do teste:** NÃO LIBERAR: há jornada quebrada ou defeito que bloqueia o uso.
- **Resumo:** Zelo: 6/8 jornadas passaram · S1 0 · S2 2 · S3 20 · S4 2 · barrados pela guarda 1

## Jornadas

| Jornada | Aparelho | Tema | Resultado | Onde parou |
| :-- | :-- | :-- | :-- | :-- |
| Visitante conhece o Zelo | celular | claro | passou | — |
| Psicólogo começa o cadastro e erra os campos | celular | claro | **falhou** | Abrir /cadastro-psicologo.html: page.goto: net::ERR_ABORTED at https://agendazelo.com.br/cadastro-psicologo.html |
| Entrar (sem enviar) | celular | claro | passou | — |
| Usuário curioso na página inicial | celular | claro | passou | — |
| Visitante conhece o Zelo | computador | claro | passou | — |
| Psicólogo começa o cadastro e erra os campos | computador | claro | **falhou** | Abrir /cadastro-psicologo.html: page.goto: net::ERR_ABORTED at https://agendazelo.com.br/cadastro-psicologo.html |
| Entrar (sem enviar) | computador | claro | passou | — |
| Usuário curioso na página inicial | computador | claro | passou | — |

## Achados (do mais grave ao mais leve)

### T01 · S2 · grave · Não consegui: Abrir /cadastro-psicologo.html

- **Tipo:** fluxo · **Onde:** Psicólogo começa o cadastro e erra os campos, passo "Abrir /cadastro-psicologo.html" · celular · claro, computador · claro (2 vezes)
- **Endereço:** https://agendazelo.com.br/cadastro-psicologo.html
- **Como repetir:**
  1. Abrir /
  2. Tocar em link "Criar grátis"
  3. Abrir /cadastro-psicologo.html
- **Esperado:** O passo funciona como um usuário faria.
- **Obtido:** page.goto: net::ERR_ABORTED at https://agendazelo.com.br/cadastro-psicologo.html Call log:
- **Print:** `prints/psicologo-comeca-o-cadastro-e-erra-os-campos-01-falhou-celular-claro.png`

### T02 · S2 · grave · Acessibilidade: Form elements must have labels

- **Tipo:** acessibilidade · **Onde:** Entrar (sem enviar), passo "Print "esqueci-senha"" · celular · claro, computador · claro (2 vezes)
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
  2. Tocar em #linkEsqueciSenha
- **Esperado:** Regra label do axe-core (https://dequeuniversity.com/rules/axe/4.10/label?application=playwright)
- **Obtido:** #mf_email — Element does not have an implicit (wrapped) <label>
- **Print:** `prints/entrar-sem-enviar-02-esqueci-senha-celular-claro.png`

### T03 · S3 · médio · Botão ou link sem nome (leitor de tela diz só "botão")

- **Tipo:** acessibilidade · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro, computador · claro (6 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Todo botão com texto ou aria-label.
- **Obtido:** a.underline.font-medium; a.underline.font-semibold
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T04 · S3 · médio · Acessibilidade: Elements must meet minimum color contrast ratio thresholds

- **Tipo:** acessibilidade · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro, computador · claro (10 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape" · Entrar (sem enviar) → Print "login" · Entrar (sem enviar) → Print "esqueci-senha"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Regra color-contrast do axe-core (https://dequeuniversity.com/rules/axe/4.10/color-contrast?application=playwright)
- **Obtido:** .text-xl > .zelo-logo-texto > small — Element has insufficient color contrast of 2.82 (foreground color: #53a17d, background color: #f7f4ec, font size: 6.3pt (8.4px), font weight: normal). Expected contrast ratio of 4.5:1; .zelo-logo.mb-3.text-lg > .zelo-logo-texto > small — Element has insufficient color contrast of 2.82 (foreground color: #53a17d, background color: #f7f4ec, font size: 5.7pt (7.56px), font weight: normal). Expected contrast ratio of 4.5:1; .text-xl > .zelo-logo-texto > small — Element has insufficient color contrast of 2.63 (foreground color: #4e9f7a, background color: #e5ebe0, font size: 6.3pt (8.4px), font weight: normal). Expected contrast ratio of 4.5:1; .zl-cel-app > .zelo-logo > .zelo-logo-texto > small — Element has insufficient color contrast of 2.82 (foreground color: #53a17d, background color: #f7f4ec, font size: 1.7pt (2.22642px), font weight: normal). Expected contrast ratio of 4.5:1
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T05 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro, computador · claro (6 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Nenhum erro.
- **Obtido:** Connecting to 'https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap' violates the following Content Security Policy directive: "connect-src 'self' https://www.facebook.com https://connect.facebook.net https://*.supabase.co wss://*.livekit.cloud https://*.livekit.cloud". The action has been blocked.
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T06 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro, computador · claro (6 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Nenhum erro.
- **Obtido:** csp https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T07 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro, computador · claro (6 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Nenhum erro.
- **Obtido:** Connecting to 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css' violates the following Content Security Policy directive: "connect-src 'self' https://www.facebook.com https://connect.facebook.net https://*.supabase.co wss://*.livekit.cloud https://*.livekit.cloud". The action has been blocked.
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T08 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro, computador · claro (6 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Nenhum erro.
- **Obtido:** csp https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T09 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Psicólogo começa o cadastro e erra os campos, passo "Abrir /cadastro-psicologo.html" · celular · claro, computador · claro (2 vezes)
- **Endereço:** https://agendazelo.com.br/cadastro-psicologo.html
- **Como repetir:**
  1. Abrir /
  2. Tocar em link "Criar grátis"
  3. Abrir /cadastro-psicologo.html
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://agendazelo.com.br/cadastro-psicologo.html
- **Print:** `prints/psicologo-comeca-o-cadastro-e-erra-os-campos-01-falhou-celular-claro.png`

### T10 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Entrar (sem enviar), passo "Abrir /login.html" · celular · claro
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/webfonts/fa-solid-900.woff2

### T11 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Entrar (sem enviar), passo "Print "login"" · celular · claro, computador · claro (4 vezes)
- **Telas:** Entrar (sem enviar) → Print "login" · Entrar (sem enviar) → Print "esqueci-senha"
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
- **Esperado:** Nenhum erro.
- **Obtido:** Connecting to 'https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap' violates the following Content Security Policy directive: "connect-src 'self' https://www.facebook.com https://connect.facebook.net https://*.supabase.co wss://*.livekit.cloud https://*.livekit.cloud". The action has been blocked.
- **Print:** `prints/entrar-sem-enviar-01-login-celular-claro.png`

### T12 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Entrar (sem enviar), passo "Print "login"" · celular · claro, computador · claro (4 vezes)
- **Telas:** Entrar (sem enviar) → Print "login" · Entrar (sem enviar) → Print "esqueci-senha"
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
- **Esperado:** Nenhum erro.
- **Obtido:** csp https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap
- **Print:** `prints/entrar-sem-enviar-01-login-celular-claro.png`

### T13 · S3 · médio · Erro no console

- **Tipo:** console · **Onde:** Entrar (sem enviar), passo "Print "login"" · celular · claro, computador · claro (4 vezes)
- **Telas:** Entrar (sem enviar) → Print "login" · Entrar (sem enviar) → Print "esqueci-senha"
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
- **Esperado:** Nenhum erro.
- **Obtido:** Connecting to 'https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css' violates the following Content Security Policy directive: "connect-src 'self' https://www.facebook.com https://connect.facebook.net https://*.supabase.co wss://*.livekit.cloud https://*.livekit.cloud". The action has been blocked.
- **Print:** `prints/entrar-sem-enviar-01-login-celular-claro.png`

### T14 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Entrar (sem enviar), passo "Print "login"" · celular · claro, computador · claro (4 vezes)
- **Telas:** Entrar (sem enviar) → Print "login" · Entrar (sem enviar) → Print "esqueci-senha"
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
- **Esperado:** Nenhum erro.
- **Obtido:** csp https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css
- **Print:** `prints/entrar-sem-enviar-01-login-celular-claro.png`

### T15 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar: tocar em "Zelo, início"" · celular · claro, computador · claro (8 vezes)
- **Telas:** Usuário curioso na página inicial → Explorar: tocar em "Zelo, início" · Usuário curioso na página inicial → Explorar: tocar em "Criar minha agenda grátis →" · Usuário curioso na página inicial → Explorar: tocar em "Agenda" · Usuário curioso na página inicial → Explorar: tocar em "Experimentar grátis →" · Usuário curioso na página inicial → Explorar: tocar em "Meus pacientes precisam instalar algum aplicativo?" · Usuário curioso na página inicial → Explorar: tocar em "Começar grátis agora →" · Usuário curioso na página inicial → Explorar a tela tocando em tudo que é seguro
- **Endereço:** https://agendazelo.com.br/#topo
- **Como repetir:**
  1. Abrir https://agendazelo.com.br/
  2. Tocar em "Zelo, início"
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://fonts.googleapis.com/css2?family=Outfit:wght@400;500;600;700;800&family=IBM+Plex+Mono:wght@400;500&display=swap
- **Print:** `prints/usuario-curioso-na-pagina-inicial-01-explorar-zelo-inicio-celular-claro.png`

### T16 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar: tocar em "Meus pacientes precisam instalar algum aplicativo?"" · celular · claro
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir https://agendazelo.com.br/
  2. Tocar em "Meus pacientes precisam instalar algum aplicativo?"
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://agendazelo.com.br/textura-la.svg
- **Print:** `prints/usuario-curioso-na-pagina-inicial-05-explorar-meus-pacientes-precisam-instalar-algum-aplicativo-celular-claro.png`

### T17 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Entrar (sem enviar), passo "Abrir /login.html" · computador · claro
- **Endereço:** https://agendazelo.com.br/login.html
- **Como repetir:**
  1. Abrir /login.html
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2

### T18 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar: tocar em "Zelo, início"" · computador · claro (4 vezes)
- **Telas:** Usuário curioso na página inicial → Explorar: tocar em "Zelo, início" · Usuário curioso na página inicial → Explorar: tocar em "Criar minha agenda grátis →" · Usuário curioso na página inicial → Explorar: tocar em "Começar grátis agora →" · Usuário curioso na página inicial → Explorar a tela tocando em tudo que é seguro
- **Endereço:** https://agendazelo.com.br/#topo
- **Como repetir:**
  1. Abrir https://agendazelo.com.br/
  2. Tocar em "Zelo, início"
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://cdn.jsdelivr.net/npm/@supabase/supabase-js@2
- **Print:** `prints/usuario-curioso-na-pagina-inicial-01-explorar-zelo-inicio-computador-claro.png`

### T19 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar: tocar em "Zelo, início"" · computador · claro
- **Endereço:** https://agendazelo.com.br/#topo
- **Como repetir:**
  1. Abrir https://agendazelo.com.br/
  2. Tocar em "Zelo, início"
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://fonts.gstatic.com/s/outfit/v15/QGYvz_MVcBeNP4NJtEtq.woff2
- **Print:** `prints/usuario-curioso-na-pagina-inicial-01-explorar-zelo-inicio-computador-claro.png`

### T20 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar: tocar em "Ver como funciona"" · computador · claro
- **Endereço:** https://agendazelo.com.br/#como-funciona
- **Como repetir:**
  1. Abrir https://agendazelo.com.br/
  2. Tocar em "Ver como funciona"
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://agendazelo.com.br/favicon.svg
- **Print:** `prints/usuario-curioso-na-pagina-inicial-03-explorar-ver-como-funciona-computador-claro.png`

### T21 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar: tocar em "Agenda Seus horários e os pedidos num olhar"" · computador · claro
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir https://agendazelo.com.br/
  2. Tocar em "Agenda Seus horários e os pedidos num olhar"
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/webfonts/fa-solid-900.woff2
- **Print:** `prints/usuario-curioso-na-pagina-inicial-05-explorar-agenda-seus-horarios-e-os-pedidos-num-olhar-computador-claro.png`

### T22 · S3 · médio · Pedido de rede falhou

- **Tipo:** rede · **Onde:** Usuário curioso na página inicial, passo "Explorar a tela tocando em tudo que é seguro" · computador · claro
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
  2. Explorar a tela tocando em tudo que é seguro
- **Esperado:** Nenhum erro.
- **Obtido:** net::ERR_ABORTED https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.1/css/all.min.css

### T23 · S4 · leve · 4 alvo(s) de toque menores que 44 px no celular

- **Tipo:** toque · **Onde:** Visitante conhece o Zelo, passo "Print "inicio"" · celular · claro (5 vezes)
- **Telas:** Visitante conhece o Zelo → Print "inicio" · Visitante conhece o Zelo → Print "como-funciona" · Visitante conhece o Zelo → Print "rodape" · Entrar (sem enviar) → Print "login" · Entrar (sem enviar) → Print "esqueci-senha"
- **Endereço:** https://agendazelo.com.br/
- **Como repetir:**
  1. Abrir /
- **Esperado:** Botões e links com pelo menos 44 x 44 px no celular (dedo de idoso).
- **Obtido:** a "Criar minha agenda →" 139x20 px; a.zelo-logo.text-xl "Zelo, início" 79x32 px; a.zelo-btn-ghost.text-sm "Entrar" 41x20 px; a.text-sm.font-semibold "Ler a política de privacidade" 173x19 px; a.text-sm.font-semibold "Ler a política de privacidade" 179x20 px; a.zelo-logo.text-2xl "Zelo agenda" 93x38 px; button#linkEsqueciSenha "Esqueci minha senha" 129x20 px
- **Print:** `prints/visitante-conhece-o-zelo-01-inicio-celular-claro.png`

### T24 · S4 · leve · Texto cortado

- **Tipo:** texto · **Onde:** Visitante conhece o Zelo, passo "Print "rodape"" · celular · claro, computador · claro (2 vezes)
- **Telas:** Visitante conhece o Zelo → Print "rodape" · Visitante conhece o Zelo → Print "inicio"
- **Endereço:** https://agendazelo.com.br/#como-funciona
- **Como repetir:**
  1. Abrir /
  2. Tocar em "Como funciona"
  3. Rolar até fim
- **Esperado:** Texto inteiro visível ou com forma de ver o resto.
- **Obtido:** a.zelo-btn-primary.text-sm "Criar grátis": "Criar grátis"; a.zelo-btn-primary.zl-cta "Criar minha agenda grátis →": "Criar minha agenda grátis →"
- **Print:** `prints/visitante-conhece-o-zelo-03-rodape-celular-claro.png`

## Barrado pela guarda (o teste não fez de propósito)

- explorador não toca em "convidar": Começar e convidar meus pacientes →

## O que este teste não cobre

- Pagamento, envio de mensagem, e-mail, publicação e exclusão de verdade (a guarda corta).
- Entrega real de notificação, e-mail e SMS; Safari e iPhone (o motor é o Chromium).
- Opinião de especialista (comunicação comercial, marca, motivação, lei): isso vem da rodada com a família (`familia.mjs`).

## Explorador (toques automáticos)

44 elementos vistos; 30 tocados sem erro; 10 com erro.

---
Arquivos desta rodada: `prints/` (todas as telas), `achados.json` (para o Thomas e para a consolidação), `dossie.json` (texto visível de cada tela, para a família de agentes).