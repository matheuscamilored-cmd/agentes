# MIDAS · Revisão geral da família de 20/10/2026 · D. Conferência na web

Nota da revisão do MIDAS (v1.1 → v1.2), feita em 20/10/2026 por um revisor sob o método do DÉDALO v1.9, a pedido do Matheus (revisão geral da família de agentes). Complementa as notas da v1.0 em `pesquisa_2026-10-20/` (A, B, C), que continuam valendo.

**Condições desta conferência (importa para a força de cada item):**

- A busca na web (WebSearch) funcionou: 25 buscas com resultado; as duas últimas (LC 227/2026 e Pix Automático) foram recusadas por cota esgotada e ficaram para a próxima rodada.
- A abertura de página (WebFetch e `curl` pelo proxy da sessão) falhou para **todos** os sites tentados: Planalto, Mercado Livre, EUR-Lex, Central do Vendedor da Shopee, gov.br/anatel, CONAR, Banco Central, Legisweb, Imprensa Nacional, escritórios e blogs (`getaddrinfo ENOTFOUND` ou `CONNECT tunnel failed, response 403`, "policy denial" no status do proxy). Só github.com respondeu. Nenhuma página foi lida inteira.
- Por isso, nenhum fato desta nota ganha [OFICIAL] ou [LEI] por esta revisão. O máximo aqui é **[SECUNDÁRIA via busca]**: o trecho do resultado da busca, com a URL da página de origem, que não foi aberta. O que a v1.0 leu na fonte em 20/10/2026 (CDC no Planalto, etc.) continua com o rótulo da v1.0 e a observação "não reaberto nesta revisão".
- Rótulos: os da base do MIDAS ([LEI], [JURIS], [OFICIAL], [INDEP], [SECUNDÁRIA], [PRAT], [CONTA], [MITO], [NÃO CONFIRMADO]), mais o sufixo "via busca" quando o conteúdo veio só do trecho da busca.

---

## D0. O que não abriu (lista pronta para a próxima rodada)

Tentadas em 20/10/2026, todas sem resposta (proxy 403 ou DNS). Nenhuma delas conta como conferida.

| Assunto | URL | O que conferir |
| :---- | :---- | :---- |
| Shopee, tarifas oficiais | https://seller.shopee.com.br/edu/article/18483 (Política de Taxas e Comissões, Centro de Educação do Vendedor; o número do artigo veio de busca e pode ter mudado) | Faixas, tarifa fixa (R$ 4,00 ou R$ 4,50 até R$ 79,99), teto da regra "metade do preço", R$ 26 ou R$ 28 acima de R$ 500, data de vigência |
| Mercado Livre, custos de venda | https://www.mercadolivre.com.br/ajuda/Custos-de-vender-um-produto_870 | Clássico e Premium por categoria; custo por unidade abaixo de R$ 79 (peso e dimensões) |
| CDC compilado | https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm | Arts. 31, 37, 39, 52, 54-B a 54-D (texto vigente) |
| Decreto 5.903/2006 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2006/decreto/d5903.htm | Parcelado com total, número e valor das parcelas e juros; se há regra de preço anterior |
| Lei 10.962/2004 | https://www.planalto.gov.br/ccivil_03/_ato2004-2006/2004/lei/l10.962.htm | Art. 5 (vale o menor preço) |
| Lei 14.181/2021 | https://www.planalto.gov.br/ccivil_03/_Ato2019-2022/2021/Lei/L14181.htm | Art. 54-B (custo efetivo total), 54-C (inciso I vetado: o que dizia), 54-D; Mensagem de veto 314/2021 |
| Decreto 7.962/2013 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2013/decreto/d7962.htm | Art. 2 (preço com frete e seguro), 4, 5 |
| LC 214/2025 | https://www.planalto.gov.br/ccivil_03/leis/lcp/Lcp214.htm | Art. 348 (2026: CBS 0,9% e IBS 0,1%; dispensa de recolhimento; Simples) e as mudanças da LC 227/2026 |
| Diretiva 98/6/CE (texto consolidado) | https://eur-lex.europa.eu/eli/dir/1998/6/2022-05-28/eng | Art. 6a (preço anterior = menor preço de pelo menos 30 dias) |
| Diretiva 2019/2161 | https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:32019L2161 | Art. 2 (insere o 6a); aplicação em 28/05/2022 |
| Anatel, chamadas abusivas e Não Me Perturbe | https://www.gov.br/anatel/pt-br/consumidor/telemarketing | Regra dos 6 segundos, multa, bloqueio, abrangência do Não Me Perturbe, Acórdão 201/2025 |
| CONAR, guia de influenciadores 2ª ed. | https://conar.org.br (página do guia não localizada pela busca) | Datas e texto do guia |
| Banco Central, Pix (tarifas) | https://www.bcb.gov.br/estabilidadefinanceira/pix (perguntas frequentes) | Gratuidade PF, hipóteses de cobrança, PJ, Pix Automático |
| Portaria SPA/MF 1.818/2026 | https://www.legisweb.com.br/legislacao/?id=497376 e https://legismap.com.br/leis-e-normas/portaria-spa-mf-n-1-818-de-22-06-2026 (texto); DOU de 29/06/2026 | Teto da multa (100% dos prêmios ou dosimetria do art. 41) |
| Portaria SPA/MF 230/2026 | https://okai.com.br/documento/2026-02-04/portaria-spa-mf-nº-230-de-28-de-janeiro-de-2026 | Conclusões do grupo de trabalho (75 dias), se saíram |
| Lei estadual ES 11.377/2021 | https://www.legisweb.com.br/legislacao/?id=419598 e https://www.normasbrasil.com.br/norma/lei-11377-2021-es_419598.html | Texto vigente, alteração pela Lei 11.463/2021 |
| Senacon, cartilha Black Friday 2025 | https://www.gov.br/mj/pt-br/assuntos/arquivos-imprensa/senacon/cartilha-black-friday-senacon-2025 | Se há critério de preço anterior |

