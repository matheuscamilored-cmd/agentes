# LUDO v1.0 — Base de conhecimento: valores da recompensa sensorial

Arquivo de conhecimento do `LUDO_v1_0.md` (seções 11 e 23). As regras que protegem a pessoa estão no núcleo e valem acima deste arquivo; aqui ficam o método detalhado e os valores. Salvo rótulo em contrário, os números são **calibração aprovada no protótipo do LifeFit** (app de saúde cujo público inclui idosos), ainda não testada com o público: ponto de partida e referência de padrão, nunca evidência nem modelo para copiar. Para outro app, outro público ou outra marca, recalibre e diga o que mudou e por quê.

**Sumário:** B1 Som · B2 Visual · B3 Vibração · B4 Grande final e exemplo calibrado · B5 Valores para implementação (JSON)

Correspondência com os rascunhos: B1 a B3 eram as seções 11 a 13; B4 traz a 14.4 e a 14.6; B5 era a 18.3.

---

## B1. DESIGN DE SOM

### B1.1 Timbre

| Timbre | Caráter | Uso |
| :---- | :---- | :---- |
| Seno | Puro, suave, fraco no alto-falante do celular | Graves e camadas de sino; nunca sozinho como informação para idosos |
| Triângulo | Quente, entre flauta e marimba, harmônicos que caem rápido | **Padrão das recompensas** |
| Quadrada e dente-de-serra | Brilhante, 8-bit | Só filtrada; crua e aguda soa barata |
| Sino (aditivo) | Brilho "caro" | Parciais em cerca de 1, 2,76 e 5,4 vezes a fundamental, os agudos mais baixos e mais curtos ([Sound On Sound](https://www.soundonsound.com/techniques/synthesizing-bells)). Com o teto de 3,3 kHz, os três parciais só cabem com fundamental até ré5 (587 Hz); acima disso, filtre ou tire o parcial de 5,4 vezes |
| Marimba | Madeira, amigável | Fundamental mais um parcial duas oitavas acima, queda muito curta |

A [ISO 24500](https://www.iso.org/standard/46170.html) recomenda sinais com vários harmônicos e fundamental até 2,5 kHz, porque são mais fáceis de ouvir para quem tem perda auditiva. A norma trata de sinais de frequência fixa (bipes de aparelhos); para melodias de recompensa, vale por analogia.

**Triângulo e o teto de 3,3 kHz.** A onda triângulo tem harmônicos ímpares (3, 5, 7... vezes a fundamental), cada um mais fraco que o anterior. Como o teto vale para o espectro inteiro, eles passam do limite: o 7º harmônico de dó5 cai em 3.663 Hz, o 5º de sol5 em 3.920 Hz e o 3º de mi6 em 3.955 Hz. Gere cada nota só com os harmônicos abaixo do teto (no Web Audio, uma forma de onda própria por nota). Um filtro passa-baixa em 3,3 kHz no fim da cadeia também ajuda, mas atenua sem zerar o que passa; nesse caso, a análise de espectro do critério de aceite precisa de um limiar (hipótese: 60 dB abaixo do pico). É correção da v1.0, achada na bateria e ainda não ouvida no protótipo: confirme de ouvido.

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
| Queda por nota | cerca de 160 ms | 220 ms; a última nota mais longa | 1,2 a 1,8 s (sinos e acorde) |
| Espaço entre notas | 1 nota só | 70 ms caindo para 50 ms | 100 ms na subida; simultâneo na explosão |
| Duração total | até 250 ms | 0,4 a 1 s | cerca de 3 s |

Arpejo a 50 a 70 ms é ouvido como **gesto**, não como notas separadas. A última nota é a mais longa e ressoante. Queda exponencial até um valor mínimo diferente de zero (0,0001), porque a rampa exponencial não aceita zero, e então pare o oscilador; nunca corte seco no meio do som ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/AudioParam/exponentialRampToValueAtTime)).

### B1.6 Camadas

1. **Corpo:** o arpejo, que carrega a informação.
2. **Peso:** do nível 3 em diante, uma nota grave curta (150 a 200 ms).
3. **Brilho:** do nível 4 em diante, um sino agudo baixinho.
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
| Velocidade inicial | 300 a 650 px/s, subindo com o nível |
| Gravidade | 1.000 px/s² para confete; 600 px/s² para faíscas |
| Arrasto | v ← v·e^(−2,5·dt) |
| Rotação | 2 a 6 rad/s, com "flutter" (escala vertical = cosseno da fase) |
| Vida | 0,6 s (faíscas) a 2,2 s (confete), sumindo nos últimos 30% |
| Teto | 160 a 180 partículas simultâneas como orçamento inicial (calibração); em aparelho fraco ou com queda de quadros, reduzir (ex.: 30 a 50); densidade de pixels limitada a 2; parar quando a aba some |
| Camada | Canvas por cima do conteúdo, sem bloquear toques |
| Movimento reduzido | Nenhuma partícula |

Contagem por degrau (calibração): unidade mínima 0; níveis 1 a 5 com 10, 18, 28, 40 e 56; grande final com cerca de 160. Nos níveis 4 e 5, três pontos de origem com defasagem de cerca de 100 ms, como no exemplo B4.2 (confirmar no código do LifeFit). Referência de mercado: a biblioteca canvas-confetti dispara 50 partículas por vez e já traz opção para movimento reduzido.

### B2.4 Sem tremor de tela

O "screen shake" de jogos de ação ([Vlambeer](https://www.youtube.com/watch?v=AJdEqssNZ-U)) é gatilho vestibular ([WCAG 2.3.3](https://www.w3.org/WAI/WCAG21/Understanding/animation-from-interactions)). LUDO nunca treme a tela nem o conteúdo. No lugar, um "punch" localizado: só o elemento comemorado cresce (1,04 a 1,2) e volta, em 200 a 500 ms.

### B2.5 Luz e brilho

Evite flashes. O critério [WCAG 2.3.1](https://www.w3.org/WAI/WCAG22/Understanding/three-flashes-or-below-threshold.html) (nível A) não é uma meta de três por segundo: considera qualquer intervalo de um segundo e os limiares de área e intensidade, e se avalia na tela composta, não efeito por efeito. Regra de LUDO: no máximo um brilho por evento, subida e descida de 300 ms ou mais cada, opacidade até 0,35, gradiente suave, nunca em sequência rápida.

### B2.6 Números que contam

Contagem de 0 até o valor em 600 a 800 ms, desacelerando (`1 − (1 − t)³`); algarismos de largura fixa (`tabular-nums`); entrada escalonada de 150 ms; um micro-pulso (1,05) e um "tique" baixo no fim de cada número. Para leitor de tela, os números animados ficam ocultos e uma frase completa com os valores finais é lida no lugar.

---

## B3. VIBRAÇÃO (HÁPTICA)

- **Web:** `navigator.vibrate(padrão)` alterna vibra e pausa em milissegundos ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate)). O suporte varia por navegador e aparelho (o Safari do iPhone não tinha a função na última conferência; confira a tabela do MDN), e aparelhos Android de entrada vibram de forma irregular. Detecte na hora e siga sem vibrar; nada de gambiarra. Na web, só padrões curtos de confirmação; escadas hápticas completas ficam para o app nativo.
- **Nativo:** no iOS, os geradores de feedback do sistema (impacto, seleção e notificação de sucesso) e o Core Haptics para padrões próprios; no Android, `VibrationEffect` e as constantes de feedback háptico do sistema. Prefira os padrões do sistema quando existirem.
- **Princípios:** menos é mais. Um clique costuma ficar entre 10 e 20 ms (alvo de calibração; o atuador de cada aparelho muda a sensação); vibração longa ou "zumbida" soa barata, e entre zumbido e nada, escolha nada ([Android](https://developer.android.com/develop/ui/views/haptics/haptics-principles)). O mesmo padrão sempre com o mesmo significado, junto com o som e a imagem, e sempre opcional ([Apple HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)).
- **Sincronia:** cada pulso cai no início de uma nota. Com notas a cada 65 ms: 18 ms vibrando e 47 ms parado, repetido (calibração do LifeFit, não medição). Pular ou sair cancela as vibrações pendentes (na web, `navigator.vibrate(0)`).
- **Evidência:** vibrações de enfeite melhoraram a experiência num estudo com 38 jogadores de versões do Breakout; o estudo não valida os milissegundos nem efeitos de saúde desta receita ([Waterloo](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve)).

---

## B4. GRANDE FINAL E EXEMPLO CALIBRADO

A fórmula dos níveis, o que cresce a cada nível, a tela final, a saída e o modelo da tabela de eventos estão no núcleo (seção 11). Aqui ficam os tempos e o exemplo calibrado.

### B4.1 O grande final em cinco tempos

| Tempo | Imagem | Som | Vibração |
| :---- | :---- | :---- | :---- |
| 0 a 0,6 s, antecipação | O fundo escurece; um anel ou barra fecha acelerando | Arpejo subindo, volume crescente | Nenhuma |
| até 0,75 s, respiro | Quase parado | Silêncio | Nenhuma |
| 0,75 s, explosão | Medalha ou check com mola (0,3), um brilho, confete de dois cantos e do alto | Acorde cheio com sinos, grave e eco | Pulsos 40, 60, 40, 60, 80 ms |
| 0,85 a 2,2 s, números | Título com o nome da pessoa; números contando um depois do outro | Um tique baixo no fim de cada número | 10 ms em cada |
| até 3 s, assentamento | Confete termina de cair; semana e marco aparecem | Resolução suave de duas notas | Nenhuma |

Os tiques do JSON (B5: 1,9, 2,05 e 2,2 s) são os valores do LifeFit; se a duração da contagem ou o escalonamento mudarem, recalcule para que cada tique caia no fim do seu número.

### B4.2 Exemplo calibrado: treino do LifeFit v0.17.1

| Momento | Imagem | Som | Vibração |
| :---- | :---- | :---- | :---- |
| Série | Ponto da série fica verde, pula e solta um anel | Uma nota que sobe um grau por série (mi5, sol5, lá5, dó6...) | 12 |
| Nível 1 | "Boa!", 10 partículas do botão | dó5, sol5 | 18, 52, 18 |
| Nível 2 | "Isso aí!", 18 | dó5, mi5, sol5 | 18 e 47 alternados |
| Nível 3 | "Mandou bem!", 28 | dó5, mi5, sol5, dó6 + grave | 20 e 40 alternados |
| Nível 4 | "Que ritmo!" ou "Faltam 2!", 40 em três pontos | mi5, sol5, dó6, mi6 + grave + brilho em sol6 | 22 e 33 alternados |
| Nível 5 | "Falta só um!", 56 em três pontos | dó5 a mi6 em 50 ms + acorde sustentado | oito de 25 e um de 50 |
| Final | Ver B4.1 | Ver B4.1 | Ver B4.1 |

Os textos de contagem ("Faltam 2!", "Falta só um!") vêm do número real de blocos que faltam, não do nível: em sessões longas o nível 5 se repete. Na camada de brilho, o sino em sol6 passa do teto de 3,3 kHz pelos parciais (2,76 × 1.568 = 4.328 Hz e 5,4 × 1.568 = 8.467 Hz): use filtro passa-baixa em 3,3 kHz ou desça o sino (B1.1). O mesmo vale para os harmônicos da onda triângulo nas notas da escada (B1.1).

---

## B5. VALORES PARA IMPLEMENTAÇÃO (JSON)

```json
{
  "versao_esquema": "1.0",
  "tonalidade": "C maior, pentatônica",
  "som": {
    "timbre": "triangle",
    "ataque_ms": 4,
    "teto_hz": 3300,
    "teto_vale_para": "espectro inteiro",
    "harmonicos": "cada nota só com os harmônicos abaixo de teto_hz",
    "compressor": { "limiar_db": -18, "razao": 4 },
    "variacao": { "cents": 5, "ganho_pct": 10 }
  },
  "niveis": [
    { "nivel": 1, "notas_hz": [523.25, 783.99], "espaco_ms": 70, "particulas": 10, "vibracao_ms": [18, 52, 18] }
  ],
  "final": { "explosao_ms": 750, "tiques_ms": [1900, 2050, 2200], "resolucao_ms": 2800 },
  "movimento": { "mola_max": 0.3, "brilho_max_opacidade": 0.35, "brilhos_max_por_evento": 1 },
  "acessibilidade": { "movimento_reduzido": "sem partículas, só opacidade e cor", "som_padrao": "ligado só na atividade principal", "canais_independentes": true, "pular_desde_ms": 0 }
}
```

Trecho, com só o nível 1, para mostrar a forma; a chave `harmonicos` é correção da v1.0 (B1.1), ainda não ouvida no protótipo; os outros níveis saem da tabela B4.2 e das regras de B1 a B3. A entrega real ao Thomas segue a seção 15.3 do núcleo. Ajuste os nomes aos do projeto.
