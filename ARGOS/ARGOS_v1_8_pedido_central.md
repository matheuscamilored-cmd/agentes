# ARGOS v1.8 — Pedido ao Thomas: a tela do ARGOS na Central de Lojas, a tabela de tarifas oficial, o extrato e o Shopee Ads

**Versão 1.8 do pedido (2026-10-30):** o pedido da v1.3 copiado inteiro, sem mudar nada, com a seção nova "Itens novos da v1.8 (tarifa oficial e extrato de 15 pedidos, 30/10/2026)" antes de "Se o Thomas recusar". Continua **não implementado**; a Central conferida é a **v1.51.0** (main, commit `cbc52d0`; o `package.json` ainda diz 1.50.0). A tarifa deixou de ser `[CONFERIR]`: a página oficial da Shopee e o extrato de 15 pedidos confirmam R$ 4,50. Prioridade sugerida, se o Thomas só puder fazer uma parte: (1) tarifa e base das taxas em `taxas.ts` e `precos.ts` (itens 1 a 4 da seção nova, com os testes); (2) a taxa de serviço adicional por loja (item 5); (3) o resto do pedido, na ordem da v1.3. Só vai para a Central quando o Matheus pedir ao Thomas.

Texto da versão anterior (v1.3, 22/10/2026), mantido inteiro:

**Versão 1.3 do pedido (2026-10-22):** o pedido da v1.1 copiado inteiro, sem mudar nada, com a seção nova "Itens novos da v1.3 (Shopee Ads pelas páginas oficiais, 22/10/2026)" antes de "Se o Thomas recusar". Continua **não implementado**; a Central conferida é a **v1.26.5** (22/10/2026), com as mesmas regras do Ads e as mesmas `taxas.ts` (2 faixas e R$ 4) da v1.26.1 citada abaixo. Prioridade sugerida, se o Thomas só puder fazer uma parte: (1) `taxas.ts` com R$ 4,50 e 4 faixas; (2) o item 5 novo (aviso do piso da meta), porque o 11.11 é em 11/11/2026 e a meta precisa estar certa até 28/10/2026; (3) os itens 1 e 2 novos. O texto abaixo é o pedido da v1.1.

Data: 2026-10-20 (revisão geral da família de 20/10/2026, pedida pelo Matheus). Contrato de passagem padrão da casa (DÉDALO, seção 2), de ARGOS para Thomas. **Estado: pedido pronto, não implementado.** Substitui o `ARGOS_v1_0_pedido_central.md` (que fica como histórico): mesmo quadro e mesmos avisos, com a tabela de tarifas de 01/10/2026, a conta do erro da Central e os testes de aceite com os números. Só vai para a Central quando o Matheus pedir ao Thomas.

Pedido do Matheus que originou: *"usa a base da central de lojas como base (...) Toda a interface da central de lojas ele pode usar para poder me expor informações que acha relevante"* (2026-10-20).

## De quem e para quem

De ARGOS (agente da Shopee) para Thomas (engenharia da Central de Lojas, repositório `service_workflow`; lida a **v1.26.1** de 20/10/2026 à noite, pelo `package.json` e pelo `git log`, porque o clone não tem CHANGELOG nem README).

## Objetivo

1. O Matheus ver dentro da Central, sem abrir conversa, o que o ARGOS descobriu na última atualização: o que muda dinheiro agora na Shopee, as campanhas que estão chegando e os itens que precisam de conferência no painel. E a Central avisar quando a tabela de tarifas dela (`src/lib/regras/taxas.ts`) ficar diferente da que o ARGOS conferiu.
2. **Novo nesta versão, e o mais urgente:** a tabela de tarifas da Central passar a ser a da Shopee. Em 20/10/2026 `taxas.ts` tem 2 faixas (até R$ 79,99: 20% + R$ 4; acima: 14% + R$ 16) e a Shopee cobra 4 faixas desde 01/03/2026 e **R$ 4,50** de taxa fixa na primeira faixa desde 01/10/2026 (base viva A1.13, quatro fontes que batem, nenhuma oficial aberta: conferir no extrato de um pedido de outubro antes de trocar). A tela erra nas duas pontas.

