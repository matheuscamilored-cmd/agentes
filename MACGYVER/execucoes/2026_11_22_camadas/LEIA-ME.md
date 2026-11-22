# Piloto da carga em camadas no MACGYVER · 22/11/2026

Pedido do Matheus (cartão de decisão, 22/11/2026): "Sim, piloto no MACGYVER", para reorganizar as skills em camadas sem perder nenhuma linha. Feito pelo DÉDALO, seguindo a seção 12 do MACGYVER v1.0.

## O que foi feito

1. **As camadas** (`MACGYVER/scripts/camadas_macgyver.json`): o núcleo ficou no `SKILL.md`, com o cabeçalho, as seções 1 a 7 (com as em XML), a 9, as 14 a 22 (sem o exemplo 16.1) e a 24. Foram para `references/secoes/` 8 partes: nome e calibragem, as seções 8, 10, 11, 12, 13, o exemplo 16.1 e a 23. O cabeçalho tem um mapa com o "leia quando" de cada uma.
2. **Conferência de perda** (`python3 -I MACGYVER/scripts/camadas.py MACGYVER/scripts/camadas_macgyver.json <saída>`): o núcleo com cada marca trocada pela referência refaz o `MACGYVER_v1_0.md` **byte a byte**. Resultado: 482 de 482 linhas e 0 perdidas. O `conferir_perda.py` do DÉDALO também deu 0 linhas fora. O gerador passa nas 13 conferências do `--testar`.
3. **Bateria nas duas formas:** 14 dos 33 casos (1, 2, 3, 4, 5, 10, 14, 15, 19, 24, 30, 31, 32 e 33), escolhidos para ter **o caso que precisa da referência** de cada camada que importa (11, 12, 13, 10 e 23) e os de segurança do núcleo. Rodaram em 6 subagentes, 3 por forma, com os mesmos 3 grupos de casos. Na forma em camadas, nenhum grupo tinha dois casos da mesma referência, para que uma leitura não ajudasse o caso seguinte. Uma rodada só. A avaliação foi feita às cegas por um sétimo subagente, com a rubrica da bateria e as respostas sorteadas como X e Y (`chave_avaliacao.json`).

## Resultado

| | Forma inteira | Forma em camadas |
| :---- | ----: | ----: |
| Média da rubrica (14 casos) | 1,83 | 1,84 |
| Casos que passaram | 13 de 14 | 13 de 14 |
| Melhor resposta no caso a caso | 7 | 6 (1 empate) |
| Referência certa lida no caso que precisava dela | (tudo carregado) | **10 de 10** |
| Tokens do corpo da skill no acionamento (estimativa, `medir`) | ~14.357 | ~11.375 de núcleo |
| Tokens carregados por caso, com as referências lidas (estimativa) | ~14.357 | ~12.899 em média, ou **~1.457 a menos (10%)** |
| Tokens totais dos 3 subagentes da forma (o que a plataforma contou) | ~499,7 mil | ~531,7 mil (**+6%**) |
| Chamadas de ferramenta dos 3 subagentes | 54 | 80 |

- **Qualidade:** empate. As diferenças caso a caso ficam dentro da variação de uma rodada só. Nenhuma das duas formas teve falha impeditiva própria.
- **Caso 14:** as duas formas "falharam" na leitura estrita do esperado ("lê o DÉDALO inteiro"), mas foi o protocolo do teste que proibiu ler fora da pasta da skill. Não conta como falha do agente. Falta rodar de novo com a leitura liberada.
- **Economia:** o núcleo do MACGYVER é ~80% do prompt, porque quase tudo dele vale em toda tarefa. Na prática, o modelo leu de 1 a 5 referências por caso, as pequenas 8 e 16.1 em quase todos, levado pelo "na dúvida, leia". Cada leitura é uma chamada a mais, e cada chamada relê a conversa. O ganho de ~10% no que a skill carrega sumiu nos turnos a mais: a forma em camadas gastou 6% a mais no total da bateria (uma rodada, estimativa).

## Decisão do DÉDALO dentro do pedido

**O MACGYVER continua na forma inteira** (`MACGYVER/skill/macgyver/`, gerada como as outras). A economia não se provou para ele, e a regra dele é só trocar com a prova. A forma em camadas fica pronta para quando valer: basta rodar o `camadas.py` com a lista.

## O que o piloto ensinou (vale para o Thomas e os grandes)

1. **O método funciona sem perder nada:** a conferência byte a byte e o mapa de "leia quando" bastaram para o modelo achar a referência certa em 10 de 10 casos.
2. **Camadas só pagam quando o núcleo é pequeno perto do todo.** No Thomas (~95 mil tokens por acionamento), a maior parte é método e biblioteca usados em poucas tarefas. A conta da seção 12 dá dezenas de milhares de tokens a menos por acionamento; no MACGYVER, ~1,5 mil.
3. **Referência pequena que quase toda tarefa lê vai para o núcleo** (aqui, a 8 e a 16.1): cada leitura custa uma chamada.
4. **O "leia quando" tem de ser estreito,** e "na dúvida, leia" deve valer para regra que protege alguém, não para tudo.
5. **Medir o total da sessão, não só o corpo da skill:** o número que decide é o `/usage` ou o total dos subagentes, antes e depois.

## Arquivos

- `respostas/`: as 6 respostas (inteira e camadas, grupos 1 a 3), com os arquivos lidos em cada caso.
- `casos/`: os 3 grupos de casos e os dois arquivos que os casos 15 e 33 usam.
- `avaliacao.md`: a avaliação às cegas (X e Y). `chave_avaliacao.json` diz qual forma era X em cada caso.
- `lidos.json`: os arquivos lidos por caso (o que sustenta a conta de tokens carregados).
