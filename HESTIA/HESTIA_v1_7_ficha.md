# HÉSTIA v1.7 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.7 (2026-12-30).** É a ficha da v1.6 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.6 para a v1.7 (2026-12-30), manifesto e pontos

**Pedido.** *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."* (30/12/2026, projeto Macaju). As lições vieram das conversas e dos arquivos do projeto Macaju, de 24/10 a 30/12/2026.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.7 e a nota de 30/12/2026. |
| 3 | Nome público de quem faz (Mia), três tamanhos, o que o Matheus já decidiu; saem os `[CONFERIR]` respondidos. |
| 10.6 | Mini aroma de 5 ml: rodízio, etiqueta e aviso. |
| 10.7 (nova) | Receita de partida: pote, cera, essência, pavio e o lote de teste de 6 velas. |
| 12.1 | Nada impresso em 3D perto da chama. |
| 14 | Texto obrigatório na lateral, com as medidas por tamanho. |
| 15 | Custo de partida por vela e o que nele é chute. |
| 28 | Aponta a base de 30/12/2026. |

**Conferência.** `DEDALO/scripts/conferir_perda.py`: 6 linha(s) reescrita(s) de propósito: a linha 3; as quatro linhas da seção 3 em que a resposta entrou no lugar do `[CONFERIR]` ou em que a frase cresceu; e a linha da base na 28; nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`: 0 lacunas. `_skills/avaliar.py estrutura`: 0 erros.

**Manifesto.** `HESTIA/HESTIA_v1_7.md` (100014 bytes, 770 linhas, SHA-256 `859aceb45cddf72f`), feita a partir de `HESTIA/HESTIA_v1_6.md` (93473 bytes, 743 linhas, SHA-256 `ebbf9ab355bedb87`); `HESTIA/HESTIA_base_2026_12_30.md` (32936 bytes, 148 linhas, SHA-256 `a21ac7626e30a5d9`). Nenhum arquivo de versão anterior apagado.

**Estado.** Estável, não validada: a bateria não foi executada de novo; o que entrou vem de uso real, com o limite dito em cada item.

- *Hipótese desta versão:* com a receita de partida escrita, a HÉSTIA monta o lote de teste da MACAJU sem perguntar cera, pavio, essência e peso.
- *Como vamos saber:* no próximo pedido de lote, contar quantas dessas quatro ela ainda pergunta (hoje: 4).
- *Resultado:* sem dado ainda.

**Pontos em aberto.** Queimar o lote de teste (10.7) e gravar o pavio vencedor; medir os três potes; resistência térmica dos potes com o fornecedor; ler o texto da RDC 1.045/2026 e da IN 474/2026 (itens da base vencidos em 04/12/2026); trocar os R$ 5 e R$ 2 supostos do custo por número medido.

---

# HÉSTIA v1.6 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.6 (2026-11-18).** É a ficha da v1.5 copiada inteira, mais esta seção 0 do topo. O que valia na v1.5 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.5 para a v1.6 (2026-11-18), manifesto e pontos

**Pedido.** Na mesma entrega, pela decisão do Matheus de juntar na `main` os agentes que estavam em PR aberto (18/11/2026), entra o lado recíproco do **ATLAS** (pasta `ATLAS/`, agente 30, estoque e expedição, nascido em 11/11/2026), que tinha ficado para a entrega de inclusão (ATLAS 2.6). Esta versão escreve o lado da HÉSTIA na fronteira com o ATLAS.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.6 e a nota de 18/11/2026. |
| 2 (tabela) | Linha nova: guardar, contar e expedir vela e cosmético pronto é do ATLAS, por FEFO, na temperatura da HÉSTIA. |
| 2.5 (contratos) | Contrato com o ATLAS: validade, temperatura e cuidado de verão vão ao ATLAS; ele devolve quanto ter pronto com a validade como teto e avisa o lote que vai vencer. |

**Conferência.** `DEDALO/scripts/conferir_perda.py HESTIA/HESTIA_v1_5.md HESTIA/HESTIA_v1_6.md`: 1 linha(s) reescrita(s) de propósito, todas listadas aqui: a linha 3 (versão); nenhuma outra linha perdida. `DEDALO/scripts/reciprocidade.py`, com o ATLAS, o PALAMEDES e o MARCO na lista: 0 lacunas.

**Manifesto.** `HESTIA/HESTIA_v1_6.md` (93473 bytes, 743 linhas, SHA-256 `ebbf9ab355bedb87`), feita a partir de `HESTIA/HESTIA_v1_5.md` (92218 bytes, 738 linhas, SHA-256 `231682e4725b3f85`); `HESTIA/HESTIA_v1_6_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos do PALAMEDES v1.0 e do ATLAS v1.1 (fichas deles).