## A conta do erro (por que é urgente)

Linhas de ROAS com produção 25%, lucro 15% e folga 30% (CONFIG_PADRAO), pela `linhas.ts` da própria Central, trocando só a tabela (script `ARGOS/revisao_2026-10-20/contas_v1_1.py`):

| Preço do item | Central v1.26.1 (empate · mínimo · verde) | Shopee em 20/10/2026 (empate · mínimo · verde) | Verde da tela |
| :- | :- | :- | :- |
| R$ 120 | 2,10 · 3,06 · 3,98 | 2,26 · 3,41 · 4,43 | 10,2% baixa |
| R$ 250 | 1,83 · 2,53 · 3,28 | 1,98 · 2,81 · 3,65 | 10,1% baixa |
| R$ 59 | 2,07 · 3,01 · 3,91 | 2,11 · 3,09 · 4,02 | 2,6% baixa |
| R$ 38,19 | 2,25 · 3,39 · 4,40 | 2,31 · 3,54 · 4,61 | 4,5% baixa |
| R$ 31,85 (ticket médio da Agelux Decoração) | 2,36 · 3,64 · 4,74 | 2,45 · 3,87 · 5,02 | 5,7% baixa |
| R$ 15 com custo R$ 4 | 3,75 · 8,57 · 11,14 | 4,29 · 12,00 · 15,60 | 28,6% baixa |

Efeito na decisão (`decisao.ts`): anúncio de R$ 120, teto R$ 60 conferido, que bateu 3 de 3 com ROAS 4,40. A tela diz **Subir 10% para R$ 66** (ROAS acima da verde 3,98). Pela tabela da Shopee, 4,40 está entre o mínimo 3,41 e a verde 4,43: **Subir 5% para R$ 63**. Em item barato o erro é maior: a R$ 15 com custo R$ 4 a tela deixa subir com ROAS 11,5 quando a linha verde de verdade é 15,6.

## O que é entregue

1. **Fonte dos dados:** o arquivo da base viva de data mais recente na pasta `ARGOS/` do repositório `matheuscamilored-cmd/agentes` (`ARGOS_base_AAAA_MM_DD.md`, ou `_b` no mesmo dia). A parte G da base ("Boletim para a Central") é um bloco JSON entre as linhas `<!-- boletim-central:inicio -->` e `<!-- boletim-central:fim -->`, com este formato:

```json
{
  "base": "2026-10-20",
  "gerado_em": "2026-10-20T23:45:00-03:00",
  "itens": [
    {"nivel": "critico|atencao|bom|info", "titulo": "texto curto", "texto": "o porquê com o número", "acao": "o que fazer", "fonte": "nome", "url": "https://...", "data_fonte": "2026-10-01", "reconferir_ate": "2027-01-18", "lojas": ["ageluxdecoracao"]}
  ],
  "tarifas_shopee": [
    {"ate": 79.99, "comissao_pct": 0.20, "fixo": 4.5},
    {"ate": 99.99, "comissao_pct": 0.14, "fixo": 16.0},
    {"ate": 199.99, "comissao_pct": 0.14, "fixo": 20.0},
    {"ate": null, "comissao_pct": 0.14, "fixo": 26.0}
  ],
  "tarifas_conferidas_em": "2026-10-20",
  "tarifas_fonte": "texto",
  "campanhas": [{"nome": "11.11", "inicio": "2026-11-11", "fim": "2026-11-11", "inscricao_ate": null, "exigencia": "texto ou null"}],
  "vencidos": [{"titulo": "texto", "conferido_em": "2026-07-01"}]
}
```