---

## D1. Shopee: tarifas 2026 (ficha v1.0, ponto 4)

**O que a v1.0 dizia (base M6):** desde 01/03/2026, até R$ 79,99 = 20% + R$ 4 por item; R$ 80 a R$ 99,99 = 14% + R$ 16; R$ 100 a R$ 199,99 = 14% + R$ 20; R$ 200 em diante = 14% + R$ 26; frete grátis obrigatório; teto de R$ 100 caiu; CPF com mais de 450 pedidos em 90 dias paga R$ 3 a mais; campanha de destaque +2,5%. [SECUNDÁRIA] Rua CEP e E-commerce na Prática.

**O que a busca de 20/10/2026 mostrou:**

1. **As faixas de março de 2026 se confirmam em muitas fontes de terceiros**, nenhuma oficial. Irroba, Tributei, E-Commerce Brasil, Abaccus, Mamba Digital, Edson Saldanha, Precisão Financeira, Agência Brabos e Gazeta Mercantil repetem 20% + R$ 4 até R$ 79,99 e 14% + R$ 16 de R$ 80 a R$ 99,99; acima, fixos de R$ 20 a R$ 26; subsídio no Pix de 5% a 8% conforme a faixa; teto de R$ 100 (ou R$ 105) removido em março de 2026. Divergência acima de R$ 500: R$ 28 (Irroba) contra R$ 26 (outras). [SECUNDÁRIA via busca]
   - https://blog.irroba.com.br/novas-taxas-shopee-2026-guia-de-comissoes-e-frete/
   - https://tributei.net/blog/como-precificar-na-shopee/
   - https://www.ecommercebrasil.com.br/artigos/shopee-acaba-com-o-teto-de-comissao-de-r-100-e-aumenta-a-taxa-fixa-cobrada-por-cada-item-vendido-em-ate-550
   - https://abaccus.com.br/blog-posts/shopee-mudou-as-regras-de-comissao-2026
   - https://mambadigital.com.br/blog/quais-sao-as-taxas-da-shopee/
   - https://edsonsaldanha.com.br/como-funciona-a-politica-de-comissao-para-vendedores-da-shopee-em-2026/
   - https://www.precisaofinanceira.com.br/calculadoras-marketplaces/comissao-shopee
   - https://agenciabrabos.com.br/taxas-da-shopee-2026-guia-completo-para-sellers/
   - https://gazetamercantil.com/shopee-aumenta-taxas-vendedores-brasil-2026
2. **MUDANÇA: a tarifa fixa da faixa até R$ 79,99 subiu de R$ 4,00 para R$ 4,50 em 01/10/2026**, segundo Hunter Hub, Big Drop (que cita a Central de Educação do Vendedor como origem da tabela) e Edson Saldanha; as demais faixas sem mudança. Uma página mais antiga (Vendedor Lucrativo, cerca de 216 dias antes da busca) ainda mostra R$ 4,00, o que é coerente com a data da mudança. Nenhuma matéria de veículo de imprensa (E-Commerce Brasil, Mercado&Consumo, Brazil Journal) foi encontrada sobre o reajuste de outubro; o comunicado oficial da Shopee não apareceu. [SECUNDÁRIA via busca; três blogs concordantes, sem fonte oficial aberta]
   - https://hunterhub.com.br/blog/taxa-shopee-cpf-cnpj/
   - https://bigdrop.com.br/post/2/taxas-da-shopee-quanto-a-shopee-desconta-de-cada-venda-em-2026
   - https://edsonsaldanha.com.br/como-funciona-a-politica-de-comissao-para-vendedores-da-shopee-em-2026/
   - https://vendedorlucrativo.com.br/blog/taxa-shopee-vendedor (ainda com R$ 4,00; página antiga)
   - https://hunterhub.com.br/blog/como-vender-na-shopee/ ; https://roilabs.com.br/blog/como-vender-na-shopee/ ; https://myprecify.com/
3. **Regra "tarifa fixa limitada à metade do preço" para item barato:** limite de R$ 8 (Edson Saldanha) ou R$ 9 (Hunter Hub, que diz que subiu de R$ 8 para R$ 9 no reajuste). Divergente. [NÃO CONFIRMADO]
4. **Composição dos 20%:** Marketize diz que a faixa até R$ 79,99 soma 14% de comissão + 6% do Programa de Frete Grátis; Sales Estratégias diz que a comissão de 14% vale no programa padrão e pode chegar a 20% fora dele. As fontes divergem sobre a composição; o total de 20% é o mesmo. [SECUNDÁRIA via busca]
   - https://www.marketizesales.com.br/comissao-da-shopee-em-2026-o-que-muda-para-os-vendedores
   - https://www.salestrategias.com.br/taxas-mercado-livre-shopee-2026/
