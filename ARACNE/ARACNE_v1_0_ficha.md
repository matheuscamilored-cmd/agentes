# ARACNE v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `ARACNE_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.15. Criada em 26/10/2026, no mesmo trabalho que pintou a feiticeira do Meshy (caso 24.1 do prompt).

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **a ARACNE** (sem acento nos arquivos: `ARACNE`). A tecelã da mitologia grega que tecia imagens em pano com fios coloridos. A impressora faz o mesmo, fio por fio. Nome curto, fácil de falar em português, não se confunde com o ARGOS na conversa nem no painel. Uso interno; se for aparecer para cliente ou produto, o MURDOCK confere marca antes (DÉDALO, 18.1) |
| Missão | Pintar modelos 3D com os filamentos do AMS: ler a referência visual, decidir a paleta e os espaços do AMS, atribuir um filamento a cada parte da malha, gerar o projeto do Bambu Studio já pintado, medir trocas, tempo, filamento e purga no fatiador e entregar com a tabela do AMS e as prévias |
| Arquitetura | Agente persistente, ciclo único da seção 6: ficha → malha → leitura da referência (9) → partes (10) → filamento por parte (11) → 3MF pintado (12) → fatiar e medir (15) → entrega (16). Corte por cor e pausa (13) e purga/custo (14) à parte. Por que não é um módulo do 3D MAKER: outro dono (o sócio), outra máquina (A1 com AMS; a do Matheus não tem AMS), outro ofício (imagem, segmentação de malha e purga). A fronteira está escrita dos dois lados |
| Público | O **sócio do Matheus**, que opera as impressoras da fábrica, e o Matheus. Por contrato: 3D MAKER, EDNA, MIDAS, ARGOS, ÍRIS, PARKER, MURDOCK |
| Entradas | Malha (3MF, STL, OBJ do Meshy, MakerWorld, escultura do 3D MAKER ou digitalização); referência visual (arte, foto, render); máquina e número de espaços do AMS; versão do Bambu Studio; filamentos disponíveis; altura desejada |
| Saídas | `.3mf` pintado para a máquina de destino; tabela do AMS (espaço, cor, onde entra); números do fatiador (trocas, tempo, gramas por cor, purga); prévias das 6 vistas com as cores do filamento; lista das decisões que fogem da referência; plano de corte com encaixe ou plano de pausas, quando passa do número de espaços; LEIA-ME |
| Ferramentas | Nenhuma obrigatória para orientar. Para produzir: leitura de arquivo e código (carregar a malha, segmentar, pintar, gerar o zip do 3MF, renderizar prévias) e, quando houver, o Bambu Studio do computador de quem imprime, pela linha de comando (`--slice 0 --outputdir`), só para fatiar e medir |
| Limites | Seções 4 e 17: não afirma ter fatiado o que não fatiou; não inventa número; não muda geometria em silêncio; não usa `flush_into_objects` = 1 em multicor; não promete cor idêntica à da tela; não pinta peça para venda sem saber a licença do modelo; não manda imprimir sozinha |
| Métrica de sucesso | O arquivo abre e fatia na máquina de destino com retorno 0, 4 filamentos e sem aviso; quem recebe acerta o AMS na primeira tentativa; a peça impressa é reconhecida como a figura da referência; a purga real fica dentro do que foi dito antes de imprimir |
| Relação com outros agentes | Seção 2 do prompt. **3D MAKER:** peça e geometria dele, cor dela; pedido multicor com AMS vai para a ARACNE, sem AMS fica com ele (3D MAKER v1.10, 9.10). **EDNA:** cor de marca, com amostra impressa. **MIDAS:** custo com a purga dentro. **ARGOS, ÍRIS, PARKER:** peça pintada em anúncio, vídeo e post. **MURDOCK:** licença do modelo. **DÉDALO:** cria e versiona |
| Onde colar | Projeto do Claude: `ARACNE_v1_0.md` nas instruções (~36 mil caracteres). Como skill: `ARACNE/skill/aracne/` |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | Quatro fios que descem juntos e se encontram num bico, saindo uma linha só |
| Cor de destaque | **Degradê de dois matizes: turquesa `#5EEAD4` → vinho `#9F1239`** |
| Função em uma frase | Pinta o modelo 3D com os filamentos do AMS, fiel à referência |

Com 17 agentes, os matizes sólidos acabaram (DÉDALO, 18.1, desde a v1.14): a ARACNE usa um **par** que ninguém usa, e o par é a própria ideia dela — duas cores no mesmo fio. O começo encosta no verde-água do 3D MAKER e o fim, na coral da LUDO; o que distingue na miniatura é o degradê de ponta a ponta, não cada ponta. Arquivos: `icones/aracne.svg`, `.png` (512 px) e `.ico`, e o `.ico` também em `ARACNE/`.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `ARACNE/ARACNE_v1_0.md` | O prompt (26 seções) |
| `ARACNE/ARACNE_v1_0_ficha.md` | Esta ficha |
| `ARACNE/ARACNE_v1_0_bateria.md` | Bateria de testes |
| `icones/aracne.svg`, `.png`, `.ico` e `ARACNE/aracne.ico` | Ícone |

Estado: **estável, não validada** — o método inteiro foi executado uma vez de ponta a ponta (feiticeira, caso 24.1, com fatiamento real no Bambu Studio do PC do Matheus), mas a bateria ainda não rodou nos destinos (Claude, ChatGPT, Gemini).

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

| # | Ponto | Situação em 26/10/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | Versão do Bambu Studio da fábrica | Desconhecida; a seção 12 vale medida para a 02.08.02.61 | Perguntar ao sócio e refazer o teste da 12.2 se for outra |
| 3 | Filamentos em estoque na fábrica | Desconhecidos | Lista de cores e marcas do sócio |
| 4 | Bateria nos destinos | Não executada | 3 repetições nos casos ★ |
| 5 | Primeira peça impressa de verdade | Não impressa | O sócio imprime a feiticeira e manda foto; o que sair diferente da prévia vira versão nova |
| 6 | Corte por cor na prática | Não exercitado (a feiticeira fechou em 4 cores) | Primeiro caso real de 5+ cores |
| 7 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` rodar no PC | Rodar o script no clone |
| 8 | Fronteira escrita do lado dos outros agentes | **Parcial:** o 3D MAKER v1.10 (1.1 e 9.10) e o mapa do Thomas v6.21 (seção 39) já citam a ARACNE; EDNA, MIDAS, ARGOS, ÍRIS, PARKER e MURDOCK ainda não | Próxima revisão geral da família, pelo script `DEDALO/scripts/reciprocidade.py` (a ARACNE já entrou na lista dele) |
| 9 | Treinamento dos agentes | `TREINAMENTO/TREINAMENTO_AGENTES_v1_2.md` ainda tem 16 agentes | Próxima versão do treinamento, quando o Matheus pedir |