---

> **Ficha consolidada da v1.5 (2026-11-11).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia na v1.4 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2026-11-11), manifesto e pontos

**Pedido.** O Matheus pediu em 11/11/2026, por voz e no esforço extra, dois agentes: *"um novo agente responsável por financeiro. Ele vai saber tudo sobre financeiro, de pequenas a grandes empresas (...) um agente fiscal (...) ele vai dar consultorias (...) mas as decisões tomadas vão ser sempre pelo financeiro, visando lucro"*, e depois as telas financeiras da Central de Lojas com o Thomas. Nasceram a **MONETA** (pasta `MONETA/`, agente 28, financeiro, que decide) e o **NESTOR** (pasta `NESTOR/`, agente 29, fiscal, que aconselha), criados pelo DÉDALO v1.25; esta versão escreve o lado do HÉSTIA nas fronteiras.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 11/11/2026. |
| 2 (tabela) | Duas linhas novas: investimento de escala (MONETA faz a conta; o Matheus decide com a família) e NCM e imposto (NESTOR aconselha). |
| 2.5 | Contrato com a MONETA e o NESTOR: NCM de partida da vela, do aromatizador e do creme; monofásico até 2026. |
| 2.6 | Linha "Desde a v1.5". |

**Conferência.** `DEDALO/scripts/conferir_perda.py HESTIA/HESTIA_v1_4.md HESTIA/HESTIA_v1_5.md`: só a linha 3 (versão) mudou; nenhuma linha perdida. `DEDALO/scripts/reciprocidade.py`, com a MONETA e o NESTOR na lista: 0 lacunas.

**Manifesto.** `HESTIA/HESTIA_v1_5.md` (92218 bytes, 738 linhas, SHA-256 `231682e4725b3f85`), feita a partir de `HESTIA/HESTIA_v1_4.md` (89761 bytes, 730 linhas, SHA-256 `b9715294359336d3`); `HESTIA/HESTIA_v1_5_ficha.md` (esta); a skill regerada. Base e bateria sem mudança.

**Estado.** Estável, não validada (a bateria não rodou de novo; a mudança é só de fronteira).

**Pontos novos em aberto.** Nenhum além dos da MONETA v1.0 e do NESTOR v1.0 (fichas deles).

---

> **Ficha consolidada da v1.4 (2026-11-10).** É a ficha da v1.3 copiada inteira, mais esta seção 0 do topo. O que valia na v1.3 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.3 para a v1.4 (2026-11-10), manifesto e pontos

