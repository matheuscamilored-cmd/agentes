# MIDAS — Pesquisa C: canais, preço e números de referência

Pesquisa feita pelo DÉDALO em 20/10/2026 para escrever o `MIDAS_v1_0.md`. Números de mercado mudam rápido: estão aqui com data e fonte, e a base de conhecimento manda reconferir a cada 90 dias.

**Rótulos:** [OFICIAL] página da própria empresa ou órgão; [INDEP] estudo com amostra declarada; [SECUNDÁRIA] imprensa ou guia que cita a fonte; [PRAT] dado de consultoria ou praticante; [CONTA] fórmula ou conta feita pelo DÉDALO a partir dos números acima.

---

## C1. Carrinho abandonado e checkout

- **Baymard Institute (página atualizada em 22/09/2025):** taxa média de abandono de 70,22%, média de 50 estudos. Motivos (EUA, sem contar quem "só estava olhando"): custos extras altos (frete, taxa, imposto) 40%; entrega lenta 20%; desconfiança em pôr o cartão 19%; conta obrigatória 18%; checkout longo ou complicado 17%; erros no site 17%; política de troca ruim 13%; total não visível antes 12%; cartão recusado 10%; poucos meios de pagamento 9%. [INDEP] https://baymard.com/lists/cart-abandonment-rate
- **Uso no MIDAS:** antes de mais tráfego, tirar as causas de abandono que dependem do negócio: preço total visível cedo, frete claro, compra sem conta obrigatória, Pix e cartão, troca clara.

## C2. Pix e pagamento no Brasil

- **Global Payments Report 2026 (Worldpay/Global Payments, via Poder360, 25/05/2026):** em 2025, o Pix ficou com 42% do valor do comércio eletrônico brasileiro e o cartão de crédito com 40%. Projeção para 2030: Pix 44%, crédito 34%, carteiras digitais 15%. [SECUNDÁRIA] https://www.poder360.com.br/poder-economia/pix-chega-a-42-dos-pagamentos-on-line-no-brasil/
- **Parcelamento (pesquisa da DM com 8.489 clientes dela, 2025; não representa o país):** 69,3% parcelam compras no crédito; 61,1% em 2 ou 3 vezes; 7,5% em 10 vezes ou mais; 75,2% sempre procuram "sem juros". [SECUNDÁRIA] https://monitormercantil.com.br/cerca-de-69-dos-brasileiros-parcelam-compras-no-credito/
- **Uso no MIDAS:** oferecer Pix com desconto que caiba na margem (a taxa do Pix costuma ser menor que a do cartão; conferir no meio de pagamento do Matheus) e parcelamento curto sem juros quando a margem paga a taxa de antecipação. Mostrar sempre o total (pesquisa B5).

## C3. WhatsApp

- **Opinion Box 2025 (via ABC da Comunicação, 04/05/2026):** 97% dos adultos usam o WhatsApp todo dia; 62% já desistiram de uma compra depois de uma experiência ruim no atendimento (a pergunta não era só sobre WhatsApp). [SECUNDÁRIA] https://www.abcdacomunicacao.com.br/62-dos-consumidores-ja-desistiram-de-comprar-no-whatsapp-e-empresas-nem-sabem-quanto-dinheiro-estao-perdendo/
- Custo por mensagem, janelas de conversa e categorias da API oficial: estão na base do HERMES (B6), que acompanha a Meta. O MIDAS não repete esses números.
- **Uso no MIDAS:** o roteiro de conversa e o tempo de resposta são do MIDAS; a parte técnica e o custo das mensagens, do HERMES e do Thomas.

## C4. Tarifas dos marketplaces (conferir no painel antes de usar)

- **Shopee, desde 01/03/2026** (guia da Rua CEP com dados de maio de 2026, e confirmado por E-commerce na Prática em 28/07/2026): até R$ 79,99, comissão de 20% + R$ 4 por item; de R$ 80 a R$ 99,99, 14% + R$ 16; de R$ 100 a R$ 199,99, 14% + R$ 20; de R$ 200 em diante, 14% + R$ 26. Frete grátis obrigatório desde março de 2026; o antigo teto de R$ 100 de comissão caiu. Vendedor pessoa física com mais de 450 pedidos em 90 dias paga R$ 3 a mais por item. Campanha de destaque: +2,5%. [SECUNDÁRIA] https://www.ruacep.com.br/guias/ecommerce/comissao-marketplace-ml-amazon-shopee-magalu-2026/
- **Mercado Livre:** anúncio clássico de 11% a 14%; premium de 15% a 18% (com 12x sem juros); abaixo de R$ 79, custo operacional por peso e tamanho desde 02/03/2026. **Amazon:** de 10% a 15%. **Magalu:** de 12% a 20%. [SECUNDÁRIA, mesma fonte]
- **Conta das faixas da Shopee** [CONTA]: o que sobra ao vendedor antes do custo do produto (preço − comissão − tarifa fixa):

