# TESEU v1.6 — Base de conhecimento

> Base conferida em 2026-10-24 com rede (WebFetch); o que mudou: nenhum número mudou. Abriram e confirmam: WCAG 2.2 em w3.org (Recomendação de 12/12/2024; "18 point or 14 point bold"), web.dev (2,5 s, 200 ms, 0,1; 75º percentil), docs.github.com (limites do Actions), playwright.dev (1.64 no topo), estudo da Deque (57%, de 10/03/2021, medido pelo volume de problemas) e o registro do npm (as mesmas versões mais novas de 2026-10-20). Acréscimos: 1.63 e 1.62 com os navegadores; `playwright` pede Node 20 ou mais; limites novos do Actions (arquivo de workflow até 500 KB, aprovação de ambiente até 30 dias). Esta base continua a v1.1 (o prompt do TESEU está na v1.5); linhas antigas inteiras, as reescritas estão listadas em `DEDALO/revisao_2026-10-24/fatos_TECNICO.md`.

Título da base anterior: # TESEU v1.1 — Base de conhecimento

Material de consulta do `TESEU_v1_1.md`. Não é instrução de comportamento: as regras estão no prompt. Na v1.0 (2026-10-20) os números foram conferidos por busca, com as páginas oficiais fechadas para o ambiente de trabalho. Na revisão geral da família de 20/10/2026, pedida pelo Matheus, cada número foi reconferido na fonte oficial que abriu do ambiente (os repositórios públicos da W3C, do Google, do GitHub, da Microsoft e da Deque no github.com, o registro do npm e a API do GitHub); as páginas w3.org, web.dev, docs.github.com, playwright.dev, deque.com, satisfice.com e vercel.com continuaram sem abrir e estão marcadas. Nada da v1.0 saiu: o que mudou traz "SUBSTITUÍDO em 2026-10-20 por ..." logo abaixo. Força de cada fato: [OFICIAL] (fonte da própria organização), [SECUNDÁRIA] (resumo de terceiro) ou [NÃO CONFIRMADO] (não abriu; fica como estava, com a data da tentativa). As URLs abertas, com o que cada página diz, estão em `revisao_2026-10-20/fatos_conferidos.md`.

## 1. Heurísticas para decidir o que testar

### 1.1 Lista "SFDIPOT" (de James Bach, Heuristic Test Strategy Model)

Sete olhares sobre um produto, para não esquecer nenhuma frente:

| Letra | Olhar | Pergunta para cada tela |
| :-- | :-- | :-- |
| S | Estrutura | Do que a tela é feita? (componentes, arquivos, serviços de fora) |
| F | Função | O que ela faz? cada botão, cada regra |
| D | Dados | O que entra, o que sai, o que é guardado? vazio, muito, errado, com acento |
| I | Interfaces | Por onde ela conversa? teclado, toque, outra tela, API, e-mail, notificação |
| P | Plataforma | Em que ela depende? navegador, celular, sistema, Vercel, Supabase, fuso |
| O | Operações | Como as pessoas usam de verdade? idoso, apressado, primeira vez, todo dia |
| T | Tempo | O que muda com o tempo? meia-noite, prazo, sessão que expira, lentidão |

### 1.2 Passeios (inspirados em James Whittaker, "Exploratory Software Testing")

Dinheiro (o que gera receita), Novato (primeira vez), Idoso (letra grande, toque impreciso), Apressado (pula, toca duas vezes, volta), Do contra (ordem errada), Madrugada (dia que vira), Sem internet, Garbage (lixo em todo campo), Antigo (dado criado na versão anterior abre na nova?), Coleta (passar por toda tela que mostra um dado e ver se ele bate em todas).

### 1.3 Técnicas clássicas

- **Partição de equivalência:** dividir as entradas em grupos que o sistema trata igual e testar um de cada (idade: menor de 18, 18 a 59, 60 ou mais).
- **Valor de fronteira:** testar o limite, um antes e um depois (17, 18, 19).
- **Tabela de decisão:** quando a saída depende de várias condições juntas (no LifeFit: menor de 18 OU histórico de transtorno → não vê números).
- **Transição de estado:** o que a tela faz em cada estado e se dá para chegar a um estado proibido (consulta cancelada não pode virar confirmada sem passar pela regra).
- **Teste por par (pairwise):** com muitas combinações (aparelho × tema × papel × idioma), cobrir todos os pares em vez de todas as combinações.

As páginas de Bach (satisfice.com) e os livros de Whittaker, Kaner e o syllabus do ISTQB não abriram do ambiente em 2026-10-20: a seção fica como na v1.0 [NÃO CONFIRMADO, tentativa em 2026-10-20]. O conteúdo é método, não número; não depende de versão.

## 2. Acessibilidade (WCAG 2.2, nível AA) — o que mais aparece

