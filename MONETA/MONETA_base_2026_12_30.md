# MONETA · Base viva de 30/12/2026

**Base de 30/12/2026 (MONETA v1.9, a partir da `MONETA_base_2026_11_11.md` inteira).** Entraram E6 e E7 (energia da fábrica). **Juros e inflação (parte A) estão vencidos desde 09/12/2026** e não foram pesquisados de novo: abra a atualização antes de usar a Selic ou o CDI.

Título da base anterior: MONETA · Base viva de 11/11/2026

Arquivo `MONETA_base_2026_11_11.md`: a **primeira base** da MONETA, feita pelo DÉDALO v1.25 (que passa à v1.26 na mesma entrega) na criação do agente (prompt `MONETA_v1_0.md`, seções 7.1 e 37), com a pesquisa de 11/11/2026 (o que cada página aberta disse, com a data, está na parte F).

**Como usar:** a MONETA usa sempre a base de data mais recente da pasta `MONETA/`. Cada atualização gera um arquivo novo (`MONETA_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia), partindo deste inteiro; este arquivo nunca é sobrescrito nem apagado. Item contradito vira `SUBSTITUÍDO em DD/MM/AAAA por [id]`; item que passou da data de reconferir sai `[VELHO]` até ser conferido de novo. Os números que o script usa como padrão ficam na parte G (JSON); quem muda um número ali muda o item da parte que ele resume e roda `python3 MONETA/scripts/calcular_financas.py --testar`.

**Legenda de cada item:** `id` · fato · fonte (com a data da publicação ou da atualização da página) · força · conferido em · reconferir até. **Forças:** `[OFICIAL]` página do órgão (Banco Central, IBGE, Receita, Planalto) aberta e lida; `[OFICIAL-TRECHO]` página oficial vista só no resultado da busca; `[SECUNDÁRIA]` imprensa, escritório de contabilidade, banco, blog técnico; `[NÃO CONFIRMADO]` uma fonte só e sem dono claro. **Marcas de uso:** `[CONFERIR]` o Matheus, o contador ou o dono do assunto conferem antes de decidir; `[PRÁTICA]` costume de gestão financeira, sem fonte única; `[ESTIMATIVA]` número de trabalho do script, trocado pelo da empresa assim que existir.

**Estado em 11/11/2026: 0 itens vencidos.** Juros e inflação: reconferir até **09/12/2026** (próxima reunião do Copom `[CONFERIR a data no calendário do Banco Central]`; um mês no máximo). Crédito e pessoal: reconferir até **11/02/2027** (90 dias). Referências de gestão: reconferir até **11/11/2027** (12 meses).

**Limite da pesquisa desta base (leia antes de decidir):** nenhuma página do Banco Central nem do IBGE foi aberta nesta rodada: a Selic veio de várias reportagens do mesmo dia (04/11/2026), que concordam entre si; o IPCA-15 de outubro, de uma reportagem com os números do IBGE. O CDI não foi lido em lugar nenhum: é estimado pela Selic (A2). Tudo o que é imposto, tabela de INSS e IR, prazo de guia e obrigação **não está aqui**: está na base do NESTOR (o C1 daqui só repete o que a MONETA precisa para o caixa, com o ponteiro).

---

## A. JUROS, INFLAÇÃO E O CUSTO DO DINHEIRO

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| A1 | **Selic de 13,75% ao ano**, mantida pelo Copom em **04/11/2026**, interrompendo uma sequência de cinco cortes (estava em 15% no fim de 2025; 14% em agosto de 2026; 13,75% em setembro de 2026) | O Liberal, 04/11/2026; Diario de Pernambuco, 11/2026; Folha de Pernambuco, 11/2026 (o mesmo fato em três veículos) | [SECUNDÁRIA] | 11/11/2026 | 09/12/2026 |
| A2 | **CDI de bolso = Selic − 0,10 ponto** (perto de **13,65% ao ano**, perto de **1,07% ao mês**). É o custo de oportunidade do caixa parado: o que o dinheiro renderia aplicado sem risco. O CDI exato do dia está na B3 e no Banco Central | Prática de mercado; conta: (1,1365)^(1/12) − 1 | [PRÁTICA] [ESTIMATIVA] | 11/11/2026 | 09/12/2026 |
| A3 | **Inflação: IPCA-15 de outubro de 2026 de 0,32% no mês e 4,62% em 12 meses** (era 4,47% no período anterior; o de setembro foi 0,70% no mês) | BP Money, 23/10/2026 (números do IBGE) | [SECUNDÁRIA] | 11/11/2026 | 09/12/2026 |
| A4 | **Custo do dinheiro da MONETA para investimento operacional:** CDI do mês (A2) **mais um prêmio de 0,5 a 1 ponto ao mês** pelo risco de empresa pequena (seção 17.1 do prompt). Com o CDI de A2, de 1,6% a 2,1% ao mês. Com dinheiro emprestado, a taxa mínima é o custo efetivo do crédito | Prompt, seção 17.1 | [PRÁTICA] | 11/11/2026 | 11/11/2027 |
| A5 | **Juros reais altos** (Selic de 13,75% com inflação perto de 4,6%): perto de 9% ao ano acima da inflação. Para a empresa pequena: dinheiro parado rende bem com risco baixo, e dívida cara pesa muito; estoque parado custa caro | Conta a partir de A1 e A3 | [PRÁTICA] | 11/11/2026 | 09/12/2026 |

## B. CRÉDITO PARA MICRO E PEQUENA EMPRESA

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| B1 | **Pronampe em 2026:** para MEI (até R$ 81 mil por ano), microempresa (até R$ 360 mil) e empresa de pequeno porte (de R$ 360 mil a R$ 4,8 milhões), pela receita do ano anterior. **Juros de no máximo Selic + 6% ao ano** (Lei 14.161/2021; com a Selic de 13,75%, perto de 19,75% ao ano); **prazo de até 72 meses e carência de até 12** (Lei 14.554/2023); **limite de até 30% da receita bruta do ano anterior** (50% para empresa liderada por mulher; empresa com menos de um ano: o maior entre 50% do capital social e 30% de 12 vezes a média mensal). Garantia do FGO (até 100% da operação, com teto por banco de 85% da carteira); o banco pode pedir aval do sócio. Empresa condenada por trabalho escravo ou infantil não pode | Antecipa Fácil, regras de outubro de 2026 | [SECUNDÁRIA] `[CONFERIR no banco]` | 11/11/2026 | 11/02/2027 |
| B2 | **A MP 1.355/2026**, que propunha prazo de 96 meses e limites maiores no Pronampe, **perdeu a validade sem virar lei** | Antecipa Fácil, outubro de 2026 | [SECUNDÁRIA] | 11/11/2026 | 11/02/2027 |
| B3 | **Custo efetivo total (CET):** o banco é obrigado a informar o CET de uma operação de crédito (juros, tarifas, impostos e seguros, ao mês e ao ano) antes da contratação. A MONETA confere pelo script com as parcelas e o que cai na conta (seção 18.2 do prompt), porque o CET informado às vezes deixa de fora o que não é do banco | Regra do Banco Central conhecida (resolução não aberta nesta rodada) | [PRÁTICA] `[CONFERIR o número da norma na próxima base]` | 11/11/2026 | 11/11/2027 |
| B4 | **Ordem de custo das linhas** para empresa pequena, da mais barata à mais cara: prazo do fornecedor; linhas com garantia do governo (B1); capital de giro e financiamento de máquina em banco; antecipação de recebíveis; cheque especial e rotativo do cartão (os mais caros) | Prática de mercado; prompt, seção 18.3 | [PRÁTICA] | 11/11/2026 | 11/11/2027 |
| B5 | **Antecipação nos marketplaces (para comparar pelo script):** Shopee Antecipa citada em **3,5%** (2% para quem tem o selo de Vendedor Indicado), relato fraco na base do ARGOS (item A4.11); Mercado Pago tem antecipação própria (ajuda 18726 citada na base do TALES, não aberta). Em 25 dias, 3,5% de desconto é perto de 4,4% ao mês pelo script (`antecipacao --valor 10000 --desconto 350 --dias 25`) | Bases do ARGOS (20 a 24/10/2026) e do TALES (03/11/2026) | [SECUNDÁRIA] `[CONFERIR com o ARGOS e o TALES]` | 11/11/2026 | 11/02/2027 |

## C. PESSOAL (o que pesa no caixa)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| C1 | **Salário mínimo de 2026: R$ 1.621,00.** Tabela do INSS, teto (R$ 8.475,55), IRRF e a redução da Lei 15.270/2025 ficam na base do NESTOR | Contábeis, 27/01/2026; base do NESTOR de 11/11/2026 | [SECUNDÁRIA] | 11/11/2026 | 11/02/2027 |
| C2 | **Custo de um funcionário CLT além do salário (faixa de bolso):** FGTS de 8%; 13º (1/12 por mês, 8,33%); férias com um terço (11,11% por mês); FGTS sobre 13º e férias; vale-transporte (o que passar de 6% do salário é da empresa); benefícios. Só isso dá **perto de 30% sobre o salário** antes da contribuição patronal, que depende do regime e do anexo do Simples (o NESTOR diz). O número certo é o da folha do contador | Prática de departamento pessoal | [PRÁTICA] [ESTIMATIVA] | 11/11/2026 | 11/11/2027 |
| C3 | **13º salário no caixa:** primeira parcela até **30 de novembro**, segunda até **20 de dezembro** (regra da Lei 4.749/1965, conhecida; não aberta nesta rodada). Os dois entram nas 13 semanas de novembro e dezembro, junto com a Black Friday e o Natal | Prática de departamento pessoal | [PRÁTICA] `[CONFERIR com o contador]` | 11/11/2026 | 11/11/2027 |

## D. MARKETPLACES NO CAIXA (o dono de cada canal confirma)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| D1 | **Shopee:** confirmação automática "geralmente" 7 dias após a entrega, saldo em 24 a 48 h úteis, saque em 3 a 5 dias úteis (perto de **15 a 20 dias entre a venda e o dinheiro**, somando o envio). O cupom da loja sai do repasse | Base do ARGOS, itens A4.11 e A3.9 (relato fraco) | [SECUNDÁRIA] `[CONFERIR com o ARGOS]` | 11/11/2026 | 11/02/2027 |
| D2 | **Mercado Livre:** liberação **8 dias após a entrega** com Mercado Envios, reputação formada e produto novo; 12 dias para usado ou sem reputação; envio próprio de 11 a 28 dias conforme o selo e a confirmação do comprador; **prazo de fabricação** atrasa a liberação. Dinheiro retido em reclamação, devolução e contestação | Base do TALES, itens A8.1, A8.4 e A5.10 | [SECUNDÁRIA] `[CONFERIR com o TALES]` | 11/11/2026 | 11/02/2027 |
| D3 | **TikTok Shop:** prazo de repasse não pesquisado nesta rodada | — | `[CONFERIR com o ORFEU]` | 11/11/2026 | — |
| D4 | **Campanha grande (Black Friday, 11.11, Natal):** a saída (estoque, anúncio, embalagem) vem antes e a entrada vem semanas depois do pico, pelo prazo de cada canal (D1 e D2). A Black Friday de 2026 é na sexta-feira **27/11/2026** | Calendário; prompt, seções 10.6 e 26 | [PRÁTICA] | 11/11/2026 | 30/11/2026 |

## E. REFERÊNCIAS DE GESTÃO (faixas de bolso; o histórico da empresa vale mais)

| id | Fato | Fonte | Força | Conferido | Reconferir até |
| :- | :- | :- | :- | :- | :- |
| E1 | **Caixa mínimo:** um mês de despesas fixas mais impostos e parcelas do mês; confortável, de dois a três meses (prompt, seção 10.3) | Prática de gestão de caixa de empresa pequena | [PRÁTICA] | 11/11/2026 | 11/11/2027 |
| E2 | **Fluxo de caixa de 13 semanas:** horizonte usado em reestruturação de empresas porque é curto o bastante para ser preciso e longo o bastante para ver o aperto | Prática de reestruturação | [PRÁTICA] | 11/11/2026 | 11/11/2027 |
| E3 | **Indicadores de bolso** (prompt, seção 15.2): margem líquida de 5% a 15% saudável no comércio e na fábrica pequena; parcelas acima de 30% da margem de contribuição apertam; dívida ÷ EBITDA acima de 3 é alto; cobertura de juros abaixo de 2 é arriscada; LTV ÷ CAC acima de 3 em assinatura; dias de caixa de pelo menos 30 | Prática de análise de crédito e de gestão; sem fonte única | [PRÁTICA] | 11/11/2026 | 11/11/2027 |
| E4 | **Golpes mais comuns contra empresa pequena:** boleto falso, troca de conta do fornecedor, falso gerente ou falsa central, comprovante de PIX falso, falso comprador de atacado, nota ou cobrança falsa por e-mail (prompt, seção 23.4) | Prática; alertas de bancos e da Febraban (não abertos nesta rodada) | [PRÁTICA] | 11/11/2026 | 11/11/2027 |
| E5 | **Na Central de Lojas (v1.77.0, conferido no código em 11/11/2026):** Ajustes de preço com imposto padrão de **10%**, hora de máquina de **R$ 0,50**, filamento de **R$ 75/kg**, embalagem de R$ 0,49, falha de 0%, anúncio de 10% e margem de 20%; cupom de R$ 1 e desconto de 5% combinados com o Matheus em 29/10/2026; o imposto é calculado na hora (não fica gravado no mês). São padrões, não números da empresa | `service_workflow`, `src/lib/regras/precos.ts` | [OFICIAL] (código lido) | 11/11/2026 | a cada versão da Central |
| E6 | **Potência média em impressão longa:** Bambu Lab A1 perto de **100 W** (80 a 120), A1 mini perto de **75 W** (55 a 90); parada, 5 a 7 W. Ao aquecer a mesa, a A1 puxa de 900 a 1.300 W por 20 a 50 segundos. Uma máquina a 87,5 W, 24 horas por 30 dias, gasta 63 kWh | Wiki da Bambu Lab, fórum e medições publicadas, lidos em 06/12/2026 | [SECUNDÁRIA] [ESTIMATIVA até medir com tomada medidora] | 06/12/2026 | quando medir |
| E7 | **Tarifa de energia para a conta da fábrica:** perto de **R$ 1,16 por kWh** com impostos na bandeira verde e **R$ 1,19 na amarela** (a que o Matheus manda usar) | Reajuste da distribuidora de 27/08/2026, mais impostos | [ESTIMATIVA] `[CONFERIR na conta de luz]` | 15/12/2026 | 27/08/2027 |

## F. FONTES, O QUE ABRIR E REGISTRO

### F1. Páginas lidas nesta base (11/11/2026)

- O Liberal, Copom mantém a Selic em 13,75% (04/11/2026): https://www.oliberal.com/economia/bc-copom-interrompe-ciclo-de-calibracao-e-mantem-taxa-selic-em-13-75-ao-ano-1.1190560 (visto no resultado da busca, com Diario de Pernambuco e Folha de Pernambuco dizendo o mesmo)
- BP Money, IPCA-15 de outubro de 2026 (23/10/2026): https://bpmoney.com.br/economia/ipca-15-desacelera-para-032-em-outubro-mas-inflacao-em-12-meses-sobe-a-462/
- Antecipa Fácil, Pronampe em 2026 (regras de outubro de 2026): https://antecipafacil.com.br/pronampe-como-funciona
- Contábeis, MEI em 2026 e salário mínimo (27/01/2026): https://www.contabeis.com.br/noticias/74842/mei-em-2026-veja-o-que-muda-no-das-nota-fiscal-e-regras/
- Bases do ARGOS (20 a 24/10/2026) e do TALES (03/11/2026), no repositório `agentes`, para os prazos de repasse
- Código da Central de Lojas, v1.77.0 (`service_workflow`, lido em 11/11/2026)

### F2. Páginas que não abriram ou não foram abertas

- Nenhuma página do Banco Central, do IBGE ou da B3 foi aberta: abrir na próxima atualização (F3).

### F3. Onde procurar na próxima atualização (em ordem)

1. **Dinheiro:** a Selic e a data da próxima reunião no site do Banco Central (Copom); o CDI do mês (B3 ou Banco Central); o IPCA do último mês (IBGE).
2. **Crédito:** as regras do Pronampe no banco do Matheus e na página do governo; a norma do CET no Banco Central.
3. **Canais:** os prazos de repasse com o ARGOS, o TALES e o ORFEU (D1 a D3).
4. **Pessoal:** o salário mínimo de 2027 (sai no fim do ano) e o calendário do 13º com o contador.

### F4. Registro das atualizações

| Data | O que mudou | Quem |
| :- | :- | :- |
| 11/11/2026 | Primeira base, com a criação da MONETA v1.0 | DÉDALO v1.25/v1.26 |

## G. O QUE O SCRIPT USA COMO PADRÃO (JSON)

O script v1.0 recebe tudo pela linha de comando ou pelo JSON da empresa; estes são os padrões que a MONETA usa quando a empresa não disse outro número (sempre ditos na resposta):

```json
{
  "data_base": "2026-11-11",
  "selic_ano_pct": 13.75,
  "cdi_ano_pct_estimado": 13.65,
  "cdi_mes_pct_estimado": 1.07,
  "premio_risco_mes_pct": [0.5, 1.0],
  "caixa_minimo_regra": "1 mês de despesas fixas + impostos e parcelas do mês",
  "horizonte_caixa_semanas": 13,
  "cenario_pessimista_venda_pct": -20,
  "fonte": "MONETA_base_2026_11_11.md, itens A1, A2, A4, E1, E2"
}
```
