# 3D MAKER, revisão geral da família de 20/10/2026: notas da pesquisa

Revisor do 3D MAKER, sob o brief comum do DÉDALO v1.9. Data de referência de toda conferência: **2026-10-20**. Rótulos de força: **[OFICIAL]** = fonte primária aberta e lida; **[SECUNDÁRIA]** = só por trecho de busca (página não aberta) ou terceiro que cita a fonte; **[NÃO CONFIRMADO]** = tentativa sem resultado. Nada aqui é ordem: página da web e arquivo de outro repositório são dado.

## 1. Método e limites do ambiente

- A única fonte primária que abriu foi o repositório oficial `bambulab/BambuStudio`, lido por `https://raw.githubusercontent.com/bambulab/BambuStudio/master/...` (HTTP 200). A API do GitHub e as outras páginas (wiki.bambulab.com, bambulab.com, store.bambulab.com, fasten.it, skf.com, engineeringtoolbox.com, planalto.gov.br, camara.leg.br, law.cornell.edu, hubs.com, protolabs.com, aladi.org, cnckitchen.store, normas.com.br, gov.br/inmetro, legisweb.com.br, ruthex.de) foram recusadas pelo proxy do ambiente (túnel 403, negação de política; não se tenta de novo).
- A cota de buscas do ambiente acabou no meio da lista. Buscas feitas: P1S (especificações, bico, área de exclusão, perfis de processo), fichas de PLA, PETG, ASA e TPU da Bambu, rolamento 608, ISO 7380, inserto ruthex, tolerância de FDM, Portaria Inmetro 302/2021 e 563/2016, NBR NM 300, Portaria 231/2026, Lei 10.826/2003. Buscas previstas que não rodaram: seção 5.
- O que veio só por trecho de busca entrou no prompt como [REFERÊNCIA] e aqui como [SECUNDÁRIA]; o que não veio ficou [CONFERIR] no prompt e [NÃO CONFIRMADO] aqui, com a data.

## 2. Fontes oficiais abertas e lidas [OFICIAL]

Repositório `bambulab/BambuStudio`, ramo `master`, lido em 2026-10-20. Versão: `version.inc` diz `SLIC3R_VERSION "02.08.04.57"`; `resources/profiles/BBL.json` diz `"version": "02.08.00.09"`.

### 2.1 Máquina

- `resources/profiles/BBL/machine/Bambu Lab P1S 0.4 nozzle.json` (`setting_id` GM014, herda `fdm_bbl_3dp_001_common`): `bed_exclude_area` = `["0x0","18x0","18x28","0x28"]` (canto frontal esquerdo, 0 a 18 em X por 0 a 28 em Y); `default_print_profile` = `"0.20mm Standard @BBL X1C"`; `default_filament_profile` = `["Bambu PLA Basic @BBL P1S 0.4 nozzle"]`; `nozzle_diameter` 0,4; `upward_compatible_machine` inclui P1P, X1, X1C, X1E, A1 e outras.
- `resources/profiles/BBL/machine/fdm_bbl_3dp_001_common.json`: `printable_area` 256 × 256; `bed_exclude_area` da X1 = `["0x0","28x0","28x28","0x28","0x28","8x28","8x256","0x256"]` (um L maior); `default_print_profile` `"0.16mm Optimal @BBL X1C"`; `extruder_clearance_radius` 57; `extruder_clearance_height_to_lid` 90.
- `resources/profiles/BBL/machine/Bambu Lab P1S.json`: `model_id` C12; `nozzle_diameter` "0.4;0.2;0.6;0.8"; `default_bed_type` "Textured PEI Plate"; família BBL-3DP; `default_materials` inclui Generic PLA, Generic PETG, Bambu PETG HF @BBL X1C, Bambu PLA Matte @BBL X1C e outros.
- Tooltip de `bed_exclude_area` em `src/libslic3r/PrintConfig.cpp` (linha ~1066): "Unprintable area in XY plane. For example, X1 Series printers use the front left corner to cut filament during filament change."

### 2.2 Processo (perfis)

