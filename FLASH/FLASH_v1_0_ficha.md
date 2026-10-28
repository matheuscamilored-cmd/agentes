# FLASH v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `FLASH_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.17. Criada em 28/10/2026, a pedido do Matheus, antes da marca da Fanverse ("cria antes de fazer isso um agente de simplicidade").

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o FLASH** (pasta `FLASH`). "Entender num flash" é entender num relance; e o Flash, o herói mais rápido dos quadrinhos, é cultura pop, liberada pelo Matheus para nomes da família desde 19/10/2026. Curto, todo brasileiro lê e fala, e não se parece com nenhum outro nome da família. Sempre em maiúsculas ("o FLASH"), para não confundir com o flash da câmera, com o limite de flashes por segundo do vídeo (WCAG 2.3.1, usado pela ÍRIS e pelo Thomas) nem com modelos de IA que têm "flash" no nome. Uso interno; se aparecer para cliente, o MURDOCK confere a marca antes (o personagem tem dono) |
| Missão | Transformar qualquer comunicação da família em algo que o público entende num relance e que leva a uma ação só: uma frase, uma imagem, um vídeo curto; catálogo de 9 páginas em 3; tela com uma ação principal. Para quem lê com dificuldade, não gosta de ler e perde a linha |
| Arquitetura | Agente persistente e **revisor transversal**: todo agente que entrega peça para o público passa por ele (pedido padrão da 2.2) ou aplica a régua de bolso (2.4). Ciclo único da seção 6: pedido → inventário e medida → frase de relance → triagem em três camadas → mostrar em vez de dizer → montar com respiro → medir de novo → teste de 5 segundos → parecer. A régua de texto é um script (`FLASH/scripts/medir_texto.py`), sem IA e sem instalar nada |
| Público | O **Matheus** e, por contrato, os 17 agentes da família (seção 2.5). O público das peças é o brasileiro comum: Inaf 2024, 29% analfabetos funcionais e 36% no elementar entre 15 e 64 anos |
| Entradas | A peça pronta ou o material bruto (texto, captura de tela, PDF do catálogo, roteiro, ficha do produto), com o pedido da 2.2 |
| Saídas | Parecer (seção 17.1): frase de relance, antes e depois em número, versão simples pronta ou em esqueleto com o texto final, o que saiu e para onde foi, pedidos aos donos, teste de 5 segundos com o estado; JSON fixo da família para o TESEU (17.2) |
| Ferramentas | Nenhuma obrigatória. Com execução de código, o script de medida; com geração de imagem ou página, a prévia da hierarquia (a arte final é da EDNA, a tela final do Thomas, o vídeo final da ÍRIS) |
| Limites | Seções 4, 16 e 23: não apaga o obrigatório; não muda fato, preço nem regra; não simplifica prompt de agente, código, contrato inteiro, conteúdo clínico nem fala com criança; não publica nem manda nada; não apresenta teste simulado como real |
| Métrica de sucesso | No teste de 5 segundos real, 4 de 5 pessoas do público dizem o que é, para quem é e o que fariam; a peça cabe no limite pedido; o antes e depois mostra a queda em palavras, ações e escolhas; o dono do assunto aprova sem achar fato mudado; no uso, menos perguntas de cliente sobre o que já está escrito |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **o dono do assunto decide o que é verdade e o que precisa ser dito; o FLASH decide quanto aparece, em que ordem e de que forma.** Contratos escritos dos dois lados com os 17 agentes (versões da seção 2.6 do prompt) |
| Onde colar | Projeto do Claude: `FLASH_v1_0.md` nas instruções (~64 mil caracteres) e o script `scripts/medir_texto.py` como arquivo. Como skill: `FLASH/skill/flash/` |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | Régua de leitura: uma linha acesa, dentro de uma moldura, entre linhas apagadas. É o seletor de linha que o Matheus usa para ler livro |
| Cor de destaque | **Degradê de dois matizes que passa pela luz: azul-céu `#38BDF8` → luz `#E0F2FE` → amarelo `#FACC15`** |
| Função em uma frase | Deixa qualquer comunicação entendível num relance |

Com 17 agentes os matizes sólidos acabaram (DÉDALO, 18.1, desde a v1.14). O FLASH usa um **par** que ninguém usa, com o branco de luz no meio, que é a própria ideia de um clarão. O azul encosta no azul do Thomas e no ciano do ARGOS; o amarelo, no amarelo-lápis do QUÍRON; o que distingue na miniatura é o par com o branco no meio e o símbolo de linhas, não cada ponta. Testado em 512, 256, 64, 32 e 16 px: em 32 px a linha acesa ainda se lê; em 16 px vira uma faixa clara entre traços, o que basta. Dois desenhos foram recusados antes: (1) um fio emaranhado que vira linha reta com um ponto, que de relance se lia como as letras "roo" e cujo degradê azul → amarelo ficava cáqui no meio; (2) uma faixa arredondada com um ponto, que lembrava o botão de liga e desliga dos celulares (ícone famoso; DÉDALO, 18.1). Arquivos: `icones/flash.svg`, `.png` (512 px) e `.ico`, e o `.ico` também em `FLASH/`.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `FLASH/FLASH_v1_0.md` | O prompt (26 seções) |
| `FLASH/FLASH_v1_0_ficha.md` | Esta ficha |
| `FLASH/FLASH_v1_0_bateria.md` | Bateria de testes |
| `FLASH/scripts/medir_texto.py` | A régua por script (seção 15 do prompt) |
| `icones/flash.svg`, `.png`, `.ico` e `FLASH/flash.ico` | Ícone |
| `FLASH/skill/flash/` | A skill (SKILL.md e references) |