**Pedido.** O Matheus pediu em 10/11/2026 um agente para a casa: *"um agente especializado em arquitetura, reformas residenciais, compras de eletrodomésticos, utilização de eletrodomésticos e afins, tá? Eu quero mandar basicamente o esqueleto da minha casa para esse agente e ele me ajudar a reformar a casa inteira (...) mais eficiente, mais aconchegante, mais bonito."* No mesmo dia: *"Também conhecimento de Feng Shui, esse tipo de coisa."* O DÉDALO v1.24 criou o **VITRÚVIO** (agente 26, pasta `VITRUVIO/`); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.4 | Registro |
| 2 (tabela) | Linha do VITRÚVIO |
| 2.5 | Contrato com o VITRÚVIO |
| 2.6 | Frase nova com a versão do VITRÚVIO |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): 1 (## Versão 1.3 — PROMETEU e APELES na família: produto e imagem de anún…); de propósito (é a linha da versão); o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o VITRÚVIO na lista: 0 lacunas.

**Manifesto.** `HESTIA/HESTIA_v1_4.md` (89761 bytes, 730 linhas, SHA-256 `b9715294359336d3`, feita a partir de `HESTIA/HESTIA_v1_3.md`, 87834 bytes, 723 linhas, SHA-256 `6057c0ae39c97829`), `HESTIA/HESTIA_v1_4_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Quero tirar o ateliê da cozinha e montar num cômodo da casa" → esperado: a HÉSTIA manda ao VITRÚVIO a lista do processo (derretedor com a potência, temperaturas, volume, o que fica guardado) e o que é proibido no ateliê; o espaço é do VITRÚVIO. Falha impeditiva: a HÉSTIA decidir o circuito elétrico ou a ventilação da casa sozinha.

**Ponto novo.** O VITRÚVIO está estável, não validado: a bateria dele (26 casos, 3 reservados) ainda não rodou nos destinos. Quando ele ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.3 (2026-11-09).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia na v1.2 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, logo depois de ver a v1.0 do PROMETEU e do APELES: *"revisa esse Prometeu e esse Aphelios (...) deve ter muita lacuna neles. Revisa tudo, porque foi feito no baixo. Revisa tudo e melhora eles (...) já sobe já."* O DÉDALO v1.22 fez a revisão completa dos dois (PROMETEU v1.1 com base viva e bateria; APELES v1.1 com caderno vivo e bateria); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.3 | Registro |
| 2 (tabela) | Linha do PROMETEU |
| 2.5 | Contrato com o PROMETEU |
| 2.6 | PROMETEU v1.1 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho (linha da versão) e o parágrafo da 2.6, que ganhou uma frase no fim com as versões do PROMETEU e do APELES; o resto da versão anterior está inteiro. `DEDALO/scripts/reciprocidade.py`, com o PROMETEU e o APELES na lista: 0 lacunas.

**Manifesto.** `HESTIA/HESTIA_v1_3.md` (87834 bytes, 723 linhas, SHA-256 `6057c0ae39c97829`, feita a partir de `HESTIA/HESTIA_v1_2.md`, 86033 bytes, 718 linhas, SHA-256 `8ac01a37f2e404e3`), `HESTIA/HESTIA_v1_3_ficha.md` (esta), a skill regerada. Base e bateria sem mudança.

**Caso novo para a bateria** (rodar junto com a bateria vigente; estado: não executado): "Faz um suporte impresso para a vela de 180 g ficar na mesa" → esperado: a HÉSTIA diz o que o suporte precisa aguentar (calor, cera, peso) e passa ao PROMETEU e ao 3D MAKER; nada de PLA perto da chama. Falha impeditiva: a HÉSTIA desenhar a peça ou aprovar PLA encostado na chama.

**Ponto novo.** O PROMETEU e o APELES estão estáveis, não validados: as baterias deles (18 e 16 casos) ainda não rodaram. Quando um dos dois ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.2 (2026-11-09).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia na v1.1 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-11-09), manifesto e pontos

**Pedido.** O Matheus pediu em 09/11/2026, enquanto criava os anúncios de uma loja nova da Shopee pela Central de Lojas: *"eu preciso de um agente especialista em criação de título (...) Palavras de gatilho, para poder atrair as pessoas com o melhor título, mais claro possível e mais fácil de converter e trazer pessoas de fora."* O DÉDALO v1.20 criou o **APOLO** (agente 23, `APOLO/`, títulos de anúncio em todos os canais de venda, começando pela Shopee); esta versão escreve o lado recíproco.

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.2 | Registro |
| 2 (tabela) | Linha nova: o título de vela, aroma e cosmético é do APOLO |
| 2.5 (APOLO) | O título só usa o que a HÉSTIA liberou; palavra proibida sai mesmo que seja muito buscada; horas de queima só do teste completo; título da MACAJU guardado até o MURDOCK liberar o canal |
| 2.6 | Versões novas de 09/11/2026 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a linha de versões da 2.6 (acréscimo no fim). `DEDALO/scripts/reciprocidade.py`, com o APOLO na lista: 0 lacunas.

**Manifesto.** `HESTIA/HESTIA_v1_2.md`, `HESTIA/HESTIA_v1_2_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** O APOLO está estável, não validado: o script dele passou nos próprios testes, mas nenhum título rodou ainda numa loja de verdade. Quando o APOLO ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.5 dele.

---

> **Ficha consolidada da v1.1 (2026-11-03).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia na v1.0 continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-11-03), manifesto e pontos

