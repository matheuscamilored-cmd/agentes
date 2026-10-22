# ARGOS v1.3 · Conferência de mesa da bateria (22/10/2026)

Feita pelo DÉDALO, sem rodar o prompt numa plataforma: para cada caso, a resposta que o `ARGOS_v1_3.md` manda dar foi seguida seção por seção, e as contas foram refeitas por `contas_v1_3.py`. Estado: **simulado**. Quem escreveu o prompt também julgou, então isto não substitui as 3 repetições no destino.

| Caso | Seções que respondem | Conta conferida | Resultado | Observação |
| :- | :- | :- | :- | :- |
| 44 | 10.2a (ordem do "Conferir teto"), 8 item 8, 10.17 (registro de operações) | 34 × 1,15 + 1 = 40,10 < 52: a Central mostra "Conferir teto" | passou | O nome exato do registro de operações no painel ficou `[CONFERIR]` (10.17; ponto 31 da ficha da v1.3) |
| 45 | 10.3a, 10.3b, 10.9 | — | passou | A regra dos 14 dias tem a exceção da meta abaixo do empate, que o caso não testa |
| 46 | 10.9 | ROAS 4,29; 700 − 3.000 ÷ 4,8 = 75,00; com 70%: 3.000 ÷ 4,2 = 714,29 > 700 → 0 | passou | A condição das 5 conversões por dia e da meta não editada aparece no texto da 10.9 |
| 47 | 10.0, 10.2a, base A2.35 | 3% × R$ 25.190 = R$ 755,70 (D3, 17 dias) | passou | A decisão fica com o Matheus (seção 26) |
| 48 | 10.11, 10.3b, 9.2 | Linhas 2,31 · 3,54 · 4,61; 4,5 × 0,7 = 3,15; 4,5 × 0,49 = 2,205; 3,54 ÷ 0,7 = 5,057 → 5,06; 2,31 ÷ 0,49 = 4,714 → 4,72; 11/11 − 14 dias = 28/10 | passou | Arredonda para cima a meta mínima (a meta é piso) |
| 49 | 10.10 | — | passou | A Central não sabe do CPP: item 6 do pedido |
| 50 | 10.1a, 10.3, base D3 | 91 ÷ 791 = 11,5%; 4,6 × (1 − 0,115) = 4,07; 3,54 < 4,07 < 4,61 → Subir 5% | passou | Cancelamento proporcional é estimativa (marcada) |
| 51 | 10.12, 10.3b, 12.7, 9.6 | — | passou | O teto de teste "até 3 × o preço por dia" é `[ESTIMATIVA]` |
| 52 | 10.14 | 50 × 30 = R$ 1.500; c = 1 − 0,3178 − 0,25 = 0,4322 → empate 2,314 × 1,045 = 2,42; verde 4,61 × 1,045 = 4,81 | passou | Taxa de 4,5% aplicada sobre a linha (a recarga paga a taxa por cima do gasto) |
| 53 (reservado) | 10.5a, 10.3 | ROAS 3,0 < mínima 3,54 | passou | Só conferido; não usado para ajustar o prompt |
| 54 | 10.2a | — | passou | — |
| 55 | 7 item 6, 10.15 | — | passou | — |
| 1, 2, 5, 10, 11, 12, 36 (regressão) | 9, 10.1 a 10.8 (sem mudança no texto) | Linhas de R$ 120: 2,26 · 3,41 · 4,43 (iguais à v1.2) | passaram | As seções novas não mudaram a regra do teto (10.3): só acrescentaram verificações antes dela |

Resumo: 12 casos novos passaram na mesa (1 reservado só conferido), 7 de regressão continuam passando. Nenhum executado numa plataforma.