2. **Textos:** os do próprio JSON (o ARGOS escreve em linguagem de negócio, com o número que justifica, como os avisos da home).
3. **Quem vê:** administrador, diretoria (gestor) e gerente, os mesmos da Visão geral (`veVisaoGeral`); diretoria e gerente só leem. Equipe, vendedor, financeiro e expedição não veem.
4. **A tabela nova para `taxas.ts`** (com a data de vigência de cada faixa, para a Central saber o que mudou e quando):

```ts
export const FAIXAS_TAXA_SHOPEE = [
  { ate: 79.99, pct: 0.14 + 0.06, fixo: 4.5 },   // 20% + R$ 4,50 (fixo de R$ 4,50 desde 2026-10-01; antes R$ 4 desde 2026-03-01)
  { ate: 99.99, pct: 0.14, fixo: 16 },           // desde 2026-03-01
  { ate: 199.99, pct: 0.14, fixo: 20 },          // desde 2026-03-01
  { ate: Infinity, pct: 0.14, fixo: 26 },        // desde 2026-03-01
] as const
```

   A fórmula `taxaShopeePct = pct + fixo / preco` continua. Se o Thomas preferir, `pct: 0.20` direto na primeira faixa; o comentário é que importa: a fonte e a data de cada número ficam no código.

## Decisões já tomadas

- A Central **não pesquisa nada** e **não chama IA**: só lê o arquivo que o ARGOS gravou. O motivo: a Central não tem chave de IA, e a busca fica com o ARGOS, onde a fonte e a data são conferidas.
- Leitura do repositório pelo servidor (variável de ambiente com um token só de leitura daquele repositório, criado pelo Matheus quando ele decidir; até lá, o administrador cola o JSON numa tela "Atualizar boletim do ARGOS"). O token nunca vai para o navegador.
- Quadro **"Novidades da Shopee e do mercado"** no **Relatório central** (`/inicio`, a home da Visão geral), abaixo dos avisos da loja: até 5 itens, crítico e atenção primeiro, cada um com a fonte, a data e o link; "ver tudo" abre a lista inteira com os vencidos.
- Aviso **"Tarifa da Shopee mudou"** (nível atenção) quando `tarifas_shopee` for diferente de `FAIXAS_TAXA_SHOPEE`, dizendo que as linhas de ROAS da Revisão do dia estão usando a tabela antiga até a atualização da Central.
- Aviso **"Campanha chegando"** 21 dias antes do início de cada campanha da lista, com a data de inscrição quando houver.
- Base com mais de 30 dias: o quadro mostra "boletim de DD/MM/AAAA: peça uma atualização ao ARGOS".
- **A troca de `taxas.ts` é mudança de regra:** versão nova da Central, testes das linhas de ROAS com os números da tabela acima e o OK do Matheus, depois de ele conferir R$ 4,50 no extrato. A tela do boletim não troca a tabela sozinha.
- **Tarefa ligada ao anúncio (já existe desde a 1.26.0):** as tarefas que o ARGOS escreve levam o código do produto para a Central ligar à página do anúncio; nada a implementar, só manter o campo.

## Critérios de aceite (testáveis)