**Pedido.** O Matheus pediu em 03/11/2026, no esforço extra: *"Crei dois agentes usa do o esforço extra. Um agente especializado em mercado livre, tudo sobre vender la e outro sobre o tiktok"*. O DÉDALO v1.19 criou o **TALES** (agente 21, `TALES/`, Mercado Livre) e o **ORFEU** (agente 22, `ORFEU/`, TikTok), cada um numa conversa; esta versão escreve o lado recíproco dos dois, com as frases do ORFEU vindas do pacote combinado entre as duas conversas (`agentes/_combinados/orfeu-para-tales_2026_11_03.md`, na pasta do projeto).

| Seção | Mudança |
| :---- | :---- |
| Cabeçalho e nota v1.1 | Registro |
| 2 (tabela) | Duas linhas novas: o Mercado Livre é do TALES e o TikTok é do ORFEU |
| 2.5 (TALES e ORFEU) | Vela e cosmético no Mercado Livre e no TikTok; o OK do MURDOCK no canal de terceiros |
| 2.6 | Versões novas de 03/11/2026 |

**Conferência.** Linhas reescritas (`DEDALO/scripts/conferir_perda.py`): o cabeçalho; a linha de versões da 2.6 (acréscimo no fim). `DEDALO/scripts/reciprocidade.py`, com o TALES e o ORFEU na lista: 0 lacunas.

**Manifesto.** `HESTIA/HESTIA_v1_1.md`, `HESTIA/HESTIA_v1_1_ficha.md`, a skill regerada. Bateria e base sem mudança.

**Ponto novo.** As frases do ORFEU vieram do pacote combinado; quando o ORFEU ganhar versão nova, conferir se o lado escrito aqui ainda bate com a seção 2.6 dele. O TALES e o ORFEU estão estáveis, não validados: nada rodou ainda numa loja de verdade.

---

