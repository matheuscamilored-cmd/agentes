# Pedido de tomada (contrato ÍRIS -> MORFEU) v1.0

A ÍRIS (ou o HERGÉ, a NYX, o PARKER, a SHERAZADE) dirige a peça e pede ao MORFEU as tomadas geradas por IA com este
pedido. O MORFEU devolve o clipe conferido, a nota de 30 e o custo gasto. Campo vazio = o MORFEU propõe e marca
como proposta.

```
PEÇA: (nome e versão do roteiro ou da decupagem)
TOMADA: n de N · função na peça (gancho, prova, virada, fim)
O QUE SE VÊ: sujeito + ação, numa frase
EMOÇÃO: (calma, tensão, choque, luxo...)        -> o MORFEU escolhe a câmera por emocoes.json
CÂMERA: (id de camera.json ou "MORFEU escolhe")
EFEITO: (id de efeitos.json ou nenhum)
FOTO INICIAL: (caminho/handle, ou "gerar")       -> pessoa real: só com a MÍSTICA; produto: foto real do produto
QUADRO FINAL: (opcional)
DURAÇÃO: s · FORMATO: 9:16 · SOM: (ambiente / fala / mudo, a trilha entra na montagem)
FALA: (4 a 10 palavras, idioma) ou nenhuma
NÃO PODE: (o que deformaria o produto, a marca ou a pessoa)
TETO: créditos aprovados pelo Matheus para esta tomada (sem teto = só montar e orçar, não gerar)
```

Devolução do MORFEU:

```
TOMADA n · modelo · s · créditos gastos (saldo antes -> depois)
ARQUIVO: ... · FOLHA: ..._folha.jpg
CONFERÊNCIA: passou | falhas
NOTA: N/30 (identidade, câmera obedecida, física e artefatos, luz e estilo, som, serve à peça)
LIÇÃO GRAVADA: sim/não
RÓTULO: "Feito com IA" no post (ÍRIS 9.7)
```
