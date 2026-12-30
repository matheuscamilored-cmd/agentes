# Patch proposto para o 3D MAKER (depois da v1.12): pausa para ímã ou porca dentro do .3mf

> **INCORPORADO na v1.13 (13/11/2026):** 5.25, 5.26 e a linha do ímã da seção 10 já estão em `3D_MAKER_v1_13.md`. Este arquivo fica só como registro.

Origem: plataforma de carros imantados (Ponto M v1), 12/11/2026. Ainda não é uma versão nova do 3D MAKER:
é o texto pronto para entrar na próxima (v1.13), pelo protocolo 5.17. Até lá, vale como antecipação.

## 📌 5.25 (nova) Pausa para inserto gravada no projeto

- A pausa vai dentro do .3mf, em `Metadata/custom_gcode_per_layer.xml`:
  `<layer top_z="4.6" type="1" extruder="1" color="" extra="" gcode="M400 U1"/>` (tipo 1 = pausa; `M400 U1` é o G-code de pausa da A1 e da P1S).
- `top_z` é a altura da **primeira camada impressa depois da pausa** (a que fecha o bolso), não a última antes.
  Bolso que termina a 4,4 mm com camada de 0,20 → `top_z = 4.6`.
- Conferir no G-code fatiado: o `M400 U1` aparece depois da última extrusão da camada de 4,4 e antes de qualquer extrusão
  da camada de 4,6. [CONFIRMADO: cupom Ponto M v1 e 17 mesas da van v1, A1 e P1S, Bambu Studio do Matheus]
- Camada fixa (sem camada adaptável nem faixas de camada abaixo do topo do bolso) e todas as alturas do bolso múltiplas da camada.
- Bolso = inserto + 0,2 de altura (o bico não raspa); pele de pelo menos 0,6 (3 camadas) por cima.
- Numa plataforma com muitas peças, pôr o bolso na mesma altura da mesa em todas elas: uma pausa só serve para qualquer mesa.

## Seção 10 (linha nova)

| Componente | Cota | Furo/bolso | Rótulo |
|---|---|---|---|
| Ímã de neodímio Ø8 × 3 N35 niquelado | 8,0 × 3,0 | bolso Ø8,2 × 3,2; cupom testa 8,1 / 8,2 / 8,3 | [REFERÊNCIA até o resultado do cupom] |

Força ímã contra ímã (Ø8 × 3 nos dois lados, ×0,80) [ESTIMATIVA]: 1,0 mm 590 gf; 1,4 mm 480 gf; 1,8 mm 396 gf; 2,4 mm 303 gf.
Ímã contra arruela ou disco de aço a 1,0 mm: 134 a 214 gf (2,5 a 4 vezes menos).

## 📌 5.26 (nova) Aliviar peça FDM é cortar parede, não volume

Origem: van modular v1.1 (alívio do chassi), 12/11/2026. Medido com `cad/estimar.py` (mini-fatiador camada a camada,
calibrado nas 17 mesas da van v1 fatiadas no Bambu do Matheus: erro de 1 a 2 % nas mesas do chassi) e confirmado no Bambu.

- Com 3 paredes e giroide 15 %, o chassi gastava 57 % do filamento em paredes, 24 % em topo/fundo maciços e só 19 % em
  preenchimento. Miolo largo já é barato; o que pesa é perímetro × altura e a faixa fina que imprime maciça.
- Por isso: **moldura oca não compensa** (tirou 1 g por peça e aumentou o perímetro impresso em 50 %, ou seja, mais tempo).
- O que compensa: **nervura e borda afinadas embaixo, com mísula a 45° até o apoio** (nervura de 6 → 1,2 mm abaixo de 6 mm,
  assento intacto) e **barra de junta só da largura do apoio** (8 → 3 mm; a junta ganha orelha local). Lajes do chassi: −19 % de
  filamento [ESTIMATIVA do mini-fatiador; Bambu confirmou nas mesas].
- Antes de propor alívio, rodar o mini-fatiador e separar parede / maciço / preenchimento. Prometer % só depois disso:
  a estimativa de cabeça ("15 a 25 %") ficou acima do que a geometria entrega.
- **Degraus de 0,2 em malha (mísula, chanfro por fatias):** nenhuma borda pode se repetir igual entre dois degraus seguidos
  (colar fixo, borda travada no mínimo): a parede repetida, recalculada em cada degrau, sai deslocada 1e-15 e vira lasca de
  espessura zero, que fecha furo na malha depois do STL em float32. Fazer cada borda andar um pouco em todo degrau, cortar
  em coordenadas locais da face (peça inclinada) e conferir a malha em float32 com vértices fundidos antes de gravar.