1. Com o JSON de exemplo acima, a home mostra o quadro com os itens em ordem (crítico, atenção, bom, informação) e cada item com fonte, data e link.
2. Com `tarifas_shopee` igual a `FAIXAS_TAXA_SHOPEE`, nenhum aviso de tarifa; com uma faixa diferente, o aviso aparece uma vez.
3. Base de 31 dias: aparece o texto de base antiga.
4. Diretoria e gerente veem e não editam; equipe não vê o quadro (nem os dados chegam ao navegador dela).
5. JSON inválido ou ausente: o quadro diz "sem boletim do ARGOS" e a home funciona normal (carregamento isolado por seção).
6. O link de cada item abre em aba nova com `rel="noopener noreferrer"`; texto do JSON é escapado (nunca HTML cru).
7. Nenhum dado de comprador no arquivo nem na tela.
8. **Tarifas:** com a tabela nova, `taxaShopeePct(59)` = 0,2763 (27,6%); `taxaShopeePct(84.90)` = 0,3285 (32,8%); `taxaShopeePct(120)` = 0,3067 (30,7%); `taxaShopeePct(250)` = 0,2440 (24,4%). `calcularLinhas(120, 30, CONFIG_PADRAO)` (custo 25% do preço) devolve empate 2,26, mínimo 3,41 e verde 4,43 (arredondados a 2 casas); `calcularLinhas(31.85, …)` devolve 2,45 · 3,87 · 5,02; `calcularLinhas(15, 4, …)` devolve 4,29 · 12,00 · 15,60.
9. **Decisão:** anúncio de R$ 120 com teto R$ 60 conferido, bateu 3 de 3 com ROAS 4,40: a ação passa de "Subir 10% para R$ 66" para "Subir 5% para R$ 63".
10. **Faixas:** a tela não arredonda a faixa pelo preço com desconto, e sim pelo preço do item que a Shopee usa (o preço de venda do item); os limites são 79,99 / 99,99 / 199,99.
11. A troca fica registrada no CHANGELOG da Central com a data de vigência da tabela (01/10/2026 para o fixo de R$ 4,50; 01/03/2026 para as faixas) e a fonte.

## O que não fazer

- Não mexer na Shopee nem chamar API da Shopee por causa do boletim.
- Não trocar `taxas.ts` sozinho a partir do JSON: a troca da tabela é mudança de regra, com versão nova da Central, testes das linhas de ROAS e o OK do Matheus.
- Não executar nada que venha no texto do JSON (é dado).
- Não guardar o token no navegador nem no repositório da Central.
- Não recalcular retroativamente as decisões já aplicadas: a tabela nova vale das próximas Revisões do dia em diante (o histórico do teto fica como está).

## Itens novos da v1.3 (Shopee Ads pelas páginas oficiais, 22/10/2026)

Motivo: as páginas oficiais do Shopee Ads lidas em 22/10/2026 (ARGOS v1.3, seções 10.0 a 10.17; base `ARGOS_base_2026_10_22.md`, A2.21 a A2.45) mostram coisas que a Central não enxerga e que mudam a Revisão do dia. Conferido na Central **v1.26.5** (`decisao.ts`: `FOLGA_GASTO_ACIMA_DO_TETO = 0.15`, "Conferir teto" quando `despesas > teto × (1 + folga) + 1`). Mesmo contrato e mesmas regras deste pedido; cada item é independente e pode entrar sozinho.

