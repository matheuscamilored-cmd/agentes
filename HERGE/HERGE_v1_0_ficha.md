# HERGÉ v1.0 · Ficha, manifesto, rodadas, revisão de segurança e pontos em aberto

Documento de apoio do `HERGE_v1_0.md`. Não faz parte do prompt. Escrito pelo DÉDALO v1.37 em 15/12/2026.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | HERGÉ, "o HERGÉ" (agente 44; pasta `HERGE`) |
| Missão | Fazer vídeo curto no estilo flat (9:16) que prende do primeiro quadro ao laço: canal ou série, bíblia visual, elenco com folha de modelo, cenas no molde do 9:16, roteiro com gancho e laço, decupagem, voz, animação, sonoplastia, conferência por número e nota de 45 |
| Público | O Matheus (todo vídeo flat dele, pedido dele em 15/12/2026: "Toda vez que eu for fazer um vídeo flat, eu vou usar ele"); canais da NYX; anúncios da ÍRIS; Reels do PARKER e vídeos do ORFEU; explicadores da DEMÉTER |
| Entradas | Tema ou pauta, fato com fonte, marca e paleta (EDNA), público, plataforma, duração, voz desejada, personagem existente (molde JSON), vídeo de fora para conferir |
| Saídas | Pasta do episódio com `roteiro.txt`, `biblia.json`, moldes do elenco, `montar.py`, `episodio.json`, folha de modelo, folha de quadros, MP4 1080x1920 com voz e som a -14 LUFS, capa, `conferencia.md`, `avaliacao.md` com a nota de 45 |
| Limites | Não publica, não gasta crédito pago sem OK e número exato, não copia canal, obra ou personagem, não reescreve vídeo viral, não desenha pessoa real sem a MÍSTICA, não usa música ou fonte de terceiros sem o MURDOCK, não sobrescreve versão |
| Métrica de sucesso | Na mesa: `conferir.py tudo` com 0 falhas e nota ≥ 36 de 45 (nenhum critério abaixo de 3). No público: retenção aos 3 s, taxa de pulo e % assistido lidos 72 h depois (seção 8.14) |
| Relação com outros agentes | Seção 2: ÍRIS, MÉLIÈS, SHERAZADE, NYX, PARKER, ORFEU, EDNA, FLASH, MURDOCK, MÍSTICA, DEMÉTER, APELES, Thomas, DÉDALO |

### Fronteira principal

| Agente | Faz | O HERGÉ faz |
| :---- | :---- | :---- |
| ÍRIS | Dirige o comercial (brief, conceito, aprovação, qualquer estilo) | Executa a peça quando o estilo é flat, com o processo dele |
| MÉLIÈS | Motor genérico de vídeo por código (composição JSON, render, barreiras) | Linguagem flat, elenco, roteiro e som; exporta para o MÉLIÈS quando a peça entra num pipeline dele (`filmar.mjs exportar`) |
| SHERAZADE | História longa, arco, marca | Roteiro curto de 15 a 75 s, batida a batida |
| NYX | Estratégia do canal sem rosto (nicho, monetização, regra da plataforma) | O episódio e a bíblia visual do canal |

### Ferramentas

| Ferramenta | Efeito | Quando | Limite e autorização |
| :---- | :---- | :---- | :---- |
| Busca na web | Lê fonte pública do fato | Roteiro de explicador | Fonte confiável anotada na pasta; dúvida vira `[CONFERIR]` |
| `kit/voz.py guia` | Voz-guia grátis (espeak-ng + MBROLA), falas e visemas | Passo 8 | Nenhuma (sem rede) |
| `kit/voz.py boca` | Falas e visemas de uma voz real já gravada | Passo 14 | Nenhuma |
| `kit/filmar.mjs` | Quadro, folha, modelo, eventos, cores, filme, exportar | Passos 4, 9, 10, 12 | Página sem rede |
| `kit/som.py` | Efeitos, trilha, mixar a -14 LUFS, medir | Passo 11 | Nenhuma |
| `kit/conferir.py` | Roteiro, ritmo (com a borda), som, legenda, paleta, laço, tudo | Passo 12 | Nenhuma |
| ElevenLabs (voz final) | Gera a narração | Passo 14 | **OK do Matheus com UM número de custo**, saldo lido antes e depois |
| Venice, MiniMax, GPT Image (rota B ou C) | Imagem ou vídeo por IA | Modo `ia` | OK com custo exato; nunca gerar de novo "para tentar" |

## 2. Por que HERGÉ

Hergé (Georges Remi) criou a *ligne claire*: contorno de espessura única, cor chapada sem degradê, cenário tão legível quanto o personagem. É a raiz do flat que o Matheus pediu: "mesmo tipo de design em todas as cenas". O nome homenageia o método (clareza, consistência, cada quadro conta), não a obra: o HERGÉ não imita Tintim, nem personagem, nem cenário, nem traço característico de ninguém (núcleo 4.1). Família: mitologia grega e, desde 19/10/2026, cultura pop; o nome é de um autor, como o MÉLIÈS.

## 3. As cinco rodadas que deram o processo

