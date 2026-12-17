# VÍDEO EP. 1 "A CHAMADA" v1.1 · Repara no Fundo

HERGÉ v1.7 · 17/12/2026 · refeito depois da sua reprovação da v1.0

**Vídeo:** `ep01/video_v1_1/ep01_a_chamada_v1_1.mp4` (2 min 3 s, 9:16, 36 cenas, narração grátis Kokoro, sem trilha de fundo).
A v1.0 continua em `ep01/video/` para comparar.

## 0. O que você disse e o que mudou

| Você disse | O que mudou |
| :---- | :---- |
| "ta muito confuso", "explica um pouco mais sobre o universo" | Os primeiros 25 s explicam o mundo: a mensagem da mãe na tela ("plantão até as 6h, cuida da Nina"), a ligação das onze e a vó dizendo as duas regras, com o cartão de cada uma. |
| "o video ta muito atropelado" | Cenas de 3 a 4 s (eram 2,5 s), câmera lenta e suave cobrindo a cena inteira (antes ela corria até a ação em 0,35 s), voz um pouco mais lenta (narrador 0,88 e vó 0,86; eram 0,92 e 0,88). |
| "as coisas acontecem muito rapido, sem criar suspense algum", "sem teatralidade, sem truque de palco" | Cada aparição tem três passos: a câmera chega devagar no vidro em silêncio, a coisa surge devagar **antes** de o narrador falar (você acha sozinho; o narrador só pergunta "Você viu?") e só depois vem a confirmação. Um **falso susto** (a gargalhada da Nina estoura no silêncio) antes da coisa de verdade. Um plano de **ironia** ("A Nina não vê nada."). |
| "pode ter uns 2 min (...) o que n pode é ele ficar arrastado ou atropelado", "sem suspense ou com suspense demais que não acontece nada" | 123 s. Toda pausa da narração vem antes de uma revelação e tem algo mexendo na tela (câmera chegando, coisa surgindo, mão descendo, luz piscando no corredor). |

## 1. A história, em 10 passos

1. **Gancho (0 a 5 s):** os óculos da vó; você conta junto (1, 2... 3) e só então o narrador diz "Três".
2. **O universo (5 a 27 s):** você e a Nina na sala; a mãe no plantão; a vó liga às onze; as regras: o que aparece no vidro e não na sala já entrou (tira a Nina de perto); vidro que vê vidro vira porta. A câmera escorrega até o espelho atrás da vó (plantado).
3. **O chinelo (27 a 45 s):** a TV apagada, a câmera chegando devagar; o chinelo surge no reflexo; o tapete de verdade, vazio; volta à TV: sumiu; está no vidro da janela, de frente para a TV.
4. **Falso susto (45 s):** silêncio e a gargalhada da Nina estoura. "É só a Nina."
5. **A coisa (48 a 58 s):** a Nina na frente da TV; no silêncio, a coisa sobe atrás dela no reflexo; "Você viu?"; a Nina de verdade rindo, sem ver nada.
6. **O falso alívio (58 a 72 s):** a vó pede para ver a Nina; você vira devagar; a TV entra no fundo da chamada e o sofá do reflexo está vazio. "Você solta o ar."
7. **Virada (72 a 85 s, 59%):** a vó para de sorrir; no espelho atrás dela, a coisa; o diagrama "sua TV → tela da vó → espelho": vidro viu vidro, você mandou ele pra vó.
8. **Custo (85 a 104 s):** ela não sabe; olha o corredor (nada, a luz pisca); volta; no espelho ele está mais perto e a mão desce no ombro dela. "Que friagem." Na sua janela, duas mãos.
9. **Dilema (104 a 117 s):** desligar fecha a porta e a Nina fica segura, mas a vó fica sozinha; ficar guia a vó, mas a porta fica aberta do lado da Nina. 1 DESLIGA · 2 FICA.
10. **Fim (117 a 123 s):** EP. 2 às seis da tarde, seguir para ver quem você salvou; volta aos óculos do começo (laço).

O roteiro inteiro está em `ep01/video_v1_1/roteiro.txt`. A verdade reservada, as duas aberturas do EP. 2 e o voto continuam os do `ROTEIRO_EP01_A_CHAMADA_v1_0.md`.

## 2. Conferência

`conferir.py` 1.6: **0 falha, 1 aviso**, 37 ok. O aviso: aos 38 s ficam 2,8 s sem mudança grande na tela ("Você volta pra TV. O chinelo sumiu."), um olhar de propósito para o reflexo vazio. Som a -14 LUFS, pico -3,5 dBTP, sem trilha.

O `conferir.py` também tinha dado 0 falha na v1.0 que você reprovou: ele mede ritmo de imagem, não mede suspense. Por isso a folha de quadros agora é tirada em cada revelação (`folha.jpg`), e as regras do ritmo de suspense entraram no HERGÉ v1.7 (seção 8.20).

## 3. Como refazer

```
K=<repo agentes>/HERGE/kit
KOKORO_DIR=<pasta do modelo> python3 $K/voz_kokoro.py roteiro.txt --vel pm_alex=0.88,pf_dora=0.86
python3 montar.py
node $K/filmar.mjs eventos episodio.json --saida eventos.json
python3 $K/som.py mixar --eventos eventos.json --voz voz.wav --duracao 123.18 --saida mix.wav
node $K/filmar.mjs filmar episodio.json --audio mix.wav --saida ep01_a_chamada_v1_1.mp4
python3 $K/conferir.py tudo .
```

## 4. Para decidir

1. Se este ritmo e esse suspense servem (é a sua opinião que vale, não o 0 falha).
2. Se a voz Kokoro serve (eu não consigo ouvir áudio).
3. Nome e @ da página (sugestão: Repara no Fundo) e o dia do EP. 2 (o fim diz "às seis da tarde", sem dia).
