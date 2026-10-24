# Scripts do DÉDALO

Ferramentas da rodada de revisão da família (DÉDALO v1.15, seção 15.2). Rodam com Python 3, sem instalar nada, da raiz do repositório `agentes`.

| Script | Para quê | Como rodar |
| :---- | :---- | :---- |
| `reciprocidade.py` | Acha fronteira escrita de um lado só: "A cita B na seção 2, mas B não cita A". Rodar antes de fechar a rodada, até dar 0 lacunas. | `python3 DEDALO/scripts/reciprocidade.py` |
| `conferir_perda.py` | Lista as linhas não vazias da versão antiga que não estão inteiras na nova (prompt, base e bateria). Cada linha listada vai para a ficha como reescrita de propósito, com o motivo. | `python3 DEDALO/scripts/conferir_perda.py LUDO/LUDO_v1_6.md LUDO/LUDO_v1_7.md` |

Agente novo na família: acrescente a pasta e o nome em `NOMES`, no `reciprocidade.py`.

Criados em 2026-10-24, na rodada de pendências (registro em `DEDALO/revisao_2026-10-24/`).