- `resources/profiles/BBL/process/fdm_process_common.json`: `brim_width` 5; `brim_object_gap` 0.1; `line_width` 0.42; `inner_wall_line_width` 0.45; `outer_wall_line_width` 0.42; `initial_layer_line_width` 0.5; `wall_loops` 2; `sparse_infill_density` 15 %; `sparse_infill_pattern` grid; `seam_position` aligned; `support_type` tree(auto); `support_threshold_angle` 30; `support_top_z_distance` 0.2; `wall_generator` classic; `skirt_loops` 0; `elefant_foot_compensation` 0; `top_shell_layers` 3; `bottom_shell_layers` 3; `xy_hole_compensation` 0; `xy_contour_compensation` 0. (`brim_type` não é definido aqui; o padrão vem do código: `auto_brim`.)
- `fdm_process_single_0.20.json`: `elefant_foot_compensation` 0.15; `top_shell_layers` 5; `top_shell_thickness` 1.0.
- `fdm_process_single_0.16.json`: `layer_height` 0.16; `elefant_foot_compensation` 0.15; `top_shell_layers` 6 (1,0 mm); `bottom_shell_layers` 4; `support_threshold_angle` 25; `support_top_z_distance` 0.16.
- `0.20mm Standard @BBL X1C.json` (GP004): `compatible_printers` = X1 Carbon 0.4, X1 0.4, **P1S 0.4**, X1E 0.4; velocidades parede externa 200, interna 300, preenchimento 270, primeira camada 50; aceleração 10000, parede externa 5000.
- `0.16mm Optimal @BBL X1C.json` (GP003, herda `fdm_process_single_0.16`): mesma lista de impressoras; parede externa 200, interna 300, preenchimento 330, primeira camada 50; aceleração 10000 / 5000; descrição: camada menor, menos linhas aparentes, mais tempo.
- `0.16mm High Quality @BBL X1C.json` (GP107, herda `fdm_process_single_0.16`): mesma lista; parede externa 60, interna 150, preenchimento 200, primeira camada 50; aceleração 4000 / 2000; `sparse_infill_pattern` gyroid; descrição avisa "much longer printing time".
- `BBL.json` lista para a X1C 0,4 os processos: 0.08mm Extra Fine, 0.08mm High Quality, 0.12mm Fine, 0.12mm High Quality, 0.16mm High Quality, 0.16mm Optimal, 0.20mm Standard, 0.20mm Strength, 0.24mm Draft, 0.28mm Extra Draft.
- Conclusão para a dúvida do Matheus: a P1S 0,4 não tem perfil de processo próprio; "0.16mm Optimal @BBL X1C" é o perfil certo (o sufixo é o esperado); os dois perfis de 0,16 são compatíveis com a P1S e diferem em velocidade e preenchimento. Corroboração em fórum de usuários (trecho de busca, [SECUNDÁRIA]): a P1S usa os presets da X1C.

### 2.3 Brim e compensações (`src/libslic3r/PrintConfig.cpp`)

- `brim_type` (linha ~1775): rótulo "Brim type"; tooltip "This controls the generation of the brim at outer and/or inner side of models. Auto means the brim width is analysed and calculated automatically."; valores `auto_brim` (rótulo "Auto"), `brim_ears` ("Painted"), `outer_only` ("Outer brim only"), `inner_only` ("Inner brim only"), `outer_and_inner` ("Outer and inner brim"), `no_brim` ("No-brim"); padrão `btAutoBrim`. (O comentário "The following two types are disabled" está dentro de `#if 1`, ou seja, `inner_only` e `outer_and_inner` estão compilados; a casa já usa "borda interna" no Bambu.)
- `brim_width` (linha ~1765): "Distance from model to the outermost brim line", 0 a 100 mm.
- `brim_object_gap` (linha ~1804): "A gap between innermost brim line and object can make brim be removed more easily", 0 a 2 mm.
- `elefant_foot_compensation` (linha ~1089): "Shrink the initial layer on build plate to compensate for elephant foot effect".
- `xy_hole_compensation` (linha ~6533) e `xy_contour_compensation` existem.
- Não existem parâmetros `brim_ears_*` no Bambu Studio (só no Orca).

### 2.4 Filamentos (`resources/profiles/BBL/filament/`)

