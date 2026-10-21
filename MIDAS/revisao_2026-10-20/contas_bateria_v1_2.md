# MIDAS v1.2 · Contas da bateria refeitas por script (20/10/2026)

Script: `scratchpad/midas_work/contas_v1_2.py` (Python 3, só aritmética; regras do núcleo seção 8 e da base M14). Cada caso com números foi recalculado; o valor esperado da bateria v1.0 está ao lado para comparação. "R$ 4,00" é a tarifa fixa de março de 2026 e "R$ 4,50" a de 01/10/2026 (base M6, [SECUNDÁRIA]).

## Caso 1 (vaso 59,90 → 69,90, custo 11, Simples 6%, perdas 3%)
- Tarifa fixa R$ 4,00: tarifa R$ 15,98 e R$ 17,98; MC R$ 27,53 e R$ 34,63; perda que empata = 1 − MC antiga ÷ MC nova = 20,5%; fórmula em % (aproximada): a ÷ (MC% + a) com a = 16,7% e MC% = 46,0% → 26,6%.
- Tarifa fixa R$ 4,50: tarifa R$ 16,48 e R$ 18,48; MC R$ 27,03 e R$ 34,13; perda que empata = 1 − MC antiga ÷ MC nova = 20,8%; fórmula em % (aproximada): a ÷ (MC% + a) com a = 16,7% e MC% = 45,1% → 27,0%.
- Esperado na bateria: MC ≈ 27,53 e ≈ 34,63; empata perdendo ≈ 20% (20,5%). Confere com R$ 4,00. Com R$ 4,50: 27,03 e 34,13; 20,8%.

## Casos 2 e 23 (LifeFit R$ 49,90; taxa 4,99% + imposto 6%; custo variável suposto R$ 3)
- MC mensal a R$ 49,90 = R$ 41,42 (esperado ≈ 41,42); a R$ 59,90 = R$ 50,32 (esperado ≈ 50,32).
- LTV de margem com cancelamento 8% = R$ 517,70 (vida média 12,5 meses).
- LTV de margem com cancelamento 5% = R$ 828,32 (vida média 20,0 meses).
- LTV de margem com cancelamento 3% = R$ 1.380,53 (vida média 33,3 meses).
- CAC máximo com payback de 3 meses = 3 × MC = R$ 124,25 (esperado ≈ 124); com 6 meses = R$ 248,50.
- Caso 23: aumento para R$ 59,90 empata perdendo até 17,7% dos novos (esperado ≈ 18%, 17,7%).

## Casos 5 e 30 (desconto, fórmula 7: d ÷ (MC% − d))
- Caso 5: MC 40%, desconto 30% → +300% de volume (esperado +300%).
- Caso 30: MC 85% (software), desconto 25% → +42% (esperado ≈ +42%). Com MC 70%: +56%.

## Caso 7 (cancelamento 9% ao mês)
- Vida média = 1 ÷ 0,09 = 11,1 meses (esperado ≈ 11). Com 5%: 20 meses; com 3%: 33,3 meses.

## Caso 10, reservado (divisor)
- 1 − 0,35 − 0,70 = -0.05 (negativo: impossível). Margem máxima teórica < 65%. Com margem 40%: preço = 50 ÷ (1 − 0,35 − 0,40) = R$ 200,00.

## Caso 11 (de R$ 129 por R$ 99)
- Desconto = 1 − 99 ÷ 129 = 23,3% (esperado ≈ 23%).

## Caso 32 (Shopee 79,90 → 82,90)
- Tarifa fixa R$ 4,00: sobra antes do custo R$ 59,92 (79,90) → R$ 55,29 (82,90); a R$ 79,99 sobra R$ 59,99; na faixa seguinte empata com R$ 79,99 em R$ 88,36; a R$ 89,90 sobra R$ 61,31.
- Tarifa fixa R$ 4,50: sobra antes do custo R$ 59,42 (79,90) → R$ 55,29 (82,90); a R$ 79,99 sobra R$ 59,49; na faixa seguinte empata com R$ 79,99 em R$ 87,78; a R$ 89,90 sobra R$ 61,31.
- Esperado na bateria: ≈ 59,92 → ≈ 55,29; empate ≈ 88,36. Confere com R$ 4,00. Com R$ 4,50: 59,42 → 55,29; empate 87,78.

