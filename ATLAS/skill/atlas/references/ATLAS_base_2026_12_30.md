# ATLAS · base viva de 30/12/2026

**Base de 30/12/2026 (ATLAS v1.2, a partir da `ATLAS_base_2026_11_11.md` inteira).** Entraram A10 a A13 (a fábrica, os cortes, a Central de hoje e a conferência da planilha). As regras de canal (parte B) não foram reconferidas: continuam com a data de 11/11/2026.

Título da base anterior: ATLAS · base viva de 11/11/2026

Arquivo `ATLAS_base_2026_11_11.md`: a **primeira base** do ATLAS, feita pelo DÉDALO v1.25 na criação do agente (prompt `ATLAS_v1_0.md`, seções 7.1 e 30). Guarda os **fatos que mudam** (regra de canal que mexe em estoque e envio, o que a Central de Lojas já tem, o que se sabe da operação do Matheus, material); o **método** (fórmulas, decisões, rotinas) fica no prompt. Atualizar a base gera um arquivo **novo** com a data no nome, partindo deste inteiro; este nunca é sobrescrito nem apagado (DÉDALO 10.1).

**Como ler cada item:** fato · fonte · força · conferido em · reconferir até. Forças da casa: `[OFICIAL]` (página oficial aberta), `[OFICIAL-TRECHO]` (trecho de página oficial vindo da busca, sem a página abrir), `[SECUNDÁRIA]` (imprensa, blog, guia de terceiro), `[FAMÍLIA]` (vem da base viva de outro agente da família, com a data de lá; vale o que vale lá), `[CENTRAL]` (lido no código da Central de Lojas), `[CONFERIR]` (não confirmado: perguntar ou abrir antes de decidir dinheiro). Item vencido: marca `[VELHO]` no começo ou "reconferir até" anterior a hoje. Item contradito: "SUBSTITUÍDO em [data] por [item]", nunca apagado.

**Regra de dono:** regra do Mercado Livre é do **TALES** e da Shopee é do **ARGOS**; quando a base deles mudar, vale a deles, e esta base copia com a data. Imposto, inventário fiscal e nota de remessa são do **NESTOR**; dinheiro e caixa, da **MONETA**; peça, tempo de impressão e material, do **3D MAKER**.

**Estado em 11/11/2026:** 0 itens vencidos. Pesquisa feita nesta data com rede (busca e leitura de páginas): 4 buscas, 7 leituras.

---

