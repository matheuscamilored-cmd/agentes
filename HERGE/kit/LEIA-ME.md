# HERGÉ · kit de vídeo flat (passo a passo)

Kit da casa, escrito para as rodadas do HERGÉ v1.0 (15/12/2026). Nada de fora instalado; as fontes Fredoka e
Nunito vêm com a licença OFL (`fontes/LICENCA-fontes.txt`). Cada script tem `--testar`.

## O que precisa

- Node 22 e Playwright com Chromium (na nuvem do Claude Code já vêm), ffmpeg.
- Python 3 com numpy e Pillow (o `capa.py` usa só o Pillow).
- Voz-guia: `apt-get install espeak-ng mbrola mbrola-br1 mbrola-br3 mbrola-br4` (uma vez).
- Narração grátis neural (HERGÉ v1.7): `pip install kokoro-onnx` e, das releases do kokoro-onnx no GitHub (`model-files-v1.0`),
  `kokoro-v1.0.int8.onnx` e `voices-v1.0.bin` numa pasta (`$KOKORO_DIR` ou `~/.cache/kokoro`). Na nuvem do Claude Code o
  edge-tts não conecta (proxy sem WebSocket) e o Hugging Face não baixa: use este.

## Conferir o kit

```
python3 HERGE/kit/conferir.py --testar
python3 HERGE/kit/som.py --testar
python3 HERGE/kit/voz.py --testar
python3 HERGE/kit/voz_kokoro.py --testar      # não precisa do modelo
node HERGE/kit/filmar.mjs --testar
```

## Um episódio, do zero ao MP4 (rode dentro da pasta do episódio)

```
K=<caminho>/HERGE/kit
# 0. comece dos modelos (ou de uma rodada parecida em HERGE/rodadas/)
cp <caminho>/HERGE/modelos/{biblia_modelo.json,personagem_modelo.json,roteiro_modelo.txt,montar_modelo.py} .
mv biblia_modelo.json biblia.json; mv personagem_modelo.json nina.json; mv roteiro_modelo.txt roteiro.txt

# 1. roteiro conferido antes da voz
python3 $K/conferir.py roteiro roteiro.txt --formato explicador
# episódio de série: declare # serie:, # votacao:, # voto_anterior:, # proximo: e # final: seguir no roteiro;
# o conferir cobra o cartão de seguir (pedido + motivo + prazo nas últimas falas; HERGÉ 8.15)

# 2. voz-guia (145 palavras por minuto): voz_guia.wav, falas.json, visemas.json
python3 $K/voz.py guia roteiro.txt

# 3. episódio (o montar.py usa o tempo das palavras) e a folha de modelo do elenco
python3 montar_modelo.py
node $K/filmar.mjs modelo episodio.json nina --saida modelo_nina.png     # fundo claro, rótulo coberto

# 4. animatic: 12 quadros numa imagem e as cores usadas contra a bíblia
node $K/filmar.mjs folha episodio.json --n 12 --saida folha.jpg
node $K/filmar.mjs cores episodio.json

# 5. som: eventos do vídeo, trilha da série, mixagem a -14 LUFS
node $K/filmar.mjs eventos episodio.json --saida eventos.json
python3 $K/som.py trilha --clima curioso --duracao <segundos> --saida trilha.wav
python3 $K/som.py mixar --eventos eventos.json --voz voz_guia.wav --trilha trilha.wav --duracao <segundos> --saida mix.wav

# 6. filmar e conferir tudo (grava conferencia.md e conferencia.json)
node $K/filmar.mjs filmar episodio.json --audio mix.wav --saida episodio.mp4
python3 $K/conferir.py tudo .
```

## Capa de série (HERGÉ v1.8, 8.21 e 8.22)

```
# capa inteira a partir de uma cena 1080x1920 sem legenda (quadro do vídeo ou cena montada só para a capa)
python3 $K/capa.py nova --cena cena.png --titulo "NÃO FALA SEU *NOME*" --ep 1 [--decisao 2] \
    --serie SKINWALKER --cor "#E11D48" [--cartao "Mãe|Se alguém perguntar seu nome, mente."] --saida skinwalker_ep1_capa_v1.jpg
# faixa da série numa capa que já tem título, episódio e decisão
python3 $K/capa.py faixa --entrada capa_v1.jpg --serie SKINWALKER --cor "#E11D48" --saida skinwalker_ep1_capa_v1.jpg
# cartão do mundo (mensagem, notificação, avaliação de app) numa capa pronta, longe do rosto
python3 $K/capa.py cartao --entrada skinwalker_ep1_capa_v1.jpg --quem "Mel" --msg "Tô presa no banheiro. Quem tá aí com vocês?" \
    --app "Grupo: Festa do Pijama" --x 70 --y 800 --w 520 --saida capa2.jpg
# capa do destaque (ícone para a página, iniciais da série na cor dela)
python3 $K/capa.py destaque --texto "SKINWALKER" --cor "#E11D48" --icone serie --saida skinwalker_destaque.jpg
python3 $K/capa.py teste
```