5. **Programa de Frete Grátis obrigatório desde 01/03/2026** para todos os vendedores (participação automática no Frete Grátis Extra; parte do frete subsidiada pela Shopee, diferença pode cair no vendedor); custo citado como 6% já dentro da comissão. Conflito antigo: Tributei ainda fala em teto de R$ 100 por produto; Actana diz que o teto acabou (a maioria concorda que acabou). Vendedor CPF: Seu Crédito Digital fala em R$ 7 por item para CPF; E-commerce na Prática, em R$ 3 a mais por item em todas as faixas (a base do MIDAS segue a segunda, concordante com a base viva do ARGOS). [SECUNDÁRIA via busca]
   - https://ecommercenapratica.com/blog/taxa-shopee/
   - https://www.actana.com.br/blog/mudancas-na-shopee-em-2026
   - https://seucreditodigital.com.br/shopee-taxas-vendedores-2026/
   - https://blog.bling.com.br/custo-para-vender-na-shopee/
6. **Anymarket (23/02/2026):** a Shopee anunciou em 04/02/2026 a nova política de comissão para CNPJ, vigente a partir de 01/03/2026, com comissão variável por faixa de preço e valores fixos por pedido, e subsídio de 5% a 8% no Pix. Guia de 18/08/2026 do mesmo site diz que a estrutura foi redesenhada em março. [SECUNDÁRIA via busca]
   - https://marketplace.anymarket.com.br/mudanca-de-comissao-shopee/
   - https://marketplace.anymarket.com.br/canais-de-venda-online/como-vender-pela-shopee/
7. **Central de Lojas** (`/home/user/service_workflow/src/lib/regras/taxas.ts`, lido em 20/10/2026): calcula com duas faixas só (`{ ate: 79.99, pct: 0.2, fixo: 4 }` e `{ ate: Infinity, pct: 0.14, fixo: 16 }`): não tem as faixas de R$ 100 e R$ 200 nem o R$ 4,50. O ARGOS já aponta (ficha dele, ponto 5). [CONTA, lido no código]

**Decisão para a v1.2:** a base M6 ganha item novo [ATUALIZADO 2026-10-20] com R$ 4,50 e a tabela refeita; o item de março fica como "SUBSTITUÍDO em 2026-10-20 pelo item seguinte". O núcleo (17.1) manda fazer a conta com os dois valores até a tarifa ser lida no painel. Força: [SECUNDÁRIA via busca]; o ponto 4 da ficha continua aberto (conferir no painel, Matheus).

## D2. Mercado Livre 2026

**Antes (base M6):** clássico 11% a 14%; premium 15% a 18% (12x sem juros); abaixo de R$ 79, custo operacional por peso e tamanho desde 02/03/2026. [SECUNDÁRIA] Rua CEP.

**Hoje:** a maioria das fontes de 2026 situa a tarifa entre 10% e 14% no Clássico e 15% a 19% no Premium por categoria (uma fonte: 11% a 14% e 16% a 19%); a tarifa de R$ 6 a R$ 7 para produtos abaixo de R$ 79 deixou de ser fixa desde 02/03/2026 e varia com peso e dimensões (produto leve paga menos, pesado paga bem mais); páginas antigas ainda citam R$ 6,25 a R$ 6,75 ou R$ 5,50 a R$ 6,50. Premium parcela sem juros (até 12x). A página oficial de custos não abriu. [SECUNDÁRIA via busca]

- https://ecommercenapratica.com/blog/comissao-mercado-livre/
- https://hunterhub.com.br/blog/taxas-mercado-livre-2026-quanto-paga-por-venda/
- https://cargoos.com.br/blog/taxas-mercado-livre
- https://ajudaecom.com.br/taxas-mercado-livre/
- https://www.gestorshop.com.br/blog/comissoes-mercado-livre-2026-tabela
- https://yav.com.br/blog/quanto-custa-vender-mercado-livre-2026/
- https://calculalucro.com.br/como-vender-mercado-livre.html

**Decisão:** base M6, item [ATUALIZADO] com as faixas 10% a 14% e 15% a 19% e a regra do custo variável por peso; o MIDAS manda usar o Simulador de Custos do próprio Mercado Livre antes de qualquer preço.

## D3. Pix: gratuidade e tarifas (ficha v1.0, ponto 4 e M5)

**Hoje:** as reportagens apontam a Resolução BCB 19/2020 (01/10/2020) como a norma da gratuidade para pessoa física, com exceções: Pix feito por canal presencial ou telefônico, recebimento ligado a venda comercial (cobrança possível a partir do 31º Pix recebido no mês, ou por QR Code dinâmico, que é o gerado para uma única transação); cobrança só com aviso antes de concluir. MEI e empresário individual: as mesmas regras da pessoa física. Pessoa jurídica: o Banco Central permite a cobrança e cada banco decide tarifa ou isenção; não há taxa definida pelo BC. Uma fonte cita "Resolução BCB 30/2020" como fundamento para PJ (número não conferido). Fontes de 2020 a 2023; nenhuma confirma o estado em 2026. [SECUNDÁRIA via busca; norma não aberta]