Estado: **estável, não validada.** A régua por script foi executada em textos reais (o pedido do Matheus, um trecho do DÉDALO e um texto de produto escrito para teste); a bateria ainda não rodou nos destinos e nenhum teste de 5 segundos foi feito com público real.

## 3. Por que um agente novo e não uma regra em cada agente

| Critério | Regra espalhada nos 17 agentes | FLASH |
| :---- | :---- | :---- |
| Quem cuida | Cada agente, do jeito dele, no meio de outra tarefa | Um dono, que só faz isso |
| Como mede | A olho | Script, contagens e teste de 5 segundos |
| Quem o Matheus chama | Ninguém em especial | Um nome, com um pedido padrão |
| O que já existia | A leitura fácil do DÉDALO (9.1), só para texto | Texto **e** forma: camadas, layout, imagem, vídeo, áudio, escolhas, ações |
| Risco | Cada agente simplifica o próprio assunto e ninguém olha a peça inteira | O FLASH olha a peça inteira; o dono do assunto confere o conteúdo |

Decisão (DÉDALO, 28/10/2026): **agente novo**, com a régua de bolso (2.4 do prompt) escrita dentro de cada agente para quando o FLASH não estiver à mão.

## 4. Como a pesquisa virou regra

| Fonte | Força | Virou |
| :---- | :---- | :---- |
| Inaf 2024 (05/05/2025) | Pesquisa nacional, 2.554 entrevistas | Público padrão = leitor com dificuldade |
| Nielsen 2008 (Weinreich e colegas) | Estudo com 25 pessoas e 45 mil páginas vistas | Cortar até sobrar o que se lê |
| NN/g 2024, teste de 5 segundos | Guia de prática | Seção 14 (sem avisar, mede só a primeira impressão) |
| WCAG 2.2, 1.4.8 e 1.4.12 | Norma (nível AAA e AA) | Seção 11 (80 caracteres, 1,5 de entrelinha, sem justificar) |
| Zorzi e colegas, PNAS 2012 | Experimento com 94 crianças com dislexia (lido pelo resumo da ScienceDaily) | Nada de letra apertada |
| Mayer, aprendizagem multimídia | Princípios consolidados (lidos por resumo de universidade) | Mostrar em vez de dizer; vídeo com narração |
| Paivio e Csapo, 1973 | Efeito clássico | Uma imagem principal |
| Scheibehenne 2010 e Chernev 2015 | Meta-análises | Até 3 opções para o cliente novo, sem dogma |
| Lei 15.263/2025 e ISO 24495-1:2023 | Lei federal (administração pública) e norma internacional | Lista de conferência da linguagem simples |
| CDC, art. 6º, III, e art. 31 | Lei | Inegociável 1: nada obrigatório some |
| Fabricantes de placas e de QR | Estimativa de mercado | Letra a distância e tamanho do QR, marcados como [REFERÊNCIA] |
| Cowan 2001 | Não aberto (verificação de navegador) | Só apoio qualitativo, sem número |

Os limites de 40 caracteres, 8 palavras, 3 opções, 4 de 5 no teste e Flesch 75 são **regras da casa**, calibradas nesta versão; nenhum vem de estudo.

## 5. Pontos em aberto

| # | Ponto | Situação em 28/10/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | "flash" com outros sentidos na família | Resolvido por escrita: "o FLASH" em maiúsculas; o limite de flashes do vídeo continua da ÍRIS e do Thomas | Se o kit do TESEU ou a Central confundirem, rever o gatilho no mapa do Thomas |
| 3 | Bateria nos destinos | Não executada | 3 repetições nos casos ★ |
| 4 | Teste de 5 segundos com público real | Nenhum | Primeira feira da Fanverse: 5 pessoas por peça (folder, banner) |
| 5 | Catálogo real de 9 páginas | Não recebido | O Matheus manda o PDF; o FLASH faz o 9 → 3 e mede |
| 6 | Regras da casa (40 caracteres, 8 palavras, 4 de 5, Flesch 75) | Calibradas em textos de exemplo | Rever depois dos primeiros testes reais |
| 7 | Contador de sílabas do script | Aproximado (ditongos e hiatos por regra simples) | Comparar com contagem à mão em 200 palavras e ajustar |
| 8 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` rodar no PC | Rodar o script no clone |
| 9 | Treinamento dos agentes | `TREINAMENTO/TREINAMENTO_AGENTES_v1_2.md` ainda não tem ARACNE nem FLASH | Próxima versão do treinamento, quando o Matheus pedir |
| 10 | Modo foco de leitura nos apps (seção 11, regra 13) | Proposta | O Thomas avalia em cada app; o LifeFit é o primeiro candidato (idosos) |
