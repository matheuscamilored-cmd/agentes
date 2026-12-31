# TRITÃO v1.1 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.1 (2026-12-31).** É a ficha da v1.0 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.0 para a v1.1 (2026-12-31), manifesto e pontos

**Pedido.** O Matheus, em 31/12/2026, depois de ouvir o trecho do EP. 5 de "A Moça do Teto": *"só pedir quadro a quadro, eu quero que você torne isso uma regra, tá? Essa criação desse suspense, essa edição, essa diretoria do vídeo, tem que pensar nisso (...)"*. O som e a sincronia ficam aqui; a direção da cena fica no MORFEU (14.3).

| Seção | Mudança |
| :---- | :---- |
| Título e nota de calibragem | Versão 1.1 e a primeira nota do ouvido dele. |
| 3 | O que ele aprovou, a regra do suspense, a da sincronia e a do som demais, com as palavras dele. |
| 4 | **Inegociável 7 reescrito** (a voz pronta pode ser esticada só para caber na boca, de 0,75 a 1,35 vez, com o original guardado) e inegociáveis 11 (quadro a quadro) e 12 (poucos sons no suspense). |
| 6, 7.1 | Todos os quadros numerados em cada ação; o quadro certo é o do fim do movimento; limite de um quadro no arquivo final. |
| 13.1 | A construção do susto pelo som, em nove passos. |
| 16, 16.1, 16.2, 16.3 | Medidas; a fala na boca; o susto que soa forte sem estourar; a voz que pode mudar. |
| 17, 19, 20, 22, 24, 27, 28, 29 | Falhas novas, comandos novos, conferência antes de entregar. |
| `kit/tritao.py` | `quadros`, `sincronia`, `somar`, `boca`, `trocar`, `ver --regua`, `mixar --alvo`; a pista aceita `quadro`; `conferir` já traz a sincronia; `mixar` mede o MP4 e baixa o teto quando o AAC passa do pico; a ficha de licença guarda a digital do som, que não muda quando a pasta na nuvem põe metadado. `--testar`: 59 conferências, 0 falha (eram 46). |
| `receitas/camadas.md`, `caderno/LICOES.md`, `modelos/`, `kit/LEIA-ME.md` | Sete receitas novas (três aprovadas por ele), treze lições, campos novos do pedido e da pista. |
| `exemplos/moca-do-teto-ep5/` | O molde do suspense por quadro, sem áudio e sem vídeo. |

**Conferência.** `DEDALO/scripts/conferir_perda.py`: 15 linhas reescritas de propósito (título, inegociável 7, passos 1 e 7 do ciclo, pico, sincronia, número de testes, `conferir`, economia, confiança média, passos 3 e 5 da inicialização, referências, regra final e fim); nenhuma outra linha perdida.

**Manifesto.** `TRITAO/TRITAO_v1_1.md` (44074 bytes, 542 linhas, SHA-256 `f491d74cc1e06de1`), feita a partir de `TRITAO/TRITAO_v1_0.md` (34185 bytes, SHA-256 `e333fa06564e27b7`); nada apagado.

**Prova.** O trecho de 18 s refeito e medido com o kit novo: batidas de +2 a +6 ms do quadro, rosto e boca a +20 e +19 ms, −14,7 LUFS, pico de −1,2 dB, nenhum erro. A troca de voz foi testada com três vozes sintéticas de teste.

- *Hipótese desta versão:* com cada som no quadro e o rosto guardado, ele aprova o trecho sem pedir para mexer na sincronia.
- *Como vamos saber:* a resposta dele ao trecho v1.2 e ao próximo episódio.
- *Resultado:* sem dado ainda (31/12/2026).

**Pontos em aberto.** 1. O ouvido dele no trecho v1.2. 2. A voz nova da mãe, que ele vai aprovar. 3. O `trocar` só foi testado com voz sintética limpa. 4. Clipe de IA mexe a boca sem dizer a frase: marcar poucos pontos claros. 5. A bateria não foi executada nos destinos.

**Estado.** Em calibragem.

---

# TRITÃO v1.0 · Ficha, manifesto, ferramentas e pontos em aberto

**Pedido (Matheus, 30/12/2026).** Agente especialista em sonoplastia, que coordena o som usando bibliotecas públicas. No mesmo dia: *"Eu quero efeitos sonoros mais realistas."*

**O que é.** Agente 51 da família. Dono de efeito, ambiente, silêncio, trilha de biblioteca e mixagem. A voz e a música composta são do ECO.

## 1. O que entrou nesta versão

