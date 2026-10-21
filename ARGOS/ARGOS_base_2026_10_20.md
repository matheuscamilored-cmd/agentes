# ARGOS · Base viva de 20/10/2026

Base de conhecimento datada do ARGOS (prompt `ARGOS_v1_0.md`, seções 7 e 29). **Primeira base.** Feita pelo DÉDALO v1.8 na criação do ARGOS, com a pesquisa completa de 20/10/2026 (`pesquisa_2026-10-20/`), a Central de Lojas (lida na v1.4.0 de 16/10/2026 e conferida na v1.22.0 de 20/10/2026), o **prompt do especialista Shopee v1** (18/10/2026, o "assistente Shopee", que a Central traz em `src/lib/ia/promptAgente.ts`; itens marcados "(especialista)") e os relatórios da Agelux que estavam no computador do Matheus.

**Como usar:** o ARGOS usa sempre a base de data mais recente da pasta `ARGOS/`. Cada atualização gera um arquivo novo (`ARGOS_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia), partindo deste inteiro; este arquivo nunca é sobrescrito nem apagado. Item contradito vira `SUBSTITUÍDO em DD/MM/AAAA por [id]`; item que passou da data de reconferir sai `[VELHO]` até ser conferido de novo.

**Legenda de cada item:** `id` · fato · fonte (com data da publicação) · força (**oficial**: página, PDF ou canal da Shopee, lei ou órgão público; **painel**: visto no painel do Matheus; **pesquisa**: instituto com método; **imprensa**; **relato**: blog, ERP, curso, consultoria) · conferido em · reconferir até. `[CONFERIR]` = só terceiros ou fontes que divergem: confira no painel antes de decidir dinheiro.

**Estado em 20/10/2026:** **2 itens vencidos** (nascem `[VELHO]`: regras de 2022 e 2024 que a pesquisa não achou de novo, A4.6 e A5.4). Na pergunta de abertura, "itens vencidos" = os marcados `[VELHO]` mais os que passaram da data de reconferir. Reconferir tudo de plataforma até **18/01/2027**.

**Limite da pesquisa desta base:** a Central de Educação do Vendedor (`seller.shopee.com.br/edu`) monta o texto por JavaScript e não pôde ser lida; a tabela de comissão veio de imprensa e ERPs que batem entre si; pontos de penalidade, selo e ferramentas de marketing vêm em boa parte de terceiros. A lista dos artigos oficiais não lidos está na parte C3: são os primeiros a conferir com a conta logada.

---

## A. A SHOPEE POR DENTRO

### A1. Tarifas e comissões (CNPJ)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A1.1 | **Tabela em vigor desde 01/03/2026** (fim do teto de R$ 100 por item): até R$ 79,99 → **20% + R$ 4**; R$ 80 a R$ 99,99 → **14% + R$ 16**; R$ 100 a R$ 199,99 → **14% + R$ 20**; R$ 200 a R$ 499,99 → **14% + R$ 26**; R$ 500 ou mais → **14% + R$ 26** (a Irroba diz R$ 28 `[CONFERIR]`) | Brazil Journal 04/02/2026; E-Commerce Brasil 23/02/2026; EuQueroInvestir 05/02/2026; ANYMARKET 23/06/2026; Lupfy 09/09/2026; página oficial (artigos 18483, 18484, 26839) não lida | imprensa (4 fontes batem) | 20/10/2026 | 18/01/2027 |
| A1.2 | Nenhuma mudança de comissão anunciada entre março e 20/10/2026; as matérias de agosto a outubro repetem a tabela | Lupfy 09/09/2026 e buscas de 20/10/2026 | relato | 20/10/2026 | 18/01/2027 |
| A1.3 | A taxa fixa é **por item**, não por pedido: duas unidades no mesmo pedido pagam duas taxas. Kit vendido como um item paga uma vez | Lupfy 09/09/2026 (a ANYMARKET diz "por pedido" na introdução e "por item" no corpo) | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A1.4 | A comissão incide só sobre o produto, não sobre o frete; inclui a taxa de transação; não é cobrada em cancelamento, devolução ou reembolso | Lupfy 09/09/2026; ANYMARKET 23/06/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A1.5 | Item abaixo de R$ 8 (CNPJ): a taxa fixa é metade do preço | ANYMARKET 23/06/2026; Lupfy 09/09/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A1.6 | **Subsídio Pix:** a Shopee dá ao comprador 5% (R$ 80 a R$ 499) ou 8% (R$ 500 ou mais) quando paga com Pix; sai da comissão, o líquido do vendedor fica igual, mas a nota sai pelo preço com desconto | EuQueroInvestir 05/02/2026; ANYMARKET 23/06/2026 | imprensa + relato | 20/10/2026 | 18/01/2027 |
| A1.7 | "Campanhas de Destaque" somariam 2,5% à comissão durante a promoção | Só Irroba 06/02/2026 | relato `[CONFERIR]` (não confirmado) | 20/10/2026 | 18/01/2027 |
| A1.8 | CPF: mesma tabela abaixo de 450 pedidos em 90 dias; acima, + R$ 3 por item; migração obrigatória para CNPJ ao somar R$ 81 mil em 12 meses. Não vale para as lojas do Matheus (CNPJ) | Lupfy 09/09/2026; EuQueroInvestir 05/02/2026; Actana 18/08/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A1.9 | **Full+** (desde junho de 2026): até 14% de desconto sobre a comissão (cerca de 2 pontos percentuais) em itens acima de R$ 50, para quem manda pelo menos 40% desses pedidos pelo Full, mais cupons e campanhas exclusivas | Telegram oficial "Shopee Brasil · Vendedores", post 1432 (jun/2026); Times Brasil 01/08/2026 | oficial + imprensa | 20/10/2026 | 18/01/2027 |
| A1.10 | **Faixas mortas** (conta do ARGOS sobre A1.1): de R$ 80,00 a R$ 88,36 a loja recebe menos que a R$ 79,99; de R$ 100,00 a R$ 104,64, menos que a R$ 99,99; de R$ 200,00 a R$ 206,97, menos que a R$ 199,99. Ou o preço fica em R$ 79,99, R$ 99,99 ou R$ 199,99, ou passa com folga | Cálculo sobre A1.1 | cálculo | 20/10/2026 | junto com A1.1 |
| A1.11 | **A Central de Lojas v1.4.0 usa 2 faixas** (`src/lib/regras/taxas.ts`: até R$ 79,99 → 20% + 4; acima → 14% + 16). Para anúncios de **R$ 100 ou mais**, as linhas de ROAS da Revisão do dia saem mais baixas que as reais (ex.: R$ 129,90: empate 2,05 na Central contra 2,19 pela A1.1; verde 3,86 contra 4,25; R$ 249,90: verde 3,28 contra 3,65). Abaixo de R$ 100 as duas tabelas batem | Leitura do código da Central v1.4.0 + cálculo | painel (código) | 20/10/2026 | até a Central mudar `taxas.ts` |
| A1.12 | **Divergência antiga:** uma análise da XP noticiada em 06/01/2026 falava em tarifa fixa de R$ 7 para pessoa física e R$ 4 para CNPJ, com comissão de 14%; a regra mudou em janeiro e de novo em março/2026 e a tabela de A1 é a de março. Sem comissão em pedido cancelado ou devolvido com retorno do produto (há relato de vendedor dizendo o contrário). Se o extrato mostrar outro valor, vale o extrato | Prompt do especialista Shopee v1 (18/10/2026), citando a XP e relatos | relato `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |

**Exemplos de tarifa (conta sobre A1.1, sem frete, imposto, Ads nem cupom):** R$ 15 → 46,7% do preço; R$ 24,90 → 36,1%; R$ 31,85 (ticket médio da Agelux Decoração em outubro) → 32,6%; R$ 49,90 → 28,0%; R$ 59 → 26,8%; R$ 79,99 → 25,0%; R$ 84,90 → 32,8%; R$ 129,90 → 29,4%; R$ 249,90 → 24,4%.

### A2. Shopee Ads

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A2.1 | Tipos: Busca de Produtos (lance por palavra, CPC), Busca da Loja, Descoberta, Display (CPM), Combinados, **GMV Max** e Mídia Colaborativa (Google e Meta) | ads.shopee.com.br/learn/faq/473/1527 e páginas de tipos (sem data) | oficial | 20/10/2026 | 18/01/2027 |
| A2.2 | **GMV Max** tem três formas, escolhidas antes dos produtos: **GMV Max da Loja** (automático, loja inteira), **Grupo de Anúncios** (vários produtos com orçamento e meta em comum) e **Anúncios Individuais**. Não garante posição acima dos anúncios comuns | ads.shopee.com.br/learn/faq/329/2261 e 473/1667 (sem data) | oficial | 20/10/2026 | 18/01/2027 |
| A2.3 | **GMV Max da Loja:** define só orçamento e duração; escolhe os produtos **sem campanha ativa** e reparte a verba; lance automático ou Meta de ROAS Alvo; **uma campanha por loja** | ads.shopee.com.br/learn/faq/329/1672 (atualizada em 17/07/2026) | oficial | 20/10/2026 | 18/01/2027 |
| A2.4 | **Lance Automático** (substitui o antigo "Anúncio de Produto – Lance Automático"): uma campanha por produto, até 30 de uma vez no computador; a Shopee recomenda orçamento ilimitado e sem data final | ads.shopee.com.br/learn/faq/473/1912 (sem data) | oficial | 20/10/2026 | 18/01/2027 |
| A2.5 | **Aprendizado:** a Shopee pede não editar a campanha no período de aprendizado: **7 dias** (página 1667) ou **pelo menos 14 dias** (página 1527); depois de estabilizar, revisar uma vez por mês. Convive com o método da Central (teto a cada 3 dias): ver a seção 10.1 do prompt | ads.shopee.com.br/learn/faq/473/1667 e 473/1527 (sem data) | oficial (as duas divergem) | 20/10/2026 | 18/01/2027 |
| A2.6 | **Meta de ROAS:** a Shopee sugere três níveis (mais baixa: mais entrega e gasto; ideal; mais alta: gasta menos e pode sobrar verba) e meta personalizada. Produto novo: meta mais baixa, pelo ROAS da categoria; produto que vende: o ROAS das campanhas anteriores | ads.shopee.com.br/learn/faq/473/1667 | oficial | 20/10/2026 | 18/01/2027 |
| A2.7 | **Desde 07/05/2026 o GMV Max é cobrado por impressão otimizada (oCPM)**, não mais por clique; não dá para voltar ao CPC. **Atribuição: 7 dias após o clique ou 1 dia após a visualização** (na visualização, só o próprio produto). O gasto pode subir com mais exposição | ads.shopee.com.br/learn/faq/473/2205 (data da mudança na página) | oficial | 20/10/2026 | 18/01/2027 |
| A2.8 | **Cupom Inteligente:** cupom de loja pago 100% pela Shopee, dado a quem vê o anúncio GMV Max; para valores maiores, baixar a Meta de ROAS ou subir o orçamento; a Shopee pode encerrar sem aviso. Caminho: Shopee Ads > "Quero Cupons agora" > Configurações | ads.shopee.com.br/learn/faq/473/1979 | oficial | 20/10/2026 | 18/01/2027 |
| A2.9 | A página 1667 avisa que o acompanhamento vai usar o **GMV Pago** além do GMV Feito, sem data de início | ads.shopee.com.br/learn/faq/473/1667 | oficial | 20/10/2026 | 18/01/2027 |
| A2.10 | **Começo recomendado:** produto com vendas → Meta de ROAS sugerida; produto novo → Lance Automático; **R$ 10 por dia por produto, 2 produtos, 15 dias ou mais**; recarga = produtos × orçamento × dias; saldo acabou, anúncio para; só aumentar produtos quando o investimento começar a voltar. Pré-pago, com recarga automática | ads.shopee.com.br/learn/faq/111/1563 | oficial | 20/10/2026 | 18/01/2027 |
| A2.11 | **Métricas oficiais:** ROAS = receita ÷ investimento; ACOS = investimento ÷ receita; **CTR acima de 1,5% é bom**; métricas gerais (tudo da loja até 7 dias após o clique) × diretas (só o produto anunciado); esperar 15 dias para concluir; a exportação cobre só 90 dias | ads.shopee.com.br/learn/faq/111/426 | oficial | 20/10/2026 | 18/01/2027 |
| A2.12 | **ACOS não pode passar da margem de contribuição** (margem 40% → ROAS mínimo 2,5). É a mesma lógica da linha de empate da Central | ads.shopee.com.br/learn/faq/473/1951 | oficial | 20/10/2026 | 18/01/2027 |
| A2.13 | Incentivo GMV Max na Central de Prêmios do Shopee Ads (créditos de bônus): página existe, não lida | ads.shopee.com.br/learn/faq/473/1911 | oficial (não lida) | 20/10/2026 | 18/01/2027 |
| A2.14 | **ROAS amplo × ROAS direto:** o amplo soma outros produtos da loja comprados até 7 dias depois do clique; o direto conta só o produto anunciado. **Para decidir o lucro de um produto, use o direto** (é o que a Central compara com as linhas) | Prompt do especialista v1 (18/10/2026), com a definição oficial de A2.11 | oficial (definição) e método | 18/10/2026 (especialista) | 18/01/2027 |
| A2.15 | **Clique no Lance Automático saiu de 3 a 4 vezes mais caro que na Meta de ROAS** nos dados da Agelux (set–out/2026). Antes de trocar o lance, conferir no painel se dá para trocar sem recriar o anúncio `[CONFERIR]` | Relatórios da Agelux lidos pelo especialista | painel | 18/10/2026 (especialista) | 18/01/2027 |
| A2.16 | **Impulsão Rápida:** testa ROAS até 30% abaixo da meta, para destravar entrega de produto que gasta pouco | Prompt do especialista v1 | relato `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |
| A2.17 | **Proteção de ROAS:** devolve crédito quando o ROAS real fica abaixo de 80% da meta, em campanhas com 5 ou mais conversões por dia (condições atuais a conferir) | Prompt do especialista v1 | relato `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |
| A2.18 | **Recarga Automática** do saldo do Ads: recomendada antes de 11.11 e 12.12, com o Ads ligado 2 semanas antes e orçamento maior nos campeões (D8) | Prompt do especialista v1 | relato | 18/10/2026 (especialista) | 18/01/2027 |

### A3. Ferramentas de marketing e campanhas

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A3.1 | **Cupons do vendedor:** da loja, de produto, exclusivo (código) e de live; validade de 1 hora a 3 meses; **compra mínima até 2 vezes o preço unitário médio da loja**; opção de devolver em Moedas. Caminho: Central de Marketing > Cupons | UpSeller (01/11/2024, revisado 19/10/2026) | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A3.2 | **Oferta Relâmpago:** a da Shopee (vitrine da plataforma, por indicação ou convite) e a da Loja (o vendedor monta). O preço da oferta não inclui frete. Regras da da Loja no artigo 18421, não lido | help.shopee.com.br artigo 76205 (sem data) | oficial (parcial) | 20/10/2026 | 18/01/2027 |
| A3.3 | Desconto, Combo ("Compre mais, pague menos") e Leve Junto existem na Central de Marketing; regras atuais sem fonte oficial legível. Em combo, cada unidade continua pagando a taxa fixa (A1.3); kit como item único paga uma vez | Blogs de ERP | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A3.4 | **Entrar em campanha:** Central de Marketing > Campanhas > sessão > "Indicar Produtos" (% de desconto dentro da faixa aceita, estoque reservado, limite por comprador). Produto sem outra promoção ativa. Filtros por nota da loja, tempo médio de preparação e % de pré-venda. Prazos: indicação (edita), análise (não edita), sessão ativa (não repõe estoque) | PDF oficial "Guia de Usuário para Campanhas" (sem data) | oficial | 20/10/2026 | 18/01/2027 |
| A3.5 | **Com 3 pontos de penalidade ou mais a loja fica fora das campanhas**; chegando a 3 depois de indicar, os itens são recusados automaticamente | Mesmo PDF oficial | oficial | 20/10/2026 | 18/01/2027 |
| A3.6 | **No menu real** da Central do Vendedor em 20/10/2026 (lido pelo coletor da Central de Lojas) existem, em Central de Marketing, **Melhor Oferta** (ao lado de Shopee Ads, Anúncios de tráfego externo, Afiliados do Vendedor, Live & Video, Desconto, Oferta Relâmpago da Loja e Cupons) e, em Produto, **Otimizador de IA** e **Produto Padronizado Shopee**. A busca pública **não achou regra** com esses nomes; o que elas sugerem (preço, texto) é dado, conferido pela conta da seção 9 do prompt | Diagnóstico do coletor 1.3.3 (20/10/2026); busca de 20/10/2026 | painel (existem) · limitação (regras) | 20/10/2026 | na próxima completa |
| A3.7 | **Leve Mais por Menos:** Central de Marketing > Leve + por − > Criar; até 3 meses; o produto não pode estar ao mesmo tempo em Oferta Relâmpago nem em outro Leve + por − | Guias oficiais em PDF da Central de Educação (sem data), pelo especialista; nomes de menu podem ter mudado | oficial (sem data) `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |
| A3.8 | **Ofertas Combinadas** (combo, brinde com gasto mínimo): o item adicional precisa ter preço menor e o mesmo canal de envio | Mesmos guias | oficial (sem data) `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |
| A3.9 | **Recompensa de Seguidor:** cupom para quem começa a seguir a loja, até 90 dias, 1 evento por vez. **Cupom da loja:** validade máxima de 3 meses, 1 uso por comprador, o desconto sai do repasse | Mesmos guias | oficial (sem data) `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |
| A3.10 | **Chat:** responder em menos de 12 horas; resposta automática não conta para a taxa de resposta. **Vídeo e live:** o produto precisa estar vinculado ao vídeo na hora de publicar; link na descrição não conta | Mesmos guias | oficial (sem data) `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |
| A3.11 | **Campanhas de data** (9.9, 10.10, 11.11, 12.12) podem cobrar adicional sobre as vendas do período: conferir na tela de adesão antes de indicar | Mesmos guias e relatos | relato `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |

### A4. Reputação, penalidades e selo

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A4.1 | Pontos avaliados toda semana, lançados às segundas; **zeram a cada trimestre** (jan, abr, jul, out), mas a penalidade em curso vai até o fim | UpSeller 07/07/2026; GoBots 03/08/2026; artigo oficial 7955 não lido | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.2 | **Multa por nível desde julho de 2026:** 3 pontos R$ 100 (começam as restrições: promoção, frete grátis, visibilidade); 6 R$ 300; 9 R$ 600 (menos visibilidade em anúncio); 12 R$ 1.000; 15 ou mais R$ 1.500 (conta congelada). Sai da carteira 2 semanas depois; pagar não zera os pontos; **loja com GMV abaixo de R$ 2.500 no mês anterior é isenta**; 1 ou 2 pontos são só aviso | UpSeller 07/07/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.3 | Taxa de não envio acima de 40% numa semana = 1 ponto automático; violação de anúncio dá pontos pela gravidade; a extrema tira o anúncio na hora | UpSeller 07/07/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.4 | Pontos por tipo de falta: atraso 1; cancelamento por falta de estoque 2; produto falso ou diferente 3; **violação de propriedade intelectual 4** (personagem ou marca em peça 3D); manipular avaliação 4; abandonar conta 5 | GoBots 03/08/2026 (a própria fonte traz escadas que não batem) | relato fraco `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.5 | **Vendedor Indicado** (critérios citados em 2025): mais de 90 dias de loja; 30 pedidos e 10 compradores em 30 dias; nota 4,5+; **não envio ≤ 2%**; **chat ≥ 60%**; preparo até 1 dia útil; no máximo 1 ponto; CNPJ, Frete Grátis, nada falsificado. Benefício citado: Shopee Antecipa de 3,5% para 2%. "Preferred": nota 4,6+ e chat 70%+ (exemplos) | E-Commerce na Prática 02/07/2025; GoSmarter 25/05/2026; artigo oficial 1892 não lido | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.6 | `[VELHO]` Limites de 2022: não cumprimento < 8% (pontos em 9%, 20% e 40%); envio atrasado < 8%; preparo < 2 dias; chat > 70% | Destrave Escale 28/12/2022 | relato antigo | 20/10/2026 | já vencido: conferir no painel "Desempenho da Conta" |
| A4.7 | **Envio no sábado para o selo** (desde 07/02/2026): pelo menos 20% dos pedidos pendentes às 23h59 de sexta postados no sábado (1 a 5 pendentes: pelo menos 1); avaliação na segunda, aviso na terça; corrigindo antes da segunda seguinte não perde o selo | Algoritmo Que Vende 10/02/2026 (cita o artigo oficial 26838) | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.8 | Shopee Mall: registro de marca ou autorização do fabricante, CNPJ e métricas boas; sem taxa de adesão; condições por categoria sem números públicos | GoSmarter 25/05/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A4.9 | Assistente de IA no chat (configurável) e subcontas com permissão por função e grupos de atendimento | Algoritmo Que Vende 06/03/2026 `[CONFERIR]`; Telegram oficial posts 1469 e 1477 (subcontas) | relato + oficial | 20/10/2026 | 18/01/2027 |
| A4.10 | **Devolução** (política de 18/06/2024): motivos aceitos (não recebido, incompleto ou diferente, defeito, arrependimento do CDC); defeito mediado até 30 dias (não duráveis) ou 90 (duráveis); frete de volta pago pelo vendedor quando o erro é dele e **pela Shopee no arrependimento**; **vendedor tem 3 dias corridos** depois de receber a devolução para aprovar ou disputar (sem resposta, aceita); provas em 2 dias corridos; contestar reembolso em até 30 dias. A regra de defeito não vale para item personalizado (o arrependimento do CDC continua) | help.shopee.com.br artigo 77827 (atualizada em 18/06/2024) | oficial | 20/10/2026 | 18/01/2027 |
| A4.11 | Repasse: confirmação automática "geralmente" 7 dias após a entrega, saldo em 24 a 48 h úteis, saque em 3 a 5 dias úteis; Shopee Antecipa 3,5% (2% no selo) | GoSmarter 03/03/2026; E-Commerce na Prática 02/07/2025 | relato fraco `[CONFERIR]` | 20/10/2026 | 18/01/2027 |

### A5. Logística e frete

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A5.1 | **Frete Grátis para todos desde 01/03/2026**, sem opção de sair. Teto do subsídio por faixa: R$ 20 até R$ 79,99; R$ 30 de R$ 80 a R$ 199,99; R$ 40 acima de R$ 200 | E-Commerce Brasil 23/02/2026; ANYMARKET 23/06/2026; GoSmarter 13/08/2026 (a UpSeller fala em 01/05/2026) | imprensa + relato | 20/10/2026 | 18/01/2027 |
| A5.2 | **Coparticipação do CNPJ no cupom de frete:** 25% vendedor, 75% Shopee, até R$ 10 por pedido para o vendedor. A Irroba diz que vale só para frete por API; o EuQueroInvestir, para CNPJ em geral | EuQueroInvestir 05/02/2026; Irroba 06/02/2026 | imprensa + relato `[CONFERIR qual é o caso das lojas]` | 20/10/2026 | 18/01/2027 |
| A5.3 | Pontos de penalidade podem limitar ou bloquear os cupons de frete grátis da loja | ANYMARKET 23/06/2026; UpSeller 07/07/2026 | relato `[CONFERIR]` | 20/10/2026 | 18/01/2027 |
| A5.4 | `[VELHO]` Pagamento confirmado até as 13h: enviar em 1 dia útil; depois das 13h, até 48 h (regra de 01/06/2024). Há artigo oficial "DTS0" (23724) não lido | GiroNews 16/05/2024 | imprensa antiga | 20/10/2026 | já vencido: conferir no painel |
| A5.5 | Prazo de envio: produto comum até **2 dias úteis** após o pagamento; **personalizado ou pré-venda: 7 a 30 dias corridos**; perder o prazo ou ficar inativo mais de 7 dias cancela o pedido. Peça 3D sob encomenda: cadastrar como personalizada ou pré-venda (mas a % de pré-venda pode tirar a loja de campanha, A3.4) | help.shopee.com.br artigo 76324 (sem data) | oficial | 20/10/2026 | 18/01/2027 |
| A5.6 | **Agência Shopee:** maior lado até **120 cm**, soma dos três lados até **200 cm**, até **30 kg**. Medida ou peso errados: a diferença de frete é cobrada do vendedor; embalagem ruim tira o reembolso por avaria; produto sem documento fiscal pode ser bloqueado. Cadastrar peso e medidas **da caixa** | help.shopee.com.br artigos 198296 (sem data) e 124091 (16/02/2023) | oficial | 20/10/2026 | 18/01/2027 |
| A5.7 | Rede SPX em 2026: 26 centros de distribuição (eram 16; 21 de cross-docking e 5 de Full), 200+ hubs, 5.000+ agências; Entrega Rápida (mesmo dia ou dia seguinte) e Turbo (até 4 h na Grande São Paulo) | Mercado & Consumo 07/10/2026 (dados da Shopee) | imprensa | 20/10/2026 | 20/04/2027 |
| A5.8 | **Full Shopee:** 5 unidades (SP, PE e, em 2026, GO, RS, MG); pedidos do Full 15 vezes maiores em um ano; quem não usa o Full **não perde ranking automaticamente** (Shopee). Requisitos citados desde 08/06: preço mínimo R$ 20 (P), R$ 30 (M), R$ 40 (G e XG); até 30 kg e 120 cm; venda média de 10 unidades por mês (R$ 20 a R$ 79,99) ou 5 (R$ 80+). Tarifas de armazenagem sem fonte aberta | Times Brasil 01/08/2026; Mercado & Consumo 07/10/2026; ANYMARKET 05/08/2026 `[CONFERIR requisitos]` | imprensa + relato | 20/10/2026 | 18/01/2027 |
| A5.9 | **Prazo pelo guia oficial (sem data):** o dia 0 é o pagamento; envio no dia 3 é atraso; sem envio até o dia 4, o pedido é cancelado. O mercado cita 1 dia útil para estoque pronto (A5.4, `[VELHO]`) e o envio aos sábados para o selo (A4.7). **Diverge de A5.5** (2 dias úteis): vale o que o painel mostrar no pedido | Guia oficial em PDF (sem data), pelo especialista | oficial (sem data) `[CONFERIR]` | 18/10/2026 (especialista) | 18/01/2027 |

### A6. Busca, anúncio e IA

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A6.1 | A Shopee **não publica pesos** do algoritmo; listas de fatores com peso são estimativa de mercado | GoSmarter 13/08/2026 (ela mesma avisa) | relato | 20/10/2026 | 18/01/2027 |
| A6.2 | O curso oficial "Cadastro Campeão" trata de **título, atributos, vídeo, preço** e de **descrição com os termos que o comprador busca**; a Shopee recomenda boas fotos, título, descrição e preço para o clique; conversão e GTIN/EAN foram temas do canal oficial | Telegram oficial posts 1418, 1429, 1461, 1479; ads.shopee.com.br/learn/faq/111/1563 | oficial | 20/10/2026 | 18/01/2027 |
| A6.3 | O GMV Max usa tráfego orgânico (busca, descoberta, Prêmio da Loja, Moedas) e escolhe palavras-chave sozinho, melhor com histórico | ads.shopee.com.br/learn/faq/473/1527 | oficial | 20/10/2026 | 18/01/2027 |
| A6.4 | **Shopee dentro do ChatGPT no Brasil desde 23/06/2026** (a compra termina no app da Shopee): título e atributos claros e completos passam a valer também ali | E-Commerce Brasil 23/06/2026 | imprensa | 20/10/2026 | 18/01/2027 |
| A6.5 | Ferramenta oficial de IA para melhorar imagens na Central do Vendedor (artigo 26476, não lido) | seller.br.shopee.cn/edu/article/26476 | oficial (não lida) | 20/10/2026 | 18/01/2027 |
| A6.6 | Anúncio duplicado, palavra-chave repetida no título e contato fora da Shopee (WhatsApp, telefone, link) são infrações da política de anúncios; a lista atual com os pontos não pôde ser lida | Telegram oficial posts 1345 e 1425; UpSeller 07/07/2026 | oficial (parcial) + relato | 20/10/2026 | 18/01/2027 |
| A6.7 | Proibidos e restritos: lista oficial na Central de Ajuda (ex.: explosivos, 174108). Para puxador, luminária e decoração não há proibição geral; atenção a **armas e réplicas** em peça 3D e a **material elétrico** (luminária com fio e plugue pode exigir certificação do Inmetro pela lei, não pela Shopee: MURDOCK) | help.shopee.com.br artigos 174108, 174073, 174086 | oficial | 20/10/2026 | 18/01/2027 |

### A7. Vídeo, live, afiliados e tráfego externo

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A7.1 | Shopee Vídeo desde março de 2025 (feed próprio; vendedor, afiliado e comprador postam e ligam produto). Shopee Live: mais de 10 mil lives por dia; 33 mil lives no 8.8 de 2026, com pedidos de live até 80% acima do 7.7 | Mercado & Consumo 18/03/2025; Economic News Brasil 18/09/2026; E-Commerce Brasil ago/2026 | imprensa (dados da Shopee) | 20/10/2026 | 20/04/2027 |
| A7.2 | "Maratonas de Lives" com cupom pago pela Shopee ao comprador (ex.: 13/05, 13/06, 29/07/2026); GMV Max Live existe como produto de anúncio (página não lida) | Telegram oficial posts 1379, 1413, 1440, 1473; ads.shopee.com.br/learn/faq/329/2261 | oficial | 20/10/2026 | 18/01/2027 |
| A7.3 | **Afiliados (Comissão Extra), termos de 17/08/2026:** o vendedor define a taxa; paga por compra concluída vinda do link; cancelado, devolvido, reembolsado, fraude, compra do próprio afiliado e para revenda ficam de fora; **base: valor líquido, sem desconto, frete, cupom e Moedas**; a Shopee desconta da venda ou da carteira | help.shopee.com.br artigo 76443 (atualizado em 17/08/2026) | oficial | 20/10/2026 | 18/01/2027 |
| A7.4 | **Novo modelo fiscal da Comissão Extra:** o afiliado PJ emite uma nota por vendedor, pelo Relatório Mensal; PF não emite; a Shopee não emite. Início citado em 01/08/2026 (ou início de julho). Afiliado PF: um blog diz que o vendedor emitiria RPA e recolheria INSS e ISS (a FAQ oficial não diz) | help.shopee.com.br artigo 224220; E-Commerce Brasil 27/07/2026; Hunter HUB 14/08/2026 | oficial + relato `[CONFERIR com o contador]` | 20/10/2026 | 18/01/2027 |
| A7.5 | Mais de 5 milhões de afiliados; afiliado pode ganhar até 30% por venda; blogs usam 6% a 15% de comissão extra; afiliados podem marcar produto da Shopee no YouTube | Forbes Brasil 22/10/2025 (fala da Shopee); blogs `[CONFERIR]` | imprensa + relato | 20/10/2026 | 20/04/2027 |
| A7.6 | **Google Ads pela Shopee (Mídia Colaborativa):** conta nova; Busca, Shopping, YouTube, Gmail, Display, Discover; mínimo de 5 produtos; **R$ 50 por dia** mínimo; **4,5% de taxa sobre cada recarga** (não reembolsável, uma por dia); atribuição 7 dias após o clique; rodar 4 semanas (2 de aprendizado); para 11.11 e 12.12, começar 2 a 3 semanas antes | ads.shopee.com.br/learn/faq/363/1795 | oficial | 20/10/2026 | 18/01/2027 |
| A7.7 | Meta Ads pela Central do Vendedor: página existe (363/1855), texto não carregou. Relatório de Tráfego Fora da Plataforma e UTM: artigo 18967 não lido. Tráfego de Instagram ou anúncio no Meta para a Shopee: HERMES e PARKER | ads.shopee.com.br/learn/faq/363/1855; seller.shopee.com.br/edu/article/18967 | oficial (não lida) | 20/10/2026 | 18/01/2027 |

### A8. Fiscal e lei (o que toca a Shopee; dúvida jurídica é do MURDOCK, imposto é do contador)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A8.1 | Nota fiscal em todo pedido, com o frete certo (salvo programa de frete da Shopee); a Shopee tem emissor próprio (artigo 16631, não lido); guardar as notas das recargas do Shopee Ads como despesa | help.shopee.com.br artigo 124091 (16/02/2023); ads.shopee.com.br/learn/faq/473 | oficial | 20/10/2026 | 18/01/2027 |
| A8.2 | **Reforma tributária:** desde 01/01/2026 a NF-e destaca CBS e IBS (teste: CBS 0,9% e IBS 0,1%, compensáveis); regulamentos de 30/04/2026; **multa pela falta dos campos desde 01/08/2026** para quem está fora do Simples. **Simples Nacional: nada muda em 2026**, destaque só em 2027 | LC 214/2025; Jornal Contábil 04/12/2025; Comsefaz 31/12/2025; Sindifisco-MS 05/05/2026 | oficial + imprensa | 20/10/2026 | 18/01/2027 |
| A8.3 | **"Taxa das blusinhas":** MP 1.357/2026 (12/05/2026) zerou o imposto de importação até US$ 50 (de US$ 50 a US$ 3 mil, 30%); conversão aprovada no Congresso em 03/09/2026, sanção sem número de lei achado; ICMS continua. Importado barato de puxador, fita LED e decoração ficou mais competitivo desde maio | Agência Senado 13/05/2026 e 04/09/2026; Showmetech 11/09/2026 | oficial + imprensa `[CONFERIR sanção]` | 20/10/2026 | 18/01/2027 |
| A8.4 | **Arrependimento (CDC, art. 49):** 7 dias do recebimento em compra fora da loja física; na Shopee o frete de volta é pago pela Shopee | Planalto, Lei 8.078/1990; A4.10 | oficial | 20/10/2026 | 20/10/2027 |
| A8.5 | Peça 3D de modelo gratuito com licença "não comercial", de personagem ou de marca: risco de denúncia, derrubada e 4 pontos (A4.4). Vender só modelo próprio ou com licença comercial | MakerWorld (programa de proteção de criadores); A4.4 | relato + oficial | 20/10/2026 | 18/01/2027 |

---

## B. MERCADO, CONCORRÊNCIA E TENDÊNCIAS

### B1. Tamanho do mercado

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B1.1 | E-commerce 2025: R$ 235,5 bi (+15,3%), 438,9 mi de pedidos, ticket R$ 536,60, 94,2 mi de compradores. Projeção 2026: R$ 259,8 bi | ABIACOM via Mundo do Marketing 19/02/2026 (documento original não achado) | pesquisa (via imprensa) | 20/10/2026 | 20/04/2027 |
| B1.2 | **1º semestre de 2026: R$ 125 bi (+24,4%)**, 242 mi de pedidos, ticket R$ 517 | ABIACOM via Varejo S.A./CNDL 19/10/2026 | pesquisa (via imprensa) | 20/10/2026 | 20/04/2027 |
| B1.3 | Audiência dez/2025: Mercado Livre 416 mi de acessos (16%), **Shopee 325 mi (12,5%)**, Amazon 253 mi; mais de 79% dos acessos pelo celular (jun/2025) | Conversion (atualizado 23/02/2026); E-Commerce Brasil 25/07/2025 | pesquisa | 20/10/2026 | 20/04/2027 |
| B1.4 | Vendas (GMV) fim de 2025, com as asiáticas: Mercado Livre 39%, **Shopee 14% (2º lugar)** | BTG via Seu Dinheiro 20/01/2026 | pesquisa (banco) | 20/10/2026 | 20/04/2027 |
| B1.5 | Shopee: mais de 3 milhões de vendedores brasileiros, "mais de 85% das vendas de lojas locais", 9 de 10 pedidos de CNPJ | shopee.com.br/blog (atualizado 02/06/2026) | oficial (autodeclarado) | 20/10/2026 | 20/04/2027 |

### B2. Concorrência

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B2.1 | **TikTok Shop** (desde maio de 2025): GMV diário 102 vezes maior em um ano; comissão base 6% com 60 dias de isenção; "casa e decoração" entre as 4 categorias com ranking; GMV anualizado de cerca de R$ 20 bi em 2026; TikTok Logistics registrada em agosto de 2026. Para o BTG, a pressão cai mais sobre a Shopee e a Shein | Central do Varejo 02/06/2026; Investalk/BB 28/08/2026 | imprensa + pesquisa (banco) | 20/10/2026 | 19/12/2026 |
| B2.2 | Amazon ofereceu adesão sem comissão a novos vendedores (com 3% em anúncios e 80%+ no FBA) | Seu Dinheiro 20/01/2026 | imprensa | 20/10/2026 | 18/01/2027 |
| B2.3 | Frete grátis virou o mínimo: aumenta a conversão em 20% a 30%; sem ele, a conversão cai cerca de pela metade | BTG via Seu Dinheiro 20/01/2026 | pesquisa (banco) | 20/10/2026 | 20/04/2027 |
| B2.4 | Importado até US$ 50 sem imposto de importação desde maio de 2026 (A8.3): pressiona o preço de puxador, fita LED e decoração genéricos; diferenciação (desenho próprio 3D, kit, prazo curto) pesa mais | A8.3 + leitura | inferência | 20/10/2026 | 18/01/2027 |

### B3. Comprador

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B3.1 | 85% dos consumidores digitais das capitais compraram online em 12 meses; 30% compraram "itens para casa" no último mês | CNDL/SPC via Revista Anamaco 08/08/2026 | pesquisa | 20/10/2026 | 20/04/2027 |
| B3.2 | **Frete é o 1º critério (60%)**, à frente de preço (49%) e promoção (44%); prazo máximo aceito 4,5 dias em média (24% só até 2 dias); 93% já abandonaram compra pelo frete e 85% pelo prazo | CNDL/SPC 08/08/2026; Octadesk/Opinion Box 13/04/2026 | pesquisa | 20/10/2026 | 20/04/2027 |
| B3.3 | Avaliação de cliente tem confiança 4,14 de 5 (influenciador 2,89); 65% acham que loja sem avaliação é golpe; **57% preferem vídeo caseiro de depoimento** (22% produção profissional) | CNDL/SPC 08/08/2026; Octadesk 13/04/2026 | pesquisa | 20/10/2026 | 20/04/2027 |
| B3.4 | Problemas na última compra subiram de 20% para 27% (atraso 8%, produto errado 7%, avariado 6%) | CNDL/SPC 08/08/2026 | pesquisa | 20/10/2026 | 20/04/2027 |
| B3.5 | Pix: 72% dos compradores e 42% do valor do e-commerce em 2025; Pix Parcelado lançado pela Caixa em 03/09/2026 | CNDL/SPC 08/08/2026; Global Payments via Poder360 25/05/2026; Agência Brasil 03/09/2026 | pesquisa + imprensa | 20/10/2026 | 20/04/2027 |
| B3.6 | 72% já usaram ou aceitariam que um agente de IA comprasse por eles (24% já testaram) | Global Payments via TI Inside 16/10/2026 | pesquisa | 20/10/2026 | 20/04/2027 |
| B3.7 | 74% dos usuários do Mercado Livre esperam as datas dobradas para comprar | Consumidor Moderno 24/08/2026 | pesquisa | 20/10/2026 | 20/04/2027 |

### B4. Calendário (campanhas da Shopee e datas)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B4.1 | **11.11 "A Maior Liquida do Ano"** confirmado no canal oficial, com checklist de anúncios, ofertas, cupons, preço e estoque | Telegram oficial post 1481 | oficial | 20/10/2026 | 11/11/2026 |
| B4.2 | **Black Friday em 27/11/2026**; Cyber Monday em 30/11 | Calendário; Nuvemshop (13/10/2026); comunicado Shopee de 31/10/2024 (duas campanhas grandes em novembro) | oficial + imprensa | 20/10/2026 | 27/11/2026 |
| B4.3 | 12.12 e Natal 2026: sem fonte oficial aberta; a Shopee mostra só na Central de Marketing | Busca de 20/10/2026 | limitação `[CONFERIR na Central de Marketing]` | 20/10/2026 | 12/12/2026 |
| B4.4 | Sorteio "1 Ano de Shopee Grátis" para o comprador, de 26/10 a 29/11/2026; pesquisa da Shopee: 86% pretendem comprar no 11.11, na Black Friday ou nos dois; frete grátis é o benefício mais desejado (79%) | Portal G 20/10/2026 | imprensa `[CONFERIR]` | 20/10/2026 | 29/11/2026 |
| B4.5 | Black Friday 2025 (só o dia): R$ 4,76 bi (+11,2%), pedidos +28%, **ticket −12,8%**. No 11.11 de 2025, 20 mi de itens num dia na Shopee | Confi Neotrust via Money Times 29/11/2025; Consumidor Moderno 24/08/2026 | pesquisa + imprensa | 20/10/2026 | 20/04/2027 |
| B4.6 | Preparação para novembro: menos de 3 pontos de penalidade antes da janela de indicação (A3.5); estoque separado; Google Ads 2 a 3 semanas antes (A7.6); não mexer no GMV Max nos 7 a 14 dias antes do pico (A2.5); no Natal, postar até cerca de 15/12 | Regras acima | cálculo | 20/10/2026 | 12/12/2026 |
| B4.7 | O que tende a vender por época (casa, iluminação, ferragens): set–out reforma (puxador, fita LED, quarto infantil); nov pico de volume com ticket menor (kits e combos); dez pisca-pisca, LED e presente impresso em 3D; ago ferramentas e utilidades ("utilidades domésticas e ferramentas" passou de 179 mil itens no 8.8 de 2026). O resto é inferência sem dado por categoria | E-Commerce Brasil ago/2026; inferência | imprensa + inferência `[CONFERIR com Google Trends e os relatórios da loja]` | 20/10/2026 | 19/12/2026 |

### B5. Tendências das categorias das lojas

| id | Sinal | Fonte | Força do sinal | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B5.1 | Acabamentos de puxador em alta: **champanhe, cobre fosco, ônix escuro, aço escovado**; puxador concha ergonômico; perfil de alumínio | Portal Tudo Para Móveis (GMAD), 10/11/2025, atualizado 03/06/2026 | um sinal (setor) | 20/10/2026 | 19/12/2026 |
| B5.2 | **Cozinha sem puxador aparente** (cava, push-to-open): risco para o puxador tradicional em móvel novo; a reforma que troca só o puxador continua; perfil-puxador e fecho toque são produtos possíveis | Revista Oeste 09/03/2026; GMAD | dois sinais | 20/10/2026 | 19/12/2026 |
| B5.3 | "Neo déco": latão +35%, **luminária pendente +40%** nas buscas (globais, em inglês) | Pinterest Predicts 2026 (09/12/2025) | um sinal (global) | 20/10/2026 | 19/12/2026 |
| B5.4 | Iluminação: LED embutido em móvel, arandela no lugar do abajur, **luminária portátil recarregável sem fio**, luz dimerizável e sensor | Estado de Minas 04/03/2026; GMAD | dois sinais | 20/10/2026 | 19/12/2026 |
| B5.5 | Decoração: saída da casa toda bege (listras, curvas, peças esculturais, pontos de cor); "Lar lúdico" e "Afrodecor" (rattan, bambu); cores Pantone Cloud Dancer e Suvinil Tempestade e Cipó da Amazônia; marcenaria em tons terrosos e MDF amadeirado fosco | Estado de Minas 03/08/2026; Pinterest 09/12/2025; A Gazeta 29/12/2025; GMAD | vários sinais | 20/10/2026 | 19/12/2026 |
| B5.6 | Impressão 3D: sem dado confiável de mercado; listas de "mais vende" (organizadores, suportes, vasos, luminárias) vêm de quem vende curso e filamento. Sinergia das lojas: luminária 3D com LED, puxador 3D personalizado, organizador sob medida | tamotudo3d (fonte fraca) | relato `[CONFERIR]` | 20/10/2026 | 19/12/2026 |

### B6. Monitorar o mercado sem risco

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B6.1 | Pode: olhar à mão como comprador (preço, avaliações, vendidos, fotos) e anotar uma vez por semana; usar os dados da própria conta (Dados do Negócio, Shopee Ads, Open Platform para a própria loja), a API pública do Mercado Livre e o Google Trends | Leitura das regras | inferência | 20/10/2026 | 18/01/2027 |
| B6.2 | Não pode ou é arriscado: **robô de raspagem na Shopee** (o robots.txt bloqueia busca com filtro, busca em loja, top_products, semelhantes, avaliações e carrinho; os Termos de Serviço não puderam ser lidos); guardar dado de comprador ou avaliador (LGPD); copiar foto, vídeo ou descrição de concorrente; marca de terceiro no título | shopee.com.br/robots.txt (lido 20/10/2026) | oficial | 20/10/2026 | 18/01/2027 |
| B6.3 | Ferramentas pagas usadas no Brasil: Avantpro SHP (R$ 59,90/mês), Hunter Spy (freemium), Nubimetrics e Real Trends (só Mercado Livre), Shark, ShBusca, SellerUp, JoomPulse. "Vendas" dessas extensões são **estimativa**. Para começar sem custo: Google Trends, tendências do Mercado Livre, a planilha semanal e a Central do Vendedor | Páginas das ferramentas (lidas 20/10/2026) | relato | 20/10/2026 | 20/04/2027 |

---

## C. FONTES PARA ATUALIZAR

### C1. Ordem e frequência

| Fonte | O que traz | Frequência | Força |
| :- | :- | :- | :- |
| Painel do Matheus (Central do Vendedor: tarifas no extrato do pedido, Central de Marketing, Desempenho da Conta, Shopee Ads) e e-mails da Shopee colados | A regra que vale para a loja dele | A cada atualização | painel (vence as outras) |
| ads.shopee.com.br/learn | Shopee Ads (tipos, GMV Max, cobrança, métricas, Google Ads) | Rápida e completa | oficial |
| help.shopee.com.br | Políticas (devolução, afiliados, logística, proibidos) | Rápida e completa | oficial |
| Telegram "Shopee Brasil · Vendedores" (t.me/s/shopeebrasilvendedores) | Campanhas, programas novos, cursos | Rápida e completa | oficial |
| seller.shopee.com.br/edu | Tarifas, penalidades, selo, ferramentas (só com a conta logada; a busca não lê) | Pedir ao Matheus que cole | oficial |
| E-Commerce Brasil, Brazil Journal, Mercado & Consumo, Times Brasil | Mudança de tarifa, programas, logística | Rápida e completa | imprensa |
| ANYMARKET, Lupfy, UpSeller, GoSmarter, Irroba, Bling | Detalhe que a página oficial não abre | Só para confirmar; sempre `[CONFERIR]` | relato |
| ABIACOM (via Central do Varejo, Varejo S.A.), Conversion, Confi Neotrust, CNDL/SPC, Global Payments | Mercado e comprador | Completa (semestral) | pesquisa |
| Agência Senado, Receita Federal, Comsefaz, Planalto | Imposto de importação, reforma, CDC | Completa | oficial |
| Google Trends, Pinterest Trends e Predicts, tendências do Mercado Livre, TikTok Creative Center, "Mais vendidos" da Shopee | Tendências das categorias | Completa (mensal) | sinal |
| Nuvemshop (calendário comercial) | Datas do ano | Anual | imprensa |

### C2. Prazos de reconferir (seção 7.2 do prompt)

Regra de plataforma: 90 dias ou a próxima mudança anunciada. Campanha: a data dela. Mercado: 6 meses. Tendência: 30 a 60 dias. Lei: 1 ano ou a mudança.

### C3. Artigos oficiais que a busca não leu (conferir com a conta logada; são os primeiros da próxima atualização)

Central de Educação: 18483, 18484 e 26839 (comissão 2026); 7955 (pontos de penalidade); 1892 (Vendedor Indicado); 26838 (envio no sábado); 18421 e 8504 (Oferta Relâmpago); 23724 (prazo DTS0); 20971 (Entrega Direta); 25598 (Full); 25793 (pós-venda); 18967 (tráfego externo e UTM); 21806 (otimizar anúncios); 26476 (IA para imagens); 16631 (emissor de notas). Shopee Ads: 473/1911 (incentivo GMV Max); 363/1855 (Meta Ads); GMV Max Live.

---

## D. AS LOJAS DO MATHEUS (dados com data; nunca misturar uma loja com outra)

| id | Loja | Dado | Fonte | Data |
| :- | :- | :- | :- | :- |
| D1 | Agelux Decoração (`ageluxdecoracao`, ID 842538578) | Puxadores de móveis impressos em 3D em vários modelos, porta-controles, porta-roteador, vasos e bonecos decorativos; cerca de 50 anúncios no Ads | Central de Lojas (plano inicial, `003_plano_inicial_agelux.sql`) e relatórios | 15/10/2026 |
| D2 | Agelux Decoração | **Shopee Ads de 14/09 a 14/10/2026:** gasto R$ 5.809, vendas atribuídas R$ 39.631, **ROAS 6,8**; o anúncio 58208462067 (Puxador Barra, kit 4 a 8) responde por cerca de um quarto das vendas | Relatório "Dados Gerais" do Shopee Ads | 14/10/2026 |
| D3 | Agelux Decoração | **Loja de 01 a 17/10/2026:** R$ 25.190 em pedidos feitos, **791 pedidos**, **ticket R$ 31,85**, conversão 2,66%, 91 cancelados (11,5%), **R$ 23.400 vindos de anúncios (93%)**, R$ 0 de live e de vídeo, R$ 724 de afiliados | Estatísticas da loja (exportação da Central do Vendedor) | 17/10/2026 |
| D4 | Agelux Decoração | Leitura: depende quase toda de Ads; ticket baixo (a taxa pesa: 32,6% no ticket médio, A1.1); sem vídeo nem live; 11,5% de cancelados merece olhar o motivo (estoque, prazo de peça sob encomenda, arrependimento) | Conta sobre D2 e D3 | 20/10/2026 |
| D5 | Agelux Decoração | Linhas de ROAS no ticket médio (R$ 31,85, produção padrão de 25%): **empate 2,36, mínima 3,64, verde 4,74**; o ROAS do mês (6,8) está acima da verde no agregado | Conta pela seção 9 do prompt e `linhas.ts` | 20/10/2026 |
| D6 | Agelux Decoração | Caso real de 15/10/2026: anúncio 46714023273 com ROAS 12,4 e clique caro recebia "suba a Meta de ROAS"; o certo era trocar a capa (Central v1.3.x corrigiu) | CHANGELOG da Central | 15/10/2026 |
| D7 | Agelux Decoração | Caso real: teto registrado R$ 34 contra R$ 60 no painel (motivo da regra "Conferir teto", Central v1.1.0) | CHANGELOG da Central | 2026-10 |
| D8 | Agelux Iluminação (`ageluxiluminacao`) | Na Central; números não lidos nesta base | — | — |
| D9 | Escudero 3D | Entrou na Central pelo relatório, sem plano inicial; a lista do Shopee Ads de 15/10 serviu de teste do coletor | README da Central v1.4.0 | 15/10/2026 |
| D10 | Capsuli | Marca de produtos impressos em 3D com tabela de preços própria; números não lidos nesta base | Projeto do Matheus | — |

**Pedir na próxima conversa:** custo real por anúncio (a Central usa 25% do preço como estimativa), o regime de imposto de cada loja (Simples ou não, A8.2), se as lojas usam Full ou frete por API (A5.2), e os números de Agelux Iluminação, Escudero 3D e Capsuli.

---

## E. A CENTRAL DE LOJAS EM RESUMO TÉCNICO (versão lida: 1.22.0, 20/10/2026; antes, 1.4.0 de 16/10/2026)

- **O que é:** sistema do Matheus em Next.js na Vercel (região gru1), banco Supabase (esquema `app`), login próprio sem e-mail; repositório `matheuscamilored-cmd/service_workflow` (pacote `central-lojas`). Dois módulos: **Central de Lojas** (anúncios da Shopee, tetos e tarefas) e **Comercial** (vendas para empresas: leads, orçamentos, pedidos, clientes, frete).
- **Papéis (`src/lib/auth/papeis.ts`):** administrador (tudo); **diretoria** (gestor: só a Visão geral e as próprias tarefas, sem lista de anúncio, sem mexer; também o Comercial, só lendo); **gerente** (Visão geral e Acompanhamento, passa tarefas; não mexe em teto, usuário nem cadastro); **equipe** (as próprias tarefas, Anúncios novos, Agenda de cupons, Biblioteca de prompts); vendedor, financeiro e expedição (só o Comercial).
- **Menu da Central de Lojas:** Visão geral (Relatório central `/inicio`, Análise do mês `/mes`, Relatório da loja `/loja`); Acompanhamento (Painel da loja `/acompanhamento`, Revisão do dia `/revisao`, Anúncios editados `/mudancas`, Anúncios novos `/criacao`, Atualização em massa `/massa`, Agenda de cupons `/cupons`, Biblioteca de prompts `/prompts`, Todos os anúncios `/anuncios`, Conferir tetos `/tetos` só administrador, Relatórios enviados `/relatorios`); Equipe (Tarefas, Desempenho `/equipe`, Diário da equipe `/diario`, Usuários, Hierarquia); Cadastros (Plataformas e lojas). Detalhe e quando usar cada uma: seção 18 do prompt.
- **Regras em `src/lib/regras/` (iguais da 1.4.0 à 1.22.0, salvo os alertas):** `taxas.ts` (tarifa, **2 faixas**, ver A1.11); `linhas.ts` (c = 1 − taxa% − produção%; empate = 1/c; mínima = 1/(c − lucro%); verde = mínima × (1 + folga); infinita se c ≤ 0,02); `decisao.ts` (conferir teto, descer, aguardar ou antecipar, manter, subir 10% ou 5%, previsão); `sugestoes.ts` (gastou sem vender, prejuízo, lucro abaixo do mínimo, clique caro, capa, página, carrinho, item barato, sobra de verba); `alertasPainel.ts` (avisos do Relatório central e do Painel da loja); `analiseLoja.ts` (sinais por produto e por loja com os limites da seção 11.2 do prompt: CTR 1,5% e 1% com 2.000 impressões, rejeição 45% e 60%, conversão crítica 1%, pagamento 90% e 80%, queda −20% e −35%, alta +30%, cancelamento 1,5% e 2%, Ads 40% e 60%, três maiores 50% e 70%, o maior 30%, recompra 15%, 100 cliques de Ads sem pedido, produto novo até 30 dias); `queda.ts` (anúncio caindo: vendas via Ads 30% ou mais abaixo, com pelo menos R$ 5 por dia, por 5 dias); `mudancas.ts` (antes e depois de uma edição: 7 dias contra 7, mínimo 3 de cada lado, ±15%); `criacao.ts` (ficha do anúncio novo: até 9 fotos nos papéis Capa, Em uso, Escala e medidas, Detalhe do acabamento, Cores e opções, Embalagem, mais 1 vídeo; arquivos guardados 60 dias); `massa` (uma tarefa por anúncio, código AM-n); Biblioteca de prompts com campos `{{campo|padrão}}`.
- **Padrões (`CONFIG_PADRAO`, editáveis em Plataformas e lojas):** produção 25%, lucro 15%, folga da verde 30%, intervalo 3 dias, "bateu" = 90% do teto, piso R$ 5, passo maior 10%, passo menor 5%.
- **Relatórios:** reconhecidos **pelas colunas, não pelo título** (`relatorios/identificar.ts`): Dados Gerais, Palavra-chave/Localização, Grupo, GMV Max da Loja, Visão Geral da loja (`shopee-shop-stats`) e Desempenho do Produto (`parentskudetail`, a loja reconhecida pelos códigos dos produtos). O relatório não traz o orçamento diário: o teto vem do plano, da edição manual ou do coletor (código no console do Chrome na tela do Shopee Ads).
- **IA na Central:** só no Relatório da loja (desde a 1.13.0): os números vão ao Gemini com o **prompt do especialista Shopee v1** (`src/lib/ia/promptAgente.ts`, `VERSAO_PROMPT = "v1 (18/10/2026)"`). Sem a chave, a análise por regras funciona igual.
- **Pontos `[CONFERIR]` da própria Central:** plano grátis da Vercel e do Supabase para uso comercial; o link direto do anúncio no Shopee Ads e o coletor na tela real.
- **O que o ARGOS pediu ao Thomas:** `ARGOS_v1_0_pedido_central.md` (quadro "Novidades da Shopee e do mercado" no Relatório central lendo a parte G; aviso de tarifa diferente; aviso de campanha 21 dias antes; opcional: prompt v2 da análise da loja derivado do ARGOS). Não implementado.

---

## F. REGISTRO DAS ATUALIZAÇÕES

| Data | Tipo | Buscas | O que mudou | Quem |
| :- | :- | :- | :- | :- |
| 20/10/2026 | Criação (completa) | cerca de 140 consultas e leituras (duas frentes: A Shopee, B mercado) | Base criada. Achados que mudam dinheiro: Central com tabela de 2 faixas (A1.11); oCPM desde 07/05/2026 (A2.7); aprendizado de 7 a 14 dias do GMV Max contra o intervalo de 3 dias da Central (A2.5); multa de penalidade desde julho (A4.2); 3 pontos tiram a loja das campanhas de novembro (A3.5); Full+ (A1.9). Ficaram de fora (não lidos): os artigos da parte C3 | DÉDALO v1.8 (na criação do ARGOS) |
| 20/10/2026 | Integração (sem busca nova) | 0 (leitura do prompt do especialista Shopee v1 e da Central v1.22.0) | Entraram A1.12, A2.14 a A2.18, A3.7 a A3.11 e A5.9 (marcados "(especialista)"); A3.6 refeito com o menu real lido pelo coletor; E passou para a Central v1.22.0. Divergência registrada: prazo de envio (A5.5 × A5.9). Itens vencidos continuam 2 | DÉDALO v1.8 |

---

## G. BOLETIM PARA A CENTRAL DE LOJAS

Lido pela tela pedida em `ARGOS_v1_0_pedido_central.md`. JSON válido; sem dado de comprador; sem margem nem custo (a tela pode ser vista pelo gestor).

<!-- boletim-central:inicio -->
```json
{
  "base": "2026-10-20",
  "gerado_em": "2026-10-20T15:00:00-03:00",
  "itens": [
    {"nivel": "critico", "titulo": "3 pontos de penalidade tiram a loja do 11.11 e da Black Friday", "texto": "Pelo guia oficial de campanhas, quem tem 3 pontos ou mais não entra em campanha, e itens já indicados são recusados. Desde julho de 2026 há também multa a partir de 3 pontos (R$ 100, segundo terceiros).", "acao": "Olhar hoje o Desempenho da Conta de cada loja e resolver atraso e cancelamento antes da janela de indicação do 11.11.", "fonte": "Shopee, Guia de Usuário para Campanhas (PDF)", "url": "https://deo.shopeemobile.com/shopee/seller/seller_cms/9723b019880747190c85ef570ebf4615/%5BBR%5D%20Campaigns%20Seller%20Centre%20User%20Guide.pdf", "data_fonte": "2026-10-20", "reconferir_ate": "2026-11-11", "lojas": []},
    {"nivel": "atencao", "titulo": "Tarifa da Central desatualizada acima de R$ 100", "texto": "A Shopee cobra 14% + R$ 20 de R$ 100 a R$ 199,99 e 14% + R$ 26 a partir de R$ 200 desde 01/03/2026. A Central usa 14% + R$ 16 para tudo acima de R$ 80, e as linhas de ROAS desses anúncios saem baixas (R$ 129,90: verde 3,86 na Central, 4,25 pela tabela nova).", "acao": "Pedir ao Thomas a tabela de 4 faixas em taxas.ts; até lá, não subir teto de anúncio acima de R$ 100 que esteja perto da verde.", "fonte": "Brazil Journal e E-Commerce Brasil (página oficial não lida)", "url": "https://www.ecommercebrasil.com.br/artigos/shopee-acaba-com-o-teto-de-comissao-de-r-100-e-aumenta-a-taxa-fixa-cobrada-por-cada-item-vendido-em-ate-550", "data_fonte": "2026-02-23", "reconferir_ate": "2027-01-18", "lojas": ["ageluxdecoracao", "ageluxiluminacao"]},
    {"nivel": "atencao", "titulo": "Faixas de preço que pagam mais tarifa", "texto": "De R$ 80,00 a R$ 88,36, de R$ 100,00 a R$ 104,64 e de R$ 200,00 a R$ 206,97 a loja recebe menos do que no preço logo abaixo da faixa (R$ 79,99, R$ 99,99 e R$ 199,99).", "acao": "Listar os anúncios com preço nessas faixas e mandar ao MIDAS a decisão de preço.", "fonte": "Conta do ARGOS sobre a tabela de 01/03/2026", "url": "https://braziljournal.com/shopee-aumenta-comissoes-o-mercado-livre-agradece/", "data_fonte": "2026-02-04", "reconferir_ate": "2027-01-18", "lojas": []},
    {"nivel": "atencao", "titulo": "GMV Max cobra por impressão desde 07/05/2026", "texto": "A cobrança do GMV Max passou de clique para impressão otimizada (oCPM), com atribuição de 7 dias após o clique ou 1 dia após a visualização. O custo por clique da Central agora é gasto dividido por cliques.", "acao": "Nada a mudar no método; comparar anúncios pelo ROAS e pelo custo por clique calculado.", "fonte": "Central de Anúncios Shopee", "url": "https://ads.shopee.com.br/learn/faq/473/2205", "data_fonte": "2026-05-07", "reconferir_ate": "2027-01-18", "lojas": []},
    {"nivel": "info", "titulo": "Shopee pede 7 a 14 dias sem editar no aprendizado", "texto": "As páginas oficiais do GMV Max pedem não editar a campanha no aprendizado (7 dias numa, 14 noutra). A Central muda o teto a cada 3 dias, calibrada nos resultados da Agelux.", "acao": "Manter o método; anúncio novo ou em teste fica fixo pelo período do plano. Se a entrega cair depois de cada mudança, levar os números ao Thomas.", "fonte": "Central de Anúncios Shopee", "url": "https://ads.shopee.com.br/learn/faq/473/1527", "data_fonte": "2026-10-20", "reconferir_ate": "2027-01-18", "lojas": []},
    {"nivel": "atencao", "titulo": "93% das vendas da Agelux Decoração vêm de anúncio", "texto": "De 01 a 17/10/2026, R$ 23.400 de R$ 25.190 vieram do Ads, nada de vídeo nem de live. 57% dos compradores preferem vídeo caseiro de depoimento.", "acao": "Gravar 1 vídeo curto por semana do puxador mais vendido instalado e ligar ao anúncio.", "fonte": "Estatísticas da loja; CNDL/SPC", "url": "https://www.revistaanamaco.com.br/consumo-on-line-levou-139-milhoes-de-consumidores-as-compras-no-ultimo-ano", "data_fonte": "2026-10-17", "reconferir_ate": "2026-11-17", "lojas": ["ageluxdecoracao"]},
    {"nivel": "info", "titulo": "Full+ dá cerca de 2 pontos a menos de comissão", "texto": "Desde junho de 2026, quem manda 40% ou mais dos pedidos acima de R$ 50 pelo Full ganha até 14% de desconto na comissão, além de cupons e campanhas exclusivas.", "acao": "Avaliar com o MIDAS para os itens acima de R$ 50 que vendem 5 a 10 unidades por mês.", "fonte": "Telegram oficial Shopee Brasil Vendedores; Times Brasil", "url": "https://timesbrasil.com.br/empresas-e-negocios/como-vender-mais-na-shopee-programa-full-promete-ate-5-vezes-mais-pedidos/", "data_fonte": "2026-08-01", "reconferir_ate": "2027-01-18", "lojas": []},
    {"nivel": "info", "titulo": "Importado até US$ 50 sem imposto de importação", "texto": "A MP 1.357/2026 zerou o imposto de importação até US$ 50 desde maio (ICMS continua). Puxador, fita LED e decoração genéricos importados ficaram mais baratos.", "acao": "Destacar o que o importado não tem: desenho próprio, kit, prazo curto.", "fonte": "Agência Senado", "url": "https://www12.senado.leg.br/noticias/materias/2026/05/13/medida-provisoria-zera-taxa-das-blusinhas-para-importacoes-de-ate-us-50", "data_fonte": "2026-05-13", "reconferir_ate": "2027-01-18", "lojas": []}
  ],
  "tarifas_shopee": [
    {"ate": 79.99, "comissao_pct": 0.20, "fixo": 4.0},
    {"ate": 99.99, "comissao_pct": 0.14, "fixo": 16.0},
    {"ate": 199.99, "comissao_pct": 0.14, "fixo": 20.0},
    {"ate": null, "comissao_pct": 0.14, "fixo": 26.0}
  ],
  "tarifas_conferidas_em": "2026-10-20",
  "tarifas_fonte": "Brazil Journal 04/02/2026, E-Commerce Brasil 23/02/2026, ANYMARKET 23/06/2026, Lupfy 09/09/2026; página oficial não lida (conferir no extrato de um pedido)",
  "campanhas": [
    {"nome": "11.11 A Maior Liquida do Ano", "inicio": "2026-11-11", "fim": "2026-11-11", "inscricao_ate": null, "exigencia": "Menos de 3 pontos de penalidade; produto sem outra promoção ativa; desconto dentro da faixa aceita"},
    {"nome": "Black Friday", "inicio": "2026-11-27", "fim": "2026-11-30", "inscricao_ate": null, "exigencia": "Conferir na Central de Marketing"},
    {"nome": "12.12", "inicio": "2026-12-12", "fim": "2026-12-12", "inscricao_ate": null, "exigencia": "Sem fonte oficial aberta; conferir na Central de Marketing"}
  ],
  "vencidos": [
    {"titulo": "Limites de métricas de penalidade de 2022 (A4.6)", "conferido_em": "2022-12-28"},
    {"titulo": "Prazo de envio de 1 dia útil para pagamento até 13h (A5.4)", "conferido_em": "2024-05-16"}
  ]
}
```
<!-- boletim-central:fim -->