- https://tecnoblog.net/379812/banco-central-regras-cobranca-transacoes-pessoa-fisica/
- https://meutudo.com.br/blog/tarifa-pix/
- https://www.cora.com.br/blog/bancos-podem-cobrar-tarifa-do-pix/
- https://www.cora.com.br/blog/como-funciona-pix-para-pessoa-juridica/
- https://www.poder360.com.br/poder-economia/bancos-podem-cobrar-por-pix-de-empresas-saiba-quanto/
- https://diariodepernambuco.com.br/dpmais/banco-central-define-5-situacoes-que-taxa-sera-cobrada-no-pix/
- https://olhardigital.com.br/2023/09/09/dicas-e-tutoriais/pix-vai-ser-cobrado-entenda-regra-de-cobranca-em-transferencias-e-pagamentos/

**Pix Automático** (cobrança recorrente): a busca não foi feita (cota esgotada). A base do MURDOCK v1.1 registra o lançamento em junho de 2025 [SECUNDÁRIA]; entra na base do MIDAS com esse rótulo e a data da tentativa.

## D4. Maquininhas e antecipação (custo do parcelamento)

**Hoje (todas de terceiros, com interesse próprio; nenhuma tabela oficial aberta):**

- **Calculadora Brasil (tabela "atualizada em junho de 2026"):** Stone débito 1,74%, crédito à vista 2,69%, 12x 9,89%, antecipação 2,49%; Mercado Pago 1,58%, 2,99%, 10,99%, 2,49%; Cielo 1,8%, 2,85%, 10,5%, 2,99%; PagBank 1,86%, 2,99%, 11,49%, 3,49%; Ton com as menores da tabela. [PRAT via busca] https://calculadorabrasil.com.br/?p=10733
- **InfinitePay (blog, dados consultados em 28/09/2026; concorrente):** planos de entrada: PagBank 3,49% (0,99% após 30 dias); Mercado Pago 4,86% (0,49%); Cielo 4,42% (0,99%). [PRAT via busca] https://www.infinitepay.io/blog/dicas-escolher-sua-maquininha
- **Nuvemshop (comparativo, citando o site oficial do Mercado Pago):** Point até R$ 3 mil/mês: débito 1,98%, crédito à vista 4,86%, 12x 21,39%; de R$ 3 mil a R$ 6 mil: 1,43%, 3,36%, 13,22%. [PRAT via busca] https://www.nuvemshop.com.br/blog/qual-a-melhor-maquininha-de-cartao/
- **PagBank, plano base (comparativo):** Pix 0,99%, débito 1,99%, crédito 1x 4,99%, 12x antecipado 22,59%; outra fonte diz que essas taxas pedem R$ 2 mil/mês de vendas. [PRAT via busca] https://www.calculadoradetaxas.com.br/marcas/pagseguro-vs-stone ; https://guiadoinvestidor.com.br/?p=389051
- **Faixas gerais nas fontes:** crédito parcelado 12x de cerca de 7% a mais de 15% (9% a 11% nas tabelas); antecipação de cerca de 1,99% a 3,49% ao mês; Mercado Pago com promoção de 0,74% nos primeiros 30 dias; PagBank débito entre 1,44% e 1,99% conforme o plano. Stone e Cielo cobram aluguel; Stone só PJ.

**Leitura para o MIDAS:** as tabelas não batem entre si (a mesma empresa aparece com 2,99% e com 4,99% no crédito à vista, porque são planos diferentes). O MIDAS usa a tarifa do contrato do Matheus; sem ela, trabalha com faixa (crédito à vista 2,7% a 5%; 12x 9% a 11,5% na transação, ou 21% a 23% com antecipação embutida; antecipação 2,5% a 3,5% ao mês) e diz que é faixa de terceiros. Coincidência registrada: o "4,99%" do LifeFit (seção 3 do núcleo) é igual à taxa de crédito 1x do plano base do PagBank nessas tabelas; não prova nada sobre o contrato do Matheus.

## D5. Portaria SPA/MF 1.818/2026 (ficha v1.0, ponto 5)

**Antes (base M9):** Portaria SPA/MF 1.818/2026, vigente desde 29/06/2026 (rito de punição, suspensão cautelar, multa de até 100% dos prêmios, proibição de até 2 anos). [SECUNDÁRIA] Cescon Barrieu; Focus.

**Hoje:** a portaria existe, é datada de **22/06/2026** e foi publicada em **29/06/2026** (Legisweb, id 497376; Legismap). Regulamenta o regime sancionador e o rito do termo de compromisso para distribuição gratuita de prêmios e captação antecipada de poupança popular (Lei 5.768/1971; Decreto 70.951/1972). O processo sancionador fica com a Subsecretaria de Monitoramento e Fiscalização da SPA (art. 4º, Legisweb). Não cria infrações novas nem muda os requisitos da autorização (Souto Correa; Mattos Filho). Sanções alternativas ou cumulativas: advertência, multa, proibição de operar por até dois anos, cassação da autorização por desvio de finalidade ou descumprimento do plano (Legisweb; Mattos Filho). A SPA pode suspender cautelarmente uma promoção em andamento (Cescon Barrieu). Alcança também quem anuncia publicamente uma operação sem autorização prévia (Dias Teixeira). **Teto da multa: divergente.** Um guia comercial diz "até 100% da soma dos valores dos prêmios"; outro (Mand Digital) diz que o valor sai por dosimetria (gravidade, primariedade, vantagem auferida, capacidade econômica; art. 41). O texto oficial não abriu. [SECUNDÁRIA via busca]