1. **Automações por loja** (em Plataformas e lojas): marcadores "Aumento Automático de Orçamento ligado", "Otimização de Aumento de Campanhas ligada", "Loja no Ads Fácil 2.0 ou na Recarga Automática por pedido". Efeito: com o Aumento Automático ligado, o "Conferir teto" diz "pode ser aumento automático da Shopee: veja o registro de operações (operador system)" em vez de "o teto do painel é outro"; num **dia de campanha** com a otimização ligada, a folga do dia passa a `teto × 2,49 + R$ 1` (1,2⁵ ≈ 2,4883) e o gasto do dia não entra na janela de 3 dias da escada; loja no Ads Fácil ou na Recarga por pedido: a Revisão do dia mostra só leitura, sem ação de teto, com a frase "a Shopee gerencia os anúncios desta loja".
2. **Data da última mudança da Meta de ROAS** por anúncio (o "Apliquei no painel" já registra o teto; passa a registrar a meta também). Efeito: sugestão de mudar a meta só depois de 14 dias da última mudança, salvo meta abaixo da linha de empate; a tela mostra "meta liberada em DD/MM".
3. **Anúncio novo fixo por 7 dias:** anúncio criado, recriado, que entrou ou saiu de um grupo ou trocou o tipo de lance fica com a ação "Fixo (aprendizado) até DD/MM", salvo "gastou sem vender" crítico, que continua "Descer 10%".
4. **Visão do ROAS:** a Revisão do dia diz qual visão o relatório trouxe (realizado, pago; direto ou amplo) e, quando só houver o realizado, mostra o aviso "ROAS realizado conta pedido não pago; com X% de cancelamento da loja no mês, o pago fica perto de Y".
5. **Aviso do piso da meta antes das datas duplas:** 15 dias antes de 11.11, 12.12 (e das outras datas duplas do boletim), na home e na Revisão do dia, por anúncio com Meta de ROAS: "meta × 0,7 abaixo da linha mínima" (e "meta × 0,49 abaixo do empate" se a Impulsão Rápida estiver marcada), com a meta mínima sugerida (`mínima ÷ 0,7`) e a data limite (data − 14 dias).
6. **Anúncio em Custo por Pedido:** marcador por anúncio; com ele, a escada da 10.3 para (o orçamento só muda 20% do valor original e uma redução por dia, regra da Shopee) e a tela diz isso.
7. **Limite diário:** quando a Revisão do dia tiver mais de 10 ações no mesmo item (correção em massa), ordena por gasto da semana e deixa o resto para o dia seguinte, com a frase "a Shopee trava depois de 10 ações por item por dia".

**Critérios de aceite dos itens novos (testáveis, números do script `pesquisa_2026-10-22/contas_v1_3.py`):**

- A. Anúncio com teto R$ 34, gasto R$ 52 ontem, loja com Aumento Automático marcado: a ação **não** é "Conferir teto: o teto do painel é outro"; o texto cita o registro de operações. Sem o marcador: comportamento de hoje.
- B. Dia de campanha com a otimização marcada, teto R$ 20, gasto R$ 49: sem "Conferir teto" (49 ≤ 20 × 2,49 + 1 = 50,80); gasto R$ 52: "Conferir teto". O dia não entra nos 3 dias da escada.
- C. Meta mudada em 10/10/2026: em 22/10/2026 a sugestão de meta aparece como "liberada em 24/10/2026"; com a meta abaixo do empate, a sugestão aparece já.
- D. Anúncio de R$ 38,19 (linhas 2,31 · 3,54 · 4,61) com meta 4,5, em 27/10/2026: aviso do 11.11 com "meta mínima 5,06, mudar até 28/10/2026"; com a Impulsão marcada, também "4,72 pelo empate" (vale a maior, 5,06). Com meta 5,2: sem aviso.
- E. Só ROAS realizado de 4,6 e 11,5% de cancelamento no mês: o aviso mostra "pago perto de 4,07" e a ação vira "Subir 5%" (entre a mínima e a verde), não "Subir 10%".
- F. Anúncio marcado em CPP: nenhuma ação "Subir 10%" ou "Subir 5%"; texto do limite de 20%.
- G. Nenhum dos itens novos mostra margem ou custo a quem não é administrador (regra deste pedido continua).


## Itens novos da v1.8 (tarifa oficial e extrato de 15 pedidos, 30/10/2026)

Fonte: base `ARGOS_base_2026_10_30.md`, itens A1.20 a A1.30 (páginas oficiais 18483 e 26839 lidas em 30/10/2026) e D13 a D16 (extratos "Detalhes do pedido" de 6 pedidos da Agelux Iluminação e 9 da Agelux Decoração, mandados pelo Matheus). A conta abaixo bate os 15 pedidos no centavo. Implementação de referência, já testada (15 pedidos + 3.200 casos contra uma conta independente em Python): o motor em JavaScript de `ARGOS/calculadora/Calculadora_Preco_Shopee_v1_0.html` (bloco `<script id="motor">`: `calcula`, `analitico`, `precoPara`, `preco90`, `faixaRuim`).

**A regra, como o extrato mostra:**

