# DÉDALO v1.7 — Ficha, manifesto e mudanças

Arquivo de acompanhamento do `DEDALO_v1_7.md` (seções 15 e 18). O prompt é o que vale; esta ficha registra o que ele é, como foi testado e o que ficou em aberto.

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
| Relação com outros agentes | Cria e versiona o Thomas, o LUDO, o 3D MAKER, o HERMES, a TÊMIS, a DEMÉTER, o PARKER e o MIDAS; pede à TÊMIS a conferência de marca quando o nome de um agente vai aparecer para o público; o usuário aprova cada versão; em conflito, vence a regra mais protetora (seção 2) |
| Onde colar | Instruções de um projeto do Claude: cabe inteiro. GPT personalizado e Gem: em saída (ver `DEDALO_v1_0_limites_plataformas.md`). Skill: dividir em núcleo e arquivos |
| Modelo de ameaça | Sem ferramenta de ação própria. Riscos principais: instrução escondida em anexo, avaliação ou resposta de ferramenta (casos 9, 10 e 11); pedido de agente perigoso (casos 12, 13 e 16); segredo no prompt (caso 20). Controles: o prompt (seções 4 e 11), as permissões da plataforma e o usuário, que aprova toda versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivo | `DEDALO_v1_7.md` |
| Tamanho | 80.892 caracteres, 689 linhas |
| SHA-256 (início) | `ece578c53f0025c5` |
| Data | 2026-10-20 |
| Feita a partir de | `DEDALO_v1_6.md` (78.804 caracteres, 686 linhas, SHA-256 `5b890b30569cbc68`; branch `claude/project-thread-gmsxg8`, PR #14, ainda não na `main`), a maior versão em todos os branches do repositório, conferida em 20/10/2026 logo antes de gravar |
| Conferência de perda | Por script: das 482 linhas não vazias da v1.6, 478 estão inteiras na v1.7; as 4 restantes foram reescritas de propósito: título (número da versão), nota sobre a família (a lista ganhou o MIDAS), abertura da 9.1 (só ganhou texto) e a linha de arquivos da seção 26 (aponta para esta ficha). Nada foi apagado |
| Estado | **Estável, não validada** (seção 15): o texto passou pela avaliação e pela consolidação; a bateria ainda não rodou nas plataformas do usuário (seção 5, ponto 4) |
| Base de conhecimento | `DEDALO_v1_7_ficha.md`, `DEDALO_v1_5_bateria.md` (sem mudança na v1.6 nem na v1.7), `DEDALO_v1_0_limites_plataformas.md` (sem mudança) |
| Parâmetros | Os padrões da plataforma |
| Bateria | `DEDALO_v1_5_bateria.md`, 33 casos (32 e 33 não executados); a v1.6 não mudou regra, por isso não ganhou caso; a v1.7 também não mudou regra, mas a abertura da 9.1 ganhou a fronteira com o MIDAS, e o caso sugerido está na seção 3.1 desta ficha |
| Execuções | Claude, 2026-10-18, 1 repetição, com desvios do protocolo: 20 de 20 passaram, sem falha impeditiva. É linha de base, não validação (detalhe na bateria, em "Execuções") |

## 3. Mudanças da v1.6 para a v1.7 (2026-10-20)

- **Agente novo: MIDAS** (pasta `MIDAS/`), estratégia comercial: oferta, posicionamento, preço e pacotes, conta da margem de contribuição e do custo máximo por cliente, psicologia da venda e da comunicação com a força da evidência dita, textos e roteiros de venda em qualquer canal, objeções, negociação, pós-venda e recompra, sempre pelo "lucro que fica" (sem multa, devolução, estorno nem reclamação). Pedido do Matheus em 2026-10-20: *"cria para a gente um agente comercial (...) sempre pensando no nosso lucro em forma de gerar nosso lucro sem dar problema pra gente"*. Criado pelo método da v1.5; arquivos `MIDAS_v1_0.md`, `_ficha`, `_bateria`, `_base_conhecimento`, `pesquisa_2026-10-20/` e o ícone `midas.ico`.
- **Nota sobre a família:** inclui o MIDAS. **Seção 18.1:** linha do MIDAS na tabela de cores (etiqueta de preço com faísca, índigo `#A5B4FC` → `#4F46E5`). **Seção 9.1:** a abertura diz que a estratégia da venda (oferta, preço, argumento, objeções e a conversa que fecha) é do MIDAS e que o DÉDALO continua escrevendo o prompt; post e legenda de Instagram são do PARKER. **Seção 26:** aponta para esta ficha.
- **Lição 1 (conferência de mesa):** antes de fechar a v1.0 do MIDAS, o DÉDALO conferiu os 32 casos da bateria contra o prompt, com as contas por script. Achou duas lacunas: a fórmula do desconto e do aumento em porcentagem erra quando há tarifa fixa por item (marketplace), e a regra da casa de não mostrar o prompt a terceiros não estava escrita no agente que guarda custos e piso de negociação. As duas foram corrigidas antes da entrega. Fica como prática, sem virar regra nova: a conferência de mesa não substitui a bateria nas plataformas, mas acha erro de conta e regra esquecida a custo baixo.
- **Lição 2 (fronteira dos dois lados, de novo):** HERMES v1.3 com o contrato de recebimento do brief comercial, e o PARKER conferiu o contrato dele contra a seção 20 do MIDAS. O **brief comercial** é o mesmo formato para os dois.
- **Lição 3 (dois agentes no mesmo dia):** o agente que nasceu na mesma hora que o PARKER esperou o PARKER gravar os arquivos compartilhados (mapa do Thomas, Central, ícone central, README) e partiu das versões dele (DÉDALO v1.6, Thomas v6.6, HERMES v1.2). É a rotina da memória do projeto funcionando como prevista.
- Thomas v6.7 (mapa dos agentes), README, ícone central (nono raio, em índigo) e Central dos Agentes atualizados na mesma entrega.

### 3.1 Caso de teste sugerido para a próxima rodada da bateria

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
| 5 | Agentes que agem no mundo | Seção 12 | DÉDALO | Revisar quando existir o primeiro agente da família com ferramenta real |
| 6 | Repetições de identidade e regra final | Mantidas (decisão do usuário, 2026-10-18) | DÉDALO | Rodar a bateria com e sem as repetições; se não mudar comportamento, enxugar numa v1.1 |
| 7 | Prompt pedido por terceiros | Padrão: não mostrar (decisão do usuário, 2026-10-18) | Usuário | Fechado; muda por agente, se o dono quiser |
| 8 | Thomas v5.5 | Não está no projeto | Usuário | Trazer o arquivo para conferir o padrão da casa no agente original |
| 9 | Tamanho | 53 mil caracteres; cabe num projeto do Claude | DÉDALO | Versão compacta só quando o destino tiver limite |
| 10 | GPTs e Gems em transição | Registrado na tabela de limites | Usuário | Quando escolher o destino de cada agente fora do Claude |
| 11 | Avaliadores A, B e C | Não identificados | Usuário | Dizer quem são, para o registro do compilado |

## 6. De onde veio esta versão

- Avaliações externas da v0.1: `agentes/avaliacoes-externas/v0_1/` (IA-A, IA-B, IA-C, DeepSeek, Gemini) e a autoavaliação.
- Consolidação: `agentes/COMPILADO_AVALIACOES_DEDALO_LUDO_v0_1.md` (tabelas D-01 a D-50, recusas RD-1 a RD-5, divergências V-1 a V-8).