| Critério | O que pede | Como o TESEU confere |
| :-- | :-- | :-- |
| 1.4.3 Contraste (mínimo) | Texto com 4,5:1; texto grande (24 px, ou 18,66 px em negrito) com 3:1 | axe-core `color-contrast` |
| 1.4.11 Contraste de não texto | Bordas de campo, ícones de ação e foco com 3:1 | Olho no print + axe parcial |
| 1.4.10 Reflow | Sem rolagem para os dois lados em 320 px de largura | Kit: rolagem lateral em 390 px; manual em 320 px |
| 1.4.4 Redimensionar texto | Zoom de 200% sem perder conteúdo nem função | Manual (passo do roteiro com zoom) |
| 1.4.1 Uso de cor | Informação não depende só de cor | Olho no print (regra da casa: cor sempre com ícone e texto) |
| 2.1.1 Teclado | Tudo funciona pelo teclado | Passos `tecla` (Tab, Enter, Esc) |
| 2.4.7 Foco visível | Dá para ver onde está o foco | Print depois de Tab |
| 2.4.11 Foco não escondido (novo na 2.2) | O foco não some atrás de barra fixa | Print depois de Tab |
| 2.5.8 Tamanho do alvo (novo na 2.2) | Pelo menos 24 x 24 px, com exceções: espaçamento (círculo de 24 px sem tocar outro alvo), link dentro do texto, controle equivalente do tamanho certo na mesma página, tamanho definido pelo navegador, apresentação essencial | Kit mede; a casa usa 44 px como meta para idosos |
| 3.3.1 e 3.3.3 Erro identificado e sugestão | Diz qual campo está errado e como corrigir | Jornada de entradas ruins |
| 3.3.7 Entrada redundante (novo na 2.2) | Não pedir de novo o que a pessoa já digitou no mesmo processo | Jornada de cadastro |
| 3.3.8 Autenticação acessível (novo na 2.2) | Entrar sem teste cognitivo (permitir colar senha, gerenciador de senhas) | Jornada de entrar |
| 4.1.2 Nome, função, valor | Todo controle com nome acessível | axe `button-name`, `label`, `link-name` |

Fontes: WCAG 2.2, W3C (Recomendação de 2023; ver "Understanding SC 2.5.8 Target Size (Minimum)"); conferido por resumos que citam o documento oficial (DAISY Knowledge Base; TabNav Academy), 2026-10-20. Reconferir na página da W3C quando o ambiente permitir.

