# LUDO v1.1 — Base de conhecimento: valores da recompensa sensorial

Arquivo de conhecimento do `LUDO_v1_1.md` (seções 11 e 23). As regras que protegem a pessoa estão no núcleo e valem acima deste arquivo; aqui ficam o método detalhado e os valores. Salvo rótulo em contrário, os números são **calibração aprovada no protótipo do LifeFit** (app de saúde cujo público inclui idosos), ainda não testada com o público: ponto de partida e referência de padrão, nunca evidência nem modelo para copiar. Para outro app, outro público ou outra marca, recalibre e diga o que mudou e por quê. Os valores do LifeFit foram **conferidos no código da v0.19.0** (commit `18f795e`, 2026-10-18, só leitura), que ainda usa a calibração da v0.17.1: são medidos no código, não ouvidos nem vistos rodando. A conferência completa está em `LIFEFIT_v0_19_0_conferencia.md`.

**Sumário:** B1 Som · B2 Visual · B3 Vibração · B4 Grande final e exemplo calibrado · B5 Valores para implementação (JSON)

Correspondência com os rascunhos: B1 a B3 eram as seções 11 a 13; B4 traz a 14.4 e a 14.6; B5 era a 18.3. A v1.1 mudou só valores (B1.1, B1.5, B1.6, B2.3, B2.6, B3, B4 e B5); a estrutura é a da v1.0.

---

## B1. DESIGN DE SOM

### B1.1 Timbre

