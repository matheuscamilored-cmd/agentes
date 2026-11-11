# Pedido do ATLAS ao Thomas · tela "Quanto estocar" na Central de Lojas

Arquivo `ATLAS_v1_0_pedido_central.md`, escrito pelo DÉDALO v1.25 com o ATLAS v1.0 em 11/11/2026, no contrato de passagem padrão da família (DÉDALO 2; ATLAS 2.5, "Thomas"). **Ainda não é para implementar:** o Matheus disse que a tela vem depois do agente (*"a tela em si fica para depois"*). Quando ele pedir, o Thomas parte deste arquivo (o de número maior na pasta `ATLAS/`) e da versão da Central de Lojas do dia.

---

**De:** ATLAS (estoque e expedição) · **Para:** Thomas (Central de Lojas, `matheuscamilored-cmd/service_workflow`)

## 1. Objetivo

Uma tela na Central de Lojas que diz, produto a produto, **o que vale estocar, quanto ter e quanto produzir**, pelo giro de cada um, com **três cenários de dias** (padrão 7, 15 e 30, editáveis), cada um com a quantidade, em quantos dias isso vende e o **investimento a custo**, mais as horas de impressora e o filamento. O que vai faltar antes de repor aparece primeiro. Pedido do Matheus (11/11/2026): *"o produto XYB lá estoca 10 porque isso aí vai vender em 2 dias (...) 3 projeções diferentes. Tantos dias, quanto de estocagem, quanto isso vai de investimento, trouxe as informações lá separadinhas, bonitinhas."*

## 2. O que é entregue

- **A regra escrita:** ATLAS v1.0, seções 9 (limpar a venda), 10 (decidir), 11 (a conta), 12 (capacidade) e 20 (a tela).
- **A conta de referência:** `ATLAS/scripts/calcular_estoque.py` (Python, sem dependência). A tela faz **a mesma conta**, linha por linha; `--json` dá a saída no formato que a tela pode espelhar. `--testar` traz 14 conferências que viram testes da tela.
- **Dado inventado para teste:** `ATLAS/exemplos/lojas_exemplo.json` (8 produtos: regular, subindo, com dias sem estoque e promoção, novo, raro, sem venda, comprado pronto com prazo incerto).

## 3. De onde vem cada número

| Número | Fonte na Central (v1.78.0) | Novo? |
| :---- | :---- | :---- |
| Venda por dia de cada produto | Central de Produtos: vendido de verdade por dia (relatório de pedidos), somando as lojas que dividem a mesma prateleira; kits convertidos na unidade que se estoca (`KitVendido.pecas`) | Não |
| Custo por unidade | Preço e lucro (`calcularCusto`): filamento + impressora + falha + mão de obra + extras; embalagem só se o item fica embalado | Não |
| Gramas e minutos por unidade | Preço e lucro (`InsumoUsado`) | Não |
| Dias sem estoque | Deduzir dos cancelamentos por falta (`devolucoes.ts`, causa `estoque`) e deixar o Matheus marcar na tela | Parcial |
| Dias de promoção | Marcar na tela (ou ler das campanhas quando a Central tiver) | Sim |
| **Estoque pronto e em produção** | Campo novo por SKU, com a data da contagem | **Sim** |
| **Prazo de repor (dias)** e quanto varia | Campo novo por SKU; padrão 2 (impresso) e 10 (comprado) | **Sim** |
| **Peças por mesa e minutos da mesa** | Campo novo por produto (opcional; sem ele, minutos × unidades) | **Sim** |
| Impressoras e horas por dia para estoque | Configuração da tela | **Sim** |
| Cenários (dias), nível de serviço por classe, janela | Configuração da tela; padrões do script | **Sim** |

## 4. Decisões já tomadas (não reabrir sem o ATLAS)

1. Dia sem estoque e dia de promoção **saem da média** (ATLAS 4.1 e 9.2).
2. Tendência: últimos 7 dias 30% acima da média → usa a média dos 7; abaixo → mantém a média e avisa (9.3).
3. Classes ABC pelo dinheiro a custo (80/95) e XYZ pelo coeficiente de variação (0,5/1,0) (10.1).
4. Decisão por produto: estocar, estocar pouco, sob demanda, não estocar, revisar (10.2).
5. Segurança `z × √(prazo × σ² + média² × σ_prazo²)`; ponto de repor `média × prazo + SS`; alvo do cenário `média × (prazo + D) + SS`; mesa cheia arredonda para cima (11).
6. Investimento **a custo**; produto sem custo mostra "sem custo em Preço e lucro" com link para cadastrar, **nunca R$ 0,00** (11.3).
7. Ordem: risco de faltar primeiro; depois decisão; depois classe; depois dinheiro (11.6).

## 5. O que a tela mostra (forma a confirmar com o FLASH)

1. **Topo:** "Vão faltar antes de repor: N produtos", cada um com quantos dias tem e "Produzir X" (ação).
2. **Três cartões de cenário** lado a lado (empilhados no celular): dias; investimento a custo (número grande); unidades a produzir; horas de impressora e "= N dias das impressoras"; filamento em kg. O cartão recomendado tem o selo "recomendado" com o motivo em uma linha.
3. **Lista por produto:** SKU e nome; selo da decisão (com ícone e texto, nunca só cor); classe (ex.: AX); venda por dia; tem; para o cenário escolhido: ter, produzir, vende em, investimento. Filtros: decisão, classe, loja.
4. **Detalhe do produto** (uma camada abaixo): a conta aberta (dias válidos, dias tirados e por quê, média, últimos 7, desvio, segurança, ponto de repor, os três cenários) e de onde veio cada número.
5. **Exportar** a lista do cenário escolhido para a produção (sem dinheiro) e para a MONETA (com dinheiro, uma linha por SKU).

## 6. Quem vê o quê

O investimento e o custo só para quem já vê custo e lucro na Central (a regra de quem vê é do Thomas). A equipe da produção vê quantidades, mesas e horas, sem dinheiro. Nenhum dado de comprador na tela.

## 7. Critérios de aceite (testáveis)

1. Com `lojas_exemplo.json` carregado como dado, a tela mostra os mesmos números que `calcular_estoque.py --json` (quantidade, vende em, investimento, horas, kg, totais), produto a produto e nos totais.
2. As 14 conferências do `--testar` existem como testes da tela (vitest) e passam.
3. Produto sem custo aparece como "sem custo", e o total diz quantos ficaram de fora.
4. Mudar os cenários (ex.: 5, 10, 20) recalcula tudo sem recarregar a página.
5. Os produtos com risco de faltar ficam no topo.
6. 390 px e 1440 px sem rolagem de lado; selos com ícone e texto; contraste AA.
7. Nada na tela muda estoque em loja nenhuma.

## 8. O que não fazer

- Mexer no estoque anunciado das lojas ou chamar API de canal para isso sem o Matheus (ATLAS 27).
- Mostrar investimento a preço de venda.
- Guardar dado de comprador.
- Inventar estoque atual: sem contagem, mostrar "sem contagem" e calcular como zero, com o aviso.

## 9. Se o Thomas recusar

Por motivo técnico, de segurança ou de privacidade, o Thomas vence: devolve o motivo e a alternativa (ex.: campos novos numa migração separada, a tela em duas entregas). Mudança na conta volta ao ATLAS antes, porque muda o número que o Matheus usa para decidir dinheiro.
