# Scripts da EDNA (desde a v1.17, seção 10.9)

Python 3, sem instalar nada, da raiz do repositório `agentes`.

| Script | Para quê | Como rodar |
| :---- | :---- | :---- |
| `conferir_icone.py` | Confere ícones SVG pela régua da casa (grade 24, área viva 20, traço único, ponta redonda, currentColor, até 8 peças, sem `style=`) e o peso de cada um contra a família. Código 1 se houver erro. | `python3 EDNA/scripts/conferir_icone.py pasta [--traco 1.5] [--estilo linha/solido/misto] [--grade 16]` |
| `folha_icones.py` | Folha de prova em HTML: 16 a 48 px, claro e escuro, cor de destaque e a grade com as formas-guia, com o resultado do conferir em cada ícone. | `python3 EDNA/scripts/folha_icones.py pasta folha.html --titulo "Família X"` |
| `buscar_icone.py` | Busca a metáfora nas ~480 coleções abertas do Iconify (o índice do icones.js.org) com a licença; baixa com `LICENCAS.txt`. | `python3 EDNA/scripts/buscar_icone.py "copo de agua" --baixar pasta` (ou `--local pasta_iconify_json`) |

Exemplo: `EDNA/exemplos/familia-4-pilares/` (`linha/` e `selecionado/`).
