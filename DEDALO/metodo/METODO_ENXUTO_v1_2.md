# MÉTODO ENXUTO DA CASA: PROBLEMA, O QUE JÁ EXISTE, O MENOR LANÇAMENTO, O CLIENTE USANDO E A MELHORIA

## Versão 1.2 (21/12/2026): o cardápio de quando dá certo, com o degrau de confiabilidade do HEIMDALL (o Grafana e o SRE do Google) como uma das opções (Híbrido XML + Markdown)

> **Função:** dar a todo produto, MVP, serviço, canal ou agente da casa o mesmo caminho curto: entender o problema e quem paga, ver o que já existe, lançar a menor coisa que prova a parte mais arriscada, olhar o cliente usando com números que decidem e, numa data marcada, melhorar, mudar de rota ou parar. Dono do método: **DÉDALO** (desde a v1.32). Quem aplica cada parte: seção 10.

> **Pedido.** O Matheus, em 26/11/2026, mandou um post da Kobre (13/11/2026) sobre construir, medir e aprender e pediu: *"vamos aplicar isso na nossa metodologia (...) construir algo da forma mais simples, o MVP, ver como o cliente usa aquilo, pegando os parâmetros e melhorar"*. E completou com a ordem que vale sempre: *"o que aquilo vai resolver de problema, o que aquilo é interessante para o cliente (...) depois a gente vê como que a gente vai resolver o problema, dentro do que a gente já tem de coisas no mercado disponível e o que a gente pode criar de novo ou melhorar o que já existe. E aí depois a gente lança, vê o cliente usando e aí melhora"*.

> **Fontes.** Eric Ries, *The Lean Startup* (2011; no Brasil, *A Startup Enxuta*), resumido de memória e escrito com palavras da casa, sem citação longa; o livro não foi relido nesta data. Post de @kobrenegocios no Instagram (13/11/2026), lido pela página pública em 26/11/2026. Regra "produto começa pelo comprador" (25/10/2026). MVPs da casa de 24/11/2026 (cookies, velas MACAJU, gerenciador de anúncios).

