# Kit do MORFEU v1.0 (21/12/2026)

Um arquivo só, `morfeu.py` (Python 3 + ffmpeg/ffprobe + numpy + Pillow). **Não gera vídeo e não gasta crédito.**
Monta o prompt pela receita, soma o custo do plano, confere o clipe que voltou, guarda a lição e junta as tomadas.
Quem gera é a ferramenta (OpenArt MCP, Estúdio de Vídeo, Higgsfield MCP), sempre depois do OK do Matheus com UM número.

| Comando | Faz |
|---|---|
| `receitas [camera\|efeitos\|modelos\|emocoes]` | lista o que tem; avisa `[VELHO]` se os preços têm mais de 14 dias |
| `ver <id>` | mostra uma receita, um modelo, uma emoção ou um gênero inteiro |
| `sugerir --emocao tensao` / `--genero terror` | câmera, plano, ângulo e lente que combinam (e o que evitar) |
| `montar --sujeito "..." [--efeito ID] [--camera ID[,ID]] ...` | prompt na ordem da casa + parâmetros do formulário da OpenArt + custo + avisos e erros |
| `plano plano.json [--teto N]` | monta todas as tomadas e dá **UM número** de créditos; sai com erro se passa do teto ou do anúncio de 15 s |
| `conferir clip.mp4 [--duracao 5 --formato 9:16 --som --tomada-unica] --saida pasta` | conferência técnica (1º quadro preto, parado, congelado, corte que ninguém pediu, luz piscando, formato, som, duração) + folha de contato 3x3 em JPEG |
| `licao --modelo --receita --nota N --licao "causa -> efeito" --prova "..."` | grava no `caderno/LICOES.md` (nota de 6 a 30) |
| `licoes [--modelo ID] [--receita ID]` | lê o caderno filtrado (passo 0 do ciclo) |
| `juntar a.mp4 b.mp4 --saida final.mp4 [--formato 9:16] [--trilha som.wav]` | junta normalizando tamanho, 30 fps e som; a trilha entra a -14 LUFS e corta no fim do vídeo |
| `--testar` | 565 conferências sem rede e sem crédito (receitas, regras, preço, plano, conferidor com clipes sintéticos, juntar, caderno) |

Exemplos:

```
python3 kit/morfeu.py montar --efeito virar-pelucia --sujeito "the little girl in the photo" --rascunho
python3 kit/morfeu.py montar --sujeito "a matte black 3D-printed lamp on a walnut desk" --foto --tipo produto \
  --camera micro-aproximacao --modelo kling-v3 --plano detalhe --luz "soft warm key light, dark background"
python3 kit/morfeu.py montar --sujeito "a barista" --modelo byte-plus-seedance-2-mini --camera mao-livre \
  --blocos "0-4: the barista smiles at the camera | 4-8: close on the hands pouring milk art"
python3 kit/morfeu.py plano modelos/plano_modelo.json --teto 150
python3 kit/morfeu.py conferir tomada1.mp4 --duracao 5 --formato 9:16 --tomada-unica --saida conferencia/
```

O que o `montar` faz sozinho: trava de identidade quando há foto (pessoa, personagem, produto, cena), o sujeito
vira "the product"/"the person" depois da primeira vez, negativos viram frase curta no fim (nenhum modelo da OpenArt
pelo MCP tem campo de negativo), "single continuous take" quando é uma tomada, `enhancePrompt: false` onde o modelo
reescreve o prompt, direção de som quando o modelo tem som, fala entre aspas com ponto final, conta as palavras da cena
(fora a trava e a cauda; alvo 40 a 90, ou 120 a 280 com blocos).

O que ele recusa: três movimentos numa tomada; dois que não combinam sem `--tempos`; modo, duração, resolução ou
formato que o modelo não faz; quadro final em modelo que não aceita; fala em modelo sem boca; blocos em modelo de uma
tomada; anúncio acima de 15 s.

O conferidor pega o técnico. A nota de 30 (6 critérios de 1 a 5, no prompt do MORFEU) é de quem olha o clipe e a folha.
