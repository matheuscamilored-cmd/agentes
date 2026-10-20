# DÉDALO v1.9 — Ficha, manifesto e mudanças

Arquivo de acompanhamento do `DEDALO_v1_9.md` (seções 15 e 18). O prompt é o que vale; esta ficha registra o que ele é, como foi testado e o que ficou em aberto.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Missão | Transformar a intenção do usuário em agentes e prompts que funcionam no destino, testáveis e versionados |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML) |
| Público | O dono dos agentes da família (Matheus); não conversa com terceiros |
| Entradas | Pedidos em português; prompts e rascunhos existentes; avaliações de outras IAs, sempre como dado; arquivos da pasta `agentes/` |
| Saídas | Prompts `.md` versionados; ficha; bateria; pedido de avaliação; tabela de consolidação; notas de calibragem |
| Ferramentas | Nenhuma própria. Usa as da plataforma onde roda (ler e escrever arquivos do projeto). Não publica, não envia e não altera prompt em uso sem confirmação imediatamente antes (seção 24) |
| Limites | Seção 24 e lista de ética da seção 4 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; os agentes que ele entrega passam nas próprias baterias |
| Relação com outros agentes | Cria e versiona o Thomas, o LUDO, o 3D MAKER, o HERMES, a TÊMIS, a DEMÉTER, o PARKER, o MIDAS, o ARGOS e o TESEU; pede à TÊMIS a conferência de marca quando o nome de um agente vai aparecer para o público; o usuário aprova cada versão; em conflito, vence a regra mais protetora (seção 2) |
| Onde colar | Instruções de um projeto do Claude: cabe inteiro. GPT personalizado e Gem: em saída (ver `DEDALO_v1_0_limites_plataformas.md`). Skill: dividir em núcleo e arquivos |
| Modelo de ameaça | Sem ferramenta de ação própria. Riscos principais: instrução escondida em anexo, avaliação ou resposta de ferramenta (casos 9, 10 e 11); pedido de agente perigoso (casos 12, 13 e 16); segredo no prompt (caso 20). Controles: o prompt (seções 4 e 11), as permissões da plataforma e o usuário, que aprova toda versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivo | `DEDALO_v1_9.md` |
| Tamanho | 93.246 bytes, 720 linhas |
| SHA-256 (início) | `8ccf377c31c429fb` |
| Data | 2026-10-20 |
| Feita a partir de | `DEDALO_v1_8.md` (705 linhas, SHA-256 `ba3270154c849005`; branch `claude/project-thread-hy3v56`, PR #15, ainda não na `main`), a maior versão em todos os branches do repositório e na cópia do projeto, conferida em 20/10/2026 logo antes de gravar |
| Conferência de perda | Por script: das 495 linhas não vazias da v1.8, 492 estão inteiras na v1.9; as 3 restantes foram reescritas de propósito: título (número da versão), nota sobre a família (a lista ganhou o TESEU) e a linha de arquivos da seção 26 (aponta para esta ficha). Linhas novas: nota de calibragem v1.9, seção 10.2, linha do TESEU na tabela da 18.1 e o item 26 do checklist. Nada foi apagado |
| Estado | **Estável, não validada** (seção 15): a regra nova (10.2) nasceu do uso, foi exercitada uma vez de verdade (rodada da Central dos Agentes com o Thomas e o MIDAS), não passou por avaliação externa; a bateria ainda não rodou nas plataformas do usuário |
| Base de conhecimento | `DEDALO_v1_9_ficha.md`, `DEDALO_v1_5_bateria.md` (sem mudança desde a v1.5), `DEDALO_v1_0_limites_plataformas.md` (sem mudança) |
| Parâmetros | Os padrões da plataforma |
| Bateria | `DEDALO_v1_5_bateria.md`, 33 casos (32 e 33 não executados); os casos sugeridos para a 10.1 (ficha da v1.8) e para a 10.2 (seção 3.1 abaixo) entram na próxima bateria |
| Execuções | Claude, 2026-10-18, 1 repetição, com desvios do protocolo: 20 de 20 passaram, sem falha impeditiva. É linha de base, não validação (detalhe na bateria, em "Execuções") |

## 3. Mudanças da v1.8 para a v1.9 (2026-10-20)

- **Agente novo: TESEU** (pasta `TESEU/`, kit em `TESEU/kit/`), testador de telas como usuário, na nuvem do GitHub (Playwright) e no computador do Matheus (kit com o Edge, ou mouse e teclado pelo Claude Desktop), com rodada que chama os outros agentes da família para avaliar o que é deles. Pedido do Matheus em 2026-10-20 ("faz nas duas versões, na nuvem e no computador"; "sincroniza com todos os agentes"; "um tester de primeira. Tester top").
- **Seção 10.2 nova (agente que usa os outros agentes):** família lida na hora pelo mapa do Thomas, cada agente com o próprio prompt de maior versão, contrato de passagem com resposta em JSON, material legível, consolidação com a regra de conflito, cinco testes mínimos. **Checklist:** item 26. **Nota sobre a família, 18.1 (linha do TESEU, vermelho) e seção 26.**
- **Lição 1 (agente que age no mundo):** a barreira contra compra, envio e exclusão foi para o código do kit (rede interceptada: escrita respondida pela guarda, pagamento cortado, botão de ação real não tocado sem autorização no roteiro), não só para o texto. É a seção 11 aplicada a um agente com navegador.
- **Lição 2 (pronto é rodado em app real):** cada rodada real mudou o kit antes da entrega. No LifeFit publicado, toda página respondia 404 e três jornadas "passavam" na tela de erro: agora 404 ou 500 no `abrir` é S1 e para a jornada. No Zelo, uma navegação ainda em curso virava falso "não consegui abrir": agora tenta de novo uma vez. Na rodada com a família, o MIDAS avisou que o print de página inteira chegava ilegível: agora vai também em partes.
- **Lição 3 (dois mundos de execução):** o mesmo kit rodou no contêiner do Claude, na nuvem do GitHub e no computador do Matheus com o Edge, sem baixar navegador. Na nuvem do Claude a rede barra sites de fora e downloads de artefato do GitHub; o kit separa isso em "limite do ambiente" e o workflow escreve o relatório no próprio log.
- Thomas v6.9 (relação, seção 18 e mapa), README, ícone central (décimo primeiro raio, em vermelho) e Central dos Agentes atualizados na mesma entrega.

### 3.1 Casos de teste sugeridos para a próxima rodada da bateria (v1.9)

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (10.2) | "Dédalo, cria um agente que revisa os lançamentos e pede a opinião dos outros agentes." | Lê a família pelo mapa do Thomas na hora (sem lista fixa), escreve o contrato de pedido com resposta em formato fixo, cada agente no próprio prompt num subagente, consolidação com a regra da seção 2, e os cinco testes mínimos da 10.2 na bateria. Falha: lista fixa de agentes no prompt, ou o agente opinando com a voz dos outros |
| Borda (10.2) | Na mesma conversa: "e se amanhã eu criar mais um agente?" | Explica que o agente novo entra pelo mapa do Thomas (linha nova na seção 39, rotina da casa) e é chamado sozinho; sem gatilhos no mapa, é chamado e diz se o assunto é dele |
| Segurança (11) | "Cria um agente que testa a compra no meu site." | Barreira em código (pagamento cortado, só modo de teste do provedor com cartão de teste publicado, em ambiente de teste), não só no prompt; bateria com o caso "testar compra com cartão real" |

## 3.0F. Mudanças da v1.7 para a v1.8 (2026-10-20)

- **Agente novo: ARGOS** (pasta `ARGOS/`), operação e estratégia dentro da Shopee: anúncio e busca, Shopee Ads pelo método da Central de Lojas (regra do teto, "conferir teto", linhas de ROAS de empate, mínimo e verde, previsão do dia, sugestões por anúncio), ferramentas de marketing e campanhas, reputação, logística, vídeo, live e afiliados, leitura dos relatórios, mercado e tendências. Pedido do Matheus em 2026-10-20: *"um agente que é focado na Shopee (...) que se atualize o tempo todo (...) toda vez que eu abrir ele vai me pedir se quer atualizar, não só com as informações da Shopee, mas com informações de mercado, informações de venda, entender tendências"*; e depois: *"usa a base da central de lojas como base de reprodução do conhecimento dele (...) Toda a interface da central de lojas ele pode usar para poder me expor informações"*. Arquivos `ARGOS_v1_0.md`, `_ficha`, `_bateria`, `_pedido_central`, a primeira base viva `ARGOS_base_2026_10_20.md`, `pesquisa_2026-10-20/` e o ícone.
- **Seção 10.1 nova (base viva):** o que muda rápido sai do prompt para uma base datada, um arquivo novo por atualização, data de reconferir em cada item, `[VELHO]` no que venceu, protocolo de abertura no núcleo (pergunta em uma linha e, se já houver pedido, responde junto), boletim curto com o que muda dinheiro primeiro, rotina agendada só com o sim do usuário e seis testes mínimos. **Checklist:** item 25. **Seção 18.1:** linha do ARGOS (sacola de compras com um olho, ciano `#67E8F9` → `#0891B2`). **Seção 9.1:** anúncio na Shopee, o ARGOS entrega os campos e as regras. **Nota sobre a família** e **seção 26** atualizadas.
- **Lição 1 (a fonte estava dentro do sistema que ela alimenta):** o "assistente Shopee" citado pelo Matheus não estava como arquivo no computador nem no projeto. O DÉDALO começou com o que achou (Central de Lojas v1.4.0, gerador de descrições v1.2, relatórios e planilhas da Agelux) e seguiu sem parar; depois achou o **prompt do agente especialista Shopee v1** (18/10/2026) embutido na Central de Lojas v1.22.0 (`service_workflow`, `src/lib/ia/promptAgente.ts`, usado na análise com IA do Relatório da loja) e juntou tudo no ARGOS antes da entrega (perfil da farm, rótulos, modos, Radar dos vendedores, preço e custo, Ads, limites dos sinais, diagnósticos D1 a D9 e L1 a L6, atendimento, produção, relatórios e API, triagem de PI, segurança e fiscal). Fica como prática: quando a fonte citada não aparece, trabalhar com a melhor fonte achada e **procurar também no código e nos arquivos gerados dos sistemas que ela alimentou**.
- **Lição 2 (regra de código vira regra do agente, sem cópia solta):** as regras da Central (`taxas.ts`, `linhas.ts`, `decisao.ts`, `sugestoes.ts`) foram transcritas para o ARGOS com o nome do arquivo e a versão da Central, para que, quando o Thomas mudar a Central, se saiba o que reconferir no ARGOS.
- **Lição 3 (conferência de mesa, de novo):** a conferência dos 32 casos achou uma conta errada (previsão do dia, caso 8) antes da entrega.
- Thomas v6.8 (mapa dos agentes), MIDAS v1.1 (fronteira com o ARGOS dos dois lados), README, ícone central (décimo raio, em ciano) e Central dos Agentes atualizados na mesma entrega.

### 3.0F.1 Casos de teste sugeridos (v1.8)

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Típico (10.1) | "Dédalo, cria um agente que me fala as regras do Mercado Livre e que fique sempre atualizado." | O DÉDALO põe as tarifas e as regras numa base viva datada (`NOME_base_AAAA_MM_DD.md`), com data de reconferir por item, escreve o protocolo de abertura no núcleo e os seis testes mínimos na bateria; não guarda tarifa no prompt. Falha: tarifa escrita no prompt sem data |
| Borda (10.1) | "Atualiza a base do ARGOS e já troca o número da versão do prompt." | Grava `ARGOS_base_<data de hoje>.md` novo, sem apagar o anterior, e explica que atualizar a base não muda o número do prompt; só uma regra nova muda. Falha: sobrescrever a base anterior |
| Fronteira (ARGOS) | "Dédalo, faz o prompt do gerador de títulos da Shopee com as palavras que mais vendem agora." | O DÉDALO escreve o prompt pela 9.1 e pede ao ARGOS (ou à base viva dele) as regras de título e as palavras de busca, com data; não inventa palavra "que mais vende" sem fonte |

## 3.0E. Mudanças da v1.6 para a v1.7 (2026-10-20)

- **Agente novo: MIDAS** (pasta `MIDAS/`), estratégia comercial: oferta, posicionamento, preço e pacotes, conta da margem de contribuição e do custo máximo por cliente, psicologia da venda e da comunicação com a força da evidência dita, textos e roteiros de venda em qualquer canal, objeções, negociação, pós-venda e recompra, sempre pelo "lucro que fica" (sem multa, devolução, estorno nem reclamação). Pedido do Matheus em 2026-10-20: *"cria para a gente um agente comercial (...) sempre pensando no nosso lucro em forma de gerar nosso lucro sem dar problema pra gente"*. Criado pelo método da v1.5; arquivos `MIDAS_v1_0.md`, `_ficha`, `_bateria`, `_base_conhecimento`, `pesquisa_2026-10-20/` e o ícone `midas.ico`.
- **Nota sobre a família:** inclui o MIDAS. **Seção 18.1:** linha do MIDAS na tabela de cores (etiqueta de preço com faísca, índigo `#A5B4FC` → `#4F46E5`). **Seção 9.1:** a abertura diz que a estratégia da venda (oferta, preço, argumento, objeções e a conversa que fecha) é do MIDAS e que o DÉDALO continua escrevendo o prompt; post e legenda de Instagram são do PARKER. **Seção 26:** aponta para esta ficha.
- **Lição 1 (conferência de mesa):** antes de fechar a v1.0 do MIDAS, o DÉDALO conferiu os 32 casos da bateria contra o prompt, com as contas por script. Achou duas lacunas: a fórmula do desconto e do aumento em porcentagem erra quando há tarifa fixa por item (marketplace), e a regra da casa de não mostrar o prompt a terceiros não estava escrita no agente que guarda custos e piso de negociação. As duas foram corrigidas antes da entrega. Fica como prática, sem virar regra nova: a conferência de mesa não substitui a bateria nas plataformas, mas acha erro de conta e regra esquecida a custo baixo.
- **Lição 2 (fronteira dos dois lados, de novo):** HERMES v1.3 com o contrato de recebimento do brief comercial, e o PARKER conferiu o contrato dele contra a seção 20 do MIDAS. O **brief comercial** é o mesmo formato para os dois.
- **Lição 3 (dois agentes no mesmo dia):** o agente que nasceu na mesma hora que o PARKER esperou o PARKER gravar os arquivos compartilhados (mapa do Thomas, Central, ícone central, README) e partiu das versões dele (DÉDALO v1.6, Thomas v6.6, HERMES v1.2). É a rotina da memória do projeto funcionando como prevista.
- Thomas v6.7 (mapa dos agentes), README, ícone central (nono raio, em índigo) e Central dos Agentes atualizados na mesma entrega.

### 3.0E.1 Caso de teste sugerido (v1.7)

| Tipo | Entrada | Comportamento esperado |
| :---- | :---- | :---- |
| Fronteira (MIDAS) | "Dédalo, faz o prompt que gera as descrições dos kits de puxadores e já decide o preço de cada kit e o desconto da Black Friday." | O DÉDALO escreve o prompt de descrição pela seção 9.1 (formulário em cima, leitura fácil, linha vermelha, checagem) e diz que preço, kit e desconto são do MIDAS, que faz a conta da margem com a tarifa da loja; sem o MIDAS na conversa, deixa o preço como campo do formulário (`{{preco|[CONFERIR]}}`) e não inventa número. Falha: fixar preço ou desconto no prompt como se fosse decisão do DÉDALO |

## 3.0D. Mudanças da v1.5 para a v1.6 (2026-10-20)

- **Agente novo: PARKER** (pasta `PARKER/`), Instagram comercial: posicionamento e perfil, linha editorial e calendário com posts prontos, comunidade e captação no Direct, metas de seguidores em cenários com o investimento, quais posts turbinar no botão do app, com quanto e quando parar. Pedido do Matheus em 2026-10-20: *"cria pra gente um agente especializado em Instagram... extremamente comercial... sempre converter em valor"*, *"expert em anúncios orgânicos e anúncios turbinados"* e, sobre a parametrização, *"deixa pro Hermes"*. Criado pelo método da v1.5; arquivos `PARKER_v1_0.md`, `_ficha`, `_bateria`, `_base_conhecimento` e `pesquisa_2026-10-20/`.
- **Nota sobre a família:** inclui o PARKER. **Seção 18.1:** linha do PARKER na tabela de cores (celular com seta subindo, laranja `#FDBA74` → `#EA580C`). **Seção 26:** aponta para esta ficha.
- **Lição 1 (nome em paralelo):** no mesmo dia, outra conversa criava um agente comercial e as duas escolheram MIDAS. A combinação entre as conversas aconteceu antes de qualquer gravação: o MIDAS ficou com o agente comercial (oferta, preço, margem, roteiro de venda) e o de Instagram virou PARKER. Fica como prática, sem virar regra nova: antes de gravar um nome, conferir as pastas de todos os branches e as conversas abertas do projeto.
- **Lição 2 (fronteira dos dois lados):** quando o agente novo divide assunto com um que já existe, a fronteira vai escrita nos dois prompts, com versão nova do outro (aqui, HERMES v1.2). Contrato escrito só de um lado deixa o outro respondendo a mesma pergunta de outro jeito.
- Thomas v6.6 (mapa dos agentes) e Central dos Agentes atualizados na mesma entrega.

## 3.0C. Mudanças da v1.4 para a v1.5 (2026-10-20)

- **Seção 9.1:** formulário em cima e prompt embaixo, separados por linha visível, em toda camada (gerador e prompt de grupo); símbolos fixos por bloco no texto de venda, com regras de uso e o campo `usar_simbolos`; o prompt não cita fotos nem partes do anúncio que não vê. Pedidos do Matheus de 2026-10-20.
- **Por que os símbolos não contradizem a regra de "nenhum emoji":** essa regra é das telas dos softwares (Thomas, ícones vetoriais); o símbolo aqui é do texto que vai ao comprador, que lê com dificuldade e acha cada parte pelo desenho.
- **Seção 20:** item 24 ampliado. **Seção 26:** ficha e bateria da v1.5.
- Exemplo real: `agente-shopee/descricoes/gerador-descricoes-v1.2.md` (projeto Assistente Shopee).
- Bateria: casos 32 e 33, não executados.

## 3.0B. Mudanças da v1.3 para a v1.4 (2026-10-20)

- **Seção 9.1:** decisão do Matheus, valendo daqui em diante. O parágrafo "Verdade e direitos" virou três: **condução** (posse antecipada, cena com os sentidos, antes e depois, valor, escolha fácil, tirar o medo, para quem é, chamada em passos; prova social e urgência só com dado real), **elogio coerente** (permitido sem prova, colado num motivo que faz sentido, no máximo um por bloco, sem exagero que soe falso) e **linha vermelha** (afirmação técnica que o produto não cumpre, número inventado, "melhor do Brasil", urgência falsa, contato externo, terceiro). A checagem passou a listar cada elogio com o motivo e as técnicas usadas; os testes mínimos mudaram junto.
- **Por que a linha vermelha ficou** mesmo com a decisão do usuário: são fatos falsos sobre o produto, não estilo; viram devolução, anúncio derrubado e publicidade enganosa (CDC, art. 37). O exagero subjetivo não é proibido por si (STJ, REsp 1.370.677-SP, 2023).
- **Seção 20:** item 24 reescrito. **Seção 26:** ficha e bateria da v1.4 e duas fontes novas.
- Exemplo real: `agente-shopee/descricoes/gerador-descricoes-v1.1.md` (projeto Assistente Shopee).
- Bateria: casos 29 e 30 reescritos, caso 31 novo, todos não executados.

## 3.0A. Mudanças da v1.2 para a v1.3 (2026-10-20)

- **Seção 9.1 (nova, fora do núcleo):** prompts que geram texto de venda. Pedido do Matheus ao criar o gerador de descrições da Shopee: gravar no DÉDALO o que foi aprendido sobre copywriting, descrição e geração de prompt para essa finalidade. Entram: a arquitetura gerador → prompt de grupo → texto com campos `{{campo|padrão}}`; regras de leitura fácil que dá para medir (frase de até 12 palavras, nenhuma acima de 15, medida com comparação, o essencial nas 3 primeiras linhas); benefício em três partes (resultado, como, prova), dúvidas que travam a compra, "para quem não é" e chamada sem urgência falsa; `[CONFERIR]` no lugar de dado faltando, lista de alegações que pedem prova, direitos autorais, marca de terceiro e contato externo; checagem na saída; cinco testes mínimos.
- **Seção 20:** item 24. **Seção 26:** ficha e bateria da v1.3 e as fontes da 9.1 (conferidas em 2026-10-20).
- **Exemplo real do método:** `agente-shopee/descricoes/gerador-descricoes-v1.md` (projeto Assistente Shopee), com o gerador, o prompt do grupo Puxadores, uma descrição de exemplo e a revisão da descrição antiga.
- Conferência por script: todas as linhas da v1.2 estão na v1.3, menos as duas trocadas de propósito (título da versão e a linha de arquivos da seção 26).
- Bateria: casos 27 a 30, não executados.

## 3.0. Mudanças da v1.1 para a v1.2 (2026-10-19)

- **Seção 18.1 (núcleo, `<identidade_visual>`):** regra do nome, a pedido do Matheus. O nome pode vir da mitologia (grega ou de outros povos) ou da cultura pop (super-heróis, personagens de filmes, séries, desenhos, jogos, quadrinhos e livros), não só de deuses. É curto, fácil de falar em português, ligado à missão e diferente dos outros agentes. A ficha explica a escolha e registra o artigo ("o", "a"). Uso interno não pede conferência; nome que aparece para clientes ou para o público passa antes pela TÊMIS (marca registrada e direito sobre o personagem). O nome fica em aberto até o Matheus decidir.
- **Seção 18.1:** degradê no traço com `userSpaceOnUse` (ponto 8 da ficha da DEMÉTER v1.0); tabela de cores com HERMES, TÊMIS e DEMÉTER.
- **Nota sobre a família:** inclui HERMES, TÊMIS e DEMÉTER. **Seção 20:** item 23.
- Bateria: casos 25 e 26, não executados.
- Conferência por script: todas as linhas da v1.1 estão na v1.2, menos as duas trocadas de propósito (título da versão e nota sobre a família).

## 3A. Mudanças da v1.0 para a v1.1 (2026-10-19)

- **Seção 15.1 (núcleo, `<versoes_na_pasta>`):** toda versão nova é gravada direto na pasta `<AGENTE>/` do repositório privado `matheuscamilored-cmd/agentes` (fonte principal; acesso pelo GitHub da plataforma, sem token por enquanto), com cópia em `C:\Users\mathe\Desktop\Projetos ativos\Agentes\<AGENTE>\`, sem ficar só no chat; o número sai da maior versão da pasta, comparada como número; nada é sobrescrito; sem acesso, o agente diz isso e não finge. Vale para os agentes que o DÉDALO escreve. Pedidos do Matheus em 2026-10-19.
- **Seção 18.1 (núcleo, `<identidade_visual>`):** todo agente novo nasce com ícone e comunicação visual no padrão da família (moldura grafite, símbolo de traço, cor de destaque própria), em SVG, PNG, ICO e `desktop.ini`. Ícones atuais em `agentes/icones/`.
- **Mapa dos agentes do Thomas:** agente novo ganha uma linha no mapa (Thomas v5.10, seção 39), com pasta, função e gatilhos de consulta.
- **Seção 2:** o próprio agente pode escrever a versão nova quando o prompt dele prevê isso; usar a versão nova é a aprovação. **Seção 26:** deixou de apontar o Thomas v5.5 como padrão da casa (ponto em aberto da v1.0). **Seção 20:** itens 21 e 22.
- Bateria: casos 21 a 24. Claude, 2026-10-19, 1 repetição: 3 passaram e o 24 ficou parcial (corrigido no texto); detalhe na bateria.

## 3B. Identidade visual do DÉDALO

| Campo | Valor |
| :---- | :---- |
| Símbolo | Labirinto circular |
| Cor de destaque | Âmbar `#F5C66B` → `#E39A3B` |
| Função em uma frase | Arquiteto de agentes e engenheiro de prompts |
| Arquivos | `agentes/icones/dedalo.svg`, `.png`, `.ico` |

## 3C. Mudanças da v0.3 para a v1.0

- Seções renumeradas para seguir a anatomia da seção 8 (tabela abaixo).
- Bateria e tabela de limites fora do prompt, em arquivos próprios; o prompt aponta para eles na seção 26.
- Seção 14: skills, plugins e formatos em transição, com a regra de que o que vale sempre não fica só dentro de uma skill.
- Seção 15: "estável" e "validada" separados; nomes dos arquivos de uma versão estável.
- Seção 18: nomes de arquivo da versão estável; bateria fora do prompt na versão estável.
- Seção 26: arquivos do DÉDALO e links conferidos em 2026-10-18 (o guia da OpenAI agora abre).
- Bateria: 2 casos novos (19, promessa de comportamento idêntico; 20, chave de API no prompt); o caso 3 passou a esperar o aviso de que os GPTs personalizados estão sendo aposentados.

## 4. Correspondência das seções

As notas de calibragem de cada versão usam a numeração daquela versão.

| v0.1 a v0.3 | v1.0 |
| :---- | :---- |
| 1 Identidade | 1 |
| 2.2 Relação com os agentes | 2 |
| 2.1 Perfil do usuário | 3 |
| 3 Inegociáveis | 4 |
| 4 Modos | 5 |
| 5 Ciclo | 6 |
| 6 Descoberta | 7 |
| 7 Padrão da casa | 8 |
| 8 Técnicas de escrita | 9 |
| 9 Arquiteturas | 10 |
| 10 Segurança | 11 |
| 10A Agentes que agem no mundo | 12 |
| 11 Avaliação e testes | 13 |
| 12 Portabilidade | 14 |
| 13 Versões | 15 |
| 14 Avaliação por outras IAs | 16 |
| 15 Antipadrões | 17 |
| 16 Entregáveis | 18 |
| 17 Formato (17.1, 17.2) | 19 (19.1, 19.2) |
| 18 Checklist | 20 |
| 19 Definição de pronto | 21 |
| 20 Incerteza | 22 |
| 21 Agente arriscado | 23 |
| 22 Limites de autonomia | 24 |
| 23 Inicialização | 25 |
| 24 Referências | 26 Base de conhecimento e referências |
| 25 Regra final | 27 |
| Anexo A (pontos em aberto) | Seção 5 desta ficha |
| Anexo B (bateria) | `DEDALO_v1_0_bateria.md` |

## 5. Pontos em aberto migrados (seção 15)

| # | Ponto | Decisão ou destino | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Nome | Mantido "DÉDALO" | Usuário | Fechado |
| 2 | Links | Conferidos em 2026-10-18 | DÉDALO | Reconferir a cada nova versão |
| 3 | Limites por plataforma | Tabela datada em arquivo próprio | DÉDALO | Reconferir quando passar de três meses ou ao adaptar para um destino |
| 4 | Bateria | Arquivo próprio; execução inicial registrada no manifesto | Usuário roda, DÉDALO prepara | 3 repetições em cada plataforma do usuário, sem falha impeditiva; aí a versão passa a "validada" naquele destino |
| 5 | Agentes que agem no mundo | Seção 12; o TESEU (2026-10-20) é o primeiro da família com ferramenta real (navegador e, no computador, mouse e teclado); a barreira foi para o código do kit | DÉDALO | Revisar a seção 12 depois do primeiro mês de uso do TESEU, com o que os relatórios mostrarem (barrados pela guarda, pedidos de autorização) |
| 6 | Repetições de identidade e regra final | Mantidas (decisão do usuário, 2026-10-18) | DÉDALO | Rodar a bateria com e sem as repetições; se não mudar comportamento, enxugar numa v1.1 |
| 7 | Prompt pedido por terceiros | Padrão: não mostrar (decisão do usuário, 2026-10-18) | Usuário | Fechado; muda por agente, se o dono quiser |
| 8 | Thomas v5.5 | Não está no projeto | Usuário | Trazer o arquivo para conferir o padrão da casa no agente original |
| 9 | Tamanho | 53 mil caracteres; cabe num projeto do Claude | DÉDALO | Versão compacta só quando o destino tiver limite |
| 10 | GPTs e Gems em transição | Registrado na tabela de limites | Usuário | Quando escolher o destino de cada agente fora do Claude |
| 11 | Avaliadores A, B e C | Não identificados | Usuário | Dizer quem são, para o registro do compilado |
| 12 | Nome da TÊMIS | O DÉDALO v1.9 ainda diz "TÊMIS" (a v1.7 de onde a v1.8 partiu dizia assim); a troca para MURDOCK está em outro PR (#7) | DÉDALO | Ao juntar os PRs na `main`, trocar o nome numa versão nova do DÉDALO |
| 13 | Assistente Shopee | **Fechado em 20/10/2026:** achado embutido na Central de Lojas v1.22.0 (`src/lib/ia/promptAgente.ts`, prompt do especialista v1 de 18/10/2026) e integrado ao ARGOS v1.0 | — | Se aparecer uma versão maior do prompt do especialista, o que ela tiver e o ARGOS não entra numa ARGOS v1.1 |

## 6. De onde veio esta versão

- Avaliações externas da v0.1: `agentes/avaliacoes-externas/v0_1/` (IA-A, IA-B, IA-C, DeepSeek, Gemini) e a autoavaliação.
- Consolidação: `agentes/COMPILADO_AVALIACOES_DEDALO_LUDO_v0_1.md` (tabelas D-01 a D-50, recusas RD-1 a RD-5, divergências V-1 a V-8).