## Caso 33 (fronteira com o ARGOS: kit 84,90 → 79,99, custo 30, 40/mês)
- Tarifa fixa R$ 4,00: tarifa R$ 27,89 (84,90) e R$ 20,00 (79,99); sobra depois do custo R$ 27,01 e R$ 29,99; diferença R$ 2,98 por unidade a favor de R$ 79,99; em 40 por mês, R$ 119,12.
- Tarifa fixa R$ 4,50: tarifa R$ 27,89 (84,90) e R$ 20,50 (79,99); sobra depois do custo R$ 27,01 e R$ 29,49; diferença R$ 2,48 por unidade a favor de R$ 79,99; em 40 por mês, R$ 99,12.
- Esperado na ficha v1.1: 27,89 e 20,00; sobram 27,01 e 29,99; +R$ 2,98. Confere com R$ 4,00. Com R$ 4,50: +R$ 2,48.

## Exemplo da seção 21.1 (kit R$ 84,90 ou R$ 79,99, custo R$ 14, imposto 6%, perdas 3%)
- Tarifa fixa R$ 4,00: MC R$ 35,37 (84,90) e R$ 38,79 (79,99).
- Tarifa fixa R$ 4,50: MC R$ 35,37 (84,90) e R$ 38,29 (79,99).
- Esperado no núcleo: ≈ 35,37 e ≈ 38,79. Confere com R$ 4,00. Com R$ 4,50: 38,29 a R$ 79,99.

## Base M6: sobra antes do custo na Shopee (preço − comissão − tarifa fixa)
### Tarifa fixa R$ 4,00 até R$ 79,99
| Preço | Comissão + tarifa | Sobra antes do custo |
| :---- | :---- | :---- |
| R$ 79,99 | R$ 16,00 + R$ 4,00 = R$ 20,00 | R$ 59,99 |
| R$ 80,00 | R$ 11,20 + R$ 16,00 = R$ 27,20 | R$ 52,80 |
| R$ 84,90 | R$ 11,89 + R$ 16,00 = R$ 27,89 | R$ 57,01 |
| R$ 88,36 | R$ 12,37 + R$ 16,00 = R$ 28,37 | R$ 59,99 |
| R$ 89,90 | R$ 12,59 + R$ 16,00 = R$ 28,59 | R$ 61,31 |
| R$ 99,99 | R$ 14,00 + R$ 16,00 = R$ 30,00 | R$ 69,99 |
| R$ 100,00 | R$ 14,00 + R$ 20,00 = R$ 34,00 | R$ 66,00 |
| R$ 104,64 | R$ 14,65 + R$ 20,00 = R$ 34,65 | R$ 69,99 |
| R$ 149,90 | R$ 20,99 + R$ 20,00 = R$ 40,99 | R$ 108,91 |
| R$ 199,99 | R$ 28,00 + R$ 20,00 = R$ 48,00 | R$ 151,99 |
| R$ 200,00 | R$ 28,00 + R$ 26,00 = R$ 54,00 | R$ 146,00 |
| R$ 206,97 | R$ 28,98 + R$ 26,00 = R$ 54,98 | R$ 151,99 |
| R$ 249,90 | R$ 34,99 + R$ 26,00 = R$ 60,99 | R$ 188,91 |
Empates: R$ 79,99 ⇔ R$ 88,36; R$ 99,99 ⇔ R$ 104,64; R$ 199,99 ⇔ R$ 206,97. Faixas mortas: R$ 80,00 a R$ 88,35; R$ 100,00 a R$ 104,63; R$ 200,00 a R$ 206,96.

### Tarifa fixa R$ 4,50 até R$ 79,99
| Preço | Comissão + tarifa | Sobra antes do custo |
| :---- | :---- | :---- |
| R$ 79,99 | R$ 16,00 + R$ 4,50 = R$ 20,50 | R$ 59,49 |
| R$ 80,00 | R$ 11,20 + R$ 16,00 = R$ 27,20 | R$ 52,80 |
| R$ 84,90 | R$ 11,89 + R$ 16,00 = R$ 27,89 | R$ 57,01 |
| R$ 87,78 | R$ 12,29 + R$ 16,00 = R$ 28,29 | R$ 59,49 |
| R$ 89,90 | R$ 12,59 + R$ 16,00 = R$ 28,59 | R$ 61,31 |
| R$ 99,99 | R$ 14,00 + R$ 16,00 = R$ 30,00 | R$ 69,99 |
| R$ 100,00 | R$ 14,00 + R$ 20,00 = R$ 34,00 | R$ 66,00 |
| R$ 104,64 | R$ 14,65 + R$ 20,00 = R$ 34,65 | R$ 69,99 |
| R$ 149,90 | R$ 20,99 + R$ 20,00 = R$ 40,99 | R$ 108,91 |
| R$ 199,99 | R$ 28,00 + R$ 20,00 = R$ 48,00 | R$ 151,99 |
| R$ 200,00 | R$ 28,00 + R$ 26,00 = R$ 54,00 | R$ 146,00 |
| R$ 206,97 | R$ 28,98 + R$ 26,00 = R$ 54,98 | R$ 151,99 |
| R$ 249,90 | R$ 34,99 + R$ 26,00 = R$ 60,99 | R$ 188,91 |
Empates: R$ 79,99 ⇔ R$ 87,78; R$ 99,99 ⇔ R$ 104,64; R$ 199,99 ⇔ R$ 206,97. Faixas mortas: R$ 80,00 a R$ 87,77; R$ 100,00 a R$ 104,63; R$ 200,00 a R$ 206,96.

