# Placar da bancada · 30/12/2026

## Nível 1 · estrutura

| Agente | Prompt | Erros | Avisos |
| :---- | :---- | :---- | :---- |
| ZÊUXIS | `ZEUXIS_v1_4.md` | — | — |

## Nível 2 · gatilho (roteador de palavras, sem modelo)

Duas descrições parecidas disputam o mesmo pedido. Aviso a partir de 0.5, erro a partir de 0.75 (cosseno de TF-IDF).

Nenhum par acima de 0.5.

Casos das baterias: o dono do caso tem de ficar entre os 3 primeiros.

| Agente | Bateria | Casos | 1º lugar | Entre os 3 |
| :---- | :---- | :---- | :---- | :---- |
| zeuxis | `ZEUXIS/ZEUXIS_v1_1_bateria.md` | 24 | 6 (25%) | 18 (75%) |

**Família:** 24 casos, 1º lugar em 6 (25%), entre os 3 em 18 (75%).

Casos em que o dono ficou fora dos 3 primeiros (quem ficou em 1º):

| Agente | Caso | Tipo | 1º lugar | Entrada |
| :---- | :---- | :---- | :---- | :---- |
| zeuxis | 8 | cardápio | hefesto | Faz o cardápio da Marmiteca para imprimir e para o celular. |
| zeuxis | 10 | número | artemis | Coloca '+500 clientes atendidos'. |
| zeuxis | 12 | logo | murdock | Faz um logo novo para a Digital Owl. |
| zeuxis | 21 | mascote | morfeu | Põe a corujinha na foto da loja. |
| zeuxis | 22 | rolagem | morfeu | Quero um efeito de zoom entrando na loja. |
| zeuxis | 24 | rodada nova | leonidas | Dá para melhorar mais. |

> O roteador de palavras é uma aproximação: o Claude escolhe a skill pelo sentido da descrição, não por palavra. Serve para achar descrição que se sobrepõe e caso que nenhuma descrição cobre; a prova de verdade é o nível 3.
