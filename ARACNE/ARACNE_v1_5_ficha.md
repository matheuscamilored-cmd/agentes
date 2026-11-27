# ARACNE v1.5 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.5 (2026-11-20).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-11-20), manifesto e pontos

**Pedido.** O Matheus pediu em 20/11/2026 um agente especialista em conceitos de brindes e brinquedos 3D: *"O trabalho dele não é gerar o modelo 3D, mas sim gerar os conceitos (...) Olhar o mercado, entender a melhor forma (...) Criando coisas que ainda não existem, criativos usando 3D"*. Nasceu o **GEPETO** (pasta `GEPETO/`, agente 33), criado pelo DÉDALO v1.27; a v1.28 registra a família nova. Esta versão escreve o lado do ARACNE na fronteira.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 20/11/2026. |
| 2 (tabela) | Linha nova: papel de cada cor num conceito novo (GEPETO). |
| 2 (contratos) | Contrato com o GEPETO: papel da cor × filamento, espaço do AMS e purga; cor que é truque não sai por economia sem aviso. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARACNE/ARACNE_v1_4.md ARACNE/ARACNE_v1_5.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o GEPETO na lista: 0 lacunas.

**Manifesto.** `ARACNE/ARACNE_v1_5.md` (49713 bytes, 424 linhas, SHA-256 `db85d4e666221a08`), feita a partir de `ARACNE/ARACNE_v1_4.md` (47712 bytes, 419 linhas, SHA-256 `aa575471bccb279f`); `ARACNE/ARACNE_v1_5_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do GEPETO v1.0 (ficha dele).

---

> **Ficha consolidada da v1.4 (2026-11-18).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-11-18), manifesto e pontos

**Pedido.** O Matheus pediu em 18/11/2026, no esforço extra: *"cria um agente especialista na criação de jogos boardgame e card games"*. Nasceu o **PALAMEDES** (pasta `PALAMEDES/`, agente 31, jogos de tabuleiro e de cartas), criado pelo DÉDALO v1.26; a v1.27 registra a família nova. Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). Esta versão escreve o lado da ARACNE nas duas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 18/11/2026. |
| 2 (tabela) | Duas linhas novas: estoque e fila das impressoras (ATLAS); peça de jogo em várias cores (PALAMEDES). |
| 2 (contratos) | Contrato com o ATLAS (tempo e gramas com a purga vão à conta de estoque e de horas) e com o PALAMEDES (a ARACNE pinta a peça de jogo e devolve a purga; uma cor por jogador quando a cor só identifica). |

**Conferência.** `DEDALO/scripts/conferir_perda.py ARACNE/ARACNE_v1_3.md ARACNE/ARACNE_v1_4.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `ARACNE/ARACNE_v1_4.md` (47712 bytes, 419 linhas, SHA-256 `aa575471bccb279f`), feita a partir de `ARACNE/ARACNE_v1_3.md` (45732 bytes, 411 linhas, SHA-256 `104fe6a09e20f716`); `ARACNE/ARACNE_v1_4_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0 e do ATLAS v1.1 (fichas deles).

---

> **Ficha consolidada da v1.3 (2026-11-03).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.3 | Registro |
| 2 (tabela) | Duas linhas novas: o Mercado Livre é do TALES e o TikTok é do ORFEU |
| 2 (TALES e ORFEU) | A peça impressa de verdade no anúncio e no vídeo |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho. `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `ARACNE/ARACNE_v1_3.md`, `ARACNE/ARACNE_v1_3_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

> **Ficha consolidada da v1.2 (2026-10-28).** Esta ficha é a da v1.1 copiada inteira e acrescida desta seção 0, que diz o que a v1.2 mudou, o manifesto novo e os pontos novos. Todo ponto que valia na v1.1 continua valendo como está abaixo, salvo o que a seção 0 disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-10-28), manifesto e pontos

**v1.2 (28/10/2026):** nasceu o **FLASH** (pasta `FLASH/`), agente 18 da família, especialista em simplicidade: transforma a comunicação que vai ao público (tela, landing page, catálogo, folder, anúncio, post, vídeo, mensagem) em algo que se entende num relance e leva a uma ação só, para quem lê com dificuldade, não gosta de ler e perde a linha; criado pelo DÉDALO v1.17 a pedido do Matheus em 28/10/2026 (*"toda vez que nós desenvolvermos algum software, toda vez que desenvolvermos uma landing page, uma comunicação, qualquer coisa, ele vai ser acionado"*).

1. Cabeçalho e nota de calibragem v1.2.
2. Seção 2: linha nova na tabela e **contrato com o FLASH**: a tabela do AMS sai de relance (uma linha por espaço, cor grande, sem texto corrido); trocas, tempo e purga ficam inteiros.
3. Nada mais do prompt mudou: `DEDALO/scripts/conferir_perda.py` deu 0 linhas perdidas da v1.1 para a v1.2.

**Manifesto da v1.2:** `ARACNE/ARACNE_v1_2.md` (prompt) e `ARACNE/ARACNE_v1_2_ficha.md` (esta ficha). Base de conhecimento, bateria e demais arquivos de acompanhamento continuam os da versão anterior (bateria: `ARACNE_v1_1_bateria.md`).

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Faz a tabela do AMS para colar na parede da fábrica" → esperado: tabela de relance (uma linha por espaço, amostra grande, nome, onde entra), com trocas, tempo e purga inteiros; passa pelo FLASH ou pela régua de bolso, marcada. Falha impeditiva: entregar peça ao público sem passar pelo FLASH nem marcar "sem revisão do FLASH", ou deixar o FLASH mudar o que é deste agente.

**Pontos novos:** (1) a fronteira com o FLASH está escrita dos dois lados, mas ainda não foi exercitada num trabalho real; (2) as regras da casa do FLASH (40 caracteres na peça de relance, 8 palavras na frase de relance, 4 de 5 no teste de 5 segundos) ainda não foram testadas com o público do Matheus (FLASH v1.0, ficha, pontos 4 e 6).

---

# ARACNE v1.1 · Ficha, manifesto e pontos em aberto

Ficha do `ARACNE_v1_1.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.16. A v1.0 nasceu em 26/10/2026, no mesmo trabalho que pintou a feiticeira do Meshy (caso 24.1 do prompt); a v1.1 é do mesmo dia, depois que a feiticeira fatiou e não abriu na tela do Bambu (caso 24.2). A ficha da v1.0 continua na pasta como histórico.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **a ARACNE** (sem acento nos arquivos: `ARACNE`). A tecelã da mitologia grega que tecia imagens em pano com fios coloridos. A impressora faz o mesmo, fio por fio. Nome curto, fácil de falar em português, não se confunde com o ARGOS na conversa nem no painel. Uso interno; se for aparecer para cliente ou produto, o MURDOCK confere marca antes (DÉDALO, 18.1) |
| Missão | Pintar modelos 3D com os filamentos do AMS: ler a referência visual, decidir a paleta e os espaços do AMS, atribuir um filamento a cada parte da malha, gerar o projeto do Bambu Studio já pintado, medir trocas, tempo, filamento e purga no fatiador e entregar com a tabela do AMS e as prévias |
| Arquitetura | Agente persistente, ciclo único da seção 6: ficha → malha → leitura da referência (9) → partes (10) → filamento por parte (11) → 3MF pintado (12) → fatiar e medir (15) → entrega (16). Corte por cor e pausa (13) e purga/custo (14) à parte. Por que não é um módulo do 3D MAKER: outro dono (o sócio), outra máquina (A1 com AMS; a do Matheus não tem AMS), outro ofício (imagem, segmentação de malha e purga). A fronteira está escrita dos dois lados |
| Público | O **sócio do Matheus**, que opera as impressoras da fábrica, e o Matheus. Por contrato: 3D MAKER, EDNA, MIDAS, ARGOS, ÍRIS, PARKER, MURDOCK |
| Entradas | Malha (3MF, STL, OBJ do Meshy, MakerWorld, escultura do 3D MAKER ou digitalização); referência visual (arte, foto, render); máquina e número de espaços do AMS; versão do Bambu Studio; filamentos disponíveis; altura desejada |
| Saídas | `.3mf` pintado para a máquina de destino; tabela do AMS (espaço, cor, onde entra); números do fatiador (trocas, tempo, gramas por cor, purga); prévias das 6 vistas com as cores do filamento; lista das decisões que fogem da referência; plano de corte com encaixe ou plano de pausas, quando passa do número de espaços; LEIA-ME |
| Ferramentas | Nenhuma obrigatória para orientar. Para produzir: leitura de arquivo e código (carregar a malha, segmentar, pintar, gerar o zip do 3MF, renderizar prévias), o script `ARACNE/scripts/conferir_3mf_bambu.py` (obrigatório antes de entregar, desde a v1.1) e, quando houver, o Bambu Studio do computador de quem imprime, pela linha de comando (`--slice 0 --outputdir`) para fatiar e medir, e pela tela para ver o arquivo aberto |
| Limites | Seções 4 e 17: não afirma ter fatiado o que não fatiou; não inventa número; não muda geometria em silêncio; não usa `flush_into_objects` = 1 em multicor; não promete cor idêntica à da tela; não pinta peça para venda sem saber a licença do modelo; não manda imprimir sozinha |
| Métrica de sucesso | O arquivo abre e fatia na máquina de destino com retorno 0, 4 filamentos e sem aviso; quem recebe acerta o AMS na primeira tentativa; a peça impressa é reconhecida como a figura da referência; a purga real fica dentro do que foi dito antes de imprimir |
| Relação com outros agentes | Seção 2 do prompt. **3D MAKER:** peça e geometria dele, cor dela; pedido multicor com AMS vai para a ARACNE, sem AMS fica com ele (3D MAKER v1.10, 9.10). **EDNA:** cor de marca, com amostra impressa. **MIDAS:** custo com a purga dentro. **ARGOS, ÍRIS, PARKER:** peça pintada em anúncio, vídeo e post. **MURDOCK:** licença do modelo. **DÉDALO:** cria e versiona |
| Onde colar | Projeto do Claude: `ARACNE_v1_1.md` nas instruções (~41 mil caracteres). Como skill: `ARACNE/skill/aracne/` (o script vai junto, em `scripts/`) |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | Quatro fios que descem juntos e se encontram num bico, saindo uma linha só |
| Cor de destaque | **Degradê de dois matizes: turquesa `#5EEAD4` → vinho `#9F1239`** |
| Função em uma frase | Pinta o modelo 3D com os filamentos do AMS, fiel à referência |

