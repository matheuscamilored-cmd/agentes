# TESEU v1.0 — Base de conhecimento

Material de consulta do `TESEU_v1_0.md`. Não é instrução de comportamento: as regras estão no prompt. Os números com fonte foram conferidos em 2026-10-20 por busca (as páginas oficiais da W3C, do web.dev e do Playwright não abriram direto do ambiente de trabalho; os números batem entre várias fontes e estão marcados com a fonte oficial a reconferir).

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

O axe-core acha automaticamente uma parte dos problemas de acessibilidade (a própria Deque fala em algo perto de metade dos problemas comuns); o resto precisa de olho e teclado. "axe sem erro" não é "acessível".

## 3. Desempenho percebido (Core Web Vitals do Google)

| Métrica | Bom | Ruim | O que mede |
| :-- | :-- | :-- | :-- |
| LCP (maior pintura) | até 2,5 s | acima de 4 s | Quando o conteúdo principal aparece |
| INP (interação até a próxima pintura) | até 200 ms | acima de 500 ms | Quanto a tela demora a reagir ao toque |
| CLS (mudança de layout) | até 0,1 | acima de 0,25 | Quanto a tela pula enquanto carrega |

A classificação oficial usa o 75º percentil das visitas reais (dados do Chrome, janela de 28 dias). Uma medida no teste é laboratório: serve de alerta, não de nota oficial. Fonte: web.dev, "How the Core Web Vitals metrics thresholds were defined" (conferido por busca em 2026-10-20).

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

**Reconferir até 2027-01-20:** números do WCAG (estável desde 2023), limites das Core Web Vitals (mudam raramente) e a versão do Playwright do kit.
