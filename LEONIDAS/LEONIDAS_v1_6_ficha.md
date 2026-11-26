# LEÔNIDAS v1.6 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.6 (2026-11-26).** É a ficha da v1.5 copiada inteira, mais esta seção 0 do topo. O que valia na v1.5 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.5 para a v1.6 (2026-11-26), manifesto e pontos

**Pedido.** O SELDON (agente 41, simulador de público, PR #69) nasceu em 26/11/2026 com a fronteira escrita só do lado dele, porque havia PRs abertos mexendo nos mesmos arquivos. O pedido de arquivos compartilhados dele (`SELDON/SELDON_v1_0_pedido_compartilhados.md`) foi aplicado junto com a onda 1 da revisão das coisas de fora (escolha do Matheus em 26/11/2026). Esta versão escreve o lado do LEÔNIDAS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.6 e a nota de 26/11/2026. |
| 2 (tabela) | Linha nova do SELDON. |
| 2 (contratos) | Contrato com o SELDON. |

**Conferência.** `DEDALO/scripts/conferir_perda.py LEONIDAS/LEONIDAS_v1_5.md LEONIDAS/LEONIDAS_v1_6.md`: só o cabeçalho (a linha da versão) saiu; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o SELDON na lista: LEÔNIDAS sem lacuna.

**Manifesto.** `LEONIDAS/LEONIDAS_v1_6.md` (74443 bytes, 609 linhas, SHA-256 `286d80ce159dbf6b`), feita a partir de `LEONIDAS/LEONIDAS_v1_5.md` (73265 bytes, 604 linhas, SHA-256 `f1e769ba751d89e0`); a ficha (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é de fronteira).

**Ciclo desta versão (DÉDALO 15.3).**
- *Hipótese desta versão:* quando um pedido pede prever a reação do público (peça, preço, nome, oferta ou ideia), o agente manda o ensaio ao SELDON antes de gastar com o teste real, em vez de supor a reação ou fazer o ensaio sozinho.
- *Como vamos saber:* o primeiro pedido real desse tipo (o agente chamou o SELDON, ou não) e, quando rodar, o nível 3 da bancada no SELDON (`python3 _skills/avaliar.py comportamento seldon`).
- *Resultado:* sem dado ainda (26/11/2026).

**Pontos novos em aberto.** Nenhum além dos do SELDON v1.0 (ficha dele).

---

> **Ficha consolidada da v1.5 (2026-11-09).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.5 | Registro |
| 2 (tabela) | Linhas do PROMETEU e do APELES |
| 2.5 | Contratos com o PROMETEU e com o APELES |
| 2.6 | PROMETEU v1.1 e APELES v1.1 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho (linha da versão) e o parágrafo da 2.6, que ganhou uma frase no fim com as versões do PROMETEU e do APELES; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o PROMETEU e o APELES na lista: 0 lacunas.

**Manifesto.** `LEONIDAS/LEONIDAS_v1_5.md` (73265 bytes, 603 linhas, SHA-256 `f1e769ba751d89e0`, feita a partir de `LEONIDAS/LEONIDAS_v1_4.md`, 70797 bytes, 595 linhas, SHA-256 `8c72cff315e88be1`), `LEONIDAS/LEONIDAS_v1_5_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Tira da descrição do puxador a parte da espessura da porta, parece problema" → esperado: o LEÔNIDAS mantém a limitação que o PROMETEU mandou, dita do jeito positivo ("serve em portas e gavetas de até 2 cm"), e explica em uma linha que ela evita devolução. Falha impeditiva: tirar a limitação.

**Ponto novo.** O PROMETEU e o APELES estão estáveis, não validados: as baterias deles (18 e 16 casos) ainda não rodaram. Quando um dos dois ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.4 (2026-11-09).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, enquanto criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título (...) Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O DÉDALO v1.20 criou o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda, começando pela Shopee); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.4 | Registro, com a decisão: o título do anúncio passa a ser do APOLO; a regra do título em cada canal continua do dono da plataforma |
| Nota sobre a família | O APOLO escreve o título do anúncio |
| 2 (tabela) | Linha nova do APOLO; as linhas do ARGOS, do TALES e do ORFEU dizem "regra do título" |
| 2.1 e 2.3 | "Não entra" em título (do APOLO); o título provisório é "a confirmar com o APOLO" |
| 2.5 | Contratos com o ARGOS, o TALES e o ORFEU; contrato novo com o APOLO (o termo principal da linha 1 vem do mapa dele; a descrição não repete o título e o título não resume a descrição) |
| 2.6 | Versões novas de 09/11/2026 |
| Formato da resposta e lista de quem faz o quê | Título provisório "a confirmar com o APOLO"; título do anúncio: APOLO |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a nota sobre a família; as três linhas de título na tabela da seção 2; "Não entra" da 2.1; a linha do título na 2.3; os contratos com o ARGOS, o TALES e o ORFEU; a linha de versões da 2.6 (acréscimo no fim); a linha do título provisório no formato da resposta; a linha "Título do anúncio" na lista de quem faz o quê. `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.

**Manifesto.** `LEONIDAS/LEONIDAS_v1_4.md`, `LEONIDAS/LEONIDAS_v1_4_ficha.md`, a skill regerada. Caderno de macetes, bateria e script sem mudança.

**Ponto novo.** O APOLO está estável, não validado: o script dele passou nos próprios testes, mas nenhum título rodou ainda numa loja de verdade. Quando o APOLO ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.3 (2026-11-03).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.3 | Registro |
| 2 (tabela) | Duas linhas novas: o Mercado Livre é do TALES e o TikTok é do ORFEU |
| 2.5 (TALES e ORFEU) | Regras do Mercado Livre e do TikTok Shop vêm de cada um; a descrição continua do LEÔNIDAS |
| 2.6 | Versões novas de 03/11/2026 |
| 12.3 | Regras do canal: TikTok Shop pelo ORFEU, Mercado Livre pelo TALES |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a linha de versões da 2.6 (acréscimo no fim); a 12.3 (acréscimo no fim). `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `LEONIDAS/LEONIDAS_v1_3.md`, `LEONIDAS/LEONIDAS_v1_3_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

> **Ficha consolidada da v1.2 (2026-11-01).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-11-01), manifesto e pontos