| Preço | Comissão + tarifa | Sobra antes do custo |
| :---- | :---- | :---- |
| R$ 79,99 | 20% (R$ 16,00) + R$ 4 = R$ 20,00 | **R$ 59,99** |
| R$ 80,00 | 14% (R$ 11,20) + R$ 16 = R$ 27,20 | R$ 52,80 |
| R$ 84,90 | 14% (R$ 11,89) + R$ 16 = R$ 27,89 | R$ 57,01 |
| R$ 87,23 | 14% (R$ 12,21) + R$ 16 = R$ 28,21 | R$ 59,02 |
| R$ 89,90 | 14% (R$ 12,59) + R$ 16 = R$ 28,59 | R$ 61,31 |
| R$ 99,99 | 14% (R$ 14,00) + R$ 16 = R$ 30,00 | R$ 69,99 |
| R$ 100,00 | 14% (R$ 14,00) + R$ 20 = R$ 34,00 | R$ 66,00 |
| R$ 104,65 | 14% (R$ 14,65) + R$ 20 = R$ 34,65 | R$ 70,00 |

  Leitura: na Shopee, quem vende a R$ 84,90 fica com menos do que quem vende a R$ 79,99, e o comprador ainda paga mais. Ao passar de R$ 80, o preço precisa chegar perto de R$ 89 para valer a pena; ao passar de R$ 100, perto de R$ 104,65 para empatar com R$ 99,99. O custo do frete grátis e dos impostos sai da sobra, por isso a conta completa fica no prompt (seção 8). Conta feita com a tabela acima; se a Shopee mudar a tabela, refazer.
- **Uso no MIDAS:** preço de marketplace sempre conferido contra as faixas de tarifa e contra o dígito da esquerda (pesquisa A5), com a tabela do dia no painel do vendedor.

## C5. Compra entre empresas (B2B)

- **Gartner:** o grupo que compra tem de 6 a 10 pessoas; ele passa só 17% do tempo da jornada falando com fornecedores (5% a 6% com cada um); 75% preferem uma experiência de compra sem vendedor. [PRAT, consultoria, via resumo] https://www.growthmethod.com/gartner-b2b-buying-journey/
- **Uso no MIDAS:** em venda para clínica ou empresa (Zelo, ERP, Linktor para imobiliárias), entregar material que o comprador consegue usar sozinho para convencer os colegas: conta de retorno, comparação honesta, perguntas frequentes, teste grátis.

## C6. Indicação

- **Schmitt, Skiera e Van den Bulte, 2011, Journal of Marketing 75(1):** banco alemão, perto de 10 mil clientes. O cliente que chegou por indicação valeu pelo menos 16% mais (valor de 6 anos); a diferença de margem some em perto de 29 meses, mas a retenção ficou maior (82,0% contra 79,2% em 33 meses). O prêmio pago (€ 25) foi menor que a diferença de valor (perto de € 40). [INDEP] https://faculty.wharton.upenn.edu/wp-content/uploads/2012/04/Schmitt-Skiera-vandenBulte-2011-Referral-Programs-Customer-Value.pdf
- **Uso no MIDAS:** programa de indicação com prêmio menor que o valor extra do indicado, calculado com a margem do Matheus; prêmio garantido, sem sorteio (pesquisa B3).

## C7. Regras de bolso de assinatura (SaaS)

- LTV:CAC de 3:1 e payback em menos de 12 meses são regras de bolso de investidores, sem fonte primária forte. [PRAT]
- **Uso no MIDAS:** ponto de partida para o Zelo, o Linktor e o LifeFit; a meta real sai da conta de caixa do Matheus (quanto tempo ele aguenta esperar o retorno de cada cliente).

---

## C8. Fórmulas usadas no prompt [CONTA]

Todas com valores por unidade vendida e porcentagens sobre o preço.

1. **Margem de contribuição (MC)** = preço − custo variável − deduções sobre o preço (impostos, taxa do meio de pagamento, comissão de marketplace ou de vendedor) − perdas esperadas (devolução, troca, estorno, inadimplência, garantia acionada).
2. **Preço pelo método do divisor (markup)** = custo variável em reais ÷ (1 − deduções% − margem desejada%). Exemplo: custo R$ 30, deduções 25%, margem 20% → 30 ÷ 0,55 = R$ 54,55.
3. **Ponto de equilíbrio** = custos fixos do mês ÷ MC por unidade.
4. **Custo máximo para conquistar um cliente (CAC máximo)**, compra única = MC da primeira compra (+ MC das recompras esperadas, se houver dado).
5. **Valor do cliente (LTV de margem)**, assinatura = MC mensal ÷ cancelamento mensal (com 5% de cancelamento, vida média de 20 meses).
6. **Payback** = CAC ÷ MC mensal.
7. **Desconto: volume extra necessário para manter o mesmo lucro** = d ÷ (MC% − d). Com MC de 40%: desconto de 10% pede 33% mais vendas; de 20%, 100% mais; de 30%, 300% mais.
8. **Aumento: perda de volume que ainda empata** = a ÷ (MC% + a). Com MC de 40%: aumento de 10% empata mesmo perdendo 20% das vendas.
9. **Lucro que fica** = MC × unidades − custos fixos − perdas não previstas (reclamação, processo, multa, conta suspensa). O último termo é o que separa lucro de "lucro que dá problema".

Conferência das fórmulas 7 e 8 (MC 40%, preço 100, 100 unidades): lucro de contribuição 4.000. Com 10% de desconto, MC por unidade cai para 30; para 4.000, precisa de 133,3 unidades (+33%). Com 10% de aumento, MC sobe para 50; 4.000 ÷ 50 = 80 unidades (−20%). As duas batem.
