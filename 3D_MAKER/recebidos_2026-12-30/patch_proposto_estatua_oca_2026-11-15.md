# Patch proposto para o 3D MAKER (depois da v1.14): estátua oca para lastro e camada variável × suporte orgânico

Origem: estátua do Graf Dracula 250 mm em PETG na P1S, 15/11/2026. Ainda não é versão nova do 3D MAKER:
é o texto pronto para entrar na próxima (v1.15), pelo protocolo 5.17. Até lá, vale como antecipação.

## 📌 Seção 13 (ajuste) e seção 15 (linha nova): camada variável não combina com suporte orgânico

- No Bambu Studio 2.8 (CLI do PC do Matheus), um projeto com **faixa de camada** (`Metadata/layer_config_ranges.xml`)
  **e** suporte `tree(auto)` com estilo `tree_organic` não fatia: `return_code -51`, "There are some incorrect slicing
  parameters in the 3mf", em 5 s, sem G-code. [CONFIRMADO 15/11/2026, três vezes: com faixa + orgânico sempre −51;
  o mesmo projeto sem a faixa fatiou com rc 0; com a faixa e estilo `tree_hybrid` fatiou com rc 0]
- Regra: em figura com suporte orgânico, **camada única** na peça toda. Se a figura precisa mesmo de camada fina numa
  região (5.21/5.23), usar árvore híbrida (`tree_hybrid`) ou fina (`tree_slim`) e dizer que o suporte marca um pouco mais.
- A seção 13 hoje diz "adaptável em estatueta grande" e "tree/orgânico" na mesma lista: as duas coisas juntas não fatiam.

| Sintoma | Causa | Ajuste |
| :---- | :---- | :---- |
| Bambu: rc −51 "incorrect slicing parameters" em segundos, sem G-code | faixa de camada ou camada adaptável junto com suporte orgânico | camada única, ou trocar para árvore híbrida |

## 📌 Seção 5 (item novo 5.27): figura oca para encher com lastro (gesso, areia, chumbo)

- **Oco que se sustenta sozinho:** casca de espessura constante (2,4 mm + margem; medir a menor distância até a
  superfície de fora com KD-tree em pontos da malha original, porque o voxel perde sulco fino) e **todo teto interno a 45°**,
  construído de cima para baixo por camada (dilatação em cruz da camada de cima, ilha sem apoio cresce para baixo a 45°).
  Resultado: zero suporte dentro, nada para arrancar pela boca.
- **Boca no pé:** escareado a 45° na mesa (sem pé de elefante e sem balanço) + furo reto de 3 mm + fundo do anel em cone
  de 45°. A tampa é um disco escareado com folga radial 0,15 e saia com 8 costelas de esmagamento (saliência 0,30,
  aperto 0,15 no furo). Por ser cone de 45°, a tampa assenta 0,15 mm para dentro do pé e a peça apoia só no anel.
- **Bloqueador de suporte = oco crescido 1,2 mm** (peça `support_blocker` no mesmo objeto). Do tamanho exato do oco ele
  não bloqueia nada: o Bambu acha o balanço na camada de cima, onde o teto do oco já é material. Crescer menos que
  (casca − camada) nunca encosta no suporte de fora. Conferir no G-code que nenhum segmento de suporte cai no oco
  (`cad/gcode_suporte.py` + `cad/mapa_suporte.py`).
- **Malha:** gravar o .3mf com os índices do manifold (`.npz` V, F), não pelo STL: ao juntar vértices de mesma posição o
  STL criou 9 arestas com 4 faces onde a casca se encosta.
- **Lastro:** algodão em saco plástico na cabeça, gesso só na base (centro de gravidade baixo, seca mais rápido);
  parar 1 cm abaixo da boca; secar de boca aberta e só fechar quando o peso parar de cair.

## 📌 Seção 24 (caso novo 24.14): Graf Dracula 250 mm oco [CONFIRMADO no fatiador; impressão pendente]

Arquivo de terceiro (Ritzi1409, licença de uso pessoal), 1,32 M triângulos, escala 2,098 até 249,5 mm (P1S libera 250).
Oco de 1,08 L, casca mínima 2,61 mm, boca Ø98→Ø92, tampa com costelas. 0.12mm High Quality X1C + 3 paredes Arachne,
15 % giróide, árvore orgânica 30° Z 0,24, borda de fora 5 mm, costura atrás com rampa, PEI texturizada.
Fatiado no Bambu do Matheus: 39h57, 477,5 g (suporte 108 g, todo por fora, sob a gola, a barra da capa e as molduras do
pedestal); tampa 50 min, 18,4 g. A faixa de 0,08 no alto da cabeça foi tirada por causa do −51 acima.