- https://www.legisweb.com.br/legislacao/?id=497376
- https://legismap.com.br/leis-e-normas/portaria-spa-mf-n-1-818-de-22-06-2026
- https://www.soutocorrea.com.br/noticias/portaria-spa-mf-1818-2026-promocoes-comerciais/
- https://cesconbarrieu.com.br/portaria-promocoes-comerciais/
- https://www.mattosfilho.com.br/unico/promocoes-comerciais-pontos-de-atencao/
- https://manddigital.com.br/blog/legalizacao-de-promocao-comercial
- https://www.diasteixeira.com.br/post/promo%C3%A7%C3%B5es-comerciais-sob-nova-fiscaliza%C3%A7%C3%A3o-o-que-muda-para-os-departamentos-de-marketing

**Portaria SPA/MF 230, de 28/01/2026:** instituiu grupo de trabalho para revisar as normas das promoções comerciais, com base no Relatório nº 5/2025 de Análise de Impacto Regulatório; avalia simplificar a autorização abaixo de certo valor, autorização para várias promoções e participação de pessoa física; uma fonte fala em 14 propostas e 75 dias; nenhuma conclusão encontrada até 20/10/2026. A 1.818 é medida à parte, não resultado do grupo. [SECUNDÁRIA via busca]

- https://focusgn.com/brasil/spa-institui-grupo-tecnico-para-modernizar-regras-de-promocoes-comerciais-e-sorteios-no-pais
- https://okai.com.br/documento/2026-02-04/portaria-spa-mf-nº-230-de-28-de-janeiro-de-2026
- https://sigma.world/pt-br/news/mf-inicia-revisao-das-normas-de-promocoes-comerciais/
- https://bnldata.com.br/?p=175263

**Decisão:** a v1.2 corrige a data (22/06, publicada 29/06), registra a divergência do teto da multa e mantém "até 100% dos prêmios" como o pior caso dito por um guia, não como texto da norma; o ponto 5 continua aberto para o MURDOCK (texto oficial).

## D6. Anatel: telemarketing, 0303 e Não Me Perturbe (ficha v1.0, ponto 5)

**Antes (base M8):** fim da obrigatoriedade do 0303 em ago/2025; Não Me Perturbe para todas as operadoras desde nov/2025; Origem Verificada acima de 500 mil ligações por mês; chamada abaixo de 6 segundos é abusiva; multa de até R$ 50 milhões; bloqueio de 15 dias. [SECUNDÁRIA] Jornal Opção; Tecnoblog.

**Hoje:**

- **0303 facultativo:** o Conselho Diretor da Anatel aprovou por unanimidade, em **07/08/2025**, a revogação da obrigatoriedade do prefixo 0303 no telemarketing ativo (Meireles e Freitas; Xataka); um documento jurídico cita o **Acórdão nº 201/2025** como a decisão. A regra antiga (Ato nº 10.413/2021, ampliado pelo Ato nº 12.712/2024) valia para empresas com mais de 10 mil ligações por dia (Exame). Motivo dito pela agência: o prefixo estigmatizou as chamadas e passou a ser bloqueado ou ignorado. Procons e Idec criticaram. O 0303 continua existindo como opção (DDI-DDD, 2026). "Resolução 765/2025" não apareceu em nenhum resultado. [SECUNDÁRIA via busca]
  - https://meirelesefreitas.com.br/blog/noticias/anatel-revoga-obrigatoriedade-do-prefixo-0303-veja-o-que-muda/
  - https://exame.com/brasil/anatel-deixa-de-exigir-uso-do-prefixo-0303-em-ligacoes-de-telemarketing/
  - https://www.xataka.com.br/telefonia/anatel-tira-a-obrigacao-do-prefixo-0303-em-ligacoes-telemarketing
  - https://canaltech.com.br/telecom/telemarketings-nao-precisam-mais-usar-prefixo-0303-entenda-a-decisao-da-anatel/
  - https://diariodocomercio.com.br/legislacao/anatel-justifica-fim-obrigatoriedade-uso-0303/
  - https://teletime.com.br/13/08/2025/procons-idec-criticam-anatel-0303/
  - https://static.congressoemfoco.com.br/attachment/2026/01/15/0f5ab1_PRGO000013912026.pdf (documento que cita o Acórdão 201/2025)
  - https://www.ddi-ddd.com.br/noticias/telemarketing-2026-0303-chamada-verificada-novas-regras-anatel
- **Origem Verificada (STIR/SHAKEN, banco de dados da ABR Telecom):** empresas com mais de 500 mil ligações por mês têm 90 dias para autenticar as chamadas; as menores, até três anos; o serviço é opcional para quem quer se identificar. [SECUNDÁRIA via busca] Jornal Opção (13/09/2025), Exame, Xataka.
  - https://www.jornalopcao.com.br/ultimas-noticias/nao-me-perturbe-e-fim-do-prefixo-0303-anatel-altera-regras-do-telemarketing-745126/