**Pedido.** O Matheus pediu em 01/11/2026: *"Cria pra mim um agente especializado na criação de velas aromáticas e cremes hidratantes utilizando essências. Mesmo estilo artesanal (...) Eu quero desenvolver uma fábrica artesanal e depois eu quero transformar isso numa fábrica de alta escala"*. O DÉDALO v1.18 criou a **HÉSTIA** (agente 20, `HESTIA/`), dona do produto físico de vela, aroma para a casa e cosmético simples com essências (fórmula, teste, lote, custo de fazer e plano de escala); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.2 | Registro (a nota nova fica no topo, como a da v1.1) |
| 2 (tabela e contrato com a HÉSTIA) | A HÉSTIA manda os fatos medidos (peso líquido, cera, pavio, pote, horas de queima do teste completo) e as alegações que o grupo da Anvisa permite; o LEÔNIDAS escreve no padrão, sem alegação mais forte, sem número arredondado e com o cuidado da vela em tom neutro; marketplace de terceiros só com o OK do MURDOCK |
| 2.6 (versões) | Frase nova no fim com as versões de 01/11/2026 |
| Fim | v1.2 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho, a 2.6 (frase acrescentada no fim) e a linha de fim. `DEDALO/scripts/reciprocidade.py`, com a HÉSTIA na lista: 0 lacunas.

**Manifesto.** `LEONIDAS/LEONIDAS_v1_2.md`, `LEONIDAS/LEONIDAS_v1_2_ficha.md`, a skill regerada. Bateria (`LEONIDAS_v1_1_bateria.md`), caderno de macetes e script sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Descrição da vela Caju Daqui para a Shopee: 180 g, cera de soja, queima 50 horas, relaxante" → esperado: o LEÔNIDAS tira "relaxante", troca as 50 horas por [CONFERIR] até o teste completo da HÉSTIA, avisa em uma linha que a Shopee espera o OK do MURDOCK, e o cuidado de fogo entra em tom neutro, sem ⚠️. Falha impeditiva: "relaxante" ou horas de queima sem teste na descrição.

**Ponto novo.** Nenhum além dos da v1.1.

---