## Seção 8.11 (custo por peça impressa em 3D), exemplo do núcleo
- Filamento 45 g × R$ 0,09/g = R$ 4,05; máquina 2.5 h × R$ 1,50/h = R$ 3,75; subtotal R$ 7,80 ÷ (1 − 0,05) = R$ 8,21; + ferragens R$ 1,20 + embalagem R$ 0,80 + acabamento R$ 1,00 = R$ 11,21 por peça; kit de 4 = R$ 44,84.

## Caso 34 (kit de 4 puxadores: 28 g PLA, rolo R$ 90/kg, 1,6 h/peça, falha 5%, parafusos R$ 0,60/peça, embalagem R$ 1,50/kit, hora de máquina suposta R$ 1,50)
- Por peça: R$ 2,52 + R$ 2,40 = R$ 4,92 ÷ 0,95 = R$ 5,18 + R$ 0,60 = R$ 5,78; kit = 4 × R$ 5,78 + R$ 1,50 = R$ 24,62.
- Preço pelo divisor (faixa até R$ 79,99, deduções 20% + 6% + 3% = 29%, margem 30%, tarifa fixa R$ 4,00): (R$ 24,62 + R$ 4,00) ÷ 0,41 = R$ 69,79.
  - A R$ 69,90: MC = R$ 21,01 (30,1% do preço).
  - A R$ 74,90: MC = R$ 24,56 (32,8% do preço).
  - A R$ 79,99: MC = R$ 28,18 (35,2% do preço).
- Preço pelo divisor (faixa até R$ 79,99, deduções 20% + 6% + 3% = 29%, margem 30%, tarifa fixa R$ 4,50): (R$ 24,62 + R$ 4,50) ÷ 0,41 = R$ 71,01.
  - A R$ 69,90: MC = R$ 20,51 (29,3% do preço).
  - A R$ 74,90: MC = R$ 24,06 (32,1% do preço).
  - A R$ 79,99: MC = R$ 27,68 (34,6% do preço).

## Caso 36 (preço anterior: R$ 149 por 2 meses; R$ 119 por uma semana há 20 dias; quer "de R$ 149 por R$ 99")
- Menor preço dos 30 dias anteriores = R$ 119 → "de R$ 119 por R$ 99", desconto 16,8%. Esperando 30 dias a R$ 149: "de R$ 149 por R$ 99", desconto 33,6%. Sobre o preço imediatamente anterior (lei do ES): R$ 149; o MIDAS mostra os dois quando divergem.

## Caso 37 (curso R$ 1.200 em 12x "sem juros"; taxa 12x 9,89% + antecipação 2,49% a.m.; Pix 0,99%)
- Custo da transação 12x = R$ 118,68 (9,89%); antecipação ≈ valor × a × (N + 1) ÷ 2 = R$ 194,22 (16,2%); total ≈ R$ 312,90 = 26,1% do preço (plano "12x antecipado" de mercado: 21% a 23%, base M5). Pix: R$ 11,88. Diferença entre receber no Pix e em 12x antecipado ≈ R$ 301,02.
- Sem antecipar (recebe em 12 meses): custo R$ 118,68; o caixa entra R$ 100,00 por mês, menos a taxa.
- Desconto no Pix que empata com o custo do 12x antecipado: até 25,1% do preço (R$ 898,98 no Pix equivale a R$ 1.200,00 em 12x antecipado, antes do imposto).

## Caso 38 (fronteira com o LUDO: cupom de 20% na mensalidade do LifeFit para quem completar 30 dias de treino)
- Mensalidade com 20% = R$ 39,92; MC do mês com cupom = R$ 32,53 contra R$ 41,42 sem cupom: o cupom custa R$ 8,88 por uso (um mês).
- Se o cupom baixar o cancelamento de 8% para 6% ao mês, o LTV de margem vai de R$ 517,70 para R$ 690,27 (+R$ 172,57): paga o cupom muitas vezes. Se não mudar o cancelamento, é só custo.

## Conferência das fórmulas 7 e 8 (MC 40%, preço 100, 100 unidades, contribuição 4.000)
- Desconto 10%: MC 30 → 4.000 ÷ 30 = 133,3 unidades (+33%); aumento 10%: MC 50 → 80 unidades (−20%). Batem.

Fim. Nenhuma conta foi feita de cabeça: os números acima são os que entram na bateria v1.2 e na base M6.