- **Não Me Perturbe para todas as operadoras:** o Jornal Opção (13/09/2025) diz que "a partir de novembro" o cadastro passa a valer para todas as operadoras, inclusive as de pequeno porte, com bloqueio em até 30 dias. É matéria de setembro: **não confirma que entrou em vigor**. Nenhuma página da Anatel ou do DOU apareceu confirmando. [NÃO CONFIRMADO para "desde nov/2025"; tentativa em 20/10/2026]
- **Chamada curta e multa:** a página oficial da Anatel (trecho da busca) diz que desde **01/06/2024** chamadas de até 6 segundos, cortadas na origem ou no destino, contam como "chamadas curtas" (antes, 3 segundos); as medidas de abril de 2024 fixaram multa de até R$ 50 milhões (teto da Lei Geral de Telecomunicações, segundo uma fonte); bloqueio de 15 dias para quem gera grande volume de chamadas curtas; chamada que cai na caixa postal conta. [SECUNDÁRIA via busca; a página é oficial, mas não foi aberta]
  - https://www.gov.br/anatel/pt-br/consumidor/telemarketing
  - https://tecnoblog.net/noticias/veja-as-regras-da-anatel-contra-telemarketing-e-ligacoes-abusivas/
  - https://teletime.com.br/26/04/2024/anatel-prorroga-ate-2025-medidas-para-bloqueio-de-chamadas-abusivas/

**Decisão:** base M8 com item [ATUALIZADO] (datas, acórdão, "não confirmado" para o Não Me Perturbe ampliado); o núcleo (13.4) ganha uma frase; a regra do MIDAS não muda (ligar só para quem pediu ou é cliente).

## D7. Período do preço anterior em promoção (ficha v1.0, ponto 6)

**Antes (núcleo 10.5 e base M8):** "Não há regra brasileira encontrada que fixe o período de comparação (na UE, 30 dias)". [NÃO CONFIRMADO no Brasil]

**Hoje (quatro buscas):**

1. **Federal:** nenhuma lei ou portaria federal que fixe período ou método de preço anterior foi encontrada. O que existe: CDC, art. 37 (a "maquiagem", subir o preço antes para dar desconto, é tratada como enganosa; o Procon-SP monitora preços por semanas antes da Black Friday e já notificou lojas por maquiagem de desconto); Lei 10.962/2004, art. 5 (vale o menor preço entre o da prateleira e o do caixa). Procon-DF: o anúncio deve informar o preço anterior, o desconto real e a validade da promoção. Procon de Campinas: em promoção, deixar claro o preço original, o promocional e o percentual. Pesquisas de Procons (Vitória: 80% dos produtos monitorados subiram antes da Black Friday; PB: diferença de R$ 870 em celulares) e da Buscapé (2024) mostram a prática. [SECUNDÁRIA via busca]
   - https://www.procon.df.gov.br/procon-df-orienta-consumidores-para-compras-seguras-na-black-friday/
   - https://www.procon.sp.gov.br/black-friday-2020/
   - https://tecnoblog.net/noticias/procon-sp-black-friday-maquiagem/
   - https://www.vitoria.es.gov.br/noticia/black-friday-procon-vitoria-publica-pesquisa-que-aponta-aumento-de-precos-e-alerta-consumidor-55138
   - https://www.clickpb.com.br/economia/celulares-black-friday.html
   - https://procon.campinas.sp.gov.br/sites/procon.campinas.sp.gov.br/files/arquivos-pesquisa/MEGALIQUIDA%C3%87%C3%83O%20definitiva-2-16.pdf
2. **Senacon, Black Friday 2025 (cartilha "Boas compras exigem atenção", edição 2025, e notícia de 11/2025):** orienta o consumidor a usar sites de histórico de preços, comparar entre lojas e desconfiar de desconto muito abaixo da média; alerta que há loja que sobe o preço dias antes. **Não define prazo nem método de preço anterior.** Artigo de outubro de 2026 (2ViaOnline) diz que a cartilha específica ainda é a de 2025 e que a Senacon repetiu as orientações em agosto de 2026. [SECUNDÁRIA via busca]
   - https://www.gov.br/mj/pt-br/assuntos/noticias/black-friday-2025-senacon-orienta-consumidores-a-evitar-golpes-e-comprar-com-seguranca
   - https://www.gov.br/mj/pt-br/assuntos/arquivos-imprensa/senacon/cartilha-black-friday-senacon-2025
   - https://agenciagov.ebc.com.br/noticias/202511/black-friday-2025-senacon-orienta-consumidores-a-evitar-golpes-e-comprar-com-seguranca
   - https://www.2viaonline.com/2026/10/black-friday-desconto-real.html
3. **Lei estadual, Espírito Santo: Lei nº 11.377, de 31/08/2021** (DOE de 01/09/2021; autor dep. Fabrício Gandini; vigência 45 dias depois): quem anuncia produto ou serviço em promoção deve informar **o valor imediatamente anterior praticado, junto com o preço da oferta, pelo mesmo meio de publicidade**. A Lei 11.463/2021 (16/11/2021) tirou da obrigação as promoções de supermercados e alimentos em geral (mantendo eletrodomésticos, eletrônicos, móveis e vestuário). Penalidades: as do CDC (a imprensa fala em notificação, advertência e multa de até 200 VRTEs); suspensão de atividade e cassação de licença foram vetadas. Não confundir com a Lei 11.500/2021 (16/12/2021), sobre condutas em temporadas tipo Black Friday. [SECUNDÁRIA via busca]
   - https://www.normasbrasil.com.br/norma/lei-11377-2021-es_419598.html
   - https://www.legisweb.com.br/legislacao/?id=419598
   - https://www.es.gov.br/Noticia/governo-sanciona-lei-que-da-mais-transparencia-na-promocao-de-produtos-e-servicos
   - https://www.agazeta.com.br/es/economia/lojas-do-es-terao-que-exibir-preco-anterior-de-produtos-em-promocao-0921
   - https://www.normasbrasil.com.br/norma/lei-11500-2021-es_424597.html
