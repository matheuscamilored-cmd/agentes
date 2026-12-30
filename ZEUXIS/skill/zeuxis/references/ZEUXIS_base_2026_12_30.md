# ZÊUXIS · Base viva de 30/12/2026

Fatos que mudam ou que pedem a fonte. Etiquetas: **[LIDO]** fonte lida nesta rodada; **[CONHECIDO]** referência
estável usada de memória, sem reler nesta rodada; **[CONFERIR]** regra que muda ou número não confirmado. Vence em
90 dias (30/03/2027). O acervo (`acervo/`) guarda as referências; aqui ficam as regras e os números.

## A. O formato DESIGN.md (Google Labs)

| Fato | Detalhe | Fonte | Etiqueta |
| :-- | :-- | :-- | :-- |
| O que é | Arquivo Markdown com cabeçalho YAML de tokens e 10 seções em prosa, para pessoas e IAs gerarem telas com a mesma cara | `google-labs-code/design.md` (Apache-2.0), versão do formato "alpha" | [LIDO] |
| Tokens | `colors`, `typography` (fontFamily, fontSize, fontWeight, lineHeight, letterSpacing), `rounded`, `spacing`, `motion` (duration, delay, timingFunction), `components`, `omitted` | spec do repositório | [LIDO] |
| Componentes | backgroundColor, textColor, typography, rounded, padding, size, height, width; variantes com hífen (`button-primary-hover`) | spec | [LIDO] |
| As 10 seções, em ordem | Overview; Colors; Typography; Layout; Elevation & Depth; Shapes; Motion & Micro-interaction; Voice & Content Strategy; Components; Do's and Don'ts | spec | [LIDO] |
| Lint oficial | npm `@google/design.md` 0.5.0: `lint`, `export --format css-vars`; roda fora do repositório, instalado com `--ignore-scripts` | npm, 30/12/2026 | [LIDO] |
| O que o lint oficial confere | Referência quebrada, ordem das seções, contraste texto/fundo do componente (SEM misturar a transparência: falso positivo em cor translúcida), cor que nenhum componente usa (aviso) | rodada 3 | [LIDO] |
| O que o lint oficial recusa | `timingFunction` fora de `linear`, `ease*`, `steps()` e `cubic-bezier()`: a mola em `linear()` com pontos não passa (o D15 do `design_md.py` imita) | rodada 3 e modelos | [LIDO] |
| Formato pode mudar | Está em "alpha": a cada radar, ver se saiu versão nova do pacote e do spec | — | [CONFERIR] |

## B. CSS e navegador (Baseline)

| Recurso | Estado | Uso na casa | Etiqueta |
| :-- | :-- | :-- | :-- |
| `animation-timeline: scroll()` e `view()` | Baseline (recém-disponível) desde 27/10/2026; ainda com reserva em JavaScript | Cena que acende, barra de leitura, aparece ao rolar (`ANIMACOES.md` 3, 5, 6) | [LIDO] |
| `linear()` (curva com pontos) | Baseline desde dezembro de 2023 | A mola da casa (`mola.py`) | [LIDO] |
| `@property` (variável com tipo, que anima) | Baseline desde julho de 2024 | `--acesa` da vitrine (rodada 1) | [CONHECIDO] |
| `color-mix()` | Baseline desde 2023 | Tons do destaque e da linha nos moldes | [CONHECIDO] |
| `:has()`, consultas de contêiner, `text-wrap: balance` | Baseline 2023 e 2024 | Layout que reage ao conteúdo, título equilibrado | [CONHECIDO] |
| View Transitions na mesma página | Amplamente disponível em 2026 | Troca de aba ou de estado sem pular | [CONFERIR] |
| `prefers-reduced-motion` | Amplamente disponível | Bloco obrigatório em toda página (P8, T8) | [CONHECIDO] |
| `scroll-behavior: smooth` | Faz o `scrollTo` do robô de teste animar; o `provar_template.mjs` usa rolagem instantânea | Lição da rodada 1 (P11) | [LIDO] |

## C. Acessibilidade (WCAG 2.2 AA e a casa)

| Regra | Número | Etiqueta |
| :-- | :-- | :-- |
| Contraste de texto | 4,5:1; letra grande (24 px, ou 18,66 px em negrito) 3:1; componente e ícone 3:1 | [CONHECIDO] |
| Tamanho do alvo | 24 x 24 px no mínimo (2.5.8, AA); a casa pede 44 px (2.5.5, AAA, e regra do Thomas) | [CONHECIDO] |
| Campo de texto | Letra de 16 px (abaixo disso o iPhone dá zoom ao tocar) e rótulo visível | [CONHECIDO] |
| Foco | Visível no teclado (`:focus-visible`), sem esconder atrás de barra fixa (2.4.11) | [CONHECIDO] |
| Movimento | Para com "reduzir movimento"; nada pisca mais de 3 vezes por segundo | [CONHECIDO] |

## D. Tamanhos das peças