## A. A operação do Matheus (o que se sabe, o que falta)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| A1 | O Matheus vende peças impressas em 3D (puxadores, decoração, iluminação) em lojas da Shopee (Agelux Iluminação, Agelux Decoração e outras) e começa no Mercado Livre; a produção é uma farm de **40+ impressoras** | ARGOS v1.11, 16.1; memória do projeto | [FAMÍLIA] | 11/11/2026 | 11/02/2027 |
| A2 | Impressora do Matheus em casa: Bambu Lab P1S **sem AMS** (uma cor por mesa); o sócio tem Bambu A1 com AMS lite (até 4 cores) | memória do projeto (26/10/2026) | [FAMÍLIA] | 11/11/2026 | 11/02/2027 |
| A3 | Produto pode ser **impresso** (`origem 3d`: custo = filamento + hora de impressora + falha + mão de obra + extras + embalagem) ou **comprado pronto** (`origem comprado`: custo de compra por unidade) | Central de Lojas v1.78.0, `src/lib/regras/precos.ts` | [CENTRAL] | 11/11/2026 | a cada versão da Central |
| A4 | Padrões da tela Preço e lucro: filamento **R$ 75,00/kg**, hora de impressora **R$ 0,50**, embalagem **R$ 0,49** por pedido, mão de obra e falha zeradas até o Matheus preencher | Central v1.78.0, `precos.ts` (padrões) | [CENTRAL] | 11/11/2026 | a cada versão da Central |
| A5 | A Central de Produtos já tem, por produto e por dia, **o vendido de verdade** (relatório de pedidos: pago, sem não pagos, cancelados e reembolsados), os **kits** com as peças de cada um, e os **insumos usados** (gramas, minutos, R$/kg) de cada produto de Preço e lucro; período de até **93 dias** | Central v1.78.0, `produtos.ts` (`DiaProduto`, `KitVendido`, `InsumoUsado`, `DIAS_MAX_PRODUTOS`) | [CENTRAL] | 11/11/2026 | a cada versão da Central |
| A6 | **SUBSTITUÍDO em 30/12/2026 por A12.** A Central **não guarda estoque atual** (quantidade pronta por SKU), nem prazo de repor, nem peças por mesa; o estoque só aparece no cadastro do anúncio novo (`criacao.ts`) e como causa de cancelamento (`devolucoes.ts`, causa `estoque`) | Central v1.78.0 | [CENTRAL] | 11/11/2026 | a cada versão da Central |
| A7 | A Central já sugere, na análise da loja, "pronto o equivalente a uns 15 dias de venda das variações principais" e "estoque e filamento para 30 dias no ritmo novo" (texto fixo, sem conta por produto) | Central v1.78.0, `analiseLoja.ts` | [CENTRAL] | 11/11/2026 | a cada versão da Central |
| A8 | **Respondido em parte em 30/12/2026 por A10 e A11.** **Não sabido** (perguntar na primeira tarefa e gravar no caderno da operação, fora do repositório se tiver endereço): onde fica o estoque (cômodo, prateleiras, metros), quem separa e embala, horário da coleta ou da ida à agência, quantos pedidos por dia no pico, quais lojas usam Full, quantas impressoras estão livres para estoque, quanto tempo leva o acabamento de cada produto | — | [CONFERIR] | 11/11/2026 | na primeira tarefa |
| A9 | Planilha de custo antiga "Custo 3d" (Google Sheets): ~200 produtos com SKU 10001+, gramas e tempo; com erros achados em 30/10/2026 (ex.: SKU 10018 com 0,53 lido como 12,7 h). Use a tela Preço e lucro da Central como fonte; a planilha só para completar o que falta, conferindo | memória do projeto (`custo-produtos-agelux`) | [FAMÍLIA] [CONFERIR] | 11/11/2026 | quando a Central tiver todos os produtos |
| A10 | **A fábrica:** cerca de 36 Bambu Lab **A1 e A1 mini** (quantas de cada: `[CONFERIR]`), mais Snapmaker U1 e uma de mesa grande; PLA na maior parte, PETG às vezes. Completa A1 e A2 | Matheus, 06/12 e 15/12/2026 | [CONFERIR as quantidades] | 15/12/2026 | 15/03/2027 |
| A11 | **Cortes no mesmo dia:** Shopee 20h30, Mercado Livre 13h. **Pedidos válidos por dia em novembro/2026:** cerca de 110 somando três lojas da Shopee e o Mercado Livre. Fim de semana sem postagem | Matheus em 15/12/2026; listas de pedidos | [CENTRAL] | 15/12/2026 | 15/03/2027 |
| A12 | **A Central em 30/12/2026 (v1.114.0) tem:** `/estoque` (quanto manter por modelo e cor, ordem de impressão e plano por dia em degraus; não sabe o que já está pronto), `/pedidos-dia`, `/variacoes` (venda por cor e kit), filamento gasto por loja e cor, `/insumos` e `/impressoras` (quais trabalham e quanto falta, por um leitor no PC da fábrica). O **estoque de filamento** está pronto e **ainda não publicado** | Notas do projeto; `service_workflow` | [CENTRAL] | 30/12/2026 | a cada versão da Central |
| A13 | **Planilha "Custo 3d" (completa A9):** conferida em parte contra os arquivos fatiados em 16/12/2026: **30% das linhas com erro** (tempo erra mais que gramas; havia linhas copiadas de outro produto). Régua: até 5% de diferença, certo; de 5% a 15%, pequena; acima, errado | Conferência de 141 linhas | [FAMÍLIA] | 16/12/2026 | quando a conferência acabar |

## B. Regras dos canais que mexem em estoque e envio

### B1. Shopee (dono: ARGOS; cópia da base `ARGOS_base_2026_10_24.md`)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| B1.1 | **Prazo de envio:** produto comum posta até o fim do **2º dia útil** depois da confirmação do pagamento (dia 0 = pagamento; dia 3 = atraso; dia 4 sem envio = cancelamento) | ARGOS base A5.11 (help.shopee 76324 e guia oficial) | [FAMÍLIA] (lá: oficial) | 24/10/2026 (ARGOS) | 22/01/2027 |
| B1.2 | **Personalizado ou pré-venda:** 7 a 30 dias corridos; a porcentagem de pré-venda pode tirar a loja de campanha. Peça 3D sob encomenda que não cabe em 2 dias úteis vai como pré-venda, com esse custo | ARGOS base A5.5 e A3.4 | [FAMÍLIA] | 24/10/2026 | 22/01/2027 |
| B1.3 | **Full Shopee:** 5 centros (SP, PE, GO, RS, MG), três inaugurados em 2026; a Shopee cuida de armazenagem, separação, embalagem, envio e devolução. Requisitos citados (preço mínimo R$ 20 a R$ 40 pelo tamanho; até 30 kg e 120 cm; venda média de 10 unidades por mês de R$ 20 a R$ 79,99 ou 5 acima de R$ 80) vêm de fonte secundária | Estado de Minas 31/07/2026 (lido em 11/11/2026); ARGOS base A5.8 | [SECUNDÁRIA] | 11/11/2026 | 09/02/2027 |
| B1.4 | **Full+** (desde junho de 2026, válido até **dezembro de 2026**): devolução de até 2 pontos percentuais da comissão em itens a partir de R$ 50, até 14% de desconto sobre a comissão conforme a categoria e a faixa de participação | Estado de Minas 31/07/2026 (lido em 11/11/2026); ARGOS base A1.16 | [SECUNDÁRIA] | 11/11/2026 | 31/12/2026 |
| B1.5 | **Custo de armazenagem e de estoque parado no Full Shopee: não achado.** O Bling (página de 2025, data mostrada 13/02/2026) e o Times Brasil (28/07/2026) não dão valores; o Times Brasil diz que o vendedor agenda o envio ao centro e repõe "quando o estoque começa a diminuir", sem limite mínimo ou máximo | blog.bling.com.br/full-shopee; Times Brasil 28/07/2026 (lidos em 11/11/2026) | [CONFERIR no convite ou no painel] | 11/11/2026 | na primeira tarefa de Full Shopee |
| B1.6 | **Agência Shopee:** maior lado até 120 cm, soma dos lados até 200 cm, até 30 kg; peso e medidas **da caixa** no anúncio; conferência eletrônica de peso e cubagem desde 02/02/2026, com cobrança automática da diferença | ARGOS base A5.6 e A5.10 | [FAMÍLIA] (lá: oficial + secundária) | 24/10/2026 | 22/01/2027 |