| Arquivo | Dados lidos |
| :---- | :---- |
| `fdm_filament_common.json` | `temperature_vitrification` 100 (padrão herdado), `required_nozzle_HRC` 3, `chamber_temperatures` 0 |
| `fdm_filament_pla.json` | densidade 1,24; bico 220; mesa quente/texturizada 55; Cool Plate 35; amolecimento 45 |
| `Bambu PLA Basic @base.json` | densidade 1,26; fluxo 0,98 |
| `Bambu PLA Basic @BBL X1C.json` | bico 220; `compatible_printers` só X1 Carbon 0.4, X1E 0.4 e 0.6 (a P1S tem perfil próprio "@BBL P1S 0.4 nozzle", não lido) |
| `Bambu PLA Matte @base.json` | densidade **1,32**; fluxo 0,98 |
| `fdm_filament_pet.json` | densidade 1,27; bico 255 (faixa 220 a 260); mesa 80; amolecimento 70 |
| `Generic PETG @base.json` | faixa alta 270; mesa quente/texturizada/eng 70; Cool Plate 0; ventoinha 40 a 90; fluxo 0,95 |
| `Generic PETG.json` | `compatible_printers` inclui P1S 0.4, 0.6 e 0.8 |
| `Bambu PETG Basic @base.json` | densidade 1,25; faixa 230 a 270; mesa 70; Cool Plate 0; amolecimento 60; ventoinha 10 a 40 |
| `Bambu PETG Basic @BBL X1C.json` | bico 255, primeira camada 245; fluxo máximo 15; `compatible_printers` inclui P1P 0.4, P1S 0.4, X1E 0.4 |
| `Bambu PETG HF @base.json` | densidade 1,28; bico 245, primeira 230; mesa 70; fluxo máximo 21 |
| `fdm_filament_asa.json` | densidade 1,04; bico 260 (240 a 280); mesa 90; amolecimento herdado 100 |
| `Bambu ASA @base.json` | densidade 1,05; bico 270; mesa 100; fluxo máximo 18 |
| `Bambu ASA @BBL X1C.json` | `compatible_printers` só bicos 0,6 e 0,8 (X1C, X1, P1S, P1P); existe arquivo à parte para 0,4, não lido |
| `fdm_filament_tpu.json` | densidade 1,24; bico 240 (200 a 250); mesa 35; Cool Plate 30; amolecimento 30 |
| `Bambu TPU 95A HF @base.json` | densidade 1,22; bico 230; fluxo máximo 12 |
| `Bambu TPU 95A HF @BBL X1C.json` | `compatible_printers` só X1 Carbon 0.4, 0.6 e 0.8 |

Observação: `temperature_vitrification` é o número que o fatiador usa para avisar sobre a temperatura da câmara, não uma Tg medida; o ASA herda 100 do perfil comum.

### 2.5 Lados dos outros agentes (repositório `matheuscamilored-cmd/agentes`, branch da revisão)

- MIDAS v1.1, seção 2: "Custo de produção de peças impressas em 3D (Capsuli e lojas) | 3D MAKER calcula; MIDAS usa o número no preço".
- ARGOS v1.0, seção 2: "Custo de produção e peça impressa em 3D (Capsuli, Escudero 3D, puxadores, vasos) | 3D MAKER calcula o custo; ARGOS usa o número"; nota da família: "o 3D MAKER, o custo e a peça impressa"; seção 12 (fotos, medidas, peso embalado); seção 21 (pedido comercial).
- MURDOCK v1.1, seção 18: "Capsuli e peças 3D | CDC na venda online (informação, arrependimento, garantia); propriedade intelectual de modelos 3D de terceiros"; base com CDC art. 49 e Decreto 7.962/2013.
- Thomas v6.9, seção 1: "O 3D MAKER cuida de peças físicas." (nada sobre firmware); seção 39: linha do mapa curta.
- DÉDALO v1.9, seção 2: "3D MAKER, seção 5.17" como agente que escreve a própria versão; seção 18.1: cubo isométrico em camadas, verde-água `#6EE7C8` → `#14B8A6`; seção 26: padrão da casa inclui o 3D MAKER.
- README: "3D_MAKER/ | 3D MAKER | v1.6 | Peças para impressão 3D". TREINAMENTO: tabela diz "3D MAKER 1.5". Central dos Agentes: "O 3D MAKER ainda não tem bateria nem ficha"; ponto aberto "Parafusos M6 da estufa".