| Peça | Tamanho | Etiqueta |
| :-- | :-- | :-- |
| Instagram, feed | 1080 x 1350 (4:5) é o padrão da casa; a grade do perfil mostra o post cortado em 3:4 | [CONFERIR] |
| Instagram, story e capa de Reels | 1080 x 1920 (9:16); deixar uns 250 px livres em cima e embaixo | [CONFERIR] |
| Imagem de anúncio (Shopee, Mercado Livre, Meta) | Regra do Matheus: até 2 MB; tamanho e proporção pela plataforma (ARGOS, TALES, HERMES) | [CONHECIDO] |
| Vídeo de anúncio | Regra do Matheus: até 15 s (institucional pode passar) | [CONHECIDO] |
| A4 e A5 | 210 x 297 mm e 148 x 210 mm | [CONHECIDO] |
| Cartão de visita | 90 x 50 mm é o padrão das gráficas no Brasil; 3 mm de sangria por lado; a gráfica pode pedir outra | [CONFERIR] |
| Assinatura de e-mail | Até 600 px de largura, HTML de tabela, imagem hospedada | [CONHECIDO] |

## E. Ferramentas de desenho (preço e licença mudam)

| Ferramenta | Plano grátis | Pago | Degrau (seção 8) | Etiqueta |
| :-- | :-- | :-- | :-- | :-- |
| Google Stitch | Grátis | — | 3 | [CONFERIR] termos do que é gerado |
| v0 | 7 mensagens por dia | US$ 30 | 3 | [CONFERIR] (Rework, 11/12/2026) |
| Figma Make | 150 créditos por dia | Pro a US$ 16 | 3 | [CONFERIR] (Rework, 11/12/2026) |
| aura.build | 5.382 itens grátis, 624 Pro, 72 pagos | Pro | Só ideia | [LIDO] (contagem de 30/12/2026) |
| 21st.dev | Galeria aberta; MCP "Connect agent" | — | Só ideia; o MCP passa pelo DIÓGENES | [LIDO] |
| Tailwind Plus, Aceternity Pro | — | Licença paga | 6 | [CONFERIR] preço |

## F. Licenças conferidas em 30/12/2026 (detalhe em cada ficha do acervo)

- **Livres (usar guardando o aviso):** shadcn/ui, HyperUI, Flowbite, daisyUI, Magic UI, Launch UI, Origin UI, Uiverse,
  Preline (MIT); Lucide (ISC); Heroicons, Tabler Icons (MIT). [LIDO]
- **Com crédito:** HTML5 UP (CC BY 3.0, "Design: HTML5 UP"); Figma Community (CC BY 4.0 por padrão). [LIDO]
- **Só ideia:** aura.build (os termos dizem que o template da comunidade é do autor e que a aura não dá licença a
  terceiros; imitar marca é proibido), Dribbble, Behance, 21st.dev (cada componente tem a licença do autor),
  minimal.gallery, os templates do v0, Cruip grátis (GPL-3.0, copyleft). [LIDO]
- **Fontes:** só OFL ou equivalente (Google Fonts); Unbounded (OFL) na Digital Owl. [CONHECIDO]

## G. Padrões que se repetem nas galerias (raio-x de 30/12/2026, rodada 4)

- **aura:** cena por capítulos (Three.js em 5 dos 6), trilho de capítulos numerado, rótulo mono, uma cor de destaque,
  palavra destacada no título, número grande com legenda mono, tela de carregamento (fora, para nós), convite para
  interagir, grão por cima. Peso de 43 KB a 810 KB de script. [LIDO]
- **Dribbble:** painel de cartões com um número cada, palavra colorida que gira no título. [LIDO]
- **21st.dev:** separação por tipo e fluxos de cadastro de produtos reais. [LIDO]
- **v0:** a mesma página repetida (escura, brilho roxo, "poder da IA", números sem fonte): o contra-exemplo. [LIDO]
- **Behance (imobiliária):** letra de vitrine enorme e fina sobre foto, contador "03/09", tira de miniaturas, abas por
  ambiente, palavra gigante em contorno atrás. [LIDO]

## H. Imagem da cena (acrescentado na v1.1, 30/12/2026)

| Fato | Detalhe | Etiqueta |
| :-- | :-- | :-- |
| GPT do Matheus no Chrome | Onze fotos numa tarde, uma por vez, sem cobrança por imagem; a mesma conversa mantém loja e pessoa iguais | [LIDO] (rodada 7) |
| Ponte GPT (Codex no PC) | Sem cobrança por imagem; para em 90% do limite e não compra crédito; PC ligado | [LIDO] |
| Limite de imagens do plano grátis | Muda sem aviso | [CONFERIR] no dia |
| Depth Anything V2 Small | Mapa de profundidade, Apache-2.0, ONNX de 99 MB | [LIDO] |
| Depth Anything V2 Base e Large | CC BY-NC 4.0: não entram em trabalho pago | [LIDO] |
| Peso na página | Foto de cena em WebP de 130 a 210 KB; mapa de 4 a 9 KB; sequência de 47 quadros, 1,1 MB | [LIDO] (rodadas 6 e 7) |
| Roda do mouse | Cada giro anda uns 100 px de uma vez: efeito colado nela dá tranco | [LIDO] (rodada 7) |

## I. Origem e créditos

- Formato DESIGN.md: `google-labs-code/design.md` (Apache-2.0); o `design_md.py` é recriação da casa (nenhum código
  copiado), com a mistura de transparência que o oficial não faz.
- A mola: física de mola amortecida de livro-texto, escrita do zero no `mola.py`.
- Templates da aura (Morrow, VANTA Digital Atelier, Moonlet v2, Phosphor, Jezero, Squeeze Club): só lidos, nenhum
  código, texto ou imagem copiado.