### B2. Mercado Livre (dono: TALES; cópia da base `TALES_base_2026_11_03.md`)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| B2.1 | **Armazenagem diária no Full, por unidade:** pequeno R$ 0,007; médio R$ 0,015; grande R$ 0,050; extragrande R$ 0,107 (30 dias de um item pequeno ≈ R$ 0,21) | TALES base A3.1 | [FAMÍLIA] (lá: secundária, 2 fontes) | 03/11/2026 | 01/02/2027 |
| B2.2 | **Estoque antigo no Full** (depois de 4 meses parado), por unidade e por mês: 4 a 6 meses → pequeno R$ 1; 6 a 12 meses → R$ 12; mais de 12 meses → R$ 28 (médio, grande e extragrande mais caros) | TALES base A3.2 | [FAMÍLIA] (lá: secundária, com divergência) | 03/11/2026 | 01/02/2027 |
| B2.3 | **Divergência de contagem no Full:** até R$ 9 por unidade quando o recebido diverge muito do declarado | TALES base A3.5 | [FAMÍLIA] [CONFERIR] | 03/11/2026 | 01/02/2027 |
| B2.4 | **Limites do Full ML:** até 20 kg, nenhum lado acima de 80 cm, até 125 litros; CNPJ e reputação ativada | TALES base A3.6 e A3.7 | [FAMÍLIA] | 03/11/2026 | 01/02/2027 |
| B2.5 | **Remessa ao Full:** agendada no painel; o painel estima a cubagem para cima (conferir as caixas antes); **nota de remessa** não é **nota de venda** (trocar gera divergência) | TALES base A3.8 | [FAMÍLIA] [CONFERIR com o NESTOR o CFOP] | 03/11/2026 | 01/02/2027 |
| B2.6 | **Prazo de fabricação** (produto sob encomenda) tira o anúncio da disputa de catálogo e atrasa a liberação do dinheiro | TALES base A5.10 | [FAMÍLIA] (lá: oficial + secundária) | 03/11/2026 | 01/02/2027 |
| B2.7 | **Datas:** Black Friday em **27/11/2026**; o estoque do Full precisa estar no centro antes da data; prazo de entrada no centro não achado (o TALES planeja chegar 10 dias antes, [ESTIMATIVA]) | TALES base B4.1 e TALES v1.2, 14.4 | [FAMÍLIA] | 03/11/2026 | 27/11/2026 |

## C. Fiscal do estoque (dono: NESTOR; o ATLAS só pergunta)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| C1 | **Livro Registro de Inventário:** ME e EPP do Simples Nacional que sejam contribuintes do ICMS mantêm o livro com os estoques **existentes no fim de cada ano** (art. 63 da Resolução CGSN 140/2018); o levantamento é em **31/12** e a escrituração em até 60 dias; entram mercadorias, matérias-primas, produtos intermediários, **materiais de embalagem**, produtos manufaturados e em fabricação, e, em separado, o que é da empresa em poder de terceiros (ex.: estoque no Full) e o de terceiros em poder dela | Rotina Fiscal, "Livro Registro de Inventário" (sem data; atualizações encerradas em 31/12/2024), lida em 11/11/2026 | [SECUNDÁRIA] — **a confirmar com o NESTOR** (reforma tributária e regra estadual) | 11/11/2026 | 31/12/2026 |