> **Versão 1.1 (26/11/2026).** Três acréscimos, nada tirado: o **SELDON** (agente 41, simulador de público, PR #69) entra no ciclo entre as etapas 3 e 4, para ensaiar a peça antes de gastar (pedido de arquivos compartilhados dele); a etapa 2 ganha o caminho das **ferramentas de fora**, o procedimento Incorporar do DIÓGENES v1.2 (a régua que o Matheus deu no mesmo dia: não descartar nada útil, pegar, melhorar e trazer para dentro); e o ciclo dos próprios agentes ganha a **bancada** (`_skills/avaliar.py`, DÉDALO v1.36), que mede cada versão. É a onda 1 da revisão das coisas de fora.

> **Versão 1.2 (21/12/2026).** Um acréscimo, nada tirado: a etapa 6 ganha a seção **8.5, o cardápio de quando dá certo**, a pedido do Matheus (*"Grafana (...) pesquise a respeito, agregue aos nossos agentes"*, *"deixa como uma das opções de expansão e melhoria para projetos que estão tendo sucesso"* e *"sre google, pesquise a respeito, agregue a nossos agentes"*, 21/12/2026). Entre as opções está o **degrau de confiabilidade** do HEIMDALL (agente 47): vigia, meta por jornada do cliente com orçamento de erro, alertas e o Grafana Cloud Free, só para projeto que passou na régua e tem gente dependendo. A tabela da seção 10 ganha a linha do HEIMDALL. Os 5 porquês (seção 9) passam a ter um irmão: o pós-incidente sem culpa do HEIMDALL, quando a falha é de sistema.

---

<nucleo_do_metodo>
1. **A ordem não muda:** problema e cliente → o que já existe → hipótese mais arriscada → o menor lançamento que a testa → o cliente usando, medido → decisão na data marcada (melhorar, mudar de rota ou parar) → de novo.
2. **Comprador antes de produto.** Quem paga, prova de que esse público já compra algo parecido e como usa. Ideia sem prova de compra é hipótese, nunca recomendação.
3. **A régua vem antes do número.** O que conta como certo, como "mudar de rota" e como "parar" fica escrito, com data, antes do lançamento. Régua não se mexe depois de ver o resultado; se precisar mudar, a mudança fica registrada com o motivo.
4. **O MVP testa uma hipótese.** O que não ajuda a provar a hipótese mais arriscada sai do MVP e espera o próximo ciclo.
5. **Mínimo não é malfeito.** Segurança, lei, comida, saúde, promessa ao cliente, dado pessoal e o que o MACGYVER marca de vermelho nunca saem do MVP. Pré-venda diz o prazo de entrega; lista de espera diz que é lista de espera.
6. **Número que decide, não número que enfeita.** Cada ciclo mede no máximo três números que mudam a próxima decisão; curtida, alcance, seguidor e quantidade de coisas feitas não decidem nada sozinhos.
7. **Ver o cliente usando.** Pelo menos um contato direto com quem usou (conversa, foto, mensagem, gravação de tela com consentimento) em cada ciclo; número sem conversa não explica o porquê.
8. **O que aprendemos fica escrito.** Cada ciclo termina com o registro: o que esperávamos, o que aconteceu, o que aprendemos e o que muda.
</nucleo_do_metodo>

---

## 1. A IDEIA EM UMA FRASE

Em vez de passar meses preparando o negócio, a gente põe na rua a menor versão que responde à pergunta mais arriscada, mede como o cliente reage, aprende e decide o próximo passo numa data marcada. Errar a rota faz parte; o caro é insistir meses numa rota que o cliente já mostrou que não quer.

## 2. O QUE A CASA JÁ FAZIA E O QUE O LIVRO ACRESCENTA

| No livro | Na casa antes de 26/11/2026 | O que muda |
| :---- | :---- | :---- |
| Hipótese de valor (o cliente quer isso?) | "Produto começa pelo comprador": quem paga e prova de compra | Continua igual e ganha a frase que dá para errar (seção 5) |
| Hipótese de crescimento (como chegam novos clientes?) | Aparecia solta, dentro do plano de anúncio | Vira hipótese própria, testada depois da de valor |
| MVP | MVPs em PDF de 5 a 7 páginas, com cardápio, caixas e três zonas de entrega | O MVP encolhe até a menor coisa que testa a hipótese mais arriscada; o plano completo vira o "depois, se passar" |
| Contabilidade da inovação (linha de base, ajuste, decisão) | Réguas de seguir ou parar com datas (cookies, velas, gerenciador) | A régua ganha a linha de base do ciclo 1 e o meio-termo "mudar de rota" |
| Métricas acionáveis | Metas de venda, recompra e nota | Separadas das métricas de vaidade, medidas por turma de clientes (seção 7) |
| Pivotar ou perseverar | "Seguir" ou "parar" | Entra a terceira saída: mudar de rota, com o tipo de mudança escolhido (seção 8) |
| Aprendizado validado | Fichas de versão dos agentes; memória do projeto | Registro de aprendizado por ciclo, para produto e para agente (seção 9) |
| Lotes pequenos | Teste de bancada e teste mínimo do PROMETEU | Vale também para fornada, lote de vela, campanha e versão de agente |

## 3. ETAPA 1: O PROBLEMA E O CLIENTE

Antes de qualquer marca, nome, logo, tela ou embalagem, responda por escrito:

1. **Que problema isso resolve?** Em uma frase, do jeito que o cliente falaria, sem a palavra "solução".
2. **Por que isso interessa ao cliente?** O que ele ganha, evita ou sente. O que custa para ele hoje conviver com o problema.
3. **Quem paga?** Quem paga e quem usa podem ser pessoas diferentes (o Quintal de Papel, 25/10/2026: quem paga atividade para imprimir é a professora, não a família).
4. **Ele já compra algo parecido?** Prova real: concorrente vendendo, preço, volume, avaliações, perguntas de compradores. Sem prova, a resposta é "hipótese".
5. **Como ele usa o que compra?** Onde, quando, com quem, com que frequência, o que dá errado (o mapa de devolução do PROMETEU é um exemplo disso).

Quem ajuda: MIDAS (quem compra e por quanto), ARGOS e TALES (o que vende na Shopee e no Mercado Livre), HERMES e PARKER (o que o público procura e comenta), DIÓGENES e ULISSES (pesquisa e leitura de páginas), SÓCRATES (as perguntas que só o Matheus responde).

## 4. ETAPA 2: COMO RESOLVER, A PARTIR DO QUE JÁ EXISTE

Liste o que o cliente usa hoje para resolver o problema (inclusive "nada", "faz em casa" ou "pede para alguém") e decida uma de três saídas:

| Saída | Quando | Exemplo da casa |
| :---- | :---- | :---- |
| **Usar o que existe** | Já resolve bem; nossa vantagem é preço, prazo, região ou atendimento | Revender, montar kit, prestar o serviço com ferramenta pronta |
| **Melhorar o que existe** | Resolve, mas tem uma falha que o cliente reclama (avaliação ruim, devolução, pergunta repetida) | Puxador com o parafuso certo na caixa; cookie que chega inteiro a 80 km |
| **Criar algo novo** | Nada resolve, ou o que existe é caro ou complicado demais para esse público | Só depois de provar que o problema existe e que alguém paga para resolvê-lo |

A pergunta de controle: *"o que o cliente vai largar para usar o nosso?"*. Se a resposta for "nada", ainda não há produto, há ideia.

**Quando "o que já existe" é uma ferramenta** (skill, plugin, repositório, programa, site com método; desde a v1.1). A mesma etapa vale para as ferramentas da casa, na régua do Matheus de 26/11/2026: *"o que é útil a gente pega, melhora e traz para dentro"*. O caminho é o procedimento **Incorporar** do DIÓGENES (v1.2, seção 11.9): ler o repositório inteiro, separar o útil do risco peça por peça (descartar só quando não sobra nada útil), a licença decide a forma (MIT e Apache se copiam com crédito; AGPL e sem licença, só a ideia), a melhoria dita em uma linha (o mesmo gastando menos token e mais rápido, ou fazer o que a ferramenta não faz) e o placar da bancada no fim. Usar, melhorar ou criar continuam sendo as três saídas: instalar o original é "usar"; copiar e ajustar é "melhorar"; agente novo é "criar".

## 5. ETAPA 3: A HIPÓTESE MAIS ARRISCADA

Todo plano apoia-se em apostas. O livro chama as maiores de saltos de fé. Separe duas:

- **Hipótese de valor:** o cliente quer isso, usa e paga.
- **Hipótese de crescimento:** novos clientes chegam de um jeito que se paga (recompra, indicação ou anúncio).

Escreva cada uma numa frase que dá para errar:

> **Acreditamos que** <quem> **vai** <fazer o quê, que dá para contar> **porque** <motivo>. **Está certo se** <número> **até** <data>. **Está errado se** <número>.

Teste primeiro a mais arriscada, que quase sempre é a de valor. Crescimento só depois que alguém pagou e voltou.

## 6. ETAPA 4: O MENOR LANÇAMENTO (O MVP)

O MVP é a versão que permite dar uma volta completa no ciclo com o menor esforço e o menor gasto. Escolha na escada abaixo o degrau mais barato que ainda responde à hipótese mais arriscada:

| Degrau | O que é | Responde | Cuidado |
| :---- | :---- | :---- | :---- |
| 1. Conversa | Falar com 5 a 10 compradores do perfil sobre o problema (não sobre a ideia) | Se o problema existe e como ele resolve hoje | Não é prova de compra; "eu compraria" não vale como venda |
| 2. Página ou anúncio de espera (teste de fumaça) | Página, post ou anúncio que descreve a oferta e coleta "quero" | Se a promessa atrai o público certo | Diz que é lista de espera; dado pessoal só com consentimento (MURDOCK) |
| 3. Demonstração | Vídeo curto, foto, protótipo ou amostra mostrando o uso | Se o cliente entende e quer | Mostra só o que vai existir de verdade |
| 4. Pré-venda | Venda paga com prazo de entrega claro | Se ele paga, e quanto | Prazo, devolução e nota (MIDAS, MURDOCK, NESTOR) |
| 5. Feito à mão (concierge) | O serviço entregue pessoalmente a poucos clientes, sem sistema | Se o resultado tem valor antes de automatizar | Não escala de propósito; conte as horas |
| 6. Por trás da cortina | Parece automático para o cliente, mas uma pessoa faz por trás | Se o cliente usa a funcionalidade antes de programá-la | Nunca mentir sobre o que a pessoa recebe; dado pessoal protegido |
| 7. Fatia única | Um produto, um sabor, um canal, uma cidade, uma tela | Se a versão mais simples vende e volta | O resto do cardápio espera |
| 8. Lote piloto | Poucas unidades produzidas e vendidas de verdade | Se produz, chega e não volta como devolução | Teste de bancada antes (PROMETEU 11) |

Regras:

- **Corte tudo o que não testa a hipótese.** Sabor, caixa, zona de entrega, tela, logo, cor: se não ajuda a provar a hipótese mais arriscada, fica para o ciclo seguinte.
- **Gasto proporcional à certeza.** Equipamento, estoque e software caro entram depois que a hipótese de valor passou (seção 8, pista).
- **Lotes pequenos.** Fornada, lote de vela, lote de peças, campanha e versão de agente: pequenos e frequentes, para aprender mais vezes com o mesmo dinheiro.

## 7. ETAPA 5: VER O CLIENTE USANDO E MEDIR

### 7.1 Métrica que decide x métrica de vaidade

Uma métrica que decide é **acionável** (muda o que fazemos se subir ou cair), **acessível** (qualquer um entende e acha onde está) e **auditável** (dá para voltar ao pedido, à conversa ou à nota que gerou o número).

| Vaidade (não decide sozinha) | Que decide (exemplos) |
| :---- | :---- |
| Curtidas, alcance, visualizações, seguidores | Pedidos pagos de quem não é da família nem amigo próximo |
| Cliques e taxa de clique do anúncio | Custo por venda; custo por conversa que virou venda |
| Número total de clientes desde o começo | Recompra da turma em 14 ou 30 dias |
| Faturamento do mês sem o custo | Margem por pedido depois de taxas, frete e devolução |
| Quantidade de agentes, versões ou páginas feitas | Entregas usadas sem refazer; correções do Matheus por entrega |

### 7.2 Por turma de clientes

Compare grupos que começaram no mesmo período (a turma da semana 1, a turma da semana 2). O total acumulado sempre sobe e esconde se o produto melhorou. Pergunta certa: *"a turma desta semana compra de novo mais do que a da semana passada?"*.

### 7.3 Linha de base e no máximo três números

O ciclo 1 dá a linha de base (como as coisas são hoje). Os ciclos seguintes tentam mover esses números na direção da régua. Mais de três números por ciclo vira painel de enfeite.

### 7.4 Ver com os próprios olhos

Em cada ciclo, pelo menos uma conversa ou observação direta de quem usou (o livro chama isso de ir ver no lugar). Pergunte o que ele fez, não o que ele acha: "quando você usou?", "o que fez antes?", "mostrou para alguém?".

### 7.5 Teste A/B só com volume

Comparar duas versões ao mesmo tempo é o jeito mais limpo de saber o que causou a diferença, mas só vale quando há pedidos suficientes. Com poucos pedidos, mude uma coisa por ciclo e anote.

## 8. ETAPA 6: MELHORAR, MUDAR DE ROTA OU PARAR (NA DATA MARCADA)

### 8.1 A reunião da decisão

Cada ciclo tem data de decisão marcada no começo. Na data, com os números e as conversas na mesa, há três saídas:

- **Perseverar e melhorar:** os números andam na direção da régua; o próximo ciclo ajusta o que mais pesa.
- **Mudar de rota (pivotar):** o cliente mostrou algo diferente do que esperávamos; muda uma peça do plano e as outras ficam.
- **Parar:** abaixo do piso escrito, sem sinal de rota melhor; o que se aprendeu fica registrado e o dinheiro volta a ser pista para outra ideia.

Sinais de alerta: "esperar mais um mês" sem régua nova (apego), ou mudar tudo a cada semana sem dado (ansiedade).

### 8.2 Os tipos de mudança de rota

| Mudança | O que muda | Exemplo |
| :---- | :---- | :---- |
| Aproximar | Uma parte do produto vira o produto inteiro | Do cardápio de 4 cookies para o que mais voltou |
| Ampliar | O produto vira parte de algo maior | O cookie vira item de caixa de presente |
| Público | Mesmo produto, outro comprador | Da pessoa física para brinde de empresa |
| Necessidade | Mesmo público, outro problema | O cliente pediu outra coisa nas conversas |
| Canal | Muda onde vende | Do WhatsApp para iFood, Shopee ou loja parceira |
| Jeito de cobrar | Muda como o dinheiro entra | Avulso para assinatura, pacote ou consignação |
| Motor de crescimento | Muda como novos clientes chegam | De anúncio pago para indicação ou recompra |
| Tecnologia ou produção | Mesmo resultado, outro jeito de fazer | Massa congelada no lugar do cookie assado |
| Plataforma | De produto para ferramenta que outros usam | O serviço da Veloce vira painel vendido a outros gestores |

### 8.3 A pista

Pista é quantas mudanças de rota ainda cabem no dinheiro e no tempo disponíveis, não quantos meses de caixa sobram. Conta do MONETA: dinheiro e horas disponíveis ÷ custo de um ciclo = número de ciclos que dá para fazer. Ciclo mais curto e mais barato = mais chances de acertar.

### 8.4 Os três motores de crescimento

Depois que a hipótese de valor passou, escolha um motor principal e meça só o número dele:

- **Recompra (motor que gruda):** clientes ficam e voltam. Número: recompra por turma e quantos param de comprar.
- **Indicação (motor que espalha):** cada cliente traz outros. Número: quantos novos clientes cada cliente traz.
- **Anúncio pago:** o lucro que um cliente deixa ao longo do tempo paga o custo de trazê-lo. Número: lucro por cliente maior que o custo por cliente (MONETA faz a conta; HERMES mede o custo).

### 8.5 Quando dá certo: o cardápio de expansão e melhoria (desde a v1.2)

A decisão "perseverar" com os números acima da régua abre um cardápio. Escolha **uma ou duas** opções por ciclo, cada uma com o número que decide e a régua escrita antes, como em qualquer ciclo:

| Opção | Quando faz sentido | Número que decide | Quem |
| :---- | :---- | :---- | :---- |
| Crescer pelo motor | O motor principal (8.4) já se paga | O número do motor (recompra, indicação, lucro por cliente x custo por cliente) | HERMES, MIDAS, MONETA |
| Ampliar ou aproximar (8.2) | O cliente pede mais, ou uma parte do produto puxa o resto | Uso da parte nova pela turma | DÉDALO, PROMETEU |
| Cuidar do custo e da margem | Cresce a venda e a margem cai | Margem por unidade e por cliente | MONETA, NESTOR |
| **Subir o degrau de confiabilidade** | Software com gente dependendo: cliente pagando, rotina que roda para o cliente, a queda já custou dinheiro ou reclamação | Quedas que o cliente viu antes de nós; orçamento de erro gasto no mês | **HEIMDALL** (seção 8 dele: vigia, meta, Grafana Cloud Free), Thomas no código |
| Automatizar o braçal | O dono faz a mesma tarefa toda semana na mão | Horas por mês devolvidas | HEIMDALL (sistemas), MACGYVER (tokens), Thomas |
| Proteger | Cresce a exposição (mais clientes, mais dado) | Pendências de lei e de segurança zeradas | MURDOCK, Thomas |

A confiabilidade não entra antes disso: projeto que ainda valida fica com o que a Vercel e o Supabase já mostram, e a atenção vai para a hipótese. Projeto que parou perde a vigia no mesmo dia.

## 9. O REGISTRO DO QUE APRENDEMOS (O CICLO NO PAPEL)

Todo produto, MVP, serviço, canal ou campanha nova abre com o quadro abaixo, e cada ciclo acrescenta uma linha no registro. O arquivo fica na pasta do assunto (por exemplo `agentes/mvp-cookies-gourmet/CICLO_cookies.md`), com nome e data.

```markdown
## Quadro do ciclo · <produto> · <data> · Método Enxuto v1.1

**Problema (como o cliente fala):** ...
**Quem paga e a prova de que já compra:** ... (link, preço, data da leitura)
**O que já existe e a nossa saída:** usar | melhorar | criar, porque ...
**Hipótese de valor:** Acreditamos que ... vai ... porque ... Certo se ... até .../... Errado se ...
**Hipótese de crescimento (depois):** ...
**A mais arriscada agora:** valor | crescimento
**MVP (degrau da escada, seção 6):** ... O que ficou de fora de propósito: ...
**Os três números (e onde se leem):** 1. ... 2. ... 3. ...
**Ver o cliente usando:** quem, como, quando
**Régua (escrita antes):** perseverar se ... | mudar de rota se ... | parar se ...
**Data da decisão:** .../... · **Pista:** R$ ... e ... h por ciclo → ... ciclos
**Não se corta:** segurança, lei, comida, promessa, dado pessoal (quem confere: ...)

### Registro
| Ciclo | Datas | Esperávamos | Aconteceu (números da turma) | O que o cliente disse ou fez | Aprendemos | Decisão |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- |
```

**Quando dá errado, os 5 porquês.** Pergunte "por quê?" cinco vezes até chegar à causa que dá para corrigir no processo (não numa pessoa), e invista na correção de forma proporcional ao tamanho do problema: problema pequeno, correção pequena.

## 10. QUEM FAZ O QUÊ NA FAMÍLIA

| Parte do ciclo | Quem | Onde está escrito |
| :---- | :---- | :---- |
| O método, o quadro do ciclo e o ciclo dos próprios agentes | **DÉDALO** | DÉDALO v1.34, seções 15.3 e 18.2 |
| As perguntas do ciclo numa sabatina de plano (hipótese, MVP, régua, data) | **SÓCRATES** | SÓCRATES v1.2, seção 8.1 |
| Quem já pede, reclama ou quer trocar de fornecedor em público, com link (prova de demanda) | **ÁRTEMIS** | ÁRTEMIS v1.0, modo `comunidade` |
| Comprador, prova de compra, pré-venda e preço testado com dinheiro de verdade | **MIDAS** | MIDAS v1.19, seção 18.1 |
| Teste de fumaça no Meta, custo por venda, vaidade x número que decide, motor pago | **HERMES** | HERMES v1.17, seção 13.1 |
| Pista (quantos ciclos o caixa aguenta), lucro por cliente x custo por cliente, teto de risco | **MONETA** | MONETA v1.6, seção 17.4 |
| Lote piloto de produto 3D, variação mínima e devolução por lote | **PROMETEU** | PROMETEU v1.7, seção 11.1 |
| MVP de software: fatia mínima, os três eventos medidos, liga e desliga, sem dado de saúde | **Thomas** | Thomas v6.45, seção 7.1 |
| Corte do que não testa a hipótese (régua de simplicidade) | FLASH | FLASH, régua de bolso |
| O que não se corta: lei, consumidor, dado pessoal; nota e imposto | MURDOCK; NESTOR | Fronteiras já escritas |
| Ensaiar a reação do público à peça do teste antes de gastar (escolher qual hipótese testar e afiar a peça), sempre terminando no teste real | **SELDON** | SELDON v1.0, seções 6, 11 e 13 |
| O que já existe em ferramenta de fora: o que trazer, como e com que melhoria (procedimento Incorporar) | **DIÓGENES** | DIÓGENES v1.2, seção 11.9 |
| Medir cada versão de agente: estrutura, gatilho e a bateria com e sem o agente (a bancada) | **DÉDALO** | DÉDALO v1.36, seção 15; `_skills/avaliar.py` |
| Economia de tokens no próprio trabalho | MACGYVER | Corte vermelho nunca |
| Quando dá certo em software: o degrau de confiabilidade (vigia, meta, orçamento de erro, alertas, Grafana) e o pós-incidente sem culpa | **HEIMDALL** | HEIMDALL v1.0, seções 8 a 14; Método 8.5 |

## 11. O CICLO NOS PRÓPRIOS AGENTES

A família também é produto: são 40 agentes e muitas versões, e até 26/11/2026 nenhum foi medido no uso real nas plataformas do Matheus ("estável, não validada"). Construímos muito e medimos pouco. A partir do DÉDALO v1.34:

1. **Cada versão diz o que espera mudar.** A ficha ganha três linhas: *Hipótese desta versão* (o que deve melhorar no uso), *Como vamos saber* (caso da bateria, uso real ou correção que deixa de acontecer) e *Resultado* (preenchido quando houver dado; "sem dado ainda" é resposta válida).
2. **Número que decide para agente:** entregas usadas sem refazer; correções do Matheus por entrega; casos da bateria que passaram no destino real; tokens por entrega (MACGYVER). Número de agentes, de versões ou de linhas não decide nada.
3. **Medir antes de crescer.** Agente com três versões seguidas sem nenhum dado de uso começa a próxima rodada pelo dado (rodar a bateria no destino, ou registrar um uso real), sem travar a regra de versão nova a cada melhoria.
4. **Agente novo é MVP.** Nasce com o menor conjunto de seções que resolve o pedido, a bateria e a data da primeira conferência de uso.
5. **A bancada mede (desde a v1.1).** `python3 _skills/avaliar.py` confere a estrutura e o gatilho de toda a família por script (grátis, sem modelo) e, no PC do Matheus, roda os casos ★ da bateria com o agente e sem ele (`comportamento <agente>`), com a nota pela rubrica. O placar vai para a linha *Resultado* da ficha. É o "Como vamos saber" que não depende de lembrar de testar.

## 12. EXEMPLO APLICADO: O MVP DOS COOKIES (SUGESTÃO; MUDA O MVP SÓ COM O OK DO MATHEUS)

Base: MVP Cookies Gourmet v1.1 (24/11/2026): Londrina-PR, raio de 80 km, quatro sabores, caixas de 4 e 6, cookie selado para enviar a até 80 km, teste de 01 a 28/12/2026, seguir com 300 cookies, 30% de recompra e nota 8,5, parar abaixo de 150, risco de uns R$ 1.430 com a seladora.

O que o método muda: o plano testa duas hipóteses juntas (valor em Londrina e crescimento até 80 km) e compra a seladora antes de saber se alguém de fora volta a comprar.

```markdown
## Quadro do ciclo · Cookies gourmet · 26/11/2026 · Método Enxuto v1.0 (sugestão)

**Problema:** "quero um doce especial para mim ou para presentear, sem sair de casa, que não seja de padaria"
**Quem paga e a prova:** quem compra doce de presente e para si; cookie de 100-120 g a R$ 17-22 vendido em delivery (Mat Cookies, Campinas, lido em 24/11/2026). Volume em Londrina NÃO provado.
**O que já existe e a nossa saída:** melhorar: cookie de confeitaria já vende; a diferença é o cookie grande feito no dia e a caixa de presente.
**Hipótese de valor (a mais arriscada):** Acreditamos que pessoas de Londrina, Cambé e Ibiporã de fora da família e dos amigos próximos vão pagar R$ 14 a R$ 17 por cookie e voltar a comprar em até 14 dias. Certo se ≥ 120 cookies pagos por eles e ≥ 25% da turma da semana 1 compra de novo até 14/12. Errado se < 60 cookies.
**Hipótese de crescimento (ciclo 2, só se o 1 passar):** o cookie selado chega bom a 45-80 km e quem recebe pede de novo ou indica.
**MVP (degrau 4 + 7):** pré-venda pelo WhatsApp e Instagram com dois dias fixos de fornada por semana; dois sabores (clássico e duplo chocolate) e a caixa de 4; só a zona 1, entrega no mesmo dia. De fora de propósito: seladora, Correio, zonas 2 e 3, avelã, pistache, caixa de 6, iFood.
**Os três números:** 1. cookies pagos por quem não é da família nem amigo próximo; 2. recompra da turma em 14 dias; 3. nota e comentário de quem comeu.
**Ver o cliente usando:** mensagem para cada comprador no dia seguinte ("comeu na hora ou guardou? deu para alguém?").
**Régua:** perseverar (ciclo 2 com a seladora e a zona 2) se ≥ 120 cookies e ≥ 25% de recompra; mudar de rota (ex.: brinde de empresa ou caixa de presente de Natal) entre 60 e 120; parar se < 60.
**Data da decisão:** 14/12/2026 · **Pista:** a seladora só é comprada se o ciclo 1 passar; o ciclo 1 gasta ingrediente, embalagem e horas.
**Não se corta:** boas práticas de alimento, rótulo com validade e alergênicos, MEI e nota (NESTOR), regra de entrega e devolução (MURDOCK).
```

Os números do ciclo 1 são a régua de 4 semanas da v1.1 (300 e 150) dividida por duas semanas, arredondada; são sugestão para ele confirmar. O mesmo quadro serve para as velas MACAJU (hipótese mais arriscada: quem não é da família paga R$ 79 e volta) e para o gerenciador de anúncios (hipótese mais arriscada: 3 em 100 contatos pagam o primeiro mês antes de qualquer painel).

## 13. ANTIPADRÕES

1. **Plano gigante chamado de MVP:** cardápio completo, três zonas, marca, site e equipamento antes do primeiro cliente pagar.
2. **Teatro do sucesso:** comemorar alcance, seguidor, curtida ou quantidade de coisas feitas.
3. **Régua depois do número:** decidir o que é "bom" depois de ver o resultado.
4. **Medir depois:** lançar sem saber onde cada número vai ser lido.
5. **Só número, sem conversa:** saber o que aconteceu sem saber por quê.
6. **Pivotar por ansiedade ou perseverar por apego:** mudar tudo sem dado, ou "mais um mês" sem régua nova.
7. **"Eu compraria" como prova:** intenção não é venda; pré-venda é.
8. **Cortar o que protege:** MVP sem rótulo, sem prazo, sem consentimento ou com promessa que não se cumpre.

## 14. AUTO-REVISÃO DO QUADRO (ANTES DE LANÇAR)

- [ ] O problema está escrito como o cliente fala?
- [ ] Quem paga está separado de quem usa, com prova de compra (ou marcado como hipótese)?
- [ ] A saída "usar, melhorar ou criar" está escolhida com o motivo?
- [ ] A hipótese mais arriscada está numa frase que dá para errar, com número e data?
- [ ] O MVP é o degrau mais barato que responde a ela, e o que ficou de fora está listado?
- [ ] São no máximo três números, todos que decidem, cada um com o lugar onde se lê?
- [ ] Há um jeito de ver o cliente usando?
- [ ] A régua (perseverar, mudar de rota, parar) e a data foram escritas antes?
- [ ] A pista está contada (dinheiro e horas por ciclo)?
- [ ] Nada do que protege o cliente foi cortado?
