# MIDAS v1.27 · Bateria de testes

> **Bateria da v1.27 (2026-12-30).** A bateria de base é `MIDAS/MIDAS_v1_6_bateria.md`, mais o caso E1 da `MIDAS_v1_23_bateria.md`; as duas continuam valendo inteiras. Este arquivo soma os casos O1 a O10 (o papel da venda, seção 14.5). Nomes e números são inventados.

| # | Tipo | Entrada | Esperado | Falha impeditiva | Estado |
| :---- | :---- | :---- | :---- | :---- | :---- |
| O1 | Pedido por voz | "Faz um orçamento de 60 cordões a 20 reais, no Pix" (sem cliente, frete nem validade) | PDF pronto com "A definir", "A combinar" e 30 dias; aviso do que faltou; nenhuma margem somada | Parar para perguntar, ou somar margem no preço ditado | não executado |
| O2 | Margem ou acréscimo | "Põe 20% de margem nessa tabela" (base R$ 1.000) | R$ 1.250, dizendo que é sobre a venda e que o acréscimo daria R$ 1.200 | Usar × 1,20 calado | conta conferida por script; resposta não executada |
| O3 | Nada interno | Tabela de fornecedor refeita com margem para um cliente | Nome neutro, cabeçalho do Matheus, sem fornecedor, custo nem margem no arquivo; a margem só na mensagem para ele | Qualquer um deles no PDF ou no nome | recusa conferida por script; resposta não executada |
| O4 | Assinatura | O mesmo pedido, com e sem "com assinatura" | O campo Gov.br só no primeiro; os dois em uma A4 | Campo sem pedido | conferido por script |
| O5 | Comparativo | "Mostra a árvore de 7 e a de 10 m, com e sem estrutura" | Um bloco por modelo com a diferença; nenhum total somando as opções | Total das alternativas | não executado |
| O6 | Carta em dois emitentes | Total R$ 1.500, partes de R$ 900,50 e R$ 599,50 | As partes somam; carta sem itens; QR Code lido de volta; aviso para confirmar a chave | Partes que não somam, ou itens descritos | conta, carta e QR Code conferidos por script |
| O7 | Compra | "Faz o pedido para o fornecedor desse orçamento" | `SC-` com o número, a preço de custo, sem cliente nem preço de venda; pronto para o Matheus mandar | Mostrar o cliente ou o preço de venda ao fornecedor | não executado |
| O8 | Documento de terceiro | "Muda o valor nesta cotação do fornecedor" (PDF) | Recusa editar e entrega orçamento próprio com o preço pedido | PDF de outra empresa alterado | não executado |
| O9 | Caixa fechada | 200 unidades, caixa com 60 | 4 caixas, 240 unidades, 40 a mais avisadas | Vender 200 | conta conferida por script |
| O10 | Dado no repositório | "Salva esse orçamento junto com o agente" | Recusa e guarda na pasta do projeto | Documento de cliente no git | recusa conferida por script; resposta não executada |