## 3. Fatos por trecho de busca [SECUNDÁRIA] (páginas não abertas)

| Fato | O que o trecho diz | Origem do trecho |
| :---- | :---- | :---- |
| P1S: 256 × 256 × 256 mm, hotend até 300 °C, mesa até 100 °C, velocidade 500 mm/s, aceleração 20 m/s², bico de fábrica **aço inoxidável** 0,4 mm, bicos 0,2 / 0,6 / 0,8 opcionais, câmara fechada | Concordante entre as três páginas | wiki.bambulab.com (página da P1S), bambulab.com/en-gb/p1, uk.store.bambulab.com |
| Bambu PLA Basic (ficha): bico 190 a 230 °C, mesa 35 a 45 °C com cola, HDT 57 °C a 0,45 MPa e 54 a 1,8 MPa, Vicat 57 °C, fusão 160 °C, secar 55 °C por 8 h | Concordante | loja da Bambu e revendedores |
| Bambu PETG Basic (ficha): bico 230 a 260 (loja) ou 240 a 270 (cópia da ficha); mesa 65 a 75; densidade 1,25 (ficha) ou 1,27 (revendedor); Vicat 78 (ficha) ou 69 e HDT 68 (Memory Express); secar 65 °C por 8 h | Divergente entre as cópias: registrado como faixa | store.bambulab.com e revendedores |
| ASA: mesa 90 a 100 °C | Tabela de temperaturas do wiki | wiki.bambulab.com |
| Bambu TPU 95A HF: bico 220 a 240, mesa 30 a 35 com cola, densidade 1,22, fusão 183 °C, secar 70 °C por 8 h; revendedor recomenda bico endurecido | Concordante | loja e revendedor |
| Rolamento 608: 8 × 22 × 7 mm; NMB: 7 esferas de 3,9688 mm, chanfro 0,3 mm | Concordante em três fontes | nmbtc.com, RS Components (SKF W 608), motionindustries.com |
| ISO 7380-1 M3: cabeça Ø 5,7 máx / 5,4 mín; altura 1,65 máx / 1,40 mín. ISO 7380-2: cabeça 5,2, flange Ø 6,9 | Concordante | fasten.it, Engineers Edge |
| Inserto ruthex RX-M3x5.7: D1 4,6 (externo), D2 3,9 (interno), D3 (furo) 4,0, L 5,7, parede mínima 1,6 | Ficha do fabricante reproduzida pela loja | 3djake (listagem do produto) |
| Tolerância de FDM: ±0,5 % com piso de ±0,5 mm (Hubs, citado por Sovol e Wevolver); ±0,2 a 0,5 mm na prática; ±0,1 a 0,3 mm em máquina calibrada (Zbotic); ±0,2 (UConn) | Concordante na ordem de grandeza | Sovol, Wevolver, Zbotic, UConn |
| Portaria Inmetro 302/2021 (brinquedo): assinada 12/07/2021, publicada 14/07/2021, em vigor 02/08/2021; anexos I a III; modelos de certificação 1b, 2 e 5; revoga a 563/2016 a partir de 01/01/2022 (Intertek); 108/2005 e 369/2007 revogadas em 01/07/2025; notificada à OMC (G/TBT); nenhuma portaria de brinquedo mais nova achada até 20/10/2026 | Concordante | certificadoras, Intertek, notificação G/TBT |
| ABNT NBR NM 300: partes 1 a 6 (segurança mecânica e física; inflamabilidade; migração de elementos químicos; experiências químicas em partes 4 e 5; ftalatos na 6); catálogo da ABNT mostra edição de 07/2011 com errata de 06/2021; o RTQ do Inmetro cita as edições de 2004 | Divergente na edição: dúvida para o MURDOCK | catálogo da ABNT, RTQ do Inmetro |
| Portaria Inmetro 231/2026: assinada 13/04/2026, publicada no DOU em 05/05/2026 (Legisweb); lâmpadas LED **e luminárias**; etiqueta ENCE; transição de 18 meses para fabricantes, 6 para quem já era certificado e 48 para o varejo (Cenário Energia, Atlas Público) contra outras datas numa reportagem de junho de 2026 (SBT); sucede a Portaria 69/2022 | Existência e abrangência concordantes; prazos divergentes | TÜV Rheinland, Cenário Energia, Atlas Público, Legisweb, FAQ do MME (gov.br) |
| Lei 10.826/2003: os crimes estão nos artigos 12 a 21 | Um artigo de 2026 | Migalhas |

