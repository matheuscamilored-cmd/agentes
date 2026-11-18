# Parte 2: Regras aprendidas (REGRAS_FINANCEIRAS)

Modelo vazio (MONETA v1.1, seção 10.7). O arquivo de verdade, com as contas, os fornecedores e as pessoas, fica no **caderno financeiro**, fora deste repositório. Estas regras valem mais que o palpite. Nunca apague uma linha: se uma regra mudar, marque a antiga como `SUBSTITUÍDA em [data]`.

Formato de cada regra:
`- [data] QUANDO a descrição tiver "<palavra-chave>" (conta: empresa | pessoal | qualquer) → <classe>, <categoria>. Motivo: "<palavras do Matheus>".`

## A. Contas conhecidas
- [data] <banco> da <empresa ou pessoa> é conta da empresa | pessoal.

## B. Padrões que não precisam de confirmação
- [data] QUANDO a descrição tiver "Liberação de dinheiro Venda no Mercado Livre" (conta: empresa) → Corporativo, receita do Mercado Livre.
- [data] QUANDO a descrição tiver "Dinheiro retido" → Movimento (não é gasto): o marketplace segura e devolve depois.
- [data] QUANDO a descrição tiver "Pagamento de fatura Cartão de crédito" → não entra no total: pedir a fatura.

## C. Palpites esperando confirmação

## D. Perguntas abertas

## E. Regras confirmadas pelo Matheus
- (nenhuma ainda)