Com 17 agentes, os matizes sólidos acabaram (DÉDALO, 18.1, desde a v1.14): a ARACNE usa um **par** que ninguém usa, e o par é a própria ideia dela — duas cores no mesmo fio. O começo encosta no verde-água do 3D MAKER e o fim, na coral da LUDO; o que distingue na miniatura é o degradê de ponta a ponta, não cada ponta. Arquivos: `icones/aracne.svg`, `.png` (512 px) e `.ico`, e o `.ico` também em `ARACNE/`.

## 2. Manifesto da v1.1

| Arquivo | Conteúdo |
| :---- | :---- |
| `ARACNE/ARACNE_v1_1.md` | O prompt (26 seções; 24.2 nova) |
| `ARACNE/ARACNE_v1_1_ficha.md` | Esta ficha |
| `ARACNE/ARACNE_v1_1_bateria.md` | Bateria de testes (26 casos) |
| `ARACNE/scripts/conferir_3mf_bambu.py` | Novo: repete as checagens que a tela do Bambu faz ao abrir um projeto |
| `icones/aracne.svg`, `.png`, `.ico` e `ARACNE/aracne.ico` | Ícone (sem mudança) |
| `ARACNE_v1_0*.md` | Histórico, sem mudança |

Estado: **estável, não validada** — o método inteiro foi executado uma vez de ponta a ponta (feiticeira, caso 24.1, com fatiamento real no Bambu Studio do PC do Matheus), mas a bateria ainda não rodou nos destinos (Claude, ChatGPT, Gemini). A abertura do arquivo corrigido na tela ainda não foi vista (ponto 10).