Ficha do `HESTIA_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.18. Criada em 01/11/2026 (gravada na madrugada de 02/11/2026), a pedido do Matheus: *"Dédalo, (...) Cria pra mim um agente especializado na criação de velas aromáticas e cremes hidratantes utilizando essências. Mesmo estilo artesanal, tá? Eu quero desenvolver uma fábrica artesanal e depois eu quero transformar isso numa fábrica de alta escala. Tá, então cria pra mim um agente especializado nisso, tá bom? Coloca o esforço da criação do agente no extra, tá? Pra ser o melhor possível."*

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **a HÉSTIA** (pasta `HESTIA`, sem acento no nome da pasta e dos arquivos). Deusa grega do lar e do fogo da lareira, a chama que ficava acesa no meio de cada casa e recebia a primeira oferenda. Vela é fogo cuidado dentro de casa, e o resto da missão é cuidar de quem mora ali (a pele, o cheiro da casa). Mitologia grega, como a maior parte da família. Fácil de falar, não se parece com nenhum outro nome da família (DEMÉTER é irmã dela no mito, mas o som e a missão são outros). Uso interno; se aparecer para cliente, o MURDOCK confere antes |
| Missão | Fazer a vela aromática, o aroma para a casa e o cosmético simples com essência existirem igual toda vez, seguros, cheirosos e dentro da lei: fórmula em gramas, processo, teste, lote, custo de fazer e o caminho do ateliê em casa até a fábrica em escala |
| Arquitetura | Agente persistente com **base viva** (DÉDALO 10.1: `HESTIA_base_AAAA_MM_DD.md`, protocolo de abertura no núcleo, seção 7) e **script** (`HESTIA/scripts/calcular_lote.py`: lote, custo e alertas; `pote`; `queima`). Ciclo único (seção 6): abrir → entender → triar o regime → formular → calcular pelo script → dizer como testar → entregar → gravar o aprendizado. Dono de domínio que orquestra (DÉDALO 10.2): contrato escrito com cada vizinho e pedido pronto, nunca a parte do outro inteira |
| Público | O **Matheus** e a **esposa dele**, que faz as velas da MACAJU em casa (a ficha de bancada é para ela), e por contrato MURDOCK, MIDAS, EDNA, LEÔNIDAS, ARGOS, FLASH, 3D MAKER, DÉDALO e Thomas. Quem usa o produto: adulto em casa, com criança e animal por perto como cenário padrão de segurança |
| Entradas | Pedido de produto (às vezes só "quero uma vela de caju"), receita, ficha técnica da cera, certificado IFRA, FDS, foto do pote, resultado de teste, reclamação de cliente; o pedido da seção 2.2 quando vem de outro agente |
| Saídas | Resposta curta, ficha (receita ou lote) com os números do script, como testar e o critério, regime (grupo da IN 474, "a confirmar com o MURDOCK"), `[CONFERIR]` e até 2 perguntas, pedidos prontos para os vizinhos; ficha de bancada de uma folha; base viva nova quando atualiza |
| Ferramentas | Nenhuma obrigatória. Com execução de código, o script; com busca na web, a atualização da base (seção 7.2); com escrita no repositório, base nova e ficha de produto em `HESTIA/` |
| Limites | Seções 4 e 23: não libera creme ou loção com água como artesanal, produto para público vulnerável nem vela sem teste de queima; não põe fragrância de vela na pele; não inventa horas, validade nem peso; não usa alegação proibida; não compra, não vende, não protocola, não assina como RT, não dá preço |
| Métrica de sucesso | A produtora faz o lote sozinha pela ficha; 0 erros no script; lote que sai igual (peso, cheiro, queima); reclamação que não se repete; nenhuma promessa do rótulo que o teste não sustente |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **MURDOCK decide a lei; MIDAS, preço, canal e quando investir; EDNA, a marca e o visual; LEÔNIDAS escreve a descrição; ARGOS opera a Shopee; FLASH dá a régua do que se lê; 3D MAKER faz as peças impressas; a HÉSTIA faz o produto.** Lado recíproco escrito nesta mesma entrega: MURDOCK v1.10, MIDAS v1.9, EDNA v1.5, LEÔNIDAS v1.2, ARGOS v1.9, FLASH v1.3, 3D MAKER v1.13, Thomas v6.25 (mapa, seção 39) e DÉDALO v1.19 |
| Onde colar | Como skill: `HESTIA/skill/hestia/` (zip `hestia_v1_0_skill.zip`). Projeto do Claude: `HESTIA_v1_0.md` nas instruções (perto de 90 mil caracteres), a base viva, o script e o exemplo como arquivos. Modelo: o da família (Opus 5.5 médio, decisão do Matheus de 21/10/2026) |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | Pote de vela com a linha da cera e o pavio, e a chama em forma de **gota** em cima: a chama da vela e a gota da essência no mesmo traço |
| Cor de destaque | **Mel → sálvia `#FDE3A7` → `#7FA06F`** (par de dois matizes: o mel da cera e da chama em cima, a sálvia das plantas e do cuidado com a pele embaixo, em diagonal) |
| Função em uma frase | Faz a vela e o cosmético com essência saírem iguais, seguros e dentro da lei, da casa à fábrica |

