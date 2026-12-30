# Scripts do ZÊUXIS v1.1 (Python 3 e Node com Playwright; nenhum usa rede)

| Script | Para quê | Teste |
| :-- | :-- | :-- |
| `mola.py --preset padrao [--bezier] [--json]` · `--css` | Mola (rigidez, amortecimento, massa) vira curva CSS `linear()` e duração; `--css` dá o bloco `:root` com as 6 molas da casa e o reduced-motion; `--bezier` dá também a `cubic-bezier()` mais próxima (para o DESIGN.md, que não aceita `linear()` com pontos) | `--testar` (15) |
| `conferir_template.py pagina.html [--tipo site\|app\|post] [--final] [--autonomo] [--json]` | Regras T1 a T26 lendo o HTML: idioma, zoom, um h1, alt, `alert`, lorem, emoji (site: nunca; post: em toda linha, FLASH 13.14), reduced-motion, contraste dos pares de `<meta name="zeuxis:pares">`, famílias de letra, arquivo de fora, "cara de IA", marcadores, rótulo de campo, título e descrição, foco, peso de imagem, campo de 16 px, nome acessível, `noopener`, número sem fonte, depoimento sem `data-real`, visual genérico (rótulo pequeno espaçado, 01/02/03, palavra colorida; T25) e página ou peça sem imagem com profundidade (T26; o motivo de não ter vai em `<meta name="zeuxis:imagem">`) | `--testar` (49) |
| `provar_template.mjs pagina.html [--larguras 390,1440] [--rede] [--jpg] [--pacotes node_modules] [--saida pasta]` · `--post` | Abre no Chromium, rola a página toda e mede P1 a P12: rolagem de lado, erro de script, imagem quebrada, alvo de toque, contraste calculado (em cima de foto, medido nos pixels), letra miúda, campo de 16 px, loop com reduzir movimento, pedido de fora bloqueado, foto da tela, texto que nunca aparece (cena que toca sozinha ganha até 6 s), primeira tela sem imagem; `--post` exporta cada `.slide` em PNG 1080 x 1350 e reprova acima de 2 MB | `--testar` (24) |
| `lado_a_lado.mjs --ref a.jpg --ref b.jpg --nosso tela.png --saida folha.jpg` | A folha de comparação: duas referências (e a rodada anterior) em cima, o nosso embaixo, e as quatro perguntas. Não grava dentro de repositório, porque leva print de terceiros | `--testar` (5) |
| `profundidade.py mapa foto.png --modelo model.onnx` · `encaixe a.png b.png` · `ordem apagada.png acesa.png --primeiro X,Y` | Prepara a foto para a câmera andar dentro dela (`modelos/camera.js`): o mapa do que está perto, se duas fotos encaixam (até 2 px) e a ordem em que as luzes acendem | `--testar` (9) |
| `design_md.py montar --css arquivo --nome X [--mapa primary=--var,...]` · `conferir DESIGN.md [--final]` · `css DESIGN.md` | Monta o DESIGN.md (formato do Google Labs, alpha) a partir do CSS, confere D1 a D15 (formato, YAML, referências, contraste de pares e de componentes com a transparência misturada, seções, cores sem uso, curva de movimento aceita) e exporta as variáveis CSS | `--testar` (23) |
| `acervo.py novo\|listar\|buscar\|conferir` | O acervo de referências: uma ficha por site, template, biblioteca ou ferramenta, com a licença em palavras (livre, crédito, só ideia, pago, desconhecida) e a receita de fazer do nosso jeito; o `conferir` regera o `INDICE.md` | `--testar` (15) |

Total: **140 testes, todos passando em 30/12/2026.** O `provar_template.mjs` precisa do Playwright (no PC:
`npm i playwright` e `npx playwright install chromium`; neste ambiente: `NODE_PATH=/usr/local/lib/node_modules_global`).

O `profundidade.py` é o único que pede bibliotecas: `python3 -m venv /tmp/prof && /tmp/prof/bin/pip install numpy
opencv-python-headless onnxruntime`, fora do repositório. O modelo é o Depth Anything V2 **Small** (Apache-2.0, 99 MB, do
Hugging Face); o Base e o Large têm licença não comercial e não entram em trabalho da casa. A foto não sai do computador.

## Segunda opinião (ferramenta oficial, fora do repositório)

O lint oficial do DESIGN.md é o pacote npm `@google/design.md` (Apache-2.0, versão 0.5.0 em 30/12/2026). Não vem no
repositório e não roda daqui de dentro: instale numa pasta à parte, sem os scripts de instalação, e passe o arquivo:

```
mkdir -p /tmp/fora/designmd-cli && cd /tmp/fora/designmd-cli && npm i @google/design.md@0.5.0 --ignore-scripts
node node_modules/@google/design.md/dist/index.js lint caminho/do/DESIGN.md
```

O `design_md.py` já faz o que o lint oficial faz (e mistura a transparência no contraste, que o oficial não faz);
o oficial fica como conferência de que o arquivo passa nas ferramentas de fora (Stitch, v0) antes de entregar.