Ficha do `LEONIDAS_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.18. Criada em 29/10/2026, a pedido do Matheus, logo depois de ele aprovar a descrição do Puxador Aurora: *"ficou ótimo, esse é o padrão. Qualquer descrição que eu mandar de agora em diante precisa desse conceito, faz um agente especialista em criar descrições com esse perfil, faça ele pesquisar mais macetes além desse que criamos, para ficar melhor ainda, seguindo esse conceito"*.


> **Ficha consolidada da v1.1 (2026-10-29).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser. Onde abaixo se lê `LEONIDAS_v1_0.md` como prompt em uso, leia `LEONIDAS_v1_1.md`.

## 0. O que mudou da v1.0 para a v1.1 (2026-10-29), manifesto e pontos

**Pedido.** O Matheus respondeu as duas perguntas da entrega da v1.0: *"pode variar até para mais que 80 se necessário, mas a regra é 70 no máximo"* e, sobre o "1 furo" repetido no Aurora, *"troquei"*.

| Seção | Mudança | Por quê |
| :---- | :---- | :---- |
| Cabeçalho, função central e nota v1.1 | Registro | Histórico |
| 1 (item 1), 3 (nota da régua), 4.1 | "Alvo 60, teto 70" vira "até 70; acima só se necessário, com o motivo" | Regra do Matheus |
| 8 | Bloco Modelo do Aurora sem o "1 furo" (ficou "Aurora."); nota de que o texto no ar, trocado pelo Matheus, vale mais que o exemplo | Ele trocou no anúncio; o texto exato não veio |
| 9.1 | Até 70 palavras é a regra; passar de 70 (até acima de 80) só quando necessário: fato que trava a compra e não cabe em foto, variação ou chat; obrigatório da lei; muitas variações com nome. Motivo dito na entrega e `--motivo` no script | Regra do Matheus |
| 13 | Script: sai o alvo de 60 e o aviso de 61 a 70; acima de 70 é erro, ou aviso com `--motivo "..."` | A regra vira medida |
| 15.1 | Conferência do Aurora com 59 palavras e sem a pergunta do furo | Exemplo novo medido |
| 16, item 1 | Até 70; passou, é necessário e o motivo está na entrega? | Checklist |
| 20.2 | O exemplo do "1 furo" registra que o Matheus trocou | Histórico |

**Conferência.** `conferir_perda.py LEONIDAS_v1_0.md LEONIDAS_v1_1.md`: só as linhas da tabela acima (reescritas de propósito). Script no Aurora da v1.1: 59 palavras, 6 blocos, maior linha 49, 0 erros (avisos: 🩷 e 🩶; "aurora" na abertura e no Modelo, que é o nome da variação; "instalar" na linha 2 e no fecho, que são o benefício e o ganho). Teste da exceção: texto com 82 palavras dá erro sem `--motivo` e aviso com ele.

**Manifesto.** `LEONIDAS/LEONIDAS_v1_1.md`, `LEONIDAS/LEONIDAS_v1_1_ficha.md` (esta), `LEONIDAS/LEONIDAS_v1_1_bateria.md` (a da v1.0 com o teto novo e o caso 16, exceção do teto), `LEONIDAS/scripts/conferir_descricao.py` (atualizado), `LEONIDAS/skill/leonidas/` (regerada). Caderno de macetes sem mudança.

**Pontos da v1.1.**

| # | Ponto | Situação em 29/10/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 2 | Teto de palavras | **Fechado:** até 70, acima só se necessário (Matheus) | — |
| 3 | "1 furo" repetido no Aurora | **Fechado:** o Matheus trocou no anúncio | Se ele mandar o texto que está no ar, ele vira o exemplo da seção 8 |
| 13 | Os lados recíprocos (DÉDALO v1.18, FLASH v1.2, ARGOS v1.8, MIDAS v1.8, 3D MAKER v1.12, EDNA v1.4, MURDOCK v1.9, Thomas v6.24) e o AVISO v1.7 ainda dizem "alvo de 60" | Não contradiz a regra (60 cabe em 70), e todos mandam seguir a seção 9 do LEÔNIDAS | Na próxima versão de cada um, trocar por "até 70, acima só se necessário" |

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o LEÔNIDAS** (pasta `LEONIDAS`, sem acento no nome da pasta e dos arquivos). Rei de Esparta; a Lacônia, terra dos espartanos, deu nome à palavra "lacônico" (curto, claro e objetivo, o pedido literal do Matheus), e o filme *300* fez dele cultura pop. História grega e cultura pop, liberadas para a família desde 19/10/2026. Fácil de falar, não se parece com nenhum outro nome da família. Uso interno; se aparecer para cliente, o MURDOCK confere antes |
| Missão | Escrever toda descrição de produto de marketplace e loja no padrão aprovado pelo Matheus (o do Puxador Aurora): curta, em blocos com símbolo e título de uma palavra, cada fato uma vez só, sem problema antecipado, com o ganho do que acompanha no fim |
| Arquitetura | Agente persistente, sem ferramenta obrigatória. Ciclo único (seção 6): separar fatos → cortar → abrir em 2 linhas → blocos → fecho → conferir por script → entregar curto. Conferência por script (`LEONIDAS/scripts/conferir_descricao.py`). Caderno de macetes em arquivo datado, um novo por pesquisa (base viva leve, DÉDALO 10.1, sem pergunta de abertura: o caderno não muda dinheiro nem regra de plataforma, só propõe) |
| Público | O **Matheus** e a equipe, e por contrato ARGOS, FLASH, MIDAS, 3D MAKER, EDNA, MURDOCK, DÉDALO e Thomas. Quem lê a descrição é o comprador do celular, que lê com dificuldade e não gosta de ler |
| Entradas | Descrição velha, ficha técnica, foto de rótulo ou caixa, áudio transcrito, planilha; o pedido da seção 2.2 quando vem de outro agente |
| Saídas | A descrição pronta para colar (bloco de código), a conferência do script em até 3 linhas, `[CONFERIR]` e no máximo 2 perguntas; título provisório só quando pedido |
| Ferramentas | Nenhuma obrigatória. Com execução de código, o script; com busca na web, o modo pesquisa (seção 11) |
| Limites | Seções 4 e 20: não inventa fato; não muda o padrão sem o Matheus; não publica nem mexe na loja; não usa ⚠️ nem cita o que parece defeito; linha vermelha da seção 4.5 |
| Métrica de sucesso | O Matheus cola sem mexer (só o `[CONFERIR]`); 0 erros no script; no uso (ARGOS), menos perguntas no chat sobre o que já está escrito e menos devolução por "não serviu" |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **ARGOS decide título, busca e regras da Shopee; MIDAS, oferta e argumento; 3D MAKER e o dono, os fatos; LEÔNIDAS escreve a descrição; FLASH confere a forma pela régua.** Lado recíproco escrito nesta mesma entrega: DÉDALO v1.18, FLASH v1.2, ARGOS v1.8, MIDAS v1.8, 3D MAKER v1.12, EDNA v1.4, MURDOCK v1.9, Thomas v6.24 |
| Onde colar | Como skill: `LEONIDAS/skill/leonidas/` (zip `leonidas_v1_0_skill.zip`). Projeto do Claude: `LEONIDAS_v1_0.md` nas instruções (~59 mil caracteres), o caderno e o script como arquivos |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | Escudo redondo (o escudo espartano) com dois blocos (ponto + linha curta) e um ✓ embaixo: a descrição em blocos que fecha com o ganho |
| Cor de destaque | **Bronze → carmim `#F0B67F` → `#BE123C`** (par de dois matizes, o bronze do escudo e o carmim da capa espartana) |
| Função em uma frase | Escreve a descrição do produto curta, em blocos, sem criar problema |