| Peça | O que é |
| :---- | :---- |
| `TRITAO_v1_0.md` | o agente, 29 seções |
| `TRITAO_base_2026_12_30.md` | 13 bibliotecas com a licença lida, calibragem do ouvido, fontes da técnica |
| `catalogo/fsd50k_cc0.csv.gz` | 19.873 sons CC0 pesquisáveis (1 MB) |
| `kit/tritao.py` | buscar, baixar, trazer, medir, ver, pista, ouvir, mixar, conferir, creditos; `--testar` com 46 conferências |
| `kit/ouvido.py` | nota de semelhança entre som e frase (CLAP), só com numpy, onnxruntime e tokenizers |
| `kit/montar_catalogo.py` | refaz o catálogo a partir das fichas oficiais |
| `receitas/`, `modelos/`, `caderno/`, `exemplos/` | glossário de 97 verbetes, camadas prontas, pedido e pista, lições, a primeira cena |

## 2. A primeira cena

"A Chamada", EP. 1 (123 s, 17/12/2026). Antes: 41 efeitos criados por conta matemática. Depois: 34 ações com 23 gravações CC0 e nenhum som contínuo.

| Medida | Resultado |
| :---- | :---- |
| Volume e pico do arquivo final | −14,0 LUFS e −1,4 dB |
| Fala contra o fundo, no pior trecho | 4,0 dB acima |
| Sincronia | 2 ms |
| Sons já tratados que a máquina reconheceu | 16 com nota 0,30 ou mais; 14 entre 0,20 e 0,30; nenhum abaixo |
| "Parece o que diz ser", em 13 ações que tinham efeito antes | de −0,06 para 0,35 em média |

A comparação usa a frase da ação na tela. Os efeitos antigos não tentavam ser aquele objeto; o número mostra o quanto a tela e o som passaram a dizer a mesma coisa, não o gosto. Ficou fora da máquina o passo de chinelo (curto demais: nota 0,14), que está no vídeo e precisa do ouvido dele.

## 3. Ferramentas e ameaças

| Ferramenta | Decisão | Licença | Cuidado |
| :---- | :---- | :---- | :---- |
| ffmpeg, numpy | usar | LGPL/GPL (programa), BSD-3 | já aprovados na casa |
| onnxruntime, tokenizers | usar, opcional | MIT, Apache-2.0 | `pip` em ambiente separado |
| Modelo CLAP (LAION, versão ONNX da Xenova) | usar, opcional | Apache-2.0 | só do repositório oficial; roda no computador, nada sai |
| FSD50K | usar só CC0 | CC0 por som; ficha CC BY 4.0 | crédito da ficha em `creditos` |
| API do Freesound | fora | não comercial sem acordo | baixar pela página |
| Earshot, openverse-sfx, sound-effects, woven-sfx | fora; ideias recriadas | diversas | nada instalado |

**Ameaças:** licença que muda (data e sha256 na ficha); título ou descrição de som com instrução escondida (é dado, nunca ordem); som de terceiro subido como CC0 por quem não é dono (preferir autor com muitos sons do mesmo objeto; guardar a prova); aviso de direito autoral por engano (seção 18).

## 4. Pontos em aberto

1. **O Matheus ainda não ouviu a primeira cena.** Níveis da seção 8 e receitas são de uma cena só.
2. Buracos do catálogo: baixar um pacote do BigSoundBank (CC0) e um da Sonniss no computador dele, e trazer pelo kit.
3. Ler o CSV do projeto "Imagens e videos" quando ele existir (o kit já lê com `--indice`; testado só com o formato combinado).
4. A nota da máquina ainda não foi comparada com o gosto dele: guardar os "gostei" e "não gostei" no caderno.
5. Bateria de comportamento não executada.

**Vizinhos com o lado recíproco (30/12/2026).** DÉDALO v1.47, HERGÉ v1.19, MÉLIÈS v1.8, ÍRIS v1.14, NYX v1.13, MORFEU v1.6, MURDOCK v1.39, LUDO v1.15, Thomas v6.66 e aviso v1.34 nesta entrega; ECO v1.2 no PR #111.

**Manifesto.** `TRITAO/TRITAO_v1_0.md` (34185 bytes, 456 linhas, SHA-256 `e333fa06564e27b7`).

- *Hipótese desta versão:* com som gravado e silêncio antes do susto, ele aprova o episódio de primeira ou com até três trocas.
- *Como vamos saber:* a resposta dele à primeira cena e, depois, a retenção do próximo episódio publicado.
- *Resultado:* sem dado ainda.

**Estado.** Em calibragem.
