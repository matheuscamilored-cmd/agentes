# LifeFit v0.19.0 conferido contra o LUDO v1.0

Conferência feita pelo DÉDALO em 2026-10-18, só leitura, no repositório `matheuscamilored-cmd/lifefit`, commit `18f795e` ("v0.19.0: app mais visual com a nossa personagem"). Nada foi alterado no repositório.

**Arquivos lidos:** `src/lib/reward-sound.ts`, `src/lib/confetti.ts`, `src/lib/gamification.ts`, `src/components/exercise-stage.tsx`, `supabase/migrations/20261006000500_gamification_community.sql` e as telas de evolução, conquistas, ranking e entrada na comunidade.

**O que não estava lá:** o "relatório de gratificação" citado nos comentários do código não está no repositório. Os valores abaixo são **medidos no código**; nenhum foi ouvido ou visto rodando.

**Versão da calibração:** sons e confete continuam os da v0.17.1 (comentário no topo dos dois arquivos). A v0.19.0 não mexeu neles, então o exemplo B4.2 da base do LUDO vale para a versão atual.

---

## 1. Valores dos níveis (fecha o JSON dos níveis 2 a 5)

| Nível | Notas | Espaço entre notas | Última nota | Camadas extras | Confete | Vibração (pulso · pausa) | Texto |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Série | uma nota da escada: mi5, sol5, lá5, dó6, ré6, mi6, sol6 (para no sol6 da 7ª série em diante), 160 ms | n/a | n/a | nenhuma | nenhum (a bolinha da série pulsa) | 12 | nenhum |
| 1 | dó5, sol5 | 70 ms | 560 ms | nenhuma | 10, do botão, abertura 65°, força 9 | 18 · 52 · 18 | Boa! |
| 2 | dó5, mi5, sol5 | 65 ms | 620 ms | nenhuma | 18, do botão, 80°, força 10 | 18 · 47, três pulsos | Isso aí! |
| 3 | dó5, mi5, sol5, dó6 | 65 ms | 680 ms | grave dó4 (seno, 200 ms) | 28, do botão, 95°, força 11 | 20 · 40 três vezes, depois 30 | Mandou bem! |
| 4 | mi5, sol5, dó6, mi6 | 60 ms | 740 ms | grave e brilho em sol6 (triângulo, 300 ms, 240 ms após o início) | 40 em três origens: 12 do botão (90°, força 13) em 0 ms, 14 do canto esquerdo (45°, força 15) em 60 ms, 14 do canto direito em 160 ms | 22 · 33 três vezes, depois 40 | Que ritmo! |
| 5 | dó5, mi5, sol5, dó6, mi6 | 50 ms | 800 ms | grave, brilho em sol6 e acorde dó5-mi5-sol5 de 550 ms | 57 nas mesmas três origens (17, 20, 20), força 14 no botão e 16 nos cantos | 25 · 25 quatro vezes, depois 50 | Imparável! |

Nos níveis 1 a 5, as notas que não são a última duram 220 ms; o volume sobe de 0,118 a 0,150 (0,11 + 0,008 × nível) e o eco de 0,10 a 0,25. "Faltam 2!" e "Falta só um!" trocam o texto quando faltam dois ou um exercício, em qualquer nível.

**Grande final (medido):** antecipação com sol4, dó5, mi5, sol5 e dó6 a cada 100 ms (0 a 0,5 s, 450 ms cada); explosão aos 0,75 s com acorde de dó4 a sol5 (1,6 s), grave e sinos em dó6, mi6 e sol6; confete de 60 partículas de cada canto aos 0,75 s e 40 do alto aos 1,0 s (160 no total); vibração na explosão com três pulsos (40, 40 e 80 ms) separados por 60 ms; tiques em mi6 aos 1,9, 2,05 e 2,2 s, com 10 ms de vibração cada; resolução em sol5 (2,8 s) e dó6 (2,95 s). Os números contam em 700 ms, desacelerando, e começam 150 ms um depois do outro.

**Física do confete (medida):** gravidade de 1.152 px/s²; arrasto v ← v·e^(−0,91·t); velocidade inicial de 50% a 100% da força, vezes 60 (nível 1: 270 a 540 px/s; cantos do final: 510 a 1.020 px/s); giro de até 9 rad/s e "vira-vira" de 4,8 a 12 rad/s; vida de 0,9 a 2,2 s, sumindo nos últimos 35%; teto de 180 partículas e densidade de pixels limitada a 2.

## 2. O que a base do LUDO v1.0 descreve diferente do código

