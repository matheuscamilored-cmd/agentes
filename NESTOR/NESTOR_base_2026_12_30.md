# NESTOR · Base viva de 30/12/2026

**Base de 30/12/2026 (a partir da `NESTOR_base_2026_11_11.md` inteira; prompt v1.3 sem mudança).** Entrou só o E10 (uma série de NF-e para cada plataforma). **A parte B (reforma) venceu em 11/12/2026** e a janela de desistência de B9 fechou em 20/12/2026: atualize antes de aconselhar sobre 2027.

Título da base anterior: NESTOR · Base viva de 11/11/2026

Arquivo `NESTOR_base_2026_11_11.md`: a **primeira base** do NESTOR, feita pelo DÉDALO v1.25 (que passa à v1.26 na mesma entrega) na criação do agente (prompt `NESTOR_v1_0.md`, seções 7.1 e 34), com a pesquisa de 11/11/2026 (o que cada página aberta disse, com a data, está na parte F).

**Como usar:** o NESTOR usa sempre a base de data mais recente da pasta `NESTOR/`. Cada atualização gera um arquivo novo (`NESTOR_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia), partindo deste inteiro; este arquivo nunca é sobrescrito nem apagado. Item contradito vira `SUBSTITUÍDO em DD/MM/AAAA por [id]`; item que passou da data de reconferir sai `[VELHO]` até ser conferido de novo. As tabelas que o script usa estão na parte G; quem muda um número ali muda o script (`NESTOR/scripts/calcular_impostos.py`) no mesmo dia e roda `--testar`.

**Legenda de cada item:** `id` · fato · fonte (com a data da publicação ou da atualização da página) · força · conferido em · reconferir até. **Forças:** `[OFICIAL]` página do órgão ou texto da lei aberto e lido; `[OFICIAL-TRECHO]` página oficial vista só no resultado da busca; `[SECUNDÁRIA]` imprensa especializada, conselho de contabilidade, escritório, blog técnico; `[LEI CONHECIDA]` texto de lei ou decisão conhecido e estável há anos, **não aberto nesta rodada** (conferir no Planalto ou no tribunal antes de citar em parecer que decide dinheiro); `[NÃO CONFIRMADO]` uma fonte só e sem dono claro. **Marcas de uso:** `[CONFERIR]` o contador ou o dono do assunto conferem antes de decidir; `[PRÁTICA]` costume de contabilidade, sem fonte única; `[ESTIMATIVA]` número de trabalho, trocado pelo oficial assim que existir.

**Estado em 11/11/2026: 0 itens vencidos.** Reforma (parte B): reconferir até **11/12/2026** (regulamento novo todo mês; a janela de desistência fecha em 20/12/2026). INSS, IRRF e salário mínimo (parte C): até **05/01/2027** (tabelas de 2027). LC 224 e discussões no STF: até **11/01/2027**. Calendário (parte D): até **11/02/2027**. Tabelas do Simples, regras estáveis, nota e multas: até **11/11/2027**.

**Limite da pesquisa desta base (leia antes de decidir):** nesta rodada **nenhuma página oficial foi aberta** (Planalto, Receita, Portal do Simples, CGSN, STF): os fatos novos de 2026 vieram de fontes secundárias com data, que concordam entre si (conselho de contabilidade, imprensa especializada, escritórios); as tabelas do Simples, as vedações da LC 123, os CFOPs, as decisões antigas do STF e do STJ e as multas são `[LEI CONHECIDA]`. A próxima atualização começa abrindo as páginas oficiais da parte F3, nesta ordem.

---

## A. REGIMES, SIMPLES NACIONAL E DECISÕES DOS TRIBUNAIS

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A1 | **Tabelas do Simples em 2026** (Anexos I a V da LC 123/2006, redação da LC 155/2016): seis faixas por anexo (até R$ 180 mil, 360 mil, 720 mil, 1,8 milhão, 3,6 milhões e 4,8 milhões de receita de 12 meses), com alíquota nominal e parcela a deduzir (parte G). Alíquota efetiva = (RBT12 × nominal − parcela) ÷ RBT12 | LC 123/2006, Anexos I a V | [LEI CONHECIDA] `[CONFERIR no Planalto]` | 11/11/2026 | 11/11/2027 |
| A2 | **Partilha do DAS em 2026, Anexos I e II** (% do DAS): faixas 1 a 5 do I: IRPJ 5,50; CSLL 3,50; Cofins 12,74; PIS 2,76; CPP 41,50; ICMS 34,00. Do II: IRPJ 5,50; CSLL 3,50; Cofins 11,51; PIS 2,49; CPP 37,50; IPI 7,50; ICMS 32,00. Faixa 6 tem outra partilha (parte G) | LC 123/2006, Anexos I e II | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| A3 | **Limites:** MEI R$ 81 mil por ano (sem atualização para 2026); Simples R$ 4,8 milhões; sublimite de ICMS e ISS R$ 3,6 milhões. Passar em até 20%: efeito no ano seguinte; mais de 20%: no mês seguinte (MEI: desde janeiro) | Contábeis, 27/01/2026 (MEI); LC 123/2006, arts. 3º, 18-A, 19, 20 e 30 | [SECUNDÁRIA] (MEI) · [LEI CONHECIDA] (o resto) `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| A4 | **Vedações do Simples que pegam grupo de empresas** (LC 123/2006, art. 3º, § 4º): não pode a empresa (I) de cujo capital participe outra pessoa jurídica; (III) de cujo capital participe pessoa física sócia de outra empresa do Simples, se a receita global passar do limite; (IV) cujo sócio tenha mais de 10% de empresa fora do Simples, se a receita global passar do limite; (V) cujo sócio seja administrador de outra empresa com fins lucrativos, se a receita global passar do limite; (VII) que participe do capital de outra pessoa jurídica; (IX) resultante de cisão nos 5 anos anteriores; (X) sociedade anônima; (XI) cujos sócios guardem com o contratante pessoalidade, subordinação e habitualidade | LC 123/2006, art. 3º, § 4º | [LEI CONHECIDA] `[CONFERIR a redação atual no Planalto]` | 11/11/2026 | 11/11/2027 |
| A5 | **Fator R:** folha de 12 meses (com pró-labore e encargos) ÷ RBT12 de 28% ou mais leva as atividades do Anexo V ao Anexo III. A regra continua em 2027 | LC 123/2006, art. 18, § 5º-J e M; Valor Final, 29/09/2026 (2027) | [LEI CONHECIDA] · [SECUNDÁRIA] | 11/11/2026 | 11/11/2027 |
| A6 | **Lucro Presumido federal:** presunção de 8% (IRPJ) e 12% (CSLL) no comércio e na indústria, 32% e 32% nos serviços; IRPJ 15% e adicional de 10% sobre a base acima de R$ 60 mil no trimestre; CSLL 9%; PIS 0,65% e Cofins 3% cumulativos até 2026; limite de receita de R$ 78 milhões | Lei 9.249/1995; Lei 9.430/1996; Lei 9.718/1998 | [LEI CONHECIDA] | 11/11/2026 | 11/11/2027 |
| A7 | **LC 224/2025:** sancionada em 26/12/2025; os percentuais de presunção do IRPJ e da CSLL sobem 10% sobre a receita anual que passa de **R$ 5 milhões** (serviços: 32% → 35,2% no excedente); IRPJ desde 01/01/2026, CSLL desde 01/04/2026 (noventena) | Barbieri Advogados, publicada em 01/02/2026 e atualizada em novembro de 2026 | [SECUNDÁRIA] | 11/11/2026 | 11/01/2027 |
| A8 | **LC 224 na justiça (até 01/11/2026):** liminar individual em Resende (RJ), MS 5000259-79.2026.4.02.5116 (27/01/2026); tutelas favoráveis nos TRFs da 3ª, 4ª e 5ª Regiões; decisões contrárias (Uberlândia; agravo não provido no TRF-5 em setembro de 2026); mandados de segurança coletivos concedidos na 9ª Vara (10/06/2026) e na 7ª Vara Federal Cível de São Paulo (OAB-SP, 11/10/2026); **ADIs 7.936, 7.944 e 7.982** (presumido) sem julgamento, relator ministro Luiz Fux. Se a liminar cair: tributo com juros, sem multa de mora até 30 dias depois da decisão (CTN, art. 161, § 3º, incluído pela **LC 236/2026**) | Barbieri Advogados, atualizada em novembro de 2026 | [SECUNDÁRIA] | 11/11/2026 | 11/01/2027 |
| A9 | **Lucro Real:** obrigatório acima de R$ 78 milhões de receita e para algumas atividades; IRPJ 15% e adicional de 10% acima de R$ 20 mil por mês; CSLL 9%; PIS 1,65% e Cofins 7,6% não cumulativos até 2026 | Lei 9.718/1998; Lei 10.637/2002; Lei 10.833/2003 | [LEI CONHECIDA] | 11/11/2026 | 11/11/2027 |
| A10 | **DIFAL na venda do Simples para consumidor de outro estado não é devido:** o STF julgou inconstitucional a cláusula nona do Convênio ICMS 93/2015, que cobrava o DIFAL das empresas do Simples (ADI 5464, cautelar de 2016 e mérito de 2021) | STF, ADI 5464 | [LEI CONHECIDA] `[CONFERIR com o contador o estado de destino]` | 11/11/2026 | 11/11/2027 |
| A11 | **DIFAL na compra de outro estado (entrada) pode ser cobrado da empresa do Simples** se houver lei estadual (STF, Tema 517, RE 970.821, 2021) | STF, Tema 517 | [LEI CONHECIDA] `[CONFERIR a lei do estado]` | 11/11/2026 | 11/11/2027 |
| A12 | **Industrialização por encomenda:** não incide ISS quando o bem encomendado volta a ser industrializado ou vendido pelo encomendante (STF, Tema 816, RE 882.461, 2020); para uso final do cliente, o enquadramento pode mudar | STF, Tema 816 | [LEI CONHECIDA] `[CONFERIR com o contador]` | 11/11/2026 | 11/11/2027 |
| A13 | **Transferência entre estabelecimentos do mesmo titular** não tem ICMS (STF, ADC 49, 2021); a LC 204/2023 regulou a transferência do crédito | STF, ADC 49; LC 204/2023 | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| A14 | **Crédito de ICMS de quem compra do Simples:** o comprador contribuinte pode aproveitar o ICMS do DAS sobre mercadoria para comercialização ou industrialização, no percentual informado na nota (LC 123/2006, art. 23) | LC 123/2006, art. 23 | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| A15 | **ICMS entre estados:** 4% para produto importado (Resolução do Senado 13/2012); 7% ou 12% conforme a origem e o destino (Resolução do Senado 22/1989). **Alíquota interna geral de São Paulo citada: 18%** (há alíquotas próprias por produto) | Resoluções do Senado; RICMS/SP (regra conhecida) | [LEI CONHECIDA] `[CONFERIR a do produto na Sefaz]` | 11/11/2026 | 11/11/2027 |

## B. REFORMA TRIBUTÁRIA (IBS, CBS, SIMPLES HÍBRIDO)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B1 | **Leis da reforma:** Emenda Constitucional 132/2023; LC 214/2025 (16/01/2025), alterada pela LC 227/2026 (14/01/2026); resoluções CGSN 186, 190, 191 e 194/2026; Resolução CGIBS 6/2026; Ato Conjunto RFB/CGIBS 4/2026 | Tudo Cálculo, 04/09/2026 (lista das fontes da página) | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B2 | **2026, ano de teste:** CBS de 0,9% e IBS de 0,1% destacados na nota e compensáveis com PIS e Cofins (o desembolso total não muda); Simples sem mudança em 2026 | Tudo Cálculo, 04/09/2026; Brasil 61, 13/07/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B3 | **Desde 03/08/2026**, empresas do regime regular não emitem documento fiscal eletrônico sem os campos de IBS e CBS (a nota é rejeitada); as multas por não destacar foram adiadas para o primeiro dia do quarto mês depois da publicação dos regulamentos do IBS e da CBS | Brasil 61, 13/07/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B4 | **2027:** PIS e Cofins acabam; CBS cheia (referência − 0,1 ponto); IBS de 0,1%; IPI a zero para quase tudo, menos o que vem da Zona Franca de Manaus; começam o Imposto Seletivo e o cashback da CBS; o Simples passa a mostrar IBS e CBS na nota. 2028 como 2027. 2029 a 2032: ICMS e ISS caem um décimo por ano e o IBS sobe na mesma medida. 2033: ICMS e ISS acabam | Tudo Cálculo, 04/09/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B5 | **Alíquota de referência estimada** pelo Comitê Gestor do IBS em julho de 2026: **CBS 9,21%** e IBS 18,70% (27,91% juntas); em 2027 e 2028, CBS = referência − 0,1 ponto (perto de 9,1%). O número oficial depende de resolução do Senado prevista até o fim de 2026 | Tudo Cálculo, 04/09/2026 | [SECUNDÁRIA] [ESTIMATIVA] | 11/11/2026 | 11/12/2026 |
| B6 | **Simples por dentro em 2027 e 2028 (Anexo I):** CBS 15,33% e IBS 0,17% do DAS, no lugar dos 15,50% de PIS e Cofins; ICMS 34%. 2029: CBS 15,50%, ICMS 30,60%, IBS 3,40%. 2032: ICMS 20,40%, IBS 13,60%. 2033: CBS 15,50%, IBS 34%. As alíquotas nominais das faixas 1 a 5 não mudam | Valor Final, atualizada em 29/09/2026 | [SECUNDÁRIA] `[CONFERIR na LC 214]` | 11/11/2026 | 11/12/2026 |
| B7 | **Simples híbrido:** por semestre, a empresa pode pagar IBS e CBS no regime regular, fora do DAS (IRPJ, CSLL, CPP, ICMS e ISS continuam no DAS), com crédito nas próprias compras e crédito integral para o cliente. Quem recebe ressarcimento de IBS ou CBS em dinheiro fica impedido de voltar ao DAS para esses tributos por até 2 anos | Valor Final, 29/09/2026; Tudo Cálculo, 04/09/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B8 | **Crédito do cliente que compra do Simples por dentro:** o valor de IBS e CBS efetivamente cobrado no DAS ("em montante equivalente ao cobrado por meio desse regime único"); exemplos da página: Anexo I faixa 1 perto de 0,62% da venda; Anexo III faixa 3 perto de 1,75% | Valor Final, 29/09/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B9 | **Janelas para 2027 (Resolução CGSN 194, de 25/09/2026, publicada em 28/09/2026 em edição extra do DOU):** opção pelo Simples para 2027 de **01/09 a 15/10/2026**; opção pelo regime regular de IBS e CBS (híbrido) até **30/10/2026**, com efeito em 01/01/2027; **desistência** de uma ou de outra de **03/11 a 20/12/2026** (antes, até 30/11); pendências de indeferimento regularizáveis até 30/10/2026; empresa com CNPJ aberto entre 16/10 e 31/12/2026 (Simples) ou entre 31/10 e 31/12/2026 (regime regular) tem regra própria | CFC, 29/09/2026; ReformaTributaria.com, 29/09/2026 | [SECUNDÁRIA] (duas fontes que concordam) | 11/11/2026 | 11/12/2026 |
| B10 | **Segundo semestre de 2027:** a opção pelo híbrido abre de **01/03 a 31/03/2027**; sem escolha, IBS e CBS ficam no DAS. (Uma fonte anterior à CGSN 194 falava em março e setembro de cada ano) | Valor Final, 29/09/2026; Tudo Cálculo, 04/09/2026 | [SECUNDÁRIA] `[CONFERIR na resolução]` | 11/11/2026 | 11/12/2026 |
| B11 | **Novos anexos do Simples** (LC 214/2025, Anexos XVIII a XXII) a partir de 01/01/2027; a alíquota nominal da faixa 6 cai 0,10 ponto em 2027 e 2028 (Anexo I: 19% → 18,90%); a página cita também o fim do regime de caixa, **a indústria passando para o Anexo I** e um sublimite de R$ 3,6 milhões que abrange ICMS, ISS e IBS | Valor Final, 29/09/2026 | [SECUNDÁRIA] `[CONFERIR na LC 214 antes de qualquer conta de 2027: "indústria no Anexo I" não foi visto em outra fonte]` | 11/11/2026 | 11/12/2026 |
| B12 | **MEI na reforma:** sem opção híbrida; paga IBS e CBS em valor fixo no DAS-MEI a partir de 2027; continua escolhendo o Simei em janeiro | Valor Final, 29/09/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B13 | **Quem tende a ganhar com cada forma:** venda para empresa que compara custo líquido e muita compra com crédito tendem ao híbrido; venda para consumidor final e poucas compras com imposto tendem a ficar no DAS (a página dá exemplos numéricos e tem uma inconsistência no exemplo de venda para empresa) | Valor Final, 29/09/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| B14 | **Pagamento dividido (split payment):** previsto na LC 214/2025 para o recolhimento de IBS e CBS na liquidação do pagamento, com implantação gradual; o que vale em 2027 não foi conferido nesta rodada | LC 214/2025 (tema conhecido) | [NÃO CONFIRMADO] `[CONFERIR na próxima base]` | 11/11/2026 | 11/12/2026 |

## C. PESSOAS: PRÓ-LABORE, FOLHA, DIVIDENDOS E MEI

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| C1 | **Salário mínimo de 2026: R$ 1.621,00** | Contábeis, 27/01/2026 | [SECUNDÁRIA] | 11/11/2026 | 05/01/2027 |
| C2 | **Tabela do INSS do empregado em 2026** (progressiva, cada faixa sobre a sua parte): até R$ 1.621,00, 7,5%; até R$ 2.902,84, 9%; até R$ 4.354,27, 12%; até **R$ 8.475,55 (teto)**, 14%. Desconto mínimo R$ 121,58 e máximo R$ 988,09. Contribuinte individual: 20% (normal) ou 11% (simplificado); prestando serviço a empresa, a empresa retém 11% | Trivium Contábil, publicada em 07/06/2026, modificada em 09/11/2026 | [SECUNDÁRIA] | 11/11/2026 | 05/01/2027 |
| C3 | **INSS do sócio sobre o pró-labore: 11%** até o teto (no máximo R$ 932,31 em 2026); contribuição patronal de 20% fora do Simples e no Anexo IV (nos Anexos I, II, III e V está no DAS) | Regra conhecida (Lei 8.212/1991; LC 123/2006, art. 13, VI, e art. 18, § 5º-C) | [LEI CONHECIDA] `[CONFERIR com o contador]` | 11/11/2026 | 05/01/2027 |
| C4 | **IRRF mensal de 2026:** até R$ 2.428,80 isento; até R$ 2.826,65, 7,5% (deduz R$ 182,16); até R$ 3.751,05, 15% (R$ 394,16); até R$ 4.664,68, 22,5% (R$ 675,49); acima, 27,5% (R$ 908,73). Desconto simplificado mensal de R$ 607,20; dependente R$ 189,59 | Meu Contador Online, publicada em 04/02/2026, modificada em 09/02/2026 | [SECUNDÁRIA] `[CONFERIR na Receita]` | 11/11/2026 | 05/01/2027 |
| C5 | **Lei 15.270/2025 (sancionada em 26/11/2025):** isenção de IRPF para rendimentos mensais **até R$ 5.000,00** (redução de até R$ 312,89, imposto zero); de R$ 5.000,01 a R$ 7.350,00, redução = **R$ 978,62 − 0,133145 × rendimento**; acima de R$ 7.350,00, tabela normal. No ano: isenção até R$ 60.000,00, reduções até R$ 88.200,00 | Mayer Brown, 03/12/2025; Meu Contador Online, 04/02/2026 | [SECUNDÁRIA] (duas fontes) | 11/11/2026 | 05/01/2027 |
| C6 | **Lucros e dividendos desde janeiro de 2026:** retenção de **10%** na fonte quando a mesma pessoa jurídica paga à mesma pessoa física residente **mais de R$ 50.000,00 no mesmo mês**, "sobre o respectivo montante, sem quaisquer deduções" (sobre o total do mês); é antecipação do IRPFM | Mayer Brown, 03/12/2025; Contábeis, 19/12/2025 | [SECUNDÁRIA] (duas fontes) | 11/11/2026 | 05/01/2027 |
| C7 | **Transição dos lucros até 2025:** sem retenção se a distribuição foi aprovada até 31/12/2025 pelo órgão societário, for exigível e ocorrer nos termos da aprovação; no IRPFM, a dedução pede aprovação até 31/12/2025 e pagamento de 2026 a 2028 | Mayer Brown, 03/12/2025 | [SECUNDÁRIA] `[CONFERIR com o contador o que foi aprovado]` | 11/11/2026 | 05/01/2027 |
| C8 | **IRPFM:** renda anual acima de R$ 600.000,00; alíquota progressiva de 0% a 10% até R$ 1.200.000,00 e 10% acima; fora da base: ganho de capital (com exceções), herança e doação, poupança e alguns títulos isentos, indenizações, dividendos da transição; **redutor** quando a alíquota efetiva da empresa somada à do IRPFM passa de 34% (40% seguradoras e algumas financeiras; 45% bancos) | Mayer Brown, 03/12/2025 | [SECUNDÁRIA] | 11/11/2026 | 05/01/2027 |
| C9 | **Dividendos ao exterior:** 10% desde janeiro de 2026, qualquer valor (com exceções para governos estrangeiros, fundos soberanos e previdência) | Mayer Brown, 03/12/2025 | [SECUNDÁRIA] | 11/11/2026 | 05/01/2027 |
| C10 | **Dividendos no Simples:** a Lei 15.270/2025 não menciona o Simples; os fundamentos apontam para a não aplicação, mas há risco de interpretação restritiva e de autuação; a Solução de Consulta COSIT 244/2025 não analisou a lei nova | Contábeis, 19/12/2025 | [SECUNDÁRIA] (tema em discussão) | 11/11/2026 | 11/01/2027 |
| C11 | **Distribuição isenta no Simples sem escrituração contábil:** limitada à presunção do Lucro Presumido sobre a receita, menos o IRPJ do DAS; com escrituração contábil, o lucro contábil inteiro | Resolução CGSN 140/2018 (regra conhecida) | [LEI CONHECIDA] `[CONFERIR com o contador]` | 11/11/2026 | 11/11/2027 |
| C12 | **DAS-MEI de 2026** (por mês): comércio e indústria R$ 82,05; serviços R$ 86,05; comércio e serviços R$ 87,05 | Contábeis, 27/01/2026 | [SECUNDÁRIA] | 11/11/2026 | 05/01/2027 |
| C13 | **Nota do MEI:** em 2026, obrigatória só para pessoa jurídica (para pessoa física, quando pedir); **a partir de 2027, obrigatória em todas as vendas** | Contábeis, 27/01/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |

## D. CALENDÁRIO E OBRIGAÇÕES (empresa pequena)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| D1 | **DAS do Simples e DAS-MEI:** vencem no **dia 20 do mês seguinte** ao da receita (PGDAS-D no mesmo prazo) | Regra conhecida (Resolução CGSN 140/2018) | [LEI CONHECIDA] `[CONFERIR feriado e fim de semana]` | 11/11/2026 | 11/02/2027 |
| D2 | **INSS da folha e do pró-labore e IRRF** (DCTFWeb): dia 20 do mês seguinte; **FGTS Digital**: dia 20 do mês seguinte | Regra conhecida | [PRÁTICA] `[CONFERIR com o contador]` | 11/11/2026 | 11/02/2027 |
| D3 | **DEFIS** (declaração anual do Simples): até 31 de março; **DASN-SIMEI**: até 31 de maio | Regra conhecida | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/02/2027 |
| D4 | **13º salário:** primeira parcela até 30/11, segunda até 20/12 | Lei 4.749/1965 | [LEI CONHECIDA] | 11/11/2026 | 11/11/2027 |
| D5 | **Inventário do estoque** levantado em 31 de dezembro, inclusive o que está em poder de terceiros; empresa do Simples que vende mercadoria mantém o livro Registro de Inventário | Regra conhecida (Resolução CGSN 140/2018) | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| D6 | **Declaração estadual do Simples para substituição, DIFAL de entrada e antecipação** (em São Paulo, a DeSTDA), quando houver essas operações | Regra conhecida | [PRÁTICA] `[CONFERIR com o contador o nome e o prazo no estado]` | 11/11/2026 | 11/02/2027 |
| D7 | **Prazos fatais agora:** desistência da opção de 2027 até **20/12/2026** (B9); híbrido do 2º semestre em **março de 2027** (B10) | B9 e B10 | [SECUNDÁRIA] | 11/11/2026 | 11/12/2026 |
| D8 | **Guarda de documentos:** XML das notas, PGDAS, guias e folha por pelo menos 5 anos contados do ano seguinte ao fato (prazo em que o fisco pode lançar) | CTN, arts. 150, § 4º, e 173 (regra conhecida) | [PRÁTICA] | 11/11/2026 | 11/11/2027 |

## E. NOTA, CFOP, NCM, FISCALIZAÇÃO, MULTAS E CRIMES

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E1 | **CFOPs mais usados** por fábrica pequena: venda de produção 5.101/6.101; de mercadoria comprada 5.102/6.102; a não contribuinte de outro estado 6.107/6.108; devolução 1.201/2.201 e 1.202/2.202; feira 5.904/6.904 com retorno 1.904/2.904; consignação 5.917/6.917 com devolução 1.918/2.918; amostra 5.911/6.911; bonificação e brinde 5.910/6.910; conserto 5.915/6.915 com retorno 1.916/2.916; demonstração 5.912/6.912 com retorno 1.913/2.913; industrialização por encomenda 5.901/6.901 com retorno 1.902/2.902 | Tabela de CFOP (Convênio s/nº de 1970 e ajustes SINIEF) | [LEI CONHECIDA] `[CONFERIR com o contador antes de cadastrar]` | 11/11/2026 | 11/11/2027 |
| E2 | **CSOSN** (Simples, ICMS na nota): 101 com permissão de crédito; 102 sem permissão de crédito; 103 isenção por faixa; 500 ICMS cobrado antes por substituição; 900 outros | Ajuste SINIEF (tabela conhecida) | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| E3 | **NCM de partida** para os produtos da família: brinquedo 9503.00 (subitem pelo tipo); estatueta e objeto de enfeite de plástico 3926.40.00; guarnição de móvel de plástico (puxador) 3926.30.00; outra obra de plástico 3926.90.90; filamento de outros plásticos com corte maior que 1 mm 3916.90.90; vela 3406.00.00; preparação para perfumar ambiente 3307.49.00; creme de beleza e nutritivo 3304.99.10 | Nomenclatura Comum do Mercosul (TIPI); leitura do DÉDALO | [NÃO CONFIRMADO] `[CONFERIR com o contador cada um: é ponto de partida, não classificação]` | 11/11/2026 | 11/11/2027 |
| E4 | **PIS e Cofins monofásicos** (até 2026) em perfumaria, higiene e cosméticos (capítulo 33, Lei 10.147/2000): quem revende no Simples segrega e não paga essa parte; o fabricante no Simples, `[CONFERIR]`. Em 2027, PIS e Cofins acabam | Lei 10.147/2000 (regra conhecida) | [LEI CONHECIDA] `[CONFERIR com o contador]` | 11/11/2026 | 11/12/2026 |
| E5 | **Multa de mora federal:** 0,33% ao dia, até 20%, mais juros pela Selic (Lei 9.430/1996, art. 61). **Multa de ofício:** 75%; **qualificada** (sonegação, fraude, conluio): 100%, e 150% na reincidência (art. 44, redação da Lei 14.689/2023) | Lei 9.430/1996; Lei 14.689/2023 | [LEI CONHECIDA] `[CONFERIR]` | 11/11/2026 | 11/11/2027 |
| E6 | **Denúncia espontânea** (CTN, art. 138) afasta a multa de ofício de quem confessa e paga antes de qualquer fiscalização; **não vale** para tributo declarado e pago com atraso (Súmula 360 do STJ) | CTN; STJ, Súmula 360 | [LEI CONHECIDA] | 11/11/2026 | 11/11/2027 |
| E7 | **Crimes:** suprimir ou reduzir tributo omitindo informação, com nota falsa ou documento falso (Lei 8.137/1990, art. 1º); deixar de recolher tributo descontado ou cobrado de terceiro (art. 2º, II); o STF decidiu que deixar de recolher, de forma contumaz e com dolo de apropriação, o ICMS próprio declarado pode ser crime (RHC 163.334, 2019) | Lei 8.137/1990; STF, RHC 163.334 | [LEI CONHECIDA] | 11/11/2026 | 11/11/2027 |
| E8 | **O fisco recebe informação** das instituições de pagamento e dos bancos (e-Financeira para a Receita; declaração de meios de pagamento aos estados), inclusive de PIX, e dos marketplaces nas obrigações de cada estado | Tema conhecido; nenhuma página aberta nesta rodada | [NÃO CONFIRMADO] `[CONFERIR os nomes e o alcance na próxima base]` | 11/11/2026 | 11/02/2027 |
| E9 | **Parcelamento ordinário do Simples** em até 60 parcelas; **transação da PGFN** com desconto para pequena empresa conforme os editais abertos; **exclusão do Simples por débito** por termo com prazo para regularizar | Regras conhecidas; nenhuma página aberta nesta rodada | [NÃO CONFIRMADO] `[CONFERIR prazo e edital na hora]` | 11/11/2026 | 11/02/2027 |
| E10 | **NF-e emitida por mais de uma plataforma no mesmo CNPJ:** use **uma série para cada emissor**, para a numeração de um não bater com a do outro. Na casa, definido com o contador em 07/12/2026: **Shopee série 2, Mercado Livre série 3**. Antes de ligar outro emissor (uma loja nova, um ERP), escolha uma série livre com o contador e confira o último número usado; a série 4 foi só sugerida como reserva `[CONFERIR com o contador]` | Conversa do projeto com o Financeiro, 07/12/2026 | [PRÁTICA], decisão da casa | 07/12/2026 | 07/12/2027 |

---

## F. FONTES, O QUE ABRIR E REGISTRO

### F1. Páginas lidas nesta base (11/11/2026)

| Página | Data da página | O que deu | Força |
| :- | :- | :- | :- |
| Tudo Cálculo, "Reforma Tributária 2027: o que muda e a decisão do Simples em setembro" | 04/09/2026 | Calendário de 2026 a 2033, CBS estimada, lista das leis e resoluções (B1, B2, B4, B5, B7, B10) | [SECUNDÁRIA] |
| Valor Final, "Reforma Tributária no Simples Nacional: o que muda em 2027" | Atualizada em 29/09/2026, conferida no DOU nesse dia, segundo a página | Simples por dentro e híbrido, partilha, crédito do cliente, janelas, novos anexos, MEI (B6 a B8, B10 a B13) | [SECUNDÁRIA] |
| CFC, "CGSN prorroga prazos do Simples Nacional e do regime de IBS e CBS" | 29/09/2026 | Resolução CGSN 194/2026 e as datas (B9) | [SECUNDÁRIA] |
| ReformaTributaria.com, "Opção pelo regime regular de IBS e CBS no Simples Nacional é prorrogada para 30 de outubro" | 29/09/2026 | As mesmas datas, publicação em edição extra do DOU de 28/09/2026 (B9) | [SECUNDÁRIA] |
| Brasil 61, "Destaque de IBS e CBS nas notas fiscais será obrigatório a partir de agosto" | 13/07/2026 | Campos obrigatórios desde 03/08/2026 e multas adiadas (B2, B3) | [SECUNDÁRIA] |
| Barbieri Advogados, "Lucro presumido: liminar suspende alta de 10% da LC 224/2025" | 01/02/2026, atualizada em novembro de 2026 | LC 224/2025 e o estado das ações até 01/11/2026 (A7, A8) | [SECUNDÁRIA] |
| Mayer Brown, "Sancionada a Lei n.º 15.270/2025" | 03/12/2025 | Isenção, redução, dividendos, transição, IRPFM, exterior (C5 a C9) | [SECUNDÁRIA] |
| Contábeis, "Dividendos no Simples Nacional e a nova Lei 15.270" | 19/12/2025 | Retenção de 10% e a discussão no Simples (C6, C10) | [SECUNDÁRIA] |
| Contábeis, "MEI em 2026: veja o que muda no DAS, nota fiscal e regras" | 27/01/2026 | Salário mínimo, DAS-MEI, limite do MEI, nota do MEI (A3, C1, C12, C13) | [SECUNDÁRIA] |
| Trivium Contábil, "Tabela INSS 2026" | 07/06/2026, modificada em 09/11/2026 | Faixas e teto do INSS (C2) | [SECUNDÁRIA] |
| Meu Contador Online, "Como calcular Imposto de Renda Mensal de 2026" | 04/02/2026, modificada em 09/02/2026 | Tabela do IRRF, desconto simplificado, redução da Lei 15.270 (C4, C5) | [SECUNDÁRIA] |

### F2. Páginas que não abriram ou não foram abertas

- Barbieri Advogados, página geral da Lei 15.270/2025: erro do site (o conteúdo veio de outras duas fontes).
- Marra CLT, tabela do INSS: o site recusa leitura automática (fica na lista de abrir pela pessoa).
- **Nenhuma página oficial** (Planalto, Receita Federal, Portal do Simples, CGSN no DOU, STF, STJ, Sefaz) foi aberta nesta rodada.

### F3. Onde procurar na próxima atualização (em ordem)

1. Portal do Simples Nacional (notícias e resoluções do CGSN, em especial a 194/2026 e o que vier sobre março de 2027).
2. Planalto: LC 123/2006 (art. 3º, § 4º; anexos), LC 214/2025 com a LC 227/2026 (anexos do Simples de 2027, partilha, split payment), Lei 15.270/2025, LC 224/2025 e LC 236/2026.
3. Receita Federal: tabelas do IRRF e do INSS de 2027, resolução do Senado com a alíquota de referência da CBS, perguntas e respostas da reforma.
4. Comitê Gestor do IBS: alíquotas e regulamento do IBS.
5. Sefaz de São Paulo: alíquota interna, substituição por NCM dos produtos da família, DeSTDA, NFC-e.
6. STF: andamento das ADIs 7.936, 7.944 e 7.982 (LC 224) e qualquer ação sobre dividendos no Simples.
7. Depois, as fontes secundárias, sempre marcadas.

### F4. Registro das atualizações

| Data | Quem | O que mudou |
| :- | :- | :- |
| 11/11/2026 | DÉDALO v1.25, na criação do NESTOR v1.0 | Primeira base: partes A a G |

---

## G. TABELAS QUE O SCRIPT USA

O script `NESTOR/scripts/calcular_impostos.py` tem estas tabelas no começo do arquivo (constantes `ANEXOS`, `PARTILHA`, `CBS_IBS_NO_DAS_2027`, `CBS_IBS_REGULAR_2027_ESTIMADA`, `PRESUNCAO`, `TETO_INSS`, `IRRF_2026` e as dos dividendos). Mudou aqui, muda lá, no mesmo dia, com o `--testar`.

**G1. Simples Nacional 2026 (alíquota nominal % / parcela a deduzir R$), por faixa de RBT12**

| Faixa (RBT12 até) | Anexo I | Anexo II | Anexo III | Anexo IV | Anexo V |
| :- | :- | :- | :- | :- | :- |
| 1 (R$ 180.000,00) | 4,00 / 0 | 4,50 / 0 | 6,00 / 0 | 4,50 / 0 | 15,50 / 0 |
| 2 (R$ 360.000,00) | 7,30 / 5.940 | 7,80 / 5.940 | 11,20 / 9.360 | 9,00 / 8.100 | 18,00 / 4.500 |
| 3 (R$ 720.000,00) | 9,50 / 13.860 | 10,00 / 13.860 | 13,50 / 17.640 | 10,20 / 12.420 | 19,50 / 9.900 |
| 4 (R$ 1.800.000,00) | 10,70 / 22.500 | 11,20 / 22.500 | 16,00 / 35.640 | 14,00 / 39.780 | 20,50 / 17.100 |
| 5 (R$ 3.600.000,00) | 14,30 / 87.300 | 14,70 / 85.500 | 21,00 / 125.640 | 22,00 / 183.780 | 23,00 / 62.100 |
| 6 (R$ 4.800.000,00) | 19,00 / 378.000 | 30,00 / 720.000 | 33,00 / 648.000 | 33,00 / 828.000 | 30,50 / 540.000 |

**G2. Partilha (% do DAS), faixa 6:** Anexo I: IRPJ 13,50; CSLL 10,00; Cofins 28,27; PIS 6,13; CPP 42,10; ICMS 0. Anexo II: IRPJ 8,50; CSLL 7,50; Cofins 20,96; PIS 4,54; CPP 23,50; IPI 35,00; ICMS 0. (Faixas 1 a 5 no item A2.)

**G3. Reforma:** CBS e IBS no DAS do Anexo I em 2027 e 2028: 15,50% do DAS (B6). CBS e IBS do regime regular em 2027 para o crédito do cliente: **9,21%** `[ESTIMATIVA]` (referência estimada 9,21 − 0,1 da CBS + 0,1 do IBS; B5).

**G4. Presumido:** presunção comércio 8/12, indústria 8/12, serviços 32/32 (IRPJ/CSLL); IRPJ 15%; adicional 10% acima de R$ 60.000,00 no trimestre; CSLL 9%; PIS 0,65%; Cofins 3%; aviso da LC 224 acima de R$ 5.000.000,00 por ano. Contribuição patronal na comparação: 27,8% da folha `[ESTIMATIVA]` (20% mais RAT e terceiros de bolso).

**G5. Pessoas 2026:** teto do INSS R$ 8.475,55; INSS do sócio 11%; IRRF (C4); dependente R$ 189,59; simplificado R$ 607,20; redução até R$ 5.000,00 de R$ 312,89; redução de R$ 5.000,01 a R$ 7.350,00 = 978,62 − 0,133145 × rendimento; CPP fora do Simples 20%.

**G6. Dividendos 2026:** limite de R$ 50.000,00 por mês, da mesma empresa à mesma pessoa; retenção de 10% sobre o total.

**G7. Limites:** MEI R$ 81.000,00; sublimite R$ 3.600.000,00; Simples R$ 4.800.000,00.