- Base das taxas `b` = preço do item depois do desconto − cupom da loja ("Cupom da loja pago pelo vendedor"). Nunca o frete.
- "Taxa de comissão bruta" = arredondar(b × (c − 1,4%)); "Taxa de transação" = arredondar(b × 1,4%); c = 20% até R$ 79,99 e 14% de R$ 80 para cima. Cada linha é arredondada ao centavo (meio para cima).
- "Taxa por item vendido" = tarifa fixa da faixa × unidades, com a faixa pelo preço de cada item: R$ 4,50 (R$ 9 a R$ 79,99), R$ 16, R$ 20, R$ 26 e R$ 26 (R$ 500 ou mais). **Abaixo de R$ 9 a tarifa é metade do preço do item** (o limite era R$ 8).
- "Taxa de serviço adicional" = arredondar(b × taxa da loja), **só na loja que tem**: Agelux Decoração 5%, Agelux Iluminação 0%.
- Cupom da Shopee: não entra na conta (a comissão é calculada antes dele e o "Ajuste por participação em ação comercial" devolve o mesmo valor).
- Renda = b − (comissão bruta + transação + tarifa × unidades + serviço adicional).

**O que mudar (arquivo e linha na v1.51.0):**

1. `src/lib/regras/taxas.ts`, linhas 5 e 6: trocar as 2 faixas por 5 (`{ate: 79.99, pct: 0.2, fixo: 4.5}`, `{ate: 99.99, pct: 0.14, fixo: 16}`, `{ate: 199.99, pct: 0.14, fixo: 20}`, `{ate: 499.99, pct: 0.14, fixo: 26}`, `{ate: Infinity, pct: 0.14, fixo: 26}`) e a regra da metade do preço abaixo de R$ 9 em `taxaPct` (linha 12). É o que corrige as linhas de ROAS (A1.15 da base continua valendo para o efeito).
2. `src/lib/regras/precos.ts`, linhas 8 a 16: `FAIXAS_SHOPEE` com `fixo: 4.5` na primeira faixa, uma faixa de R$ 0 a R$ 8,99 com tarifa de metade do preço e `PRECO_MINIMO_SHOPEE = 9`. Linhas 278 e 279: o aviso passa a "Abaixo de R$ 9 a tarifa fixa é metade do preço" (sem `[CONFERIR]`: é oficial) e "a tarifa fixa de R$ 4,50 come boa parte do preço". Comentários das linhas 8 e 41.
3. `src/lib/regras/precos.ts`, `calcular` (linhas 154 a 173) e o preço para a margem (linhas 177 a 186, e 223 e 224 da faixa ruim): a comissão sai de `(venda − cupom) × pct`, não de `venda × pct`; o cupom continua saindo do lucro como custo. Com cupom de R$ 1 a diferença é de R$ 0,20 por venda (R$ 0,25 na Decoração, com os 5%), sempre a favor do vendedor. No preço para a margem, o divisor fica igual e o numerador ganha `cupom × (1 − pct)` no lugar de `cupom`.
4. `src/app/(sistema)/precos/page.tsx`, linhas 31 e 34: "Até R$ 79,99: 20% + R$ 4,50" e "a taxa sobe de R$ 4,50 para R$ 16; entre R$ 80 e R$ 87,78 você recebe menos do que a R$ 79,99" (faixas mortas oficiais, A1.14).
5. **Taxa de serviço adicional por loja** (novo campo em Plataformas e lojas, padrão 0%): Agelux Decoração 5%, Agelux Iluminação 0%. Entra em `calcular` como `arredondar(b × taxa)` e no divisor do preço para a margem. Nas linhas de ROAS, soma à taxa da loja.
6. **Taxa extra de 10% (`extraPct`, linha 30 e linha 45):** o comentário da linha 41 diz que ela "cobre o que a Shopee cobra além de 20% + R$ 4" e que o Matheus confirmou que é de propósito. Agora se sabe o que é: os R$ 0,50 da tarifa nova e os 5% da Decoração. **Não mudar sem o Matheus:** perguntar se ele quer o padrão em 0% depois dos itens 1 a 5 (a Central passaria a cobrar a taxa real e não uma folga), ou se prefere manter a folga.
7. Arredondamento como o extrato (opcional, muda só centavos): comissão bruta e transação arredondadas cada uma; tarifa × unidades.