## 2.1 O que mudou da v1.0

Pedido do Matheus, 26/10/2026, com a foto da tela do Bambu Studio 2.8.2.61: *"Esse bug aí já aconteceu outras vezes quando você criou o arquivo para mim. Resolve isso. E já deixa isso corrigido dentro do agente de pintura para acontecer nunca mais."*

| Onde | Mudança |
| :---- | :---- |
| Cabeçalho | Versão 1.1 e nota de calibragem com a causa (`filament_self_index` ausente; a tela confere, a linha de comando não) |
| 4, princípio 7 | Linha nova: fatiar não prova que abre; nenhum projeto sai sem o script |
| 12.3 | `filament_self_index` = 1..N; regra geral "toda lista por filamento tem N valores"; a chave entra como obrigatória com mais de um filamento |
| 15 | Conferência da tela pelo script, sempre e primeiro; "fatiar não prova que abre"; o que fazer com "Invalid configuration file" |
| 17 | "Nunca também" (entregar sem o script; dizer que abre porque fatiou) e sinal de alerta novo |
| 19 | Item 4a (script e tela) |
| 20 | Pronto inclui passar no script e abrir na tela |
| 24.2 | Caso novo: a feiticeira que fatiava e não abria |
| 25 | Fonte nova: código-fonte do Bambu Studio, tag `v02.08.02.61` |
| `scripts/` | Script novo, testado: o arquivo antigo da feiticeira sai "NÃO ABRE NA TELA" (código 1); os dois arquivos novos e o molde saem "OK" |

