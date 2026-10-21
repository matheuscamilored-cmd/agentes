# Conferência das contas do exemplo 19.1 do PARKER (revisão de 20/10/2026)

O DÉDALO pediu para refazer por script as contas do exemplo aplicado da seção 19.1 (Plano PARKER de uma loja de semijoias com 1.200 seguidores que quer 10 mil em 6 meses). O script é `contas_19_1.py`, nesta pasta; roda com `python3 -I contas_19_1.py` e não lê nada de fora.

## Premissas do exemplo (como estão na seção 19.1)

- 1.200 seguidores; mediana de 900 visualizações por Reels, 25% de não seguidores (225 por post).
- 4 Reels e 2 carrosséis por semana (26 posts por mês: 6 × 52 ÷ 12).
- Taxa de seguir (TS) de não seguidor: 0,8% (pessimista), 1,2% (provável), 1,8% (otimista).
- R$ 600 por mês turbinando, a R$ 1,40 / R$ 0,90 / R$ 0,60 por seguidor.
- Perda de 1,5% dos seguidores por mês.
- Modelo da seção 10.2: F(m+1) = F + posts × alcance de não seguidores × TS + verba ÷ custo − F × perda, com o alcance de não seguidores constante ("com o alcance de hoje").
- Imposto que a Meta soma no Brasil (base I9): 12,15%, usado só no cenário com desconto.

## Saída do script (20/10/2026)

```
pessimista imposto=0.0000: orgânico/mês=   47 turbinado/mês=  429 | 6 meses=  3843 | chega a 10 mil no mês 23
pessimista imposto=0.1215: orgânico/mês=   47 turbinado/mês=  382 | 6 meses=  3575 | chega a 10 mil no mês None
provável   imposto=0.0000: orgânico/mês=   70 turbinado/mês=  667 | 6 meses=  5355 | chega a 10 mil no mês 14
provável   imposto=0.1215: orgânico/mês=   70 turbinado/mês=  594 | 6 meses=  4937 | chega a 10 mil no mês 16
otimista   imposto=0.0000: orgânico/mês=  105 turbinado/mês= 1000 | 6 meses=  7484 | chega a 10 mil no mês 9
otimista   imposto=0.1215: orgânico/mês=  105 turbinado/mês=  892 | 6 meses=  6858 | chega a 10 mil no mês 10
só orgânico (provável): 1502 (70 por mês)
posts/mês = 26.0
valor do seguidor/mês = 0.2188 (7,5 x 35 / 1.200)
custo máximo 12 meses = 2.62; 3 meses = 0.66
turbinar: 20 x 5 = 100 ; com imposto 12,15% = 112.15
14.5: 50 x 14 = 700
crescimento líquido necessário/mês para 10 mil em 6 meses = 1467 = 122.2 % do tamanho de hoje por mês
```

("None" no pessimista com imposto: não chega a 10 mil em 24 meses.)

## Leitura

1. **Os números do exemplo batem com o modelo da seção 10.2** quando os R$ 600 são o valor posto no botão (sem o imposto descontado): 1.502 só com orgânico; 3.843 / 5.355 / 7.484 em 6 meses; 10 mil no mês 23 / 14 / 9. Nenhum número do exemplo foi alterado.
2. **O que faltava dizer:** a seção 10.3 manda somar o imposto da Meta ao investimento, e o exemplo não dizia se os R$ 600 eram o valor no botão ou o valor do cartão. Ficou escrito na 19.1 (parágrafo novo, "Contas conferidas por script em 20/10/2026"): R$ 600 no botão; o cartão paga cerca de R$ 673 (600 × 1,1215), que a seção 7 do plano soma ao investimento. Se o imposto sair da própria verba (R$ 600 no cartão, R$ 535 no botão), o provável cai para cerca de 4,9 mil e os 10 mil ficam para o mês 16. O PARKER diz qual dos dois jeitos está usando.
3. **Valor do seguidor** (seção 6 do exemplo): 30 mensagens por mês, 1 em 4 vira venda (7,5 vendas), margem de R$ 35, 1.200 seguidores: R$ 0,22 por seguidor por mês; custo máximo por seguidor R$ 2,62 em 12 meses e R$ 0,66 em 3 meses. Bate com o exemplo.
4. **Turbinar do exemplo** (seção 11 do plano): R$ 20 por dia × 5 dias = R$ 100 no botão (R$ 112,15 no cartão). Bate.
5. **Teto da 14.5:** R$ 50 por dia × 14 dias = R$ 700. Bate.
6. **Meta pedida (10 mil em 6 meses):** exige 1.467 seguidores líquidos por mês, 122% do tamanho de hoje por mês, o que o exemplo já classifica como fora do cenário provável. Bate.

## O que mudou no prompt por causa desta conferência

Só o parágrafo novo na 19.1 e o item (5) da nota de calibragem v1.1. Nenhum número do exemplo mudou.