4. **Projeto em Tocantins (PL 09/2026):** define "maquiagem de preços" (elevação artificial antes de período promocional) e trata da divergência entre preço anunciado e cobrado; aprovação não confirmada. [SECUNDÁRIA via busca] https://sapl.al.to.leg.br/media/sapl/public/materialegislativa/2026/14053/pl_09-26.docx
5. **União Europeia (referência, não vale no Brasil):** Diretiva 98/6/CE, art. 6a (inserido pela Diretiva 2019/2161, aplicável desde **28/05/2022**): todo anúncio de redução de preço indica o preço anterior, definido como **o menor preço praticado pelo vendedor nos 30 dias anteriores, no mínimo**; os Estados podem prever exceções para bens perecíveis, produtos há menos de 30 dias no mercado e reduções progressivas. **TJUE, 26/09/2024:** a porcentagem de desconto (ou qualquer destaque de vantagem) é calculada sobre esse preço anterior; a finalidade da regra é impedir que o vendedor suba o preço por pouco tempo e apresente a redução como grande. [SECUNDÁRIA via busca; EUR-Lex não abriu]
   - https://eur-lex.europa.eu/eli/dir/1998/6/2022-05-28/eng
   - https://globallitigationnews.bakermckenzie.com/2024/10/15/european-union-the-cjeu-confirms-that-a-price-reduction-must-be-calculated-based-on-the-lowest-price-in-the-last-30-days/
   - https://sellforte.com/blog/eu-law-change-on-promotions
   - https://www.iubenda.com/en/?p=154925

**Decisão (fecha o ponto 6 no que não depende de ninguém):** o MIDAS adota regra interna, escrita na 10.5 e na linha nova da seção 19: o "de" é o menor preço praticado nos 30 dias anteriores ao começo da promoção, com histórico guardado, e a porcentagem é calculada sobre ele. É mais apertada que qualquer regra brasileira encontrada e cabe na lei capixaba (que pede o preço imediatamente anterior: o MIDAS mostra os dois quando forem diferentes). O que fica para o MURDOCK: lei estadual ou municipal onde o Matheus vender, e o texto oficial da lei do ES.

## D8. Lei 14.181/2021 nos textos de crédito e parcelamento

**Hoje:** a Câmara registra o veto parcial pela **Mensagem nº 314/2021**; o art. 54-C, inciso I, aparece como "(VETADO)" no texto da lei; os incisos restantes (II a V) valem, entre eles o IV (assediar ou pressionar para contratar, principalmente idoso, analfabeto, doente ou em vulnerabilidade, ou quando a contratação envolver prêmio) e o V (condicionar atendimento à desistência de demanda judicial). O art. 54-B manda informar, antes e no momento da oferta de crédito ou venda a prazo, o custo efetivo total e seus elementos, e um parágrafo exige que a oferta indique no mínimo o custo efetivo total, o agente financiador e o total a pagar com e sem financiamento. **O teor do inciso I vetado não apareceu em nenhum resultado**; a lembrança do revisor é que ele proibia anunciar crédito como "sem juros", "gratuito", "sem acréscimo" ou "taxa zero", e que o veto veio para não travar o parcelamento sem juros do varejo, mas isso fica [NÃO CONFIRMADO; tentativa em 20/10/2026; conferir na Mensagem 314/2021]. [SECUNDÁRIA via busca]

- https://www2.camara.leg.br/legin/fed/lei/2021/lei-14181-1-julho-2021-791536-norma-pl.html
- https://www2.camara.leg.br/legin/fed/lei/2021/lei-14181-1-julho-2021-791536-publicacaooriginal-163126-pl.html
- https://jus.com.br/artigos/91675/comentarios-a-lei-do-superendividamento-lei-n-14-181-de-1-de-julho-de-2021-e-o-principio-do-credito-responsavel/3
- https://www.normasbrasil.com.br/norma/lei-14181-2021_416615.html
- https://planalto.gov.br/ccivil_03/_Ato2019-2022/2021/Lei/L14181.htm (não abriu)

**Decisão:** 10.4 ganha a regra do texto de crédito (custo efetivo total, total com e sem parcelamento, parcelas, nada de assédio; "sem juros" só quando for verdade); base M8 com item [ATUALIZADO].

## D9. Reforma tributária: 2026, ano de teste (LC 214/2025)

**Antes (base M12):** 2026, teste com CBS 0,9% e IBS 0,1% destacados e compensáveis (regime regular), Simples no DAS; 2027 CBS cheia; 2033 completo; Simples poderá recolher CBS e IBS por fora. [SECUNDÁRIA] CompanyHero.

**Hoje:** art. 348 da LC 214/2025: em 2026, CBS 0,9% e IBS 0,1%; os §§ 1º e 2º dispensam o recolhimento quando o contribuinte cumpre integralmente as obrigações acessórias (a apuração de 2026 é informativa); empresas do Simples ficam fora do ano-teste (e-Auditoria; reformatributaria.com; Barbieri cita os arts. 343, 346 e 348 como não aplicáveis ao Simples); o DAS de 2026 segue sem IBS e CBS na guia. Nota fiscal: uma fonte diz que o Simples só destaca IBS e CBS a partir de 2027; outra diz que os documentos fiscais eletrônicos já têm campos obrigatórios de IBS e CBS (sem distinguir o Simples); a base do MURDOCK v1.1 registra campos na nota desde 03/08/2026 para o regime regular. Opção do Simples pelo regime de créditos de IBS e CBS: prevista na LC 214 mediante opção formal pelas regras do Comitê Gestor; uma fonte fala em janela "até 30/10/2026" para definir o modelo (DAS ou híbrido) [NÃO CONFIRMADO]. A **LC 227/2026** alterou dezenas de artigos da LC 214 (Barbieri); a busca sobre o que mudou não foi feita (cota esgotada). [SECUNDÁRIA via busca]