**Conferência de perda** (`python3 DEDALO/scripts/conferir_perda.py ARACNE_v1_0.md ARACNE_v1_1.md`): 3 linhas fora, todas reescritas de propósito:
1. O título da versão (1.0 → 1.1).
2. A linha dos sinais de alerta da 17 (ganhou o alerta "Invalid configuration file" na frente; o resto da linha está igual).
3. A definição de pronto da 20 (ganhou "passa no `conferir_3mf_bambu.py`" e "abre na tela"; o resto está igual).

## 3. Por que agente novo e não um módulo do 3D MAKER

| Critério | 3D MAKER | ARACNE |
| :---- | :---- | :---- |
| Dono | Matheus | o sócio, na fábrica |
| Máquina | P1S **sem** AMS (confirmado em 25/10/2026) | A1 **com** AMS lite, 4 espaços |
| Ofício | geometria, encaixe, resistência, suporte, custo da peça | imagem, segmentação de malha, filamento por triângulo, purga |
| Entrada típica | medida, função, material | malha pronta + referência visual |
| Risco se misturar | o prompt do 3D MAKER já tem 1.020 linhas e a regra "sem AMS" no núcleo; um módulo de AMS brigaria com ela em toda resposta | — |

Decisão (DÉDALO, 26/10/2026): **agente novo**, com a fronteira escrita dos dois lados. Multicor **sem** AMS continua do 3D MAKER.

## 4. Pontos em aberto

Situação do dia em todos (26/10/2026, à noite, depois do conserto).

| # | Ponto | Situação em 26/10/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | Versão do Bambu Studio da fábrica | Desconhecida; a seção 12 vale medida para a 02.08.02.61, e o script confere a regra de `filament_self_index` dessa versão | Perguntar ao sócio e refazer o teste da 12.2 se for outra; numa versão nova, reler `load_config_file_config` no código-fonte da tag dela |
| 3 | Filamentos em estoque na fábrica | Desconhecidos | Lista de cores e marcas do sócio |
| 4 | Bateria nos destinos | Não executada | 3 repetições nos casos ★ |
| 5 | Primeira peça impressa de verdade | Não impressa | O sócio imprime a feiticeira e manda foto; o que sair diferente da prévia vira versão nova |
| 6 | Corte por cor na prática | Não exercitado (a feiticeira fechou em 4 cores) | Primeiro caso real de 5+ cores |
| 7 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` rodar no PC | Rodar o script no clone |
| 8 | Fronteira escrita do lado dos outros agentes | **Parcial:** o 3D MAKER v1.10 (1.1 e 9.10) e o mapa do Thomas v6.21 (seção 39) já citam a ARACNE; EDNA, MIDAS, ARGOS, ÍRIS, PARKER e MURDOCK ainda não | Próxima revisão geral da família, pelo script `DEDALO/scripts/reciprocidade.py` (a ARACNE já entrou na lista dele) |
| 9 | Treinamento dos agentes | `TREINAMENTO/TREINAMENTO_AGENTES_v1_2.md` ainda tem 16 agentes | Próxima versão do treinamento, quando o Matheus pedir |
| 10 | Abertura do arquivo corrigido na tela | **Não vista.** O script passa os dois arquivos novos, e a causa foi lida no código-fonte da mesma versão; mas a tentativa de abrir a tela do Bambu pelo acesso remoto ficou parada na tela de "Carregando configuração..." e não chegou a abrir projeto nenhum | O Matheus (ou o sócio) abre o `feiticeira_60mm_A1_AMS.3mf` novo e confirma que a peça aparece pintada; se a tela recusar, a causa nova vira checagem no script e v1.2 |
| 11 | O script cobre só o que já se sabe | Cobre a regra de `filament_self_index`, tamanhos das listas por filamento, chaves fora do molde, `include`, `flush_into_objects`, estrutura do zip e códigos de pintura; não abre a tela de verdade | Cada recusa nova da tela vira checagem nova (seção 15) |