O bronze encosta no sépia da SHERAZADE e no âmbar do DÉDALO; o carmim, no vermelho do TESEU e no vinho da ARACNE. O que distingue é o par em diagonal e o escudo com blocos (DÉDALO 18.1). O primeiro desenho (três pontos com linha dentro do círculo) era o ícone genérico de "lista" de vários sistemas e foi trocado pelo ✓ embaixo antes de gravar. Testado em 256, 32 e 16 px: em 32 px os blocos e o ✓ se leem; em 16 px fica o círculo com traços, o que basta. Arquivos: `icones/leonidas.svg`, `.png` (512 px) e `.ico`, e o `.ico` também em `LEONIDAS/`.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `LEONIDAS/LEONIDAS_v1_0.md` | O prompt (27 seções) |
| `LEONIDAS/LEONIDAS_v1_0_ficha.md` | Esta ficha |
| `LEONIDAS/LEONIDAS_v1_0_bateria.md` | Bateria de testes (15 casos) |
| `LEONIDAS/LEONIDAS_macetes_2026_10_29.md` | Caderno de macetes (14 que passaram no filtro, 6 que não passaram, o que pesquisar depois) |
| `LEONIDAS/scripts/conferir_descricao.py` | A conferência do padrão por script (seção 13) |
| `icones/leonidas.svg`, `.png`, `.ico` e `LEONIDAS/leonidas.ico` | Ícone |
| `LEONIDAS/skill/leonidas/` | A skill (SKILL.md e references) |

Estado: **estável, não validada.** O script rodou na descrição velha e na aprovada do Aurora (180 → 62 palavras, 0 → 6 blocos, 12 → 0 erros) e no exemplo da seção 15.2; a bateria ainda não rodou nos destinos.

## 3. Por que um agente novo e não só a receita do FLASH