- https://www.e-auditoria.com.br/blog/das-no-simples-nacional-2026-o-que-muda-com-ibs-e-cbs/
- https://www.reformatributaria.com/opiniao/ibs-e-cbs-em-2026-como-funciona-a-convivencia-com-os-tributos-atuais-segundo-a-lc-no-214-2025/
- https://www.barbieriadvogados.com/lc-214/
- https://www.conam.com.br/empresas-do-simples-nacional-nao-estao-obrigados-as-aliquotas-teste-de-ibs-cbs-em-2026/
- https://escolasuperioresn.com.br/lcn-214-2025-guia-cbs-ibs-is/
- https://simplifique.contmatic.com.br/blogs/simples-nacional-ibs-cbs-reforma-tributaria-2026
- https://www.tradecavalcanti.com.br/publicacoes/reforma-tributaria-lei-complementar-214-2025

**Efeito no preço e na nota, para o MIDAS:** em 2026 nada muda no preço de quem está no Simples; empresa no regime regular mostra CBS e IBS na nota sem recolher a mais (se cumprir as obrigações acessórias); a partir de 2027 a CBS substitui PIS e Cofins e o preço precisa ser refeito com o contador. Linha nova na seção 19.

## D10. Guia do CONAR para influenciadores, 2ª edição (2026)

**Hoje:** publicado em **12/05/2026**, em vigor em 13/05/2026, efeitos desde **01/06/2026** (KLA; Meio & Mensagem fala em 13/05 como publicação). A nova edição tira a exigência de "controle editorial" pelo anunciante para caracterizar publicidade por influenciador (bastam os dois primeiros requisitos); sinalização visível desde a primeira tela; ferramentas nativas das plataformas de preferência; "#ad" e termos em inglês desaconselhados; links comissionados, cupons e programas de afiliados tratados como publicidade; conteúdo e avatar feitos com IA precisam de transparência; revisão feita à luz da Lei 15.211/2025 (ECA Digital), com atenção reforçada a menores. Divergência menor entre fontes sobre o ano da 1ª edição (2020 ou 2021). Página do CONAR não localizada. [SECUNDÁRIA via busca]

- https://www.klalaw.com.br/conar-atualiza-guia-de-publicidade-com-influenciadores/
- https://cesconbarrieu.com.br/novas-diretrizes-do-conar-para-marketing-de-influencia-o-que-muda/
- https://www.meioemensagem.com.br/midia/conar-atualiza-guia-para-influenciadores-digitais
- https://www.contabeis.com.br/artigos/77061/conar-novas-regras-para-influenciadores-e-ia-a-partir-de-1o-de-junho/
- https://mundodomarketing.com.br/marketing-de-influencia-entra-na-era-do-compliance-apos-novo-guia-do-conar
- https://smabr.com/conar-emite-novo-guia-para-influenciadores-digitais/

**Decisão:** confirma o que a base M8 já dizia; item ganha as regras novas (afiliado e cupom são publicidade). Importa ao MIDAS porque cupom de influenciador e link de afiliado são oferta comercial: o brief do PARKER precisa dizer que é publicidade.

## D11. CDC, Decreto 7.962/2013, Decreto 5.903/2006, Lei 10.962/2004 e "Lei 12.965 n/a"

Nenhum texto do Planalto abriu nesta revisão (DNS falhou). Os artigos continuam como a v1.0 leu na fonte em 20/10/2026 ([LEI]), com a observação "não reaberto na revisão de 20/10/2026". A busca D7 confirmou por fontes secundárias o art. 37 do CDC e o art. 5 da Lei 10.962/2004 no uso que o MIDAS faz deles. Sobre "Lei 12.965" (Marco Civil da Internet): o pedido do DÉDALO registra "n/a" para o MIDAS; o MIDAS não a cita em nenhuma seção, e nada mudou.

## D12. ECA Digital (Lei 15.211/2025)

Apareceu nas fontes do guia do CONAR (D10) como a lei que orientou a revisão para conteúdo dirigido a menores; a base do MURDOCK v1.1 registra a lei (17/09/2025). O MIDAS não a tinha. Entra na seção 19 como linha de fronteira (venda a criança e adolescente passa pelo MURDOCK) e na base M8 com rótulo [SECUNDÁRIA via busca; detalhes na base do MURDOCK].

---

## Contagem

25 buscas com resultado (limite do brief: 25 a 40), 12 tentativas de abrir página sem sucesso (7 WebFetch e dezenas de `curl` pelo proxy, todas recusadas), 2 buscas não feitas por cota. Fatos que mudaram: 1 (tarifa fixa da Shopee, R$ 4,50). Fatos corrigidos: 1 (data da Portaria 1.818). Fatos confirmados por fontes secundárias concordantes: faixas da Shopee, Mercado Livre, CONAR 2ª edição, Anatel (0303 e 6 segundos), Pix PF/PJ, LC 214 art. 348. Fatos que continuam sem fonte oficial aberta: todos.