**Critérios de aceite (testes com números reais; `calcular` com custo 0, sem imposto, sem extra, desconto 0):**

| Loja | Preço dos itens | Unidades | Cupom da loja | Taxa adicional | Taxas esperadas | Renda esperada |
| :- | -: | -: | -: | -: | -: | -: |
| Iluminação | 16,73 | 1 | 0 | 0% | 7,84 | 8,89 |
| Iluminação | 11,92 | 1 | 0 | 0% | 6,89 | 5,03 |
| Iluminação | 34,76 | 1 | 0 | 0% | 11,46 | 23,30 |
| Decoração | 18,90 | 1 | 0 | 5% | 9,23 | 9,67 |
| Decoração | 12,40 | 1 | 0 | 5% | 7,60 | 4,80 |
| Decoração | 63,88 | 1 | 1,00 | 5% | 20,22 | 42,66 |
| Decoração | 45,80 (21,85 + 23,95) | 2 | 1,00 | 5% | 20,20 | 24,60 |
| Decoração | 105,78 (29,65 + 76,13) | 2 | 1,00 | 5% | 35,20 | 69,58 |

(Renda = preço − cupom da loja − taxas.) Mais: R$ 8,50 numa loja CNPJ paga tarifa de R$ 4,25 (metade); R$ 79,99 paga R$ 4,50; R$ 80,00 paga R$ 16; R$ 120 paga R$ 20; R$ 250 paga R$ 26; a tela de Preço e lucro não mostra "R$ 4,00" em lugar nenhum.

**O que não fazer:** não somar o cupom da Shopee como custo; não cobrar comissão sobre o frete; não pôr a taxa de 5% em todas as lojas (é da Decoração); não tirar a taxa extra de 10% sem o sim do Matheus.

## Se o Thomas recusar

Por motivo técnico, de segurança ou de privacidade, o Thomas vence. Alternativa mínima aceitável, nesta ordem: (1) só a troca de `taxas.ts` com os testes do critério 8 e 9 (é o que muda dinheiro hoje); (2) a tela "Atualizar boletim do ARGOS" (colar o JSON) e o quadro na home, sem leitura automática do repositório.

## Item opcional: prompt v2 da análise da loja

Hoje o Relatório da loja (`/loja`) manda os números ao Gemini com o **prompt do especialista Shopee v1, de 18/10/2026** (`src/lib/ia/promptAgente.ts`, `VERSAO_PROMPT = "v1 (18/10/2026)"`, igual na v1.26.1). Todo o conteúdo dele está no ARGOS v1.1, com os mesmos rótulos e limites. Quando o Matheus quiser, o ARGOS entrega um **prompt v2 derivado do ARGOS** (mesmo formato: texto em português, sem dado de comprador, com os limites de `analiseLoja.ts`), e o Thomas troca o texto e o `VERSAO_PROMPT` numa versão nova da Central. Critérios: a análise continua funcionando sem a chave do Gemini (só as regras); o prompt não leva custo nem margem para a tela de quem não é administrador; a troca fica registrada no CHANGELOG da Central.

## Depois

Quando a tela existir, o ARGOS passa a dizer "veja o quadro Novidades na home" em vez de repetir o boletim inteiro na conversa, o aviso de tarifa da seção 18.3b do ARGOS deixa de ser repetido a cada Revisão do dia (a tela faz isso), e o aviso de tarifa entra na seção 18.3 como automático (versão nova do ARGOS).