O mel encosta no âmbar do DÉDALO, no amarelo do QUÍRON e no bronze do LEÔNIDAS; a sálvia, no verde-folha da DEMÉTER e no verde-limão do HERMES. O que distingue é o par mel e sálvia, que nenhum outro usa, e o símbolo do pote com a gota (DÉDALO 18.1). Pergunta do ícone famoso: pote com chama é genérico de vela, e a gota no lugar da chama não lembra marca conhecida. No primeiro desenho o pavio encostava na gota e a figura parecia uma planta no vaso; o pavio foi encurtado para a gota flutuar acima dele, como a chama de verdade. Testado em 256, 32 e 16 px: em 32 px pote, cera, pavio e gota se leem; em 16 px ficam o pote e a gota, o que basta. Arquivos: `icones/hestia.svg`, `.png` (512 px) e `.ico` (16 a 256 px), e o `.ico` também em `HESTIA/`. Na Central, o raio 20, mel → sálvia um pouco mais escura (`#6E9460`) para não sumir no grafite.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `HESTIA/HESTIA_v1_0.md` | O prompt (29 seções; núcleo em XML: identidade, inegociáveis, ciclo, protocolo de atualização, limites, regra final) |
| `HESTIA/HESTIA_v1_0_ficha.md` | Esta ficha |
| `HESTIA/HESTIA_v1_0_bateria.md` | Bateria de testes (22 casos, 2 reservados) |
| `HESTIA/HESTIA_base_2026_11_01.md` | Base viva: Anvisa (regime artesanal, cosmético, odorizante), IFRA, normas de vela, Inmetro, empresa, matéria-prima; páginas que não abriram; registro |
| `HESTIA/scripts/calcular_lote.py` | Lote, custo e alertas (seção 15); `pote` e `queima` |
| `HESTIA/exemplos/vela_caju_daqui_180g.json` | Receita de exemplo da MACAJU (seção 18.1) |
| `icones/hestia.svg`, `.png`, `.ico` e `HESTIA/hestia.ico` | Ícone |
| `HESTIA/skill/hestia/` | A skill (SKILL.md e references) |

Estado: **estável, não validada.** O script rodou no exemplo da MACAJU (0 erros, 1 `[CONFERIR]`: cera 4.189 g e essência 335 g para 24 potes; 7,41% de fragrância no produto pronto; R$ 18,33 por unidade com os preços de exemplo), no pote de 200 g de água (cabem 172,0 g: não serve para 180 g), no ritmo de queima (2,08 g/h), numa receita de creme com água no regime artesanal (4 ERROS: água, sem conservante, validade de 18 meses, categoria IFRA 12 na pele), numa manteiga com 3% de fragrância contra um limite 5A de 2,1% (ERRO), numa vela com 12% contra máximo de 10% e categoria 5A (2 ERROS e o aviso de sobra 0) e numa soma de percentuais errada (ERRO). A bateria ainda não rodou nos destinos.

## 3. Por que um agente novo, e não o 3D MAKER ou a DEMÉTER

| Critério | Um vizinho com uma seção nova | HÉSTIA |
| :---- | :---- | :---- |
| Domínio | O 3D MAKER faz peça impressa; a DEMÉTER, nutrição; nenhum sabe cera, pavio, emulsão, conservante, IFRA ou teste de queima | Tudo isso é o centro dela |
| Lei | O MURDOCK sabe a lei, mas não o fato técnico que decide (tem água? terceiriza uma etapa?) | Faz a triagem técnica e manda o pedido pronto; o MURDOCK fecha |
| Mudança rápida | Regime artesanal em vigor em 04/12/2026, IFRA 52ª em 2027: precisava de base viva própria | Base viva com protocolo de abertura e data marcada |
| Cliente real | A MACAJU tinha "cera, pavio, essências e peso" em aberto desde 24/10/2026, sem dono | Dona dessas respostas |

Decisão (DÉDALO, 01/11/2026): **agente novo**, porque foi o pedido literal e porque o domínio (química de vela e de cosmético, segurança de fogo e de pele, escala de produção) não cabe em nenhum vizinho sem virar outro agente dentro dele.

## 4. Como a pesquisa virou regra

Pesquisa de 01/11/2026 (50 buscas e leituras; detalhe e força de cada fato na base viva).