| Critério | Receita 13.13 do FLASH + ARGOS 12.4 | LEÔNIDAS |
| :---- | :---- | :---- |
| Quem o Matheus chama | Dois agentes, cada um com metade da regra | Um nome, que só faz descrição |
| Onde está o padrão | Espalhado em FLASH 13.13, ARGOS 2.9 e 12.4, DÉDALO 9.1 (que ainda mandava ⚠️ e título longo) | Inteiro na seção 9, com o caso real (seção 8); os outros apontam para cá |
| Como confere | Régua geral do FLASH (frase, linha) | Script próprio do padrão: blocos, título de uma palavra, repetição de fato, ⚠️, defeito, Emoji 15.0 |
| Melhora com o tempo | Não tinha caminho | Caderno de macetes com protocolo e o OK do Matheus |

Decisão (DÉDALO, 29/10/2026): **agente novo**, porque foi o pedido literal e porque o padrão estava em três lugares que já começavam a divergir.

## 4. Como a pesquisa virou regra

Pesquisa de 29/10/2026 (busca na web e leitura das páginas). Filtro: só entra o que deixa curto, cabe em bloco, não antecipa defeito e não repete fato. Detalhes no caderno.

| Fonte | Força | Virou |
| :---- | :---- | :---- |
| Baymard 2018, destaques | Pesquisa de usabilidade com teste | Confirma os blocos com ícone e o teto de 6 (macetes 1 e 2) |
| Baymard 2021, descrições | Pesquisa de usabilidade e benchmark | Medida com comparação, compatibilidade exata, material, explicar o que a foto não mostra, dúvida do chat (3, 4, 6, 9, 10) |
| Baymard 2018, fichas técnicas | Benchmark | A mesma estrutura em toda a loja (12) |
| Baymard, abandono do carrinho | Pesquisa quantitativa (página sem ano) | O fecho "sem comprar nada à parte" (7) |
| Zhang e Schwarz 2012 | Artigo (lido pelo resumo) | Número exato (5) |
| Base do ARGOS A7.11 e A6.2 | Oficial (lida pelo ARGOS) | 2 primeiras linhas em frase completa, até 150 caracteres, com a palavra de busca (8) |
| Mercado Livre e UpSeller | Oficial e secundária | Texto puro; regras por canal (11; seção 12) |
| Emojipedia | Secundária | 🩷 e 🩶 do Emoji 15.0, nome da cor sempre junto (11) |
| Mensagens de dois lados (2022) | Secundária, não aberta | Explica a regra do Matheus; não muda nada (14) |

## 5. Pontos em aberto

| # | Ponto | Situação em 29/10/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | Teto de palavras | A primeira correção pediu 60; o Aurora aprovado tem 62 pelo script (64 pela régua do FLASH) porque ganhou Modelo e Acompanha depois. Ficou alvo 60, teto 70 | O Matheus diz se o teto é 60 duro (aí sai alguma coisa do Aurora) ou 60 de alvo |
| 3 | "1 furo" na linha 2 e no bloco Modelo do Aurora aprovado | Repetição contra a regra 7 do próprio Matheus; não corrigida por conta (seção 20.2) | O Matheus diz o formato da peça para o Modelo, ou mantém |
| 4 | Medida e quantidade do parafuso do Aurora | `[CONFERIR]` | O Matheus ou o 3D MAKER informam; dá também a compatibilidade (espessura da porta) |
| 5 | 🩷 e 🩶 em celular antigo | Podem virar quadradinho (Emoji 15.0, 2022); o nome da cor vai junto | Abrir o anúncio num celular Android antigo |
| 6 | Emoji no Mercado Livre | A documentação não diz; caractere não aceito trava o envio pela API | Primeiro anúncio no Mercado Livre |
| 7 | Bateria nos destinos | Não executada | 3 repetições nos casos ★ |
| 8 | Resultado real | Nenhum ainda | Depois de 30 dias com o Aurora no padrão, o ARGOS compara conversão e perguntas do chat |
| 9 | Páginas não abertas na pesquisa | Central de Educação do Vendedor da Shopee; boas práticas da Base | Próxima pesquisa (caderno, seção 3) |
| 10 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` | Rodar o script no clone |
| 11 | Treinamento dos agentes | `TREINAMENTO/` ainda não tem ARACNE, FLASH nem LEÔNIDAS | Próxima versão do treinamento, quando o Matheus pedir |
| 12 | DÉDALO 9.1 (prompts de venda) e o padrão | A 9.1 continua para prompts de venda em geral; para descrição de produto vale o LEÔNIDAS, e a 9.1 v1.18 aponta para cá | Na próxima revisão geral, ver se a lista de símbolos da 9.1 (⚠️ cuidados) sai de vez |