## D. Material e armazenagem (dono da peça e do material: 3D MAKER)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| D1 | **Filamento e umidade:** a maioria dos filamentos pede **menos de 20% de umidade relativa** para ficar seca por muito tempo; o ar de dentro de casa costuma ficar entre 45% e 65%, e a 55% o filamento recém-seco começa a absorver umidade em 2 a 12 horas; guardar em caixa fechada ou no AMS com dessecante novo e higrômetro | Bambu Lab Wiki, "Dry filament", lida em 11/11/2026 | [OFICIAL] | 11/11/2026 | 11/05/2027 |
| D2 | **Secagem:** PLA 50 a 60 °C por 8 h no secador de ar forçado (na mesa da P1S: 65 a 75 °C por 12 h, virando o carretel a cada 6 h), "recomendada"; PETG 60 a 70 °C por 8 h (mesa: 75 a 85 °C por 12 h), "recomendada"; TPU 65 a 75 °C por 8 h, "obrigatória" | Bambu Lab Wiki, "Dry filament" | [OFICIAL] | 11/11/2026 | 11/05/2027 |
| D3 | **Sinais de filamento úmido na peça:** fiapos (stringing), falta de material, furos, superfície áspera, peça mais fraca | Bambu Lab Wiki, "Dry filament" | [OFICIAL] | 11/11/2026 | 11/05/2027 |
| D4 | **PLA amolece no calor** (carro, caminhão, galpão quente no verão): a peça pronta guardada ou transportada no quente pode deformar. O número de temperatura e o que a peça aguenta são do 3D MAKER | ARGOS v1.11, 16.1 ("PLA deforma em carro ou caminhão quente") | [FAMÍLIA] [CONFERIR com o 3D MAKER o número] | 11/11/2026 | 11/05/2027 |

## E. Método (referência; o método vive no prompt e não vence)

| # | Fato | Fonte | Força | Conferido | Reconferir até |
| :---- | :---- | :---- | :---- | :---- | :---- |
| E1 | **Estoque de segurança** com variação da venda e prazo fixo: SS = z × σ(venda por dia) × √(prazo em dias); com o prazo variando também: SS = z × √(prazo × σ² + média² × σ(prazo)²); **ponto de repor** = média × prazo + SS | metricgate.com, "Safety stock: service level calculation" (lida em 11/11/2026); fórmula padrão de gestão de estoques | [SECUNDÁRIA] (fórmula de livro) | 11/11/2026 | não vence |
| E2 | **z por nível de serviço** (distribuição normal padrão, calculado pelo Python `statistics.NormalDist` em 11/11/2026): 80% = 0,842; 85% = 1,036; 90% = 1,282; 95% = 1,645; 97,5% = 1,960; 98% = 2,054; 99% = 2,326 | cálculo | conta | 11/11/2026 | não vence |
| E3 | Cortes da casa (ajustáveis, não são lei): ABC pelo dinheiro que gira a custo (até 80% acumulado = A; até 95% = B; resto = C); XYZ pelo coeficiente de variação da venda por dia (até 0,5 = X; até 1,0 = Y; acima = Z). Os cortes variam entre autores; estes são o ponto de partida do ATLAS, a calibrar com 90 dias de uso | escolha do ATLAS v1.0 | [ESTIMATIVA] | 11/11/2026 | 11/02/2027 |

## F. Páginas para abrir na próxima atualização (na ordem)

1. Shopee, Central de Educação do Vendedor, artigo 25598 (Full) e o convite do Full, para B1.3 e B1.5 (requisitos e custos com fonte oficial).
2. Mercado Livre, ajudas 24253 (armazenagem), 15373 (estoque antigo), 16645 (retirada) e 19988 (coleta até o centro), para B2.1 a B2.5 (o TALES abre; esta base copia).
3. Resolução CGSN 140/2018 no site da Receita (art. 63) e o que o NESTOR disser sobre inventário com a reforma tributária, para C1.
4. Página do 3D MAKER (prompt, seção de materiais) sobre temperatura que o PLA e o PETG aguentam, para D4.

## G. Registro das atualizações

| Data | Tipo | Leituras | O que mudou | Quem |
| :---- | :---- | :---- | :---- | :---- |
| 11/11/2026 | Criação | 4 buscas e 7 leituras (Bling, Times Brasil, Estado de Minas, Bambu Lab Wiki, Rotina Fiscal, metricgate; leitura do código da Central de Lojas v1.78.0 e das bases do ARGOS e do TALES) | Base criada | DÉDALO v1.25 |
| 30/12/2026 | O que o projeto das lojas mostrou (ATLAS v1.2) | 0 buscas; notas, listas de pedidos e a Central | Entraram A10 a A13; A6 substituído; A8 respondido em parte | ATLAS v1.2 |