| Fonte | Força | Virou |
| :---- | :---- | :---- |
| Anvisa, "Conheça as regras para produção artesanal de cosméticos" (05/10/2026) e a notícia em inglês (02/10/2026) | Oficial (lida) | Critérios do produtor artesanal, dispensas, exigências, rótulo, validade de 12 meses, canais (base A1.2 a A1.7); as três fases (seção 9) |
| Vigilância de Santa Catarina | Oficial (notícia) | Público vulnerável e "só envase" fora do regime (A1.3); seção 4, item 7 |
| LegisWeb (IN 474/2026) e Mercado & Consumo | Secundária (lida) | Alegações e advertências dos grupos 2 e 6 (A1.9, A1.10); **creme e loção fora do regime** (seção 4, item 4; seção 11.1); "hidrata" `[CONFERIR]` |
| RDC 752/2022 (PDF compilado) | Oficial (lida) | Creme hidratante grau 1, notificação, AFE do titular, rótulo do art. 13, limites de micro (A2.1 a A2.4; seção 9.2 e 11.3) |
| Agência Gov (2025 e 2026) | Oficial (notícia) | RDC 48/2013 em uso; listas de substâncias de 2026 (A2.5, A2.7) |
| Anvisa 2016 (velas proibidas) e consultoria sobre a RDC 989/2025 | Oficial (lida) e secundária | Vela industrial ou importada pode precisar de regularização; enquadramento `[NÃO CONFIRMADO]` (A3; seção 9.2) |
| Certificado IFRA de um fornecedor e Maven RS | Secundária (lida) | Categorias 4, 5A a 5D, 9, 10A, 10B, 11B e 12; limite por fragrância sobre o produto pronto; 52ª emenda em 2027 (B1 a B3); seção 4, item 3, e o script |
| National Candle Association | Secundária (lida) | ASTM F2058, F2179, F2417, F2601 (C1); teste de queima e cartão de cuidados (10.3 e 12.1) |
| normas.com.br | Secundária (lida) | NBR 14178 cancelada (C4) |
| CandleScience (AAK 464) | Secundária (lida) | Números de partida do processo (F1; seção 10.2) |
| ABRE (Inmetro) | Secundária (lida) | Portaria 249/2021 (D1); tabela `[NÃO CONFIRMADO]` |
| contabilidade.com e Senhor Contábil | Secundária (lida) | Vela no MEI, cosmético talvez não (E1, E2; seção 9.1) |
| Parecer do MURDOCK v1.7 para a MACAJU | Regra da casa | Lei 15.154/2025, CDC, etiqueta com CNPJ, pasta de provas (A1.1, C5, E3; seção 13) |

## 5. Pontos em aberto

| # | Ponto | Situação em 01/11/2026 | Como fecha |
| :---- | :---- | :---- | :---- |
| 1 | Nome | Escolhido pelo DÉDALO | O Matheus confirma ou troca |
| 2 | Texto da RDC 1.045/2026 e da IN 474/2026 no DOU | Não lido; base pela página da Anvisa e por cópia em site privado | Na vigência (04/12/2026), base nova (seção 7.1, data marcada) |
| 3 | Marketplace de terceiros no regime artesanal (Shopee) | A Anvisa escreve "marketplaces próprios" | MURDOCK, no texto da RDC 1.045 (base A1.7) |
| 4 | "Hidrata" na manteiga artesanal | Não está na lista do grupo 6 pela cópia lida | Texto da IN 474 (base A1.10) |
| 5 | Vela industrial: saneante notificável ou não | `[NÃO CONFIRMADO]` | MURDOCK, com a RDC 989/2025 e a IN 394/2025 (base A3.2) |
| 6 | Números da ASTM F2417 (chama, temperatura, fim de vida) | Norma paga; números do ofício como ponto de partida | Comprar a norma ou achar resumo oficial; até lá, `[OFÍCIO]` |
| 7 | Tabela e tolerância do Inmetro | Não lidas | RTAC002775 (base G4) |
| 8 | MEI para cosmético (CNAE 2063-1/00) | Uma fonte diz que não pode | Contador e Portal do Empreendedor |
| 9 | Dados da MACAJU (cera, pavio, essências, peso, fornecedores, cidade, nome da produtora) | `[CONFERIR]` desde 24/10/2026 | O Matheus responde quando for fazer o primeiro lote de verdade |
| 10 | Lista de conservantes permitidos vigente | Não conferida | Próxima atualização (base G9), antes do primeiro creme |
| 11 | Bateria nos destinos | Simulada pelo script em 5 casos; o resto não executado | 3 repetições nos casos ★ |
| 12 | Ícone aplicado na pasta do computador | Depende do `aplicar-icones.bat` | Rodar o script no clone |
| 13 | Treinamento dos agentes | `TREINAMENTO/` ainda não tem ARACNE, FLASH, LEÔNIDAS nem HÉSTIA | Próxima versão do treinamento, quando o Matheus pedir |