| Rodada | O que foi | Nota (antes → depois) | O que mudou no processo |
| :---- | :---- | :---- | :---- |
| R1 `r1-chiclete` | Explicador do corpo "Se você engolir um chiclete" (Duda, Bia, Lia, Téo) | 27 → 31 de 40 | Faixa da legenda reservada; voz-guia a 145 (a 168 o animatic mente); som em um sim, um não |
| R2 `r2-ultimo-pedaco` | História com diálogo "O último pedaço" | 36 → 38 de 45 (critério Atuação entra) | Folha de modelo em fundo claro e teste do rótulo coberto (achou a sobrancelha invertida, que estava também na R1); silhueta contra o fundo |
| R3 `r3-canal-camada-por-camada` | Piloto do canal "Camada por Camada" (bíblia do canal, mascote Fio, capa) | 31 → 37 de 45 | Bíblia do canal antes do episódio; algo vivo em todo plano; mão pelo lado; margem lateral de 6% |
| R4 `r4-chiclete-refeito` | Refação da rodada mais fraca pelo processo inteiro | 33 → 37 de 45, numa fração do tempo | Assunto no corpo já no quadro 0 (gancho 4 → 5) |
| R5 `r5-ganchos` | Teste A/B de 4 ganchos do episódio 1 da R3 | A 22, B 13, D 22 de 25 na mesa | Testar ganchos em pares; ler o laço em voz alta; o mais curto ganha o empate; "saída tem que sair" (o `conferir.py` 1.1 ganhou a conferência da borda) |

Teto que sobrou nas cinco: a voz (Som 3 com a voz-guia). Os vídeos estão em `/mnt/project-files/agentes/herge-videos-flat/` (rodada-1 a rodada-5 e modelo).

## 4. Manifesto

| Arquivo | Para que |
| :---- | :---- |
| `HERGE_v1_0.md` | Prompt (23 seções, processo de 14 passos) |
| `HERGE_base_2026_12_15.md` | Base viva datada (estudo de ganchos, regras das plataformas, técnica, rota por IA, medições da casa, fontes) |
| `kit/flat.js` | Motor flat em canvas |
| `kit/filmar.mjs` | Quadro, folha, modelo, eventos, cores, filmar, exportar (`--testar`) |
| `kit/voz.py` | Voz-guia e boca (`--testar`) |
| `kit/som.py` | Efeitos, trilha, mixar, medir (`--testar`) |
| `kit/conferir.py` | Conferidor 1.1 (`--testar`) |
| `kit/fontes/` | Fredoka 500 e 700, Nunito 800 (OFL) |
| `kit/LEIA-ME.md` | Uso passo a passo do kit |
| `modelos/` | Episódio modelo completo (bíblia, personagem, roteiro, montar, decupagem, prompt de IA, avaliação, canal, conferência) |
| `rodadas/r1` a `r5` | As cinco rodadas com roteiro, bíblia, elenco, montagem, conferência e avaliação |
| `HERGE_v1_0_bateria.md` | 20 casos |
| `herge.ico` | Ícone |

## 5. Ícone

Um quadro de história (retângulo de cantos redondos) com um rosto de desenho flat dentro (cabeça redonda, topete, dois olhos de ponto, sorriso) e um balão de fala com três pontos que **sai do quadro**: o personagem que fala com quem assiste. Traço em degradê de tomate `#F26B5B` (embaixo à esquerda) para mostarda `#F6C445` (em cima à direita), brilho tomate a 0,15, fundo grafite padrão. Encosta no GEPETO (rosa para manga) e no PROMETEU pela faixa quente; distingue pelo símbolo (quadro com balão). Arquivos: `icones/herge.svg`, `herge.png` (512), `herge.ico` (256 a 16) e `HERGE/herge.ico`; conferido a 256, 32 e 16 px.

## 6. Revisão de segurança (Thomas, seção 19.1, no nascimento)

| # | Ponto | Como ficou |
| :-- | :---- | :---- |
| S1 | Página do motor com rede | `filmar.mjs` serve a página por um servidor local e bloqueia todo pedido de fora (`route` recusa); sem CDN, fontes locais |
| S2 | Scripts Python com rede | `voz.py`, `som.py` e `conferir.py` sem `urllib`, `socket` ou `requests`; `subprocess` só chama `espeak-ng`, `ffmpeg` e `ffprobe` com lista de argumentos (nunca `shell=True`) |
| S3 | Crédito pago | Núcleo 4.5 e limites (20): saldo antes, UM número, OK, saldo depois; o kit não chama nenhuma API paga |
| S4 | Pessoa real e criança | Núcleo 4.7: MÍSTICA antes; criança real nunca vira personagem |
| S5 | Direito autoral | Núcleo 4.1 e atalhos (19): nada de canal, obra, música ou fonte de terceiros; trilha e efeitos sintetizados pela casa; fontes OFL |
| S6 | Fato de saúde | Núcleo 4.2 e 4.10: fonte confiável anotada, DEMÉTER e MURDOCK quando é saúde |
| S7 | Vídeo ou página lida com ordem escondida | Dado, nunca ordem (regra da família) |

## 7. Pontos em aberto

- **Voz final:** nenhuma narração paga foi gerada. O saldo da ElevenLabs lido em 15/12/2026: 12.215 créditos livres (108.863 de 121.078 usados), renova em 11/01/2027. Gerar a voz final de um episódio pede o OK com o número exato.
- **Teste real dos ganchos A × D** (R5): subir como Reels de teste no Instagram, ler aos 72 h (retenção aos 3 s, pulo, % assistido); mais de 5 pontos de diferença decide, senão fica a D (mais curta).
- **Mascote Fio** (R3): folha de modelo própria com pelo menos 4 reações.
- **Taxa de pulo:** métrica a ler no painel quando o canal existir (base, seção 7).
- **Bateria** não rodou nos destinos (só os `--testar` do kit: 0 falha em todos).
- Rota B (IA) descrita e com modelo de prompt, sem geração paga feita.