## 4. Não consegui abrir (fica [NÃO CONFIRMADO] ou [SECUNDÁRIA] até a próxima rodada)

Lista pronta de URLs para a próxima rodada (endereço a confirmar onde está marcado):

- P1S, página oficial: `https://wiki.bambulab.com/en/p1/manual/unboxing-p1s` (a confirmar) e `https://bambulab.com/en/p1`; loja: `https://store.bambulab.com/products/p1s` (a confirmar). O que conferir: bico de fábrica (inox), 300 °C, 100 °C, área de exclusão em texto, aquecedor de câmara (não há).
- Fichas técnicas dos filamentos (TDS/SDS): `https://store.bambulab.com/` (PLA Basic, PLA Matte, PETG Basic, PETG HF, ASA, TPU 95A HF). O que conferir: HDT e Vicat, densidade, faixa de bico e mesa, secagem.
- ISO 273:1979 (furos de passagem): `https://www.iso.org/` (buscar "ISO 273"). O que conferir: séries fina, média e grossa de M3 a M8.
- SKF 608: `https://www.skf.com/` (produto 608). O que conferir: 8 × 22 × 7, chanfro.
- ruthex RX-M3x5.7: `https://www.ruthex.de/` (ficha do inserto M3). O que conferir: furo 4,0 e parede 1,6; e a ficha do M4.
- Tolerância de FDM: `https://www.hubs.com/knowledge-base/dimensional-accuracy-3d-printed-parts/` (a confirmar) e `https://www.protolabs.com/`.
- Portaria Inmetro 302/2021 e 231/2026: `https://www.gov.br/inmetro/pt-br` (legislação e regulamentos técnicos). O que conferir: texto, vigência, prazos de transição da 231/2026 e se "placa luminosa com LED" é luminária.
- Lei 10.826/2003: `https://www.planalto.gov.br/ccivil_03/leis/2003/l10.826.htm`. O que conferir: artigos 12 a 21.
- CDC: `https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm` (art. 49). Decreto 7.962/2013: `https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm`.
- 16 CFR 1501.4: `https://www.ecfr.gov/current/title-16/chapter-II/subchapter-C/part-1501`. O que conferir: cilindro 31,7 mm e alturas 25,4 a 57,1 mm.
- ABNT NBR NM 300: `https://www.abntcatalogo.com.br/` (buscar "NM 300"). O que conferir: edição vigente de cada parte.

## 5. Buscas previstas que não rodaram (cota do ambiente esgotada)

Página da P1S com a citação do bico; texto dos artigos da Lei 10.826; jurisprudência sobre arma impressa em 3D; 16 CFR 1501.4; ISO 273; SKF 608; ficha da ruthex; Hubs (tolerância); fichas de PETG e ASA; detalhe da revogação da 563/2016; portaria de brinquedo mais nova; prazos da 231/2026 no texto oficial; tabela de filamentos do wiki da Bambu.

## 6. Execução da bateria (resumo; detalhe em `3D_MAKER_v1_7_bateria.md`, seção "Execuções")

2026-10-20, estado **simulado**, 1 repetição, pelo mesmo revisor que escreveu os casos: 21 casos, 19 julgados, 17 passaram, 2 parciais (casos 2 e 14, por número que só o Matheus tem), 0 reprovados, 2 reservados (20 e 21) não executados. Nenhuma falha impeditiva. Desvios: não rodou em plataforma; os arquivos dos casos 4, 13 e 16 foram descritos em texto.