SUBSTITUÍDO em 2026-10-20 por: o texto normativo de cada critério foi lido no repositório oficial da W3C (`github.com/w3c/wcag`, pasta `guidelines/sc/`), que é a fonte do documento publicado em w3.org [OFICIAL]; a página `w3.org/TR/WCAG22/` continuou sem abrir em 2026-10-20 e abriu em 2026-10-24 [OFICIAL] (conferido em 2026-10-24: https://www.w3.org/TR/WCAG22/, Recomendação REC-WCAG22-20241212, de 12/12/2024; 1.4.3 com 4,5:1; 4.1.1 "Obsolete and removed"); a "Understanding" do 1.4.3 abriu em 2026-10-24 (https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html); a "Understanding" do 2.5.8 e "What's new in 2.2" não foram tentadas em 2026-10-24 [NÃO CONFIRMADO, tentativa em 2026-10-20]. A tabela acima está certa; o que a leitura acrescentou está na 2.1 e na 2.2.

### 2.1 Texto dos critérios, conferido na fonte em 2026-10-20

| Critério | Nível | O que o texto normativo diz (resumo fiel) | Arquivo lido |
| :-- | :-- | :-- | :-- |
| 1.4.3 Contrast (Minimum) | AA | Texto e imagem de texto com razão de contraste de pelo menos 4,5:1; texto em escala grande com pelo menos 3:1; sem exigência para texto incidental (componente inativo, decoração, texto invisível) e para logotipo ou nome de marca. A definição de "escala grande" (18 pt, ou 14 pt em negrito; 24 px e 18,66 px) não estava na página lida em 2026-10-20; em 2026-10-24 ficou [OFICIAL] (conferido em 2026-10-24: https://www.w3.org/TR/WCAG22/ diz "at least 18 point or 14 point bold"; a Understanding do 1.4.3 diz 1 pt = 1,333 px, "approximately 18.5px and 24px"; os 18,66 px são a conta 14 × 1,333; vale a regra em pt) | `guidelines/sc/20/contrast-minimum.html` |
| 1.4.11 Non-text Contrast | AA | Pelo menos 3:1 contra as cores adjacentes para a informação visual que identifica componentes de interface e seus estados (exceto componente inativo e aparência definida pelo navegador) e para as partes de gráficos necessárias para entender o conteúdo | `guidelines/sc/21/non-text-contrast.html` |
| 1.4.10 Reflow | AA | Sem perder informação ou função e sem rolagem nas duas direções: conteúdo vertical em largura de 320 px CSS; conteúdo horizontal em altura de 256 px CSS; exceção para o que exige layout em duas dimensões. Nota: 320 px equivale a 1280 px com zoom de 400% | `guidelines/sc/21/reflow.html` |
| 1.4.4 Resize Text | AA | Texto redimensionável até 200% sem tecnologia assistiva e sem perder conteúdo ou função (exceto legendas e imagens de texto) | `guidelines/sc/20/resize-text.html` |
| 1.4.1 Use of Color | A | Cor não é o único meio visual de transmitir informação, indicar ação, pedir resposta ou distinguir um elemento | `guidelines/sc/20/use-of-color.html` |
| 2.1.1 Keyboard | A | Toda função operável por teclado, sem exigir tempo específico por tecla; exceção para função que depende do caminho do movimento (não só dos pontos de início e fim) | `guidelines/sc/20/keyboard.html` |
| 2.4.7 Focus Visible | AA | Toda interface operável por teclado tem um modo em que o indicador de foco é visível | `guidelines/sc/20/focus-visible.html` |
| 2.4.11 Focus Not Obscured (Minimum) | AA, novo na 2.2 | Componente com foco de teclado não fica inteiramente escondido por conteúdo criado pelo autor; conteúdo que o próprio usuário abriu e pode fechar sem mover o foco não conta | `guidelines/sc/22/focus-not-obscured-minimum.html` |
| 2.5.8 Target Size (Minimum) | AA, novo na 2.2 | Alvo de ponteiro com pelo menos 24 por 24 px CSS, exceto: espaçamento (círculo de 24 px centrado no alvo não cruza outro alvo nem o círculo de outro alvo pequeno), equivalente (outro controle na mesma página com a mesma função atende), em linha (alvo dentro de frase ou limitado pela altura da linha), controle do navegador (tamanho definido pelo navegador e não mudado pelo autor) e essencial (a apresentação é essencial ou exigida por lei) | `guidelines/sc/22/target-size-minimum.html` e `understanding/22/target-size-minimum.html` |
| 3.3.1 Error Identification | A | Erro de entrada detectado automaticamente: o item errado é identificado e o erro é descrito em texto | `guidelines/sc/20/error-identification.html` |
| 3.3.3 Error Suggestion | AA | Quando a correção é conhecida, a sugestão é dada ao usuário, a menos que comprometa a segurança ou o propósito do conteúdo | `guidelines/sc/20/error-suggestion.html` |
| 3.3.7 Redundant Entry | A, novo na 2.2 | Informação já digitada ou fornecida no mesmo processo é preenchida sozinha ou fica disponível para selecionar; exceções: digitar de novo é essencial, é exigido por segurança, ou a informação já não vale | `guidelines/sc/22/redundant-entry.html` |
| 3.3.8 Accessible Authentication (Minimum) | AA, novo na 2.2 | Nenhum passo da autenticação exige teste cognitivo (lembrar senha, resolver quebra-cabeça), a menos que haja alternativa sem esse teste, um mecanismo de ajuda (colar, gerenciador de senhas), reconhecimento de objetos, ou conteúdo pessoal não textual que o próprio usuário forneceu | `guidelines/sc/22/accessible-authentication-minimum.html` |
| 4.1.2 Name, Role, Value | A | Para todo componente de interface, nome e função determináveis por programa; estados, propriedades e valores que o usuário muda podem ser definidos por programa; mudanças notificadas às tecnologias assistivas. Controles padrão do HTML já atendem | `guidelines/sc/20/name-role-value.html` |
| 4.1.1 Parsing | removido | Na 2.2 o critério está "Obsolete and removed": "This criterion no longer has utility and is removed". Achado do axe sobre "parsing" não é mais WCAG | `guidelines/sc/20/parsing.html` |

### 2.2 Datas e situação da WCAG 2.2 (conferido em 2026-10-20)

- Publicada como Recomendação da W3C em **05 de outubro de 2023**; **republicada em 12 de dezembro de 2024** com errata (registro de mudanças em `guidelines/index.html` do repositório `w3c/wcag`) [OFICIAL] (conferido em 2026-10-24: https://www.w3.org/TR/WCAG22/, que mostra a versão REC-WCAG22-20241212). A versão de 2024 é a que vale.
- Nível que a casa adota: AA (o axe-core roda as regras de A e AA das versões 2.0, 2.1 e 2.2). O kit mede alvo de toque em 44 px por regra da casa (idosos); a norma pede 24 px. Achado de alvo entre 24 e 44 px é regra da casa (S4), não falha de WCAG.

O axe-core acha automaticamente uma parte dos problemas de acessibilidade (a própria Deque fala em algo perto de metade dos problemas comuns); o resto precisa de olho e teclado. "axe sem erro" não é "acessível".

SUBSTITUÍDO em 2026-10-20 por: o README oficial do axe-core diz "you can find on average 57% of WCAG issues automatically" e que o axe devolve como "incomplete" o que não consegue decidir, pedindo revisão manual (`github.com/dequelabs/axe-core`, README) [OFICIAL]. O estudo da Deque que originou o número (blog, "automated testing study identifies 57 percent") não abriu em 2026-10-20 e abriu em 2026-10-24 [OFICIAL] (conferido em 2026-10-24: https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/, publicado em 10/03/2021: mais de 2.000 auditorias, mais de 13.000 páginas, quase 300.000 problemas; os 57% são do volume total de problemas achados pelo axe, não da fração de critérios WCAG que dá para testar). O README também diz que o axe é testado em todo PR só no Chrome e no Firefox, e que a regra `color-contrast` tem apoio limitado no JSDOM.

## 3. Desempenho percebido (Core Web Vitals do Google)

| Métrica | Bom | Ruim | O que mede |
| :-- | :-- | :-- | :-- |
| LCP (maior pintura) | até 2,5 s | acima de 4 s | Quando o conteúdo principal aparece |
| INP (interação até a próxima pintura) | até 200 ms | acima de 500 ms | Quanto a tela demora a reagir ao toque |
| CLS (mudança de layout) | até 0,1 | acima de 0,25 | Quanto a tela pula enquanto carrega |

A classificação oficial usa o 75º percentil das visitas reais (dados do Chrome, janela de 28 dias). Uma medida no teste é laboratório: serve de alerta, não de nota oficial. Fonte: web.dev, "How the Core Web Vitals metrics thresholds were defined" (conferido por busca em 2026-10-20). Conferido em 2026-10-24 na página viva [OFICIAL]: https://web.dev/articles/vitals (atualizada em 31/10/2024) diz LCP até 2,5 s, INP até 200 ms, CLS até 0,1, no 75º percentil das visitas, separado por celular e computador, e que o INP substituiu o FID em 2024.

Conferido em 2026-10-20 na fonte [OFICIAL]: os limites estão no código da biblioteca `web-vitals` do Google (`github.com/GoogleChrome/web-vitals`): `LCPThresholds = [2500, 4000]` em `src/onLCP.ts`, `INPThresholds = [200, 500]` em `src/onINP.ts`, `CLSThresholds = [0.1, 0.25]` em `src/onCLS.ts`; o README diz que cada medida recebe `good`, `needs-improvement` ou `poor` (até o primeiro limite é bom; acima do segundo é ruim) e que a classificação de uma página usa o 75º percentil. O artigo "Defining the Core Web Vitals metrics thresholds" existe como arquivo no repositório do site (`github.com/GoogleChrome/web.dev`, publicado em 2020-05-21 e atualizado em 2022-07-18): explica que uma página é "boa" quando pelo menos 75% das visitas ficam dentro do limite bom, "ruim" quando pelo menos 25% passam do limite ruim, e que o limite bom foi escolhido para ser alcançável (na época, por pelo menos 10% das origens); ele ainda fala de FID (100 ms e 300 ms), que o INP substituiu. As páginas vivas de web.dev não abriram em 2026-10-20; em 2026-10-24 `https://web.dev/articles/vitals` abriu e confirma [OFICIAL] (conferido em 2026-10-24); `https://web.dev/articles/defining-core-web-vitals-thresholds` não foi tentada [NÃO CONFIRMADO, 2026-10-20]; a janela de 28 dias do CrUX não aparece na página aberta e fica como na v1.0 [SECUNDÁRIA].

## 4. Playwright: boas práticas que o kit segue

1. **Achar elementos como o usuário vê:** papel e nome (`getByRole`), rótulo, texto, texto de exemplo; seletor CSS só em último caso.
2. **Asserções que esperam sozinhas** (até o limite) em vez de espera fixa.
3. **Cada jornada começa do zero** (`abrir`), sem depender da anterior; cada combinação de aparelho e tema roda num contexto novo, sem cookie herdado.
4. **Não depender de serviço de terceiros** no teste: o que é de fora e falha vira "limite do ambiente".
5. **Prova em cada passo:** print, console e rede guardados.
6. **Toque no celular** (`tap`, com `hasTouch`) e clique no computador; viewport 390 x 844 (celular) e 1440 x 900 (computador).
7. **Navegador do sistema:** `channel: "msedge"` usa o Edge instalado, sem baixar Chromium.
8. **Interceptar a rede** (`route`) para barrar escrita e pagamento.

Fonte: Playwright, "Best Practices" e documentação de `Locator`, `Page.route`, `BrowserType.launch` (versão 1.56, a do kit).

### 4.1 Conferido em 2026-10-20 nos arquivos da documentação (repositório `microsoft/playwright`, pasta `docs/src`) [OFICIAL]

- `best-practices-js.md`: testar o comportamento que o usuário vê (não nome de função nem classe CSS); testes isolados (cada um com o próprio armazenamento, cookies e dados; login compartilhado por setup); não testar dependência de terceiros (simular com a API de rede); localizadores voltados ao usuário (`getByRole`), refinados com encadeamento e filtro. Os itens 1 a 4 acima batem.
- `browsers.md`: o Playwright "pode operar contra o Google Chrome e o Microsoft Edge instalados na máquina" pela opção `channel` (`chrome`, `msedge`, `chrome-beta`, `msedge-beta`, `chrome-dev`, `msedge-dev`, `chrome-canary`, `msedge-canary`); ele não os instala por padrão; `PLAYWRIGHT_BROWSERS_PATH` muda a pasta dos navegadores; `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1` pula o download no `npm install`; sem janela, o Chromium usa o `chromium-headless-shell` (opções `--only-shell` e `--no-shell` no `playwright install`). O item 7 acima bate; o kit usa as duas variáveis (prompt, seção 9).
- Página de releases: v1.64.1 (14/10/2026, duas correções), v1.64.0 (07/10/2026: Chromium 156.0.8078.4, Firefox 157.0, WebKit 27.2; mudanças que quebram: os descritores de aparelho passam a definir `screen`, elemento invisível dentro de iframe passa a ser tratado como escondido, JSX segue o `tsconfig.json`, `--update-snapshots=missing` passa o teste), v1.63.0 (04/09/2026). A página `playwright.dev` e o arquivo grande `release-notes-js.md` não abriram inteiros em 2026-10-20. Em 2026-10-24 `https://playwright.dev/docs/release-notes` abriu [OFICIAL] (conferido em 2026-10-24): no topo a 1.64 (Chromium 156.0.8078.4, Firefox 157.0, WebKit 27.2, com as quatro mudanças que quebram acima); 1.63 com Chromium 153.0.8010.12, Firefox 155.0, WebKit 26.6; 1.62 com Chromium 151.0.7922.34, Firefox 153.0, WebKit 26.5. O texto da 1.56 em si não foi lido [NÃO CONFIRMADO; a versão do kit foi lida no `node_modules`].

## 5. Teste instável (flaky)

Causas mais comuns: espera fixa curta; elemento achado pelo lugar (seletor frágil); animação; dado que muda (data de hoje, contagem); serviço de fora lento; dois testes mexendo no mesmo dado. Regra: rodar 3 vezes; achado que aparece 1 em 3 vai como "instável (1 de 3)", com o que muda entre as vezes. Nunca "consertar" com espera maior sem entender.

## 6. Dados de teste do Brasil

- **Nome:** com acento e cedilha ("João Conceição"), nome longo (60+ letras), nome de uma palavra.
- **Telefone:** (11) 98765-4321; sem DDD; fixo com 8 dígitos; só números; com +55.
- **CPF:** usar CPF gerado com dígitos verificadores válidos e marcado como de teste, nunca um CPF de pessoa real; também um com dígito errado (deve recusar) e um com todos os números iguais (111.111.111-11, deve recusar).
- **CEP:** 01310-100 (Av. Paulista, São Paulo); sem hífen; inexistente (00000-000).
- **Data:** 31/12 e 01/01; 29/02 em ano bissexto e não bissexto; formato americano digitado (12/31/2026) deve ser recusado ou entendido certo.
- **Dinheiro:** "1.234,56" e "1234.56"; zero; negativo.
- **E-mail:** sem arroba; com espaço no fim; com maiúsculas; muito longo.
- **Texto:** só espaços; emoji; HTML (`<b>oi</b>`, que deve aparecer como texto e nunca virar formatação); 5.000 caracteres colados.

## 7. Severidade: exemplos calibrados nos softwares do Matheus

| Caso | Severidade | Por quê |
| :-- | :-- | :-- |
| LifeFit mostra calorias para paciente menor de 18 | S1 | Quebra regra de proteção do CLAUDE.md |
| Zelo: paciente vê a agenda de outro paciente | S1 | Privacidade, dado de saúde |
| Central de Lojas grava teto errado no Ads | S1 | Perde dinheiro |
| Botão "Concluir treino" some no celular de 360 px | S2 | Tarefa principal falha num grupo |
| Erro de JavaScript ao abrir a tela de receitas | S2 | Quebra silenciosa, pode travar a tela |
| Contraste 3:1 no texto auxiliar | S3 | Atrapalha leitura, tem saída |
| Emoji num rótulo de botão | S4 | Regra da casa, acabamento |

Acrescentados em 2026-10-20, a partir do que aconteceu na v1.0: toda página do site responde 404 no endereço confirmado pelo Matheus: S1 no primeiro `abrir` (caso 9 da bateria); toda página responde 404 num endereço que diverge do registro do repositório: não é achado, é endereço errado, e o TESEU pergunta (caso 27); botão só com ícone sem nome acessível (o `.home` da Central): S2 (axe `button-name`, impacto crítico; quem usa leitor de tela não sabe o que o botão faz); alvo entre 24 e 44 px: S4 (regra da casa, atende a WCAG); resposta de agente fora do formato: não é achado do app, vai em "sem parecer".

## 8. Fontes

- James Bach, *Heuristic Test Strategy Model* (satisfice.com).
- James Whittaker, *Exploratory Software Testing* (Addison-Wesley, 2009).
- Cem Kaner, James Bach e Bret Pettichord, *Lessons Learned in Software Testing* (Wiley, 2002).
- ISTQB, *Certified Tester Foundation Level Syllabus* (técnicas de partição, fronteira, tabela de decisão, transição de estado).
- W3C, *Web Content Accessibility Guidelines (WCAG) 2.2* e *Understanding SC 2.5.8* (via DAISY Knowledge Base e TabNav Academy, 2026-10-20).
- Google, web.dev, *How the Core Web Vitals metrics thresholds were defined* (via busca, 2026-10-20).
- Deque, axe-core 4.10 (regras usadas pelo kit, com link em cada achado).
- Playwright 1.56, documentação oficial (Best Practices, Locators, Network, Emulation).
- Thomas v6.8, seção 18 (relatório de testes padrão que o Matheus aprovou) e DÉDALO v1.8, seções 11 e 12.

### 8.1 Fontes abertas na revisão de 2026-10-20 (todas [OFICIAL], salvo nota)

- W3C: `https://github.com/w3c/wcag/blob/main/guidelines/index.html` (datas) e `https://github.com/w3c/wcag/blob/main/guidelines/sc/<versão>/<critério>.html` para 1.4.3, 1.4.11, 1.4.10, 1.4.4, 1.4.1, 2.1.1, 2.4.7, 2.4.11, 2.5.8, 3.3.1, 3.3.3, 3.3.7, 3.3.8, 4.1.2 e 4.1.1; `https://github.com/w3c/wcag/blob/main/understanding/22/target-size-minimum.html`.
- Google: `https://github.com/GoogleChrome/web-vitals` (README, `src/onLCP.ts`, `src/onINP.ts`, `src/onCLS.ts`); `https://github.com/GoogleChrome/web.dev/blob/main/src/site/content/en/blog/defining-core-web-vitals-thresholds/index.md`.
- Playwright: `https://github.com/microsoft/playwright/blob/main/docs/src/best-practices-js.md`, `.../docs/src/browsers.md`, `https://github.com/microsoft/playwright/releases`.
- Deque: `https://github.com/dequelabs/axe-core/blob/develop/README.md`, `https://github.com/dequelabs/axe-core/releases`.
- pixelmatch: `https://github.com/mapbox/pixelmatch/releases`.
- GitHub: `https://github.com/github/docs/blob/main/content/actions/reference/limits.md`, `.../content/billing/concepts/product-billing/github-actions.md`, `.../content/actions/reference/workflows-and-actions/events-that-trigger-workflows.md`, `.../data/reusables/billing/actions-included-quotas.md`, `.../data/reusables/actions/schedule-delay.md`, `.../data/reusables/actions/artifact-log-retention-statement.md`; `https://github.com/actions/runner-images/blob/main/README.md`.
- npm: `https://registry.npmjs.org/<pacote>` (campos `dist-tags.latest` e `time`) para playwright, @playwright/test, playwright-core, axe-core, @axe-core/playwright, pixelmatch e pngjs.
- GitHub, API: `gh api repos/matheuscamilored-cmd/<repositório>` (campo `homepage`) e `gh api repos/matheuscamilored-cmd/agentes/actions/runs` (execuções do workflow do TESEU).
- Thomas v6.9, seções 18 e 39; DÉDALO v1.9, seções 2, 4, 8, 10.1, 10.2, 11, 12, 13, 15, 15.1, 16, 18 e 20.

### 8.2 Fontes abertas em 2026-10-24 (WebFetch; todas [OFICIAL])

- `https://www.w3.org/TR/WCAG22/` e `https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html`.
- `https://web.dev/articles/vitals`.
- `https://docs.github.com/en/actions/reference/limits`.
- `https://playwright.dev/docs/release-notes`.
- `https://www.deque.com/blog/automated-testing-study-identifies-57-percent-of-digital-accessibility-issues/`.
- `https://registry.npmjs.org/playwright/latest`, `.../axe-core/latest`, `.../@axe-core/playwright/latest`, `.../pixelmatch/latest`.

**Reconferir até 2027-01-20:** números do WCAG (estável desde 2023), limites das Core Web Vitals (mudam raramente) e a versão do Playwright do kit.

**Reconferir até 2027-01-20 (acrescentado na v1.1):** as versões no npm (seção 9, mudam todo mês), a cota do GitHub Actions (seção 10, muda com o plano), o endereço publicado de cada software (seção 11, muda sem avisar: conferir a cada rodada no registro do repositório) e as páginas que não abriram (lista em `revisao_2026-10-20/fatos_conferidos.md`).

## 9. Versões no npm (conferidas em 2026-10-20 no registro) [OFICIAL]

| Pacote | No kit (publicada em) | Mais nova no npm em 2026-10-20 (publicada em) | O que muda ao subir |
| :-- | :-- | :-- | :-- |
| `playwright` | 1.56.1 (17/10/2025); traz o Chromium 141.0.7390.37, build 1194, e o `chromium-headless-shell` | 1.64.1 (14/10/2026) | 1.64.0 (07/10/2026): Chromium 156.0.8078.4, Firefox 157.0, WebKit 27.2; descritores de aparelho definem `screen`; elemento invisível em iframe vira escondido. Linhas de base visuais mudam |
| `playwright-core` | 1.56.1 dentro do `playwright`; 1.64.1 no topo do `package-lock.json`, pedida como dependência de par pelo `@axe-core/playwright` | 1.64.1 (14/10/2026) | Alinhar as duas cópias na atualização |
| `@playwright/test` | não usado pelo kit | 1.64.1 (14/10/2026) | nada |
| `@axe-core/playwright` | 4.10.2 (03/06/2025) | 4.14.0 (15/10/2026); exige Node 22.12 ou mais e `axe-core ~4.14.0` | A nuvem do GitHub usa Node 22 (atende); o computador do Matheus precisa conferir a versão do Node |
| `axe-core` | 4.10.3 (05/03/2025) | 4.14.0 (05/10/2026) | 4.14.0: regra `label-content-name-mismatch` ligada por padrão; etiquetas EN 301 549 v4 em `target-size`; 20 a 40% mais rápido. 4.13.0 (05/08/2026): ElementInternals por padrão; `aria-allowed-attr` marca atributo ARIA obsoleto como "needs review"; os números dos achados podem mudar. 4.12.1 (10/06/2026), 4.12.0 (01/06/2026), 4.11.0 (09/10/2025) |
| `pixelmatch` | 7.1.0 (21/02/2025) | 8.0.0 (06/10/2026) | Métrica de cor OKLab e HyAB no lugar do YIQ; opções `windowSize` e `ignoreMask`; antisserrilhado melhor com transparência; a API e o `threshold` (0,1) não mudam, mas a contagem de pontos diferentes muda, então o limite de 0,5% precisa ser conferido de novo. Só ESM desde a 6.0.0. Entre elas: 7.2.0 (29/04/2026) e 7.1.1 (28/04/2026) |
| `pngjs` | 7.0.0 | 7.0.0 | nada |

Subir qualquer uma é decisão do Matheus e pede a bateria do kit de novo nos apps reais (prompt, seção 9).

Reconferido em 2026-10-24 no registro [OFICIAL] (`https://registry.npmjs.org/<pacote>/latest`): `playwright` 1.64.1 (`engines`: Node 20 ou mais), `axe-core` 4.14.0, `@axe-core/playwright` 4.14.0 (Node 22.12.0 ou mais; `axe-core ~4.14.0`; `playwright-core` 1.0.0 ou mais como dependência de par), `pixelmatch` 8.0.0 (`type: module`, sem `engines`). Nada mudou desde 2026-10-20. As datas de publicação não foram relidas (o `/latest` não traz o campo `time`).

## 10. Limites e custo do GitHub Actions (conferido em 2026-10-20 nos arquivos do repositório `github/docs`) [OFICIAL]

- **Tempo:** cada job em executor do GitHub dura até 6 horas (self-hosted: 5 dias); uma execução inteira, incluindo espera e aprovação, até 35 dias; job self-hosted na fila é cancelado em 24 horas. O workflow do TESEU se limita a 30 minutos.
- **Jobs ao mesmo tempo (executores padrão):** Free 20 (5 macOS); Pro 40 (5); Team 60 (5); Enterprise 500 (50). Matriz: até 256 jobs por execução. Outros limites: 50 re-execuções por workflow; 500 execuções por 10 segundos por repositório; 1.500 eventos de API por 10 segundos por repositório.
- **Cota incluída por mês:** GitHub Free 2.000 minutos e 500 MB de artefatos; Pro 3.000 minutos e 1 GB; Free para organizações 2.000 e 500 MB; Team 3.000 e 2 GB; Enterprise Cloud 50.000 e 50 GB. Cache: 10 GB por repositório em todo plano. Repositório público em executor padrão não gasta cota; executor maior é sempre cobrado. Fora da cota, Linux custa US$ 0,006 por minuto. O repositório `agentes` é privado: gasta a cota do plano do Matheus.
- **Agenda (`schedule`):** só roda no branch padrão; pode atrasar em períodos de carga alta (o início de cada hora é pico; em carga muito alta o job pode ser descartado), por isso escolher um minuto fora do início da hora; em repositório público, a agenda é desativada depois de 60 dias sem atividade; a sintaxe é a do cron (a documentação indica o crontab guru para conferir). O horário é UTC (a página lida não diz isso em texto; fica [SECUNDÁRIA]: é o padrão conhecido do GitHub e o workflow pode confirmar na primeira execução).
- **Artefatos e logs:** guardados por 90 dias por padrão, prazo configurável (o workflow do TESEU usa `retention-days: 30`).
- **Imagens:** `ubuntu-latest` é o Ubuntu 24.04; existem `ubuntu-26.04`, `ubuntu-24.04`, `ubuntu-22.04` (x64 e arm64) e `ubuntu-slim` (repositório `actions/runner-images`, README).
- **Workflow do TESEU, de verdade:** execução 39462358106 concluída com sucesso em 2026-10-20T17:00:20Z (job de 17:00:23 a 17:02:18, todos os passos verdes), artefato `teseu-relatorios-3` com 5.733.762 bytes, expira em 2026-11-19; duas execuções anteriores falharam (16:35 e 16:41 UTC, durante a construção do workflow); o workflow está ativo (API do GitHub, 2026-10-20).
- **Conferido em 2026-10-24 na página viva [OFICIAL]** (`https://docs.github.com/en/actions/reference/limits`): 6 horas por job em executor do GitHub e 5 dias em self-hosted; 35 dias por execução; 24 horas na fila self-hosted; jobs ao mesmo tempo Free 20 (5 macOS), Pro 40 (5), Team 60 (5), Enterprise 500 (50); matriz 256; 50 re-execuções; 1.500 eventos por 10 s; 500 execuções na fila por 10 s; cache 10 GB por repositório; artefatos 500 MB, 1 GB, 2 GB e 50 GB; minutos 2.000 (Free), 3.000 (Pro e Team), 50.000 (Enterprise). Tudo bate com o de cima. Novo na página: aprovação de ambiente espera até 30 dias; arquivo de workflow até 500 KB; `GITHUB_TOKEN` com 1.000 pedidos por hora por repositório na API REST. A página de cobrança e a de eventos (`schedule`) não foram tentadas em 2026-10-24.

## 11. Endereços publicados dos softwares (campo *homepage* do registro de cada repositório no GitHub, lido pela API em 2026-10-20)

| Software | Repositório | Endereço no registro | O site abriu do ambiente? |
| :-- | :-- | :-- | :-- |
| LifeFit v0.22.0 | `matheuscamilored-cmd/Lifefit` (privado, último push 2026-10-19) | `https://lifefit-rho.vercel.app` [OFICIAL para o registro] | Não (proxy recusou) [NÃO CONFIRMADO]. O `lifefit.vercel.app` da v1.0 não aparece no código do LifeFit fora de um exemplo de teste (`src/lib/env.test.ts`); `src/lib/env.ts` usa `NEXT_PUBLIC_SITE_URL` e depois `VERCEL_PROJECT_PRODUCTION_URL`; não há `vercel.json` |
| Zelo | `matheuscamilored-cmd/Zelo` | `https://zelo-red.vercel.app`; domínio próprio `agendazelo.com.br` (roteiro) | Não [NÃO CONFIRMADO] |
| ERP Service (Hygge ERP / OlwBear) v1.42.1 | `matheuscamilored-cmd/ERP_Service` | `https://erp-service-tau.vercel.app` | Não [NÃO CONFIRMADO] |
| Central de Lojas v1.26.1 | `matheuscamilored-cmd/service_workflow` | `https://service-workflow.vercel.app` | Não [NÃO CONFIRMADO] |
| Linktor v5.2.9 | `mobpad` (a API devolveu que o caminho do repositório não é aceito, provável repositório renomeado) | sem registro legível; `linktor.app.br` só no código | Não [NÃO CONFIRMADO] |
| Central dos Agentes | `matheuscamilored-cmd/agentes` | sem registro (página local `PAINEL/central-dos-agentes.html`) | Sim, servida localmente |

Padrão observado: a Vercel acrescenta um sufixo com letra grega (`-rho`, `-tau`, `-red`) quando o nome simples já está tomado; isso sustenta a hipótese de que `lifefit.vercel.app` nunca foi do projeto. A página da Vercel sobre o erro DEPLOYMENT_NOT_FOUND não abriu [NÃO CONFIRMADO, 2026-10-20].

## 12. Limites do ambiente de trabalho (nuvem do Claude, medido em 2026-10-20)

- O proxy do contêiner recusa com 403 o CONNECT para `*.vercel.app`, `agendazelo.com.br`, `w3.org`, `web.dev`, `docs.github.com`, `playwright.dev`, `deque.com`, `satisfice.com` e `vercel.com`; `registry.npmjs.org`, `github.com` (páginas de arquivo e de releases) e a API do GitHub (`gh api`, só leitura; `deployments` devolve 403 e `environments` é bloqueado pelo proxy) funcionam. Arquivo grande no GitHub (`release-notes-js.md`, `CHANGELOG.md` do axe) volta só com a moldura da página: usar a página de releases.
- A cota de busca na web é compartilhada entre os agentes da rodada; em 2026-10-20 ela estava esgotada quando o TESEU começou (0 buscas), por isso todas as conferências foram por URL direta.
- Em 2026-10-24 a ferramenta WebFetch abriu `w3.org`, `web.dev`, `docs.github.com`, `playwright.dev`, `deque.com`, `registry.npmjs.org` e `vercel.com` (páginas da documentação); o `curl` pelo Bash continua bloqueado. Não tentados em 2026-10-24 (teto de 40 chamadas da rodada): `satisfice.com`, `vercel.com/docs/errors/DEPLOYMENT_NOT_FOUND` e os sites publicados (`*.vercel.app`, `agendazelo.com.br`).
- O kit roda no contêiner com `PLAYWRIGHT_BROWSERS_PATH=/opt/pw-browsers` (Chromium 1194, o que o Playwright 1.56.1 pede) e `PLAYWRIGHT_SKIP_BROWSER_DOWNLOAD=1`; `npm ci` instalou 7 pacotes em 1 segundo sem mudar o kit. Só app estático servido localmente é testável ali; site publicado vai para a nuvem do GitHub ou para o computador do Matheus.