Título até 5 palavras (`*palavra*` em vermelho, `/` quebra a linha); todo texto entre as alturas 240 e 1680 (corte 3:4 da
grade). A capa sobe depois de postar: Reel › ⋯ › Editar › Editar capa › Adicionar do rolo da câmera.

## Gancho com contexto (HERGÉ v1.8, 8.22; `conferir.py` 1.7)

No topo do roteiro: `# contexto: sociedade: ...` (o normal que todo mundo já entende), `# contexto: criado: ...` (mundo
novo, dito numa fala curta antes da quebra) ou `# contexto: tela: ...` (o normal na imagem). E `# quebra: ...` na linha
logo antes da fala em que o padrão se quebra (no topo, quando é a 1ª fala). A quebra chega até 6 s.

Desde o `conferir.py` 1.8 (HERGÉ v1.10): a quebra vira com "mas" ("E se sua mãe estivesse no avião, a dez mil
quilômetros, mas te ligasse da garagem?"; em fala separada, "Mas hoje, ela piscou pra você."). "Entretanto" também passa;
"e", "porém", "todavia", "contudo", "no entanto" e "mais" no lugar de "mas" dão aviso.

## Voz final (só com o OK do Matheus e o custo exato)

```
python3 $K/voz.py boca voz_final.wav roteiro.txt      # novo falas.json e visemas.json a partir da voz de verdade
python3 montar_modelo.py                              # o episódio se ajusta ao tempo da voz
# repita os passos 5 e 6 com --voz voz_final.wav
```

## Render pelo MÉLIÈS (quando o vídeo entra num fluxo dele)

```
node $K/filmar.mjs exportar episodio.json --saida composicao.html
node <caminho>/MELIES/scripts/renderizar.mjs conferir composicao.html
node <caminho>/MELIES/scripts/renderizar.mjs renderizar composicao.html --audio mix.wav --saida video.mp4
```

O quadro do MÉLIÈS sai igual ao do `filmar.mjs` (0 pixels diferentes, medido em 15/12/2026).

## O formato do episódio (`episodio.json`)

- `biblia`, `personagens` (nome → arquivo do molde), `falas`, `visemas`: arquivos da pasta (nada de fora dela).
- `cenas`: `{nome: {fundo, camadas: [{prof, hud?, itens}]}}`. `prof` < 1 anda menos com a câmera (paralaxe);
  `hud: true` não anda.
- `planos`: `[{inicio, fim, cena, camera: [{t, zoom, x, y, giro, curva}], tremores: [[t, dur, força]], entrada:
  {tipo: corte|chicote|iris|mergulho|empurrar, dur, cor}, respirar, camadas}]`. **Toda chave de câmera repete x e
  y**: uma chave sem `x` segura o valor da chave seguinte (no modelo, isso deslocou o quadro 0 e quebrou o laço).
- Itens: `ret`, `circ`, `elipse`, `poli`, `arco`, `linha`, `caminho`, `texto`, `grupo`, `prefab`, `personagem`.
  Comuns a todos: `x`, `y`, `escala`, `giro`, `cor` (nome da paleta), `traco`, `de`, `ate`, `mov` (chaves),
  `entrada` ({t, efeito: pop|escala|subir|cair|deslizar-esquerda|deslizar-direita|desenhar|carimbo}), `saida`
  ({t, dur, efeito: encolher|sumir|subir}), `som` (nome do efeito ou `nenhum`), `flutuar`, `girar`, `pulsar`,
  `tremer`, `espelhar`.
- Personagem: `quem`, `vista` (-1 a 1), `poses` ([{t, pose, som}]), `expr` ([{t, e}]), `olhar` ([{t, x, y}]),
  `fala` e `mastigar` ([[de, ate]]: a boca segue os visemas só dentro de `fala`), `andar`, `pulos`, `sustos`,
  `cabecaMov`.
- Prefab `camadas` cresce para cima a partir da base: `n`, `passo`, `largura`, `perfil`, `cores`, `altura` ou
  `alturaMov` (0 a 1), `abrir` ou `abrirMov` (afasta as fatias).

## Garantias do código

- O quadro é desenhado pelo tempo t: o mesmo episódio dá o mesmo vídeo.
- A página do motor não acessa a rede (todo pedido é cortado) e recusa arquivo fora da pasta do episódio.
- Cor fora da paleta sai em magenta e entra nos avisos (`filmar.mjs cores`).
- O som sai a -14 LUFS com pico até -1 dBTP, no máximo 3 efeitos ao mesmo tempo, trilha que abaixa na voz.
- O `conferir.py` reprova o que as rodadas mostraram que derruba o vídeo (seção 8.11 do prompt).

## Mudou o kit?

Rode o `--testar` de cada script que mudou e mande ao Thomas quando mexer na segurança (rede, pasta do episódio).
Versão nova do kit vai com a versão nova do HERGÉ (nota de calibragem e ficha).

## Versão do Instagram para ganhar seguidores (HERGÉ v1.4, `seguir.py`, seção 8.17)

O vídeo pronto ganha, ao lado, uma versão com o selo PARTE 1 no 1º quadro e a fala de seguir antes da última fala
(o laço do fim continua). A fala de seguir entra primeiro com a voz grátis (8.7); a paga só com o vídeo aprovado, o OK
do Matheus e o custo exato (8.13).

```
python3 $K/seguir.py inserir --base PASTA --cta fala.mp3 --palavras palavras.json --texto "Me segue: na parte dois, ..." --saida PASTA_IG
cd PASTA_IG && FALAS_MONTAR=falas_montar.json python3 montar.py     # o montar.py lê falas_montar.json (sem a fala nova)
python3 $K/seguir.py plano --ep episodio.json --quem ana --proxima "tema da parte 2" [--y 560 --escala 2.0]
# depois os passos 5 e 6 (trilha com a duração nova, eventos, mixar, filmar, conferir)
```

No `montar.py`, leia as falas assim: `json.load(open(os.environ.get('FALAS_MONTAR', 'falas.json')))`.

## Mulher fofa e feminina no molde (HERGÉ v1.4)

`"feminina": true`, `"bochechas": "rosa.luz"`, `"labios": "rosa.sombra"`, `"brincos": "apoio2"` e `corpo.forma: "cintura"`;
cabeça ×1,14, olho +4 e mais baixo (altura 0,07), corpo ×0,86, pernas ×0,85, braços ×0,9. Grávida: `corpo.barriga`
até 1,5, de 3/4. Mão por unidade de escala sai do molde: ombro em x = largura × 0,47 e y = −pernas − corpo × 0,74;
braço = 0,55 + 0,5 do comprimento, nos ângulos da pose.

## Narração grátis, reflexo e folha por instantes (HERGÉ v1.7)

```
# narração grátis Kokoro (no lugar do passo 2): voz.wav, falas.json (tempo de cada palavra) e visemas.json
KOKORO_DIR=<pasta do modelo> python3 $K/voz_kokoro.py roteiro.txt --vel pm_alex=0.88,pf_dora=0.86
# no roteiro: "# vozes: narrador=pm_alex, vó=pf_dora" e as falas "Vó: ..." (uma voz por personagem)

# folha com os instantes que importam (cada revelação), em vez de 12 iguais
node $K/filmar.mjs folha episodio.json --tempos 0,3.7,12.5,51.5 --saida folha.jpg

# mixagem SEM trilha (regra do Matheus de 16/12/2026); --trilha só no canal em que ele pediu
python3 $K/som.py mixar --eventos eventos.json --voz voz.wav --duracao <segundos> --saida mix.wav
```

Propriedades novas do `flat.js`:
- `opacidade` (0 a 1) em qualquer item e `opacidadeMov` ([{t, v}]) para acender ou apagar devagar; multiplica a do grupo de fora.
- Grupo com `recorte`: `{"tipo": "ret", "x", "y", "l", "a"}`, `{"tipo": "circ", "x", "y", "r"}`, `{"tipo": "elipse", "x", "y", "rx", "ry"}`
  ou `{"tipo": "caminho", "d"}`; o que está dentro do grupo não vaza (vidro de TV, janela, espelho, tela de celular).
- Molde do personagem com `oculos`: `{"cor", "lente", "opacidade", "raio", "largura", "forma"}`.
- Personagem com `reflexoOculos`: lista de itens desenhados dentro de cada lente, cortados nela (a lente mede 200 unidades
  de largura no desenho do reflexo).

Exemplo inteiro: `HERGE/rodadas/repara-no-fundo/ep01/` (TV, janela, espelho e óculos com reflexo; ritmo de suspense da 8.20).

**v1.11 (18/12/2026):** `estetica/` traz a estética do medo (papel 2D, noite que não é preta, pintura sombreada, retrato por relevo com luz de verdade); uso no `estetica/LEIA-ME.md` e teste em `python3 HERGE/kit/estetica/testar.py`. O `conferir.py` 1.9 reprova morreu, morte, matou, morto, suicídio na fala (HERGÉ 8.24).