| Onde | A base diz | O código faz |
| :---- | :---- | :---- |
| B4.1 e B4.2, vibração | "oito de 25 e um de 50", "pulsos 40, 60, 40, 60, 80" | `navigator.vibrate` alterna vibrar e parar: o nível 5 são cinco pulsos (quatro de 25 e um de 50) com pausas de 25; a explosão são três pulsos (40, 40, 80) com pausas de 60 |
| B4.2, nível 5 | Texto "Falta só um!" | Texto "Imparável!"; "Falta só um!" só quando falta um exercício |
| B4.2, nível 4 | Brilho como "sino em sol6" que passa do teto pelos parciais | O brilho é uma nota triângulo em sol6. Os sinos só tocam na explosão do final, e o código descarta os parciais acima de 3,3 kHz |
| B2.3, três origens | Defasagem de cerca de 100 ms | Botão em 0 ms, canto esquerdo em 60 ms, canto direito em 160 ms |
| B2.3, física | Gravidade 1.000 px/s², arrasto e^(−2,5·t), giro 2 a 6 rad/s, sumiço nos últimos 30% | 1.152 px/s², e^(−0,91·t), até 9 rad/s, últimos 35% |
| B2.3, nível 5 | 56 partículas | 57, por arredondamento das três origens |
| B4.1, antecipação | 0 a 0,6 s | 0 a 0,5 s |

O resto do exemplo B4.2 e do JSON confere: notas, espaço do nível 1, contagem por nível, tiques, explosão aos 750 ms, compressor (−18 dB, razão 4), variação de ±5 cents e ±10% de volume, ataque de 4 ms.

## 3. Achados no app contra as regras do LUDO

Para o Matheus decidir e o Thomas executar. Nenhum foi corrigido, porque o repositório foi aberto só para leitura.

1. **Bloqueante pela seção 4 do LUDO: a sequência é diária e zera sem perdão.** `private.current_streak` conta dias seguidos com pelo menos 3 itens e volta a zero no primeiro dia abaixo disso; não há congelamento nem reparo. As conquistas "Uma semana firme" e "Um mês firme" dependem dela. O LUDO pede sequência semanal com congelamento automático e gratuito ou reparo. As telas já suavizam (a evolução só mostra a sequência acima de 1 dia e diz "Constância conta mais que intensidade"), mas a tela de conquistas mostra "0 dia(s) seguidos".
2. **O teto de 3,3 kHz só vale para a nota principal.** A função `note` descarta a nota cuja frequência passa de 3.300 Hz, mas a onda triângulo leva harmônicos acima disso: 3º harmônico de mi6 em 3.956 Hz e de sol6 em 4.704 Hz, 5º de sol5 em 3.920 Hz e de dó6 em 5.232 Hz. Só o eco passa por filtro (2,4 kHz); o som direto não. É o achado da bateria do LUDO (B1.1), agora confirmado no código. Inferido, não medido: o 3º harmônico da triângulo fica cerca de 19 dB abaixo da nota, então é audível.
3. **Treinos curtos sobem rápido demais na escada.** `exerciseLevel` usa teto fixo 5; o LUDO usa teto min(5, N−1). Com 3 exercícios o app faz nível 1 e depois 5; o LUDO faria 1 e 2. Com 4 exercícios, app 1, 3, 5 e LUDO 1, 2, 3. De 6 exercícios para cima os dois coincidem. O arredondamento é o mesmo (`Math.round`).
4. **Ranking com entrada marcada.** A comunidade é opcional, mas quem entra já vem com "Aparecer no ranking semanal" marcado (caixa pré-marcada, e o padrão no banco também é ligado), e a posição é por pontos absolutos. O LUDO pede ranking só por escolha da pessoa e medido pela meta de cada um. Pontos por constância, sem peso nem medidas, conferem com o LUDO.
5. **Meta de movimento igual para todos** (7.000 passos ou 30 minutos ativos), inclusive para idosos. Pelo LUDO, metas vêm do profissional responsável. É uma pergunta para o profissional, não um erro.
6. **Vibração e nota um pouco fora de sincronia nos níveis 3 e 4.** Os pulsos se repetem a cada 60 e 55 ms, e as notas a cada 65 e 60 ms; no último pulso a diferença chega a 15 ms. Inferido: provavelmente imperceptível. Fica anotado.

## 4. O que já segue as regras do LUDO

- Pontos medem constância, com teto de 18 por dia e um treino pontuado por dia; peso e medidas não contam; a prática reflexiva vale mesmo respondendo que não fez.
- Com movimento reduzido, não há confete e os números aparecem parados.
- A tela final segue a ordem do LUDO: título com o primeiro nome, o que foi feito, a semana, o marco. Tocar em qualquer lugar pula a animação, e o leitor de tela recebe uma frase completa.
- Som ligado só na tela do treino, com o botão de ligar e desligar à vista e a escolha guardada no aparelho.
- "Faltam 2!" e "Falta só um!" vêm do número real que falta.
- Teto de partículas, densidade de pixels e o laço de desenho que para sozinho conferem com a base.