| Timbre | Caráter | Uso |
| :---- | :---- | :---- |
| Seno | Puro, suave, fraco no alto-falante do celular | Graves e camadas de sino; nunca sozinho como informação para idosos |
| Triângulo | Quente, entre flauta e marimba, harmônicos que caem rápido | **Padrão das recompensas** |
| Quadrada e dente-de-serra | Brilhante, 8-bit | Só filtrada; crua e aguda soa barata |
| Sino (aditivo) | Brilho "caro" | Parciais em cerca de 1, 2,76 e 5,4 vezes a fundamental, os agudos mais baixos e mais curtos ([Sound On Sound](https://www.soundonsound.com/techniques/synthesizing-bells)). Com o teto de 3,3 kHz, os três parciais só cabem com fundamental até ré5 (587 Hz); acima disso, filtre ou tire os parciais que passam (o LifeFit descarta cada parcial acima do teto) |
| Marimba | Madeira, amigável | Fundamental mais um parcial duas oitavas acima, queda muito curta |

A [ISO 24500](https://www.iso.org/standard/46170.html) recomenda sinais com vários harmônicos e fundamental até 2,5 kHz, porque são mais fáceis de ouvir para quem tem perda auditiva. A norma trata de sinais de frequência fixa (bipes de aparelhos); para melodias de recompensa, vale por analogia.

**Triângulo e o teto de 3,3 kHz.** A onda triângulo tem harmônicos ímpares (3, 5, 7... vezes a fundamental), cada um mais fraco que o anterior. Como o teto vale para o espectro inteiro, eles passam do limite: o 7º harmônico de dó5 cai em 3.663 Hz, o 5º de sol5 em 3.920 Hz e o 3º de mi6 em 3.955 Hz. Gere cada nota só com os harmônicos abaixo do teto (no Web Audio, uma forma de onda própria por nota). Um filtro passa-baixa em 3,3 kHz no fim da cadeia também ajuda, mas atenua sem zerar o que passa; nesse caso, a análise de espectro do critério de aceite precisa de um limiar (hipótese: 60 dB abaixo do pico). É correção da v1.0, achada na bateria e confirmada no código do LifeFit v0.19.0: ali o teto vale só para a frequência da nota (a nota acima de 3,3 kHz é descartada) e só o eco passa por filtro, em 2,4 kHz; o som direto ainda leva os harmônicos acima do teto. A correção ainda não foi ouvida: confirme de ouvido.

### B1.2 Altura e intervalos

- Intervalos consonantes (oitava, quinta, terça maior) e tríade maior subindo soam como "deu certo" para ouvintes acostumados à música ocidental ([Gagnon & Peretz, 2003](https://www.tandfonline.com/doi/abs/10.1080/02699930302279)). Em outra cultura musical, confirme com pessoas do público.
- **Subir é melhorar:** cada degrau da escada toca mais alto que o anterior (como no Candy Crush, um semitom acima a cada fileira; [análise](https://www.gamedeveloper.com/audio/why-candy-crush-saga-is-so-engaging-an-audio-breakdown)).
- **Faixa audível:** a perda auditiva da idade começa nos agudos e avança para 2 a 4 kHz ([HealthLinkBC](https://www.healthlinkbc.ca/healthwise/age-related-hearing-loss-presbycusis); [Kurakata et al., 2010](https://www.jstage.jst.go.jp/article/ast/31/3/31_3_239/_article)). Com público que inclui idosos: notas principais entre 262 e 1.319 Hz, brilho até cerca de 2 kHz só como camada baixa, nada acima de 3,3 kHz no espectro inteiro, contando os parciais, e não só a fundamental. É calibração aprovada no protótipo; a perda auditiva varia muito de pessoa para pessoa, e o teste com o público decide.
- Celular reproduz mal abaixo de cerca de 300 Hz: o "grave" é uma nota média-grave com harmônicos, não um subgrave.

### B1.3 Uma tonalidade para o app inteiro

Escolha uma tonalidade e use a **pentatônica** dela para as subidas: nenhuma combinação dessas notas desafina ([Peggle Blast](https://blog.audiokinetic.com/en/peggle-blast-peg-hits-and-the-music-system)). Calibração do LifeFit, em Dó maior:

| Nota | dó4 | mi4 | sol4 | dó5 | ré5 | mi5 | sol5 | lá5 | dó6 | mi6 | sol6 |
| :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- | :---- |
| Hz | 261,6 | 329,6 | 392,0 | 523,3 | 587,3 | 659,3 | 784,0 | 880,0 | 1046,5 | 1318,5 | 1568,0 |

### B1.4 Volume

- Volume é a principal causa de incômodo em sons de interface ([Brewster](https://www.dcs.gla.ac.uk/~stephen/earcon_guidelines.shtml)). A faixa entre o som mais baixo e o mais alto é estreita.
- Crescer a escada principalmente por **altura, número de notas e camadas**; o volume sobe pouco.
- Compressor no fim da cadeia para segurar picos.
- Nunca começar com estalo: ataque mínimo de 3 a 5 ms; em grandes momentos, o volume sobe aos poucos.
- **Variação anti-cansaço:** cada execução com afinação ±5 cents e volume ±10% diferentes, para não soar como metralhadora. É variação cosmética, não recompensa variável (núcleo, seção 10).
- Se houver vídeo ou áudio de orientação tocando, a festa espera o fim dele ou fica muda; nunca pause a orientação para tocar uma recompensa. Música de fundo pode baixar durante a festa (no iPhone, o volume de um vídeo não é ajustável por script: roteie o áudio por um nó de ganho).
- **Áudio seguro:** eventos seguidos se juntam num só som, sem rajada; com fone de ouvido, o volume não sobe; a pessoa pode deixar tudo calado em público.

### B1.5 Envelope e velocidade

| | Unidade mínima | Bloco (níveis 1 a 5) | Grande final |
| :---- | :---- | :---- | :---- |
| Ataque | 3 a 4 ms | 4 ms | 4 ms na explosão; 30 a 60 ms em camadas de fundo |
| Queda por nota | cerca de 160 ms | 220 ms; a última nota mais longa (560 a 800 ms, do nível 1 ao 5) | 1,2 a 1,8 s (sinos e acorde) |
| Espaço entre notas | 1 nota só | 70, 65, 65, 60 e 50 ms, do nível 1 ao 5 | 100 ms na subida; simultâneo na explosão |
| Duração total | até 250 ms | 0,4 a 1 s | cerca de 3 s |

Arpejo a 50 a 70 ms é ouvido como **gesto**, não como notas separadas. A última nota é a mais longa e ressoante. Queda exponencial até um valor mínimo diferente de zero (0,0001), porque a rampa exponencial não aceita zero, e então pare o oscilador; nunca corte seco no meio do som ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/exponentialRampToValueAtTime)).

### B1.6 Camadas

1. **Corpo:** o arpejo, que carrega a informação.
2. **Peso:** do nível 3 em diante, uma nota grave curta (150 a 200 ms).
3. **Brilho:** do nível 4 em diante, uma nota aguda baixinha logo depois da última nota do arpejo (no LifeFit, sol6 em triângulo, volume 0,03, 300 ms). Sino, só com os parciais abaixo do teto; no LifeFit, os sinos ficam para a explosão do grande final.
4. **Espaço:** eco ou reverberação curta, de 10% a 25% conforme o nível.
5. **Acorde de chegada:** no último nível e no grande final, um acorde sustentado que assenta a frase.

### B1.7 Limites de duração

Unidade mínima até 250 ms. Bloco até 1 s, tocando por cima da transição, sem bloquear. Grande final até cerca de 3 s; acima disso, áudio automático exige controle ([WCAG 1.4.2](https://www.w3.org/WAI/WCAG22/Understanding/audio-control.html)).

### B1.8 Premium ou barato

**Premium:** ataque suave, queda natural, um pouco de "ar", brilho discreto, todos os sons da mesma família e da mesma tonalidade. **Barato:** quadrada aguda crua, clique sem envelope, cauda cortada, volume alto e constante, moedas de cassino, notas fora do tom.

### B1.9 Por plataforma

- **Web:** síntese com Web Audio, sem arquivos: oscilador, envelope de ganho, compressor e eco. O contexto de áudio só liga dentro de um toque; ligue-o no primeiro toque da sessão. O comportamento do modo silencioso do iPhone com Web Audio muda entre versões do sistema: teste no aparelho e na versão, e registre a data.
- **Nativo:** arquivos curtos; respeitar o modo silencioso do sistema. **Volume dos arquivos** (ponto de partida provisório, sem fonte normativa): diferença máxima de ±1 dB de loudness entre arquivos, medida com a mesma janela curta, e pico real até −3 dBTP; o nível final se decide ouvindo no alto-falante do celular em volume médio, junto com voz e leitor de tela. Alvos de streaming (−14 ou −16 LUFS integrado) não servem para sons de menos de um segundo.
- **Arquivos encomendados** (designer de som ou IA de áudio): LUDO entrega um brief com tonalidade, notas, timbre, duração, envelope e referência (núcleo, seção 15.6), nunca "um som de vitória".

---

## B2. DESIGN VISUAL DA RECOMPENSA

### B2.1 Cor por papel

| Papel | Uso |
| :---- | :---- |
| Sucesso | Unidade e bloco concluídos |
| Progresso | Barras, anéis, meta da semana |
| Celebração | Marcos, medalha, confete principal |
| Energia | Acento só nos níveis altos e no final; nunca predominante |
| Fundo de festa | Escurece o conteúdo atrás para a festa aparecer |

Os papéis são mapeados nas cores da marca, nunca o contrário. Em fundo escuro, cor muito saturada vibra e cansa: use versões mais claras e menos saturadas ([Material, tema escuro](https://developer.android.com/design/ui/wear/guides/m2-5/styles/color)). Texto com contraste mínimo de 4,5:1, alvo de 7:1 com idosos ([WCAG 1.4.6](https://www.w3.org/WAI/WCAG22/Understanding/contrast-enhanced.html)). Nada de vermelho saturado piscando, e vermelho nunca significa "concluído".

### B2.2 Movimento

- **Molas** (valores do parâmetro `bounce` das animações de mola do SwiftUI; na web, traduza o comportamento para a biblioteca usada e compare a olho): sem elástico é o padrão seguro; 0,15 é levemente elástico; 0,3 é claramente elástico; acima de 0,4 exagera ([WWDC23](https://wwdcnotes.com/notes/wwdc23/10158)). Unidade mínima com 0,15 a 0,2; pico com 0,3; nunca acima.
- **Curvas:** entrada desacelerando `cubic-bezier(0.16, 1, 0.3, 1)`; "pop" que passa do ponto `cubic-bezier(0.34, 1.56, 0.64, 1)`; antecipação acelerando `cubic-bezier(0.5, 0, 0.75, 0)`.
- **Durações:** unidade mínima de 240 a 400 ms; bloco de 700 ms (nível 1) a 1,4 s (nível 5); grande final com cerca de 3 a 4 s de movimento, tocável desde o primeiro instante.

### B2.3 Partículas

| Parâmetro | Valor de referência |
| :---- | :---- |
| Velocidade inicial | De 50% a 100% da força do nível. No LifeFit, a força vai de 9 a 14 px por quadro a 60 qps, do nível 1 ao 5 (270 a 540 px/s no nível 1; 420 a 840 px/s no 5), com +2 nos cantos; no grande final, 17 nos cantos (510 a 1.020 px/s) e 6 do alto |
| Gravidade | 1.152 px/s² no confete do LifeFit (0,32 px por quadro² a 60 qps); 600 px/s² para faíscas, que o LifeFit não usa |
| Arrasto | v ← v·0,985 a cada quadro de 60 qps, ou v·e^(−0,91·t) com t em segundos (LifeFit; a v1.0 trazia e^(−2,5·t), que não é o valor do código) |
| Rotação | Até 9 rad/s nos dois sentidos, com "flutter" (escala vertical = cosseno da fase) de 4,8 a 12 rad/s |
| Forma | 6 a 12 px de largura, altura de 40% a 70% da largura, 1 em cada 4 redonda; cores dos papéis da marca (no LifeFit, os quatro pilares e o creme) |
| Vida | 0,9 a 2,2 s no confete do LifeFit, sumindo nos últimos 35%; 0,6 s para faíscas |
| Teto | 180 partículas simultâneas no LifeFit, como orçamento inicial (calibração); em aparelho fraco ou com queda de quadros, reduzir (ex.: 30 a 50); densidade de pixels limitada a 2; o laço de desenho para sozinho quando a última partícula sai e quando a aba some |
| Camada | Canvas por cima do conteúdo, sem bloquear toques |
| Movimento reduzido | Nenhuma partícula |

Contagem por degrau (calibração do LifeFit, medida no código): unidade mínima 0; níveis 1 a 5 com 10, 18, 28, 40 e 56 pedidas (no nível 5 saem 57, porque as três origens arredondam para 17, 20 e 20); grande final com 160: 60 de cada canto aos 0,75 s e 40 do alto aos 1,0 s. Nos níveis 1 a 3, tudo sai do botão principal, para cima, com abertura de 65°, 80° e 95°. Nos níveis 4 e 5, três origens: 30% do botão (abertura de 90°) em 0 ms, 35% do canto esquerdo em 60 ms e 35% do canto direito em 160 ms. Os cantos ficam a 85% da altura da tela e atiram para dentro, 62° acima da horizontal, com abertura de 45° e força +2; no grande final, os cantos usam a mesma direção e o confete do alto sai 20 px acima da tela, para baixo, com abertura de 160°. No JSON, `direcao_graus` segue o canvas: −90 é para cima e 90, para baixo. Referência de mercado: a biblioteca canvas-confetti dispara 50 partículas por vez e já traz opção para movimento reduzido.

### B2.4 Sem tremor de tela

O "screen shake" de jogos de ação ([Vlambeer](https://www.youtube.com/watch?v=AJdEqssNZ-U)) é gatilho vestibular ([WCAG 2.3.3](https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions)). LUDO nunca treme a tela nem o conteúdo. No lugar, um "punch" localizado: só o elemento comemorado cresce (1,04 a 1,2) e volta, em 200 a 500 ms.

### B2.5 Luz e brilho

Evite flashes. O critério [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) (nível A) não é uma meta de três por segundo: considera qualquer intervalo de um segundo e os limiares de área e intensidade, e se avalia na tela composta, não efeito por efeito. Regra de LUDO: no máximo um brilho por evento, subida e descida de 300 ms ou mais cada, opacidade até 0,35, gradiente suave, nunca em sequência rápida.

### B2.6 Números que contam

Contagem de 0 até o valor em 600 a 800 ms (LifeFit: 700 ms), desacelerando (`1 − (1 − t)³`); algarismos de largura fixa (`tabular-nums`); entrada escalonada de 150 ms; um micro-pulso (1,05) e um "tique" baixo no fim de cada número. Para leitor de tela, os números animados ficam ocultos e uma frase completa com os valores finais é lida no lugar.

---

## B3. VIBRAÇÃO (HÁPTICA)

- **Web:** `navigator.vibrate(padrão)` alterna vibra e pausa em milissegundos ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate)). O suporte varia por navegador e aparelho (o Safari do iPhone não tinha a função na última conferência; confira a tabela do MDN), e aparelhos Android de entrada vibram de forma irregular. Detecte na hora e siga sem vibrar; nada de gambiarra. Na web, só padrões curtos de confirmação; escadas hápticas completas ficam para o app nativo.
- **Como ler um padrão:** os números alternam vibrar e parar, começando por vibrar. `[25, 25, 25, 25, 25, 25, 25, 25, 50]` são cinco pulsos (quatro de 25 ms e um de 50 ms) com pausas de 25 ms, não nove pulsos. Ao passar um padrão para o nativo, conte os pulsos assim.
- **Nativo:** no iOS, os geradores de feedback do sistema (impacto, seleção e notificação de sucesso) e o Core Haptics para padrões próprios; no Android, `VibrationEffect` e as constantes de feedback háptico do sistema. Prefira os padrões do sistema quando existirem.
- **Princípios:** menos é mais. Um clique costuma ficar entre 10 e 20 ms (alvo de calibração; o atuador de cada aparelho muda a sensação); vibração longa ou "zumbida" soa barata, e entre zumbido e nada, escolha nada ([Android](https://developer.android.com/develop/ui/views/haptics/haptics-principles)). O mesmo padrão sempre com o mesmo significado, junto com o som e a imagem, e sempre opcional ([Apple HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)).
- **Sincronia:** cada pulso cai no início de uma nota, então pulso mais pausa é igual ao espaço entre notas. Com notas a cada 65 ms: 18 ms vibrando e 47 ms parado, repetido (calibração do LifeFit, não medição). No código do LifeFit v0.19.0 isso vale nos níveis 1, 2 e 5; nos níveis 3 e 4 o pulso se repete a cada 60 e 55 ms contra notas a cada 65 e 60 ms, e no último pulso a diferença chega a 15 ms (provavelmente imperceptível; não testado). Pular ou sair cancela as vibrações pendentes (na web, `navigator.vibrate(0)`).
- **Evidência:** vibrações de enfeite melhoraram a experiência num estudo com 38 jogadores de versões do Breakout; o estudo não valida os milissegundos nem efeitos de saúde desta receita ([Waterloo](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve)).

---

## B4. GRANDE FINAL E EXEMPLO CALIBRADO

A fórmula dos níveis, o que cresce a cada nível, a tela final, a saída e o modelo da tabela de eventos estão no núcleo (seção 11). Aqui ficam os tempos e o exemplo calibrado.

### B4.1 O grande final em cinco tempos

| Tempo | Imagem | Som | Vibração |
| :---- | :---- | :---- | :---- |
| 0 a 0,5 s, antecipação | O fundo escurece; um anel ou barra fecha acelerando | Arpejo subindo, volume crescente (LifeFit: sol4, dó5, mi5, sol5 e dó6 a cada 100 ms, 450 ms cada) | Nenhuma |
| até 0,75 s, respiro | Quase parado | Silêncio | Nenhuma |
| 0,75 s, explosão | Medalha ou check com mola (0,3), um brilho, confete de dois cantos (60 de cada aos 0,75 s) e do alto (40 aos 1,0 s) | Acorde cheio de dó4 a sol5 (1,6 s), grave e sinos em dó6, mi6 e sol6, 50 ms um do outro, com eco | Três pulsos (40, 40 e 80 ms) com pausas de 60 ms; no código, `[40, 60, 40, 60, 80]` |
| 0,85 a 2,2 s, números | Título com o nome da pessoa; números contando um depois do outro (LifeFit: 700 ms cada, começando aos 1,2, 1,35 e 1,5 s) | Um tique baixinho no fim de cada número (LifeFit: mi6, 80 ms) | 10 ms em cada |
| até 3 s, assentamento | Confete termina de cair; semana e marco aparecem | Resolução suave de duas notas (LifeFit: sol5 aos 2,8 s e dó6 aos 2,95 s) | Nenhuma |

Os tiques do JSON (B5: 1,9, 2,05 e 2,2 s) são os valores do LifeFit; se a duração da contagem ou o escalonamento mudarem, recalcule para que cada tique caia no fim do seu número.

### B4.2 Exemplo calibrado: treino do LifeFit (calibração da v0.17.1, conferida no código da v0.19.0)

| Momento | Imagem | Som | Vibração (pulsos e pausas, em ms) |
| :---- | :---- | :---- | :---- |
| Série | Ponto da série fica verde, pula e solta um anel; sem confete | Uma nota de 160 ms que sobe um grau por série: mi5, sol5, lá5, dó6, ré6, mi6 e sol6, que se repete da 7ª série em diante | Um pulso de 12 |
| Nível 1 | "Boa!", 10 partículas do botão | dó5, sol5; espaço de 70 ms; última nota de 560 ms | Dois de 18, pausa de 52 |
| Nível 2 | "Isso aí!", 18 do botão | dó5, mi5, sol5; 65 ms; 620 ms | Três de 18, pausas de 47 |
| Nível 3 | "Mandou bem!", 28 do botão | dó5, mi5, sol5, dó6; 65 ms; 680 ms; grave em dó4 | Três de 20 e um de 30, pausas de 40 |
| Nível 4 | "Que ritmo!", 40 em três origens | mi5, sol5, dó6, mi6; 60 ms; 740 ms; grave e brilho em sol6 | Três de 22 e um de 40, pausas de 33 |
| Nível 5 | "Imparável!", 57 em três origens | dó5, mi5, sol5, dó6, mi6; 50 ms; 800 ms; grave, brilho e acorde dó5-mi5-sol5 sustentado (550 ms) | Quatro de 25 e um de 50, pausas de 25 |
| Final | Ver B4.1 | Ver B4.1 | Ver B4.1 |

Os textos de contagem ("Faltam 2!", "Falta só um!") vêm do número real de blocos que faltam, não do nível, e substituem o texto do nível quando faltam dois ou um bloco: num treino de 6 exercícios, o nível 4 mostra "Faltam 2!" e o 5, "Falta só um!"; em sessões longas o nível 5 se repete. A v1.0 desta base trazia o caso de 6 exercícios como se fosse o texto de cada nível, e contava cada número do padrão de vibração como um pulso; a tabela acima corrige as duas coisas.

Nas notas que não são a última, a queda é de 220 ms; o volume sobe de 0,118 a 0,150 e o eco de 0,10 a 0,25, do nível 1 ao 5. O brilho dos níveis 4 e 5 é uma nota triângulo, não um sino: seus harmônicos passam do teto, como os das notas da escada (B1.1). Os sinos (parciais 1, 2,76 e 5,4) só tocam na explosão do grande final, e o código descarta cada parcial acima de 3,3 kHz: no sino em sol6, os parciais de 4.328 e 8.467 Hz não tocam.

**Escada no LifeFit.** O código (`exerciseLevel`) usa teto fixo 5, não o min(5, N−1) da seção 11 do núcleo. Os dois coincidem de 6 blocos para cima; com 3 ou 4 blocos, o app sobe mais rápido (3 blocos: níveis 1 e 5; 4 blocos: 1, 3 e 5; pela regra do núcleo, 1 e 2; 1, 2 e 3). Vale a regra do núcleo; a diferença está registrada como achado na conferência. O arredondamento é o mesmo (0,5 para cima).

---

## B5. VALORES PARA IMPLEMENTAÇÃO (JSON)

```json
{
  "versao_esquema": "1.1",
  "fonte": "LifeFit v0.19.0, commit 18f795e, medido no código (calibração da v0.17.1)",
  "tonalidade": "C maior, pentatônica",
  "som": {
    "timbre": "triangle",
    "ataque_ms": 4,
    "queda_nota_ms": 220,
    "teto_hz": 3300,
    "teto_vale_para": "espectro inteiro",
    "harmonicos": "cada nota só com os harmônicos abaixo de teto_hz",
    "compressor": { "limiar_db": -18, "joelho_db": 12, "razao": 4, "ataque_ms": 3, "liberacao_ms": 200 },
    "eco": { "atrasos_ms": [110, 180], "realimentacao": [0.3, 0.25], "passa_baixa_hz": 2400 },
    "variacao": { "cents": 5, "ganho_pct": 10 }
  },
  "serie": { "notas_hz": [659.26, 783.99, 880.0, 1046.5, 1174.66, 1318.51, 1567.98], "repete_ultima": true, "duracao_ms": 160, "ganho": 0.12, "vibracao_ms": [12] },
  "niveis": [
    {
      "nivel": 1,
      "notas_hz": [523.25, 783.99],
      "espaco_ms": 70,
      "ultima_nota_ms": 560,
      "ganho": 0.118,
      "eco": 0.1,
      "camadas": [],
      "particulas": 10,
      "forca_px_quadro": 9,
      "origens": [
        { "de": "botao", "fracao": 1, "direcao_graus": -90, "abertura_graus": 65, "inicio_ms": 0 }
      ],
      "vibracao_ms": [18, 52, 18],
      "texto": "Boa!"
    },
    {
      "nivel": 2,
      "notas_hz": [523.25, 659.26, 783.99],
      "espaco_ms": 65,
      "ultima_nota_ms": 620,
      "ganho": 0.126,
      "eco": 0.12,
      "camadas": [],
      "particulas": 18,
      "forca_px_quadro": 10,
      "origens": [
        { "de": "botao", "fracao": 1, "direcao_graus": -90, "abertura_graus": 80, "inicio_ms": 0 }
      ],
      "vibracao_ms": [18, 47, 18, 47, 18],
      "texto": "Isso aí!"
    },
    {
      "nivel": 3,
      "notas_hz": [523.25, 659.26, 783.99, 1046.5],
      "espaco_ms": 65,
      "ultima_nota_ms": 680,
      "ganho": 0.134,
      "eco": 0.15,
      "camadas": ["grave"],
      "particulas": 28,
      "forca_px_quadro": 11,
      "origens": [
        { "de": "botao", "fracao": 1, "direcao_graus": -90, "abertura_graus": 95, "inicio_ms": 0 }
      ],
      "vibracao_ms": [20, 40, 20, 40, 20, 40, 30],
      "texto": "Mandou bem!"
    },
    {
      "nivel": 4,
      "notas_hz": [659.26, 783.99, 1046.5, 1318.51],
      "espaco_ms": 60,
      "ultima_nota_ms": 740,
      "ganho": 0.142,
      "eco": 0.2,
      "camadas": ["grave", "brilho"],
      "particulas": 40,
      "forca_px_quadro": 13,
      "origens": [
        { "de": "botao", "fracao": 0.3, "direcao_graus": -90, "abertura_graus": 90, "inicio_ms": 0 },
        { "de": "canto_esquerdo", "fracao": 0.35, "direcao_graus": -62, "abertura_graus": 45, "inicio_ms": 60 },
        { "de": "canto_direito", "fracao": 0.35, "direcao_graus": -118, "abertura_graus": 45, "inicio_ms": 160 }
      ],
      "vibracao_ms": [22, 33, 22, 33, 22, 33, 40],
      "texto": "Que ritmo!"
    },
    {
      "nivel": 5,
      "notas_hz": [523.25, 659.26, 783.99, 1046.5, 1318.51],
      "espaco_ms": 50,
      "ultima_nota_ms": 800,
      "ganho": 0.15,
      "eco": 0.25,
      "camadas": ["grave", "brilho", "acorde"],
      "particulas": 56,
      "forca_px_quadro": 14,
      "origens": [
        { "de": "botao", "fracao": 0.3, "direcao_graus": -90, "abertura_graus": 90, "inicio_ms": 0 },
        { "de": "canto_esquerdo", "fracao": 0.35, "direcao_graus": -62, "abertura_graus": 45, "inicio_ms": 60 },
        { "de": "canto_direito", "fracao": 0.35, "direcao_graus": -118, "abertura_graus": 45, "inicio_ms": 160 }
      ],
      "vibracao_ms": [25, 25, 25, 25, 25, 25, 25, 25, 50],
      "texto": "Imparável!"
    }
  ],
  "camadas": {
    "grave": { "nota_hz": 261.63, "timbre": "sine", "duracao_ms": 200, "ganho": 0.12, "inicio_ms": 0 },
    "brilho": { "nota_hz": 1567.98, "timbre": "triangle", "duracao_ms": 300, "ganho": 0.03, "inicio_apos_ultima_nota_ms": 60 },
    "acorde": { "notas_hz": [523.25, 659.26, 783.99], "duracao_ms": 550, "ganho": 0.06, "eco": 0.3, "inicio_apos_ultima_nota_ms": 50 }
  },
  "cantos_forca_extra_px_quadro": 2,
  "textos_contagem": { "faltam_2": "Faltam 2!", "falta_1": "Falta só um!", "substitui_texto_do_nivel": true },
  "particulas_fisica": {
    "gravidade_px_s2": 1152,
    "arrasto_por_s": 0.91,
    "velocidade_fracao_da_forca": [0.5, 1.0],
    "giro_max_rad_s": 9,
    "flutter_rad_s": [4.8, 12],
    "vida_s": [0.9, 2.2],
    "sumico_final_pct": 35,
    "teto": 180,
    "densidade_max": 2
  },
  "final": {
    "antecipacao": { "notas_hz": [392.0, 523.25, 659.26, 783.99, 1046.5], "espaco_ms": 100, "duracao_ms": 450 },
    "explosao_ms": 750,
    "explosao_som": {
      "acorde_hz": [261.63, 329.63, 392.0, 523.25, 659.26, 783.99],
      "acorde_duracao_ms": 1600,
      "sinos_hz": [1046.5, 1318.51, 1567.98],
      "sinos_parciais": [1, 2.76, 5.4],
      "sinos_inicio_apos_explosao_ms": 40,
      "sinos_espaco_ms": 50,
      "sinos_duracao_ms": 1600
    },
    "explosao_vibracao_ms": [40, 60, 40, 60, 80],
    "confete": [
      { "de": "canto_esquerdo", "particulas": 60, "forca_px_quadro": 17, "direcao_graus": -62, "abertura_graus": 40, "inicio_ms": 750 },
      { "de": "canto_direito", "particulas": 60, "forca_px_quadro": 17, "direcao_graus": -118, "abertura_graus": 40, "inicio_ms": 750 },
      { "de": "alto", "particulas": 40, "forca_px_quadro": 6, "direcao_graus": 90, "abertura_graus": 160, "inicio_ms": 1000 }
    ],
    "contagem_ms": 700,
    "tiques_ms": [1900, 2050, 2200],
    "tique": { "nota_hz": 1318.51, "duracao_ms": 80, "vibracao_ms": [10] },
    "resolucao": [
      { "nota_hz": 783.99, "inicio_ms": 2800, "duracao_ms": 350 },
      { "nota_hz": 1046.5, "inicio_ms": 2950, "duracao_ms": 900 }
    ]
  },
  "movimento": { "mola_max": 0.3, "brilho_max_opacidade": 0.35, "brilhos_max_por_evento": 1 },
  "acessibilidade": { "movimento_reduzido": "sem partículas, só opacidade e cor", "som_padrao": "ligado só na atividade principal", "canais_independentes": true, "pular_desde_ms": 0 }
}
```

JSON completo do exemplo do LifeFit, medido no código da v0.19.0 (calibração da v0.17.1). Os números são calibração do protótipo, ainda não testada com o público; `ganho` é o valor do nó de ganho do Web Audio antes do compressor. A chave `harmonicos` é requisito da v1.0 (B1.1) que o código ainda não cumpre: lá, o teto só descarta notas e parciais de sino acima de 3,3 kHz. `inicio_apos_ultima_nota_ms` conta do início da última nota do arpejo. No nível 5 saem 57 partículas, porque as três origens arredondam 56 × 0,3 e 56 × 0,35 para 17, 20 e 20. Para outro app, recalibre e marque o que mudou. A entrega real ao Thomas segue a seção 15.3 do núcleo. Ajuste os nomes aos do projeto.
