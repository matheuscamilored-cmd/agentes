# LUDO v1.7 — Base de conhecimento: valores da recompensa sensorial, evidência, plataformas e lei (conferida com rede em 24/10/2026)

> **Base conferida em 2026-10-24 com rede (WebFetch); o que mudou:** o ECA Digital foi lido no Planalto (https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm). **O art. 18 não trata de notificações nem de recompensas:** trata das ferramentas de supervisão parental (o que os pais podem ver e configurar: conta e privacidade, compras, adultos com quem a criança fala, tempo total de uso, ligar e desligar salvaguardas; e o § 2º veda interface que enfraqueça essa supervisão). A regra de "configurações-padrão no mais alto nível de proteção", com reprodução automática, **recompensas pelo tempo de uso** e **notificações que incentivem uso excessivo** evitadas, geolocalização restrita e recomendação desativável, está no **art. 17, § 4º** (incisos II, IV, V e VI). A B8.1 antiga fica como histórico, marcada SUBSTITUÍDO. Também passaram a [OFICIAL]: vigência (art. 41-A), art. 2º, IV, art. 20, arts. 6º, 7º, 8º, IV, 17, 22, 26, 35 e 39. O resto da seção 6.2 da ficha v1.6 continua pendente (cota de WebFetch do ambiente esgotada): lista na **B9**, no fim.


Arquivo de conhecimento do `LUDO_v1_3.md` (seções 11 e 23). As regras que protegem a pessoa estão no núcleo e valem acima deste arquivo; aqui ficam o método detalhado e os valores. Salvo rótulo em contrário, os números são **calibração aprovada no protótipo do LifeFit** (app de saúde cujo público inclui idosos), ainda não testada com o público: ponto de partida e referência de padrão, nunca evidência nem modelo para copiar. Para outro app, outro público ou outra marca, recalibre e diga o que mudou e por quê. Os valores do LifeFit foram **conferidos no código da v0.19.0** (commit `18f795e`, 2026-10-18, só leitura), que ainda usa a calibração da v0.17.1, e **reconferidos no código da v0.22.0** (commit `398ee2d`, de 2026-10-19; conferência de 2026-10-20, só leitura): são medidos no código, não ouvidos nem vistos rodando. As conferências completas estão em `LIFEFIT_v0_19_0_conferencia.md` e `LIFEFIT_v0_22_0_conferencia.md`.

**Sumário:** B1 Som · B2 Visual · B3 Vibração · B4 Grande final e exemplo calibrado · B5 Valores para implementação (JSON) · B6 Evidência de 2024 a 2026 · B7 Plataformas e acessibilidade · B8 Lei e padrões enganosos

Correspondência com os rascunhos: B1 a B3 eram as seções 11 a 13; B4 traz a 14.4 e a 14.6; B5 era a 18.3. A v1.1 mudou só valores (B1.1, B1.5, B1.6, B2.3, B2.6, B3, B4 e B5); a estrutura é a da v1.0.

A v1.3 (2026-10-20, revisão geral da família de agentes pedida pelo Matheus) não apagou nada da v1.1: o que mudou de fato está marcado como **SUBSTITUÍDO em 2026-10-20** logo abaixo do texto antigo, que fica como histórico. Entraram B1.10 (parecer sobre o som do diário da DEMÉTER), B4.3 (conferência no LifeFit v0.22.0), B6 (evidência de 2024 a 2026), B7 (plataformas e acessibilidade, conferidas em 2026-10-20) e B8 (lei e padrões enganosos). Rótulos de força das fontes, nesta base: **[OFICIAL]** (lei, norma, página do fabricante ou da plataforma, lida na própria fonte), **[SECUNDÁRIA]** (resumo, notícia, escritório de advocacia ou página que reproduz a fonte) e **[NÃO CONFIRMADO]** (não foi possível abrir nem confirmar; o fato fica como estava, com a data da tentativa).

### B1.10 Parecer sobre o som do diário da DEMÉTER (2026-10-20)

Pedido: DEMÉTER v1.2, seção 2 (contrato com o LUDO, item 5) e seção 19.3, e ponto 10 da ficha dela. O protótipo do diário toca dó5 (523 Hz) e sol5 (784 Hz) em onda triângulo, com filtro passa-baixa em 3 kHz e vibração de 20 ms, e a DEMÉTER perguntou se passa do teto de 3,3 kHz da casa.

**Cálculo (medido por cálculo em 2026-10-20, não ouvido):** a onda triângulo tem harmônicos ímpares com amplitude 1/k². Em dó5: 3º em 1.570 Hz (19,1 dB abaixo da fundamental), 5º em 2.616 Hz (28,0 dB abaixo), 7º em 3.663 Hz (33,8 dB abaixo, **acima do teto**), 9º em 4.709 Hz (38,2 dB abaixo, acima do teto). Em sol5: 3º em 2.352 Hz (19,1 dB abaixo), 5º em 3.920 Hz (28,0 dB abaixo, **acima do teto**), 7º em 5.488 Hz (33,8 dB abaixo, acima do teto). Um filtro passa-baixa em 3 kHz de 1ª ordem atenua o 7º de dó5 em cerca de 4,0 dB e o 5º de sol5 em cerca de 4,3 dB (2ª ordem: 5,1 e 5,9 dB): o que passa do teto fica entre 34 e 39 dB abaixo da fundamental, atenuado, não zerado. A DEMÉTER tinha razão.

**Parecer:** (1) gere cada nota só com os harmônicos que cabem abaixo de 3.300 Hz, como o LifeFit faz desde a v0.19.1 (`createPeriodicWave`; B1.1): dó5 com os harmônicos 1, 3 e 5 e sol5 com 1 e 3, com margem de 0,5% para a variação de ±5 cents; (2) o filtro em 3 kHz pode ficar como segurança, mas não substitui o corte por nota; (3) a quinta subindo (dó5 para sol5) é consonante, está na pentatônica de Dó maior e é a mesma dupla do nível 1 do LifeFit (B4.2), então os dois apps soam da mesma família; (4) a vibração de 20 ms está dentro do clique de 10 a 20 ms (B3), opcional e independente do som; (5) é recompensa da escala micro (seção 11 do núcleo): sem partícula, cada nota até 250 ms, ataque de 3 a 4 ms, queda natural, a mesma festa para qualquer conteúdo anotado, e nenhuma em crise ou depois de menção a compensação (regra da DEMÉTER, que o LUDO aplica). Critério de aceite para o Thomas: análise de espectro do som direto sem energia acima de 3.300 Hz além do limiar (hipótese: 60 dB abaixo do pico), e a nota ouvida no aparelho com e sem o filtro sem diferença perceptível.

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

**SUBSTITUÍDO em 2026-10-20** (só a parte que descreve o código; a regra continua a mesma): desde o LifeFit v0.19.1 (commit `b80ce41`, de 2026-10-18, "Escada da recompensa e teto de 3,3 kHz pelo LUDO v1.1"), confirmado no código da v0.22.0 em 2026-10-20, cada nota triângulo é gerada com uma forma de onda própria (`createPeriodicWave`, função `triangleUnder` em `src/lib/reward-sound.ts`) só com os harmônicos ímpares que cabem abaixo de 3.300 Hz, com margem de 0,5% para a variação de ±5 cents; a nota cuja fundamental passa do teto continua descartada, e os parciais de sino acima do teto também. Ou seja, o espectro inteiro do som direto fica abaixo do teto por construção; o eco continua com filtro em 2,4 kHz. Continua sem ser ouvido: confirme de ouvido no aparelho. A tabela diz quantos harmônicos cabem em cada nota da escala do LifeFit (cálculo de 2026-10-20 com a regra do código e a margem de 0,5%; medido por cálculo, não ouvido):

| Nota | Hz | Harmônicos que cabem (com a margem de 0,5%) | Maior harmônico tocado |
| :---- | :---- | :---- | :---- |
| dó4 | 261,6 | 1, 3, 5, 7, 9, 11 | 2.878 Hz |
| mi4 | 329,6 | 1, 3, 5, 7, 9 | 2.967 Hz |
| sol4 | 392,0 | 1, 3, 5, 7 | 2.744 Hz |
| dó5 | 523,3 | 1, 3, 5 | 2.616 Hz |
| ré5 | 587,3 | 1, 3, 5 | 2.937 Hz |
| mi5 | 659,3 | 1, 3 (o 5º, em 3.296 Hz, caberia sem a margem e sai com ela) | 1.978 Hz |
| sol5 | 784,0 | 1, 3 | 2.352 Hz |
| lá5 | 880,0 | 1, 3 | 2.640 Hz |
| dó6 | 1.046,5 | 1, 3 | 3.140 Hz |
| mi6 | 1.318,5 | só a fundamental | 1.319 Hz |
| sol6 | 1.568,0 | só a fundamental | 1.568 Hz |

Consequência a ouvir: mi6 e sol6 viram senos puros, e a tabela de timbres diz que o seno é fraco no alto-falante do celular; o brilho dos níveis 4 e 5 (sol6, ganho 0,03) pode ficar inaudível (hipótese, 2026-10-20). Se o teste de ouvido confirmar, as saídas são subir o ganho do brilho, trocar o brilho por uma nota mais baixa que ainda leve um harmônico (lá5 ou dó6), ou aceitar o brilho quase subliminar; é decisão de calibração, não regra.

### B1.2 Altura e intervalos

- Intervalos consonantes (oitava, quinta, terça maior) e tríade maior subindo soam como "deu certo" para ouvintes acostumados à música ocidental ([Gagnon & Peretz, 2003](https://www.tandfonline.com/doi/abs/10.1080/02699930302279)). Em outra cultura musical, confirme com pessoas do público.
  **SUBSTITUÍDO em 2026-10-20** (a atribuição, não a regra de projeto): Gagnon & Peretz (2003), *Cognition & Emotion* 17(1), p. 25 a 40, estudaram o efeito do **modo** (maior e menor) e do **andamento** (rápido e lento) em julgamentos de "alegre" e "triste" com melodias de teste, e concluíram que o andamento pesa mais que o modo; o estudo não trata de intervalos consonantes nem de tríade subindo. A frase acima vale como inferência de projeto (modo maior e andamento vivo lidos como alegres por ouvintes da música ocidental), não como resultado do estudo. Conferido pelo resumo em 2026-10-20 ([Taylor & Francis](https://www.tandfonline.com/doi/abs/10.1080/02699930302279); o texto integral não abriu nesta sessão) [SECUNDÁRIA].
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

### B1.10 Parecer sobre o som do diário da DEMÉTER (2026-10-20)

Pedido: DEMÉTER v1.2, seção 2 (contrato com o LUDO, item 5) e seção 19.3, e ponto 10 da ficha dela. O protótipo do diário toca dó5 (523 Hz) e sol5 (784 Hz) em onda triângulo, com filtro passa-baixa em 3 kHz e vibração de 20 ms, e a DEMÉTER perguntou se passa do teto de 3,3 kHz da casa.

**Cálculo (medido por cálculo em 2026-10-20, não ouvido):** a onda triângulo tem harmônicos ímpares com amplitude 1/k². Em dó5: 3º em 1.570 Hz (19,1 dB abaixo da fundamental), 5º em 2.616 Hz (28,0 dB abaixo), 7º em 3.663 Hz (33,8 dB abaixo, **acima do teto**), 9º em 4.709 Hz (38,2 dB abaixo, acima do teto). Em sol5: 3º em 2.352 Hz (19,1 dB abaixo), 5º em 3.920 Hz (28,0 dB abaixo, **acima do teto**), 7º em 5.488 Hz (33,8 dB abaixo, acima do teto). Um filtro passa-baixa em 3 kHz de 1ª ordem atenua o 7º de dó5 em cerca de 4,0 dB e o 5º de sol5 em cerca de 4,3 dB (2ª ordem: 5,1 e 5,9 dB): o que passa do teto fica entre 34 e 39 dB abaixo da fundamental, atenuado, não zerado. A DEMÉTER tinha razão.

**Parecer:** (1) gere cada nota só com os harmônicos que cabem abaixo de 3.300 Hz, como o LifeFit faz desde a v0.19.1 (`createPeriodicWave`; B1.1): dó5 com os harmônicos 1, 3 e 5 e sol5 com 1 e 3, com margem de 0,5% para a variação de ±5 cents; (2) o filtro em 3 kHz pode ficar como segurança, mas não substitui o corte por nota; (3) a quinta subindo (dó5 para sol5) é consonante, está na pentatônica de Dó maior e é a mesma dupla do nível 1 do LifeFit (B4.2), então os dois apps soam da mesma família; (4) a vibração de 20 ms está dentro do clique de 10 a 20 ms (B3), opcional e independente do som; (5) é recompensa da escala micro (seção 11 do núcleo): sem partícula, cada nota até 250 ms, ataque de 3 a 4 ms, queda natural, a mesma festa para qualquer conteúdo anotado, e nenhuma em crise ou depois de menção a compensação (regra da DEMÉTER, que o LUDO aplica). Critério de aceite para o Thomas: análise de espectro do som direto sem energia acima de 3.300 Hz além do limiar (hipótese: 60 dB abaixo do pico), e a nota ouvida no aparelho com e sem o filtro sem diferença perceptível.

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

### B1.10 Parecer sobre o som do diário da DEMÉTER (2026-10-20)

Pedido: DEMÉTER v1.2, seção 2 (contrato com o LUDO, item 5) e seção 19.3, e ponto 10 da ficha dela. O protótipo do diário toca dó5 (523 Hz) e sol5 (784 Hz) em onda triângulo, com filtro passa-baixa em 3 kHz e vibração de 20 ms, e a DEMÉTER perguntou se passa do teto de 3,3 kHz da casa.

**Cálculo (medido por cálculo em 2026-10-20, não ouvido):** a onda triângulo tem harmônicos ímpares com amplitude 1/k². Em dó5: 3º em 1.570 Hz (19,1 dB abaixo da fundamental), 5º em 2.616 Hz (28,0 dB abaixo), 7º em 3.663 Hz (33,8 dB abaixo, **acima do teto**), 9º em 4.709 Hz (38,2 dB abaixo, acima do teto). Em sol5: 3º em 2.352 Hz (19,1 dB abaixo), 5º em 3.920 Hz (28,0 dB abaixo, **acima do teto**), 7º em 5.488 Hz (33,8 dB abaixo, acima do teto). Um filtro passa-baixa em 3 kHz de 1ª ordem atenua o 7º de dó5 em cerca de 4,0 dB e o 5º de sol5 em cerca de 4,3 dB (2ª ordem: 5,1 e 5,9 dB): o que passa do teto fica entre 34 e 39 dB abaixo da fundamental, atenuado, não zerado. A DEMÉTER tinha razão.

**Parecer:** (1) gere cada nota só com os harmônicos que cabem abaixo de 3.300 Hz, como o LifeFit faz desde a v0.19.1 (`createPeriodicWave`; B1.1): dó5 com os harmônicos 1, 3 e 5 e sol5 com 1 e 3, com margem de 0,5% para a variação de ±5 cents; (2) o filtro em 3 kHz pode ficar como segurança, mas não substitui o corte por nota; (3) a quinta subindo (dó5 para sol5) é consonante, está na pentatônica de Dó maior e é a mesma dupla do nível 1 do LifeFit (B4.2), então os dois apps soam da mesma família; (4) a vibração de 20 ms está dentro do clique de 10 a 20 ms (B3), opcional e independente do som; (5) é recompensa da escala micro (seção 11 do núcleo): sem partícula, cada nota até 250 ms, ataque de 3 a 4 ms, queda natural, a mesma festa para qualquer conteúdo anotado, e nenhuma em crise ou depois de menção a compensação (regra da DEMÉTER, que o LUDO aplica). Critério de aceite para o Thomas: análise de espectro do som direto sem energia acima de 3.300 Hz além do limiar (hipótese: 60 dB abaixo do pico), e a nota ouvida no aparelho com e sem o filtro sem diferença perceptível.

---

## B3. VIBRAÇÃO (HÁPTICA)

- **Web:** `navigator.vibrate(padrão)` alterna vibra e pausa em milissegundos ([MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate)). O suporte varia por navegador e aparelho (o Safari do iPhone não tinha a função na última conferência; confira a tabela do MDN), e aparelhos Android de entrada vibram de forma irregular. Detecte na hora e siga sem vibrar; nada de gambiarra. Na web, só padrões curtos de confirmação; escadas hápticas completas ficam para o app nativo.
- **Suporte da web, conferido em 2026-10-20** nos dados de compatibilidade do MDN ([browser-compat-data, `api/Navigator.json`](https://github.com/mdn/browser-compat-data), lidos no repositório) e na [página do MDN](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/vibrate) [OFICIAL]. **Safari e Safari do iPhone: sem suporte** (a frase "não tinha a função na última conferência", acima, fica SUBSTITUÍDA em 2026-10-20 por "continua sem a função"). Chrome desde a versão 32, e desde a 60 só dentro de um gesto da pessoa (ativação de usuário "pegajosa"); desde a 55 não funciona em iframe de outra origem. Firefox para computador teve a função da versão 16 até a 128 e a tirou na 129. **Firefox para Android, desde a 79, devolve `true` e não vibra** (decisão do navegador, por abuso). WebView do Android desde a 4.4.3. O modo silencioso ou "não perturbe" do aparelho pode suprimir a vibração. Consequência para a regra: "detectar na hora" não garante vibração, porque a função pode existir e não fazer nada; por isso a vibração nunca carrega informação sozinha (sempre há texto e imagem), e o critério de aceite da versão sem estímulo (seção 11 do núcleo) é o que protege. `navigator.vibrate(0)` ou `navigator.vibrate([])` cancela o padrão em andamento.
- **Como ler um padrão:** os números alternam vibrar e parar, começando por vibrar. `[25, 25, 25, 25, 25, 25, 25, 25, 50]` são cinco pulsos (quatro de 25 ms e um de 50 ms) com pausas de 25 ms, não nove pulsos. Ao passar um padrão para o nativo, conte os pulsos assim.
- **Nativo:** no iOS, os geradores de feedback do sistema (impacto, seleção e notificação de sucesso) e o Core Haptics para padrões próprios; no Android, `VibrationEffect` e as constantes de feedback háptico do sistema. Prefira os padrões do sistema quando existirem.
- **Princípios:** menos é mais. Um clique costuma ficar entre 10 e 20 ms (alvo de calibração; o atuador de cada aparelho muda a sensação); vibração longa ou "zumbida" soa barata, e entre zumbido e nada, escolha nada ([Android](https://developer.android.com/develop/ui/views/haptics/haptics-principles)). O mesmo padrão sempre com o mesmo significado, junto com o som e a imagem, e sempre opcional ([Apple HIG](https://developer.apple.com/design/human-interface-guidelines/playing-haptics)).
- **Sincronia:** cada pulso cai no início de uma nota, então pulso mais pausa é igual ao espaço entre notas. Com notas a cada 65 ms: 18 ms vibrando e 47 ms parado, repetido (calibração do LifeFit, não medição). No código do LifeFit v0.19.0 isso vale nos níveis 1, 2 e 5; nos níveis 3 e 4 o pulso se repete a cada 60 e 55 ms contra notas a cada 65 e 60 ms, e no último pulso a diferença chega a 15 ms (provavelmente imperceptível; não testado). Pular ou sair cancela as vibrações pendentes (na web, `navigator.vibrate(0)`).
- **Reconferência em 2026-10-20** (LifeFit v0.22.0, commit `398ee2d`): os padrões de vibração e os espaços entre notas não mudaram desde a v0.19.0; a diferença dos níveis 3 e 4 continua, e continua sem teste de percepção.
- **Evidência:** vibrações de enfeite melhoraram a experiência num estudo com 38 jogadores de versões do Breakout; o estudo não valida os milissegundos nem efeitos de saúde desta receita ([Waterloo](https://uwaterloo.ca/haptic-experience-lab/projects/juicy-haptic-design-vibrotactile-embellishments-can-improve)).

### B1.10 Parecer sobre o som do diário da DEMÉTER (2026-10-20)

Pedido: DEMÉTER v1.2, seção 2 (contrato com o LUDO, item 5) e seção 19.3, e ponto 10 da ficha dela. O protótipo do diário toca dó5 (523 Hz) e sol5 (784 Hz) em onda triângulo, com filtro passa-baixa em 3 kHz e vibração de 20 ms, e a DEMÉTER perguntou se passa do teto de 3,3 kHz da casa.

**Cálculo (medido por cálculo em 2026-10-20, não ouvido):** a onda triângulo tem harmônicos ímpares com amplitude 1/k². Em dó5: 3º em 1.570 Hz (19,1 dB abaixo da fundamental), 5º em 2.616 Hz (28,0 dB abaixo), 7º em 3.663 Hz (33,8 dB abaixo, **acima do teto**), 9º em 4.709 Hz (38,2 dB abaixo, acima do teto). Em sol5: 3º em 2.352 Hz (19,1 dB abaixo), 5º em 3.920 Hz (28,0 dB abaixo, **acima do teto**), 7º em 5.488 Hz (33,8 dB abaixo, acima do teto). Um filtro passa-baixa em 3 kHz de 1ª ordem atenua o 7º de dó5 em cerca de 4,0 dB e o 5º de sol5 em cerca de 4,3 dB (2ª ordem: 5,1 e 5,9 dB): o que passa do teto fica entre 34 e 39 dB abaixo da fundamental, atenuado, não zerado. A DEMÉTER tinha razão.

**Parecer:** (1) gere cada nota só com os harmônicos que cabem abaixo de 3.300 Hz, como o LifeFit faz desde a v0.19.1 (`createPeriodicWave`; B1.1): dó5 com os harmônicos 1, 3 e 5 e sol5 com 1 e 3, com margem de 0,5% para a variação de ±5 cents; (2) o filtro em 3 kHz pode ficar como segurança, mas não substitui o corte por nota; (3) a quinta subindo (dó5 para sol5) é consonante, está na pentatônica de Dó maior e é a mesma dupla do nível 1 do LifeFit (B4.2), então os dois apps soam da mesma família; (4) a vibração de 20 ms está dentro do clique de 10 a 20 ms (B3), opcional e independente do som; (5) é recompensa da escala micro (seção 11 do núcleo): sem partícula, cada nota até 250 ms, ataque de 3 a 4 ms, queda natural, a mesma festa para qualquer conteúdo anotado, e nenhuma em crise ou depois de menção a compensação (regra da DEMÉTER, que o LUDO aplica). Critério de aceite para o Thomas: análise de espectro do som direto sem energia acima de 3.300 Hz além do limiar (hipótese: 60 dB abaixo do pico), e a nota ouvida no aparelho com e sem o filtro sem diferença perceptível.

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

**SUBSTITUÍDO em 2026-10-20** (a parte "seus harmônicos passam do teto, como os das notas da escada"): desde a v0.19.1, as notas da escada e o brilho são gerados só com os harmônicos abaixo do teto (B1.1); o brilho em sol6 fica só com a fundamental, um seno puro de 1.568 Hz a 0,03 de ganho (hipótese de 2026-10-20: pode ficar inaudível no alto-falante do celular; confirmar de ouvido). Os sinos continuam como descritos acima.

**Escada no LifeFit.** O código (`exerciseLevel`) usa teto fixo 5, não o min(5, N−1) da seção 11 do núcleo. Os dois coincidem de 6 blocos para cima; com 3 ou 4 blocos, o app sobe mais rápido (3 blocos: níveis 1 e 5; 4 blocos: 1, 3 e 5; pela regra do núcleo, 1 e 2; 1, 2 e 3). Vale a regra do núcleo; a diferença está registrada como achado na conferência. O arredondamento é o mesmo (0,5 para cima).

**SUBSTITUÍDO em 2026-10-20:** desde o LifeFit v0.19.1 (commit `b80ce41`, de 2026-10-18), confirmado no código da v0.22.0, `exerciseLevel` usa o teto min(5, N − 1) com `Math.round` (0,5 para cima), igual à seção 11 do núcleo: 3 blocos dão níveis 1 e 2 e o final; 4 blocos, 1, 2 e 3 e o final. O teste `src/lib/reward-sound.test.ts` cobre as escadas de 1, 2, 3, 5 e 9 blocos ([1], [1, 2], [1, 2, 3], [1, 2, 3, 4, 5] e [1, 2, 2, 3, 3, 4, 4, 5, 5]), e o comentário do código cita "LUDO v1.1, seção 11". O achado 3 da conferência da v0.19.0 está fechado.

### B4.3 Conferência no LifeFit v0.22.0 (2026-10-20)

Só leitura, commit `398ee2d` (2026-10-19, "v0.22.0: receitas com carrossel, foto em cada etapa e regra da receita completa"). Sons, confete e escada não mudaram desde a v0.19.1; a calibração continua a da v0.17.1, e os valores de B4.2 e B5 valem para a v0.22.0. Resumo (detalhe em `LIFEFIT_v0_22_0_conferencia.md`):

| Achado da conferência da v0.19.0 | Situação em 2026-10-20 |
| :---- | :---- |
| 1. Sequência diária que zera sem perdão (bloqueante pela seção 4) | **Continua.** `private.current_streak` segue diária e sem congelamento; as conquistas "Uma semana firme" e "Um mês firme" dependem dela; a tela de conquistas mostra "0 dia(s) seguidos". O `CLAUDE.md` do LifeFit diz "nada de ranking nem vergonha pelo que faltou" |
| 2. Harmônicos acima de 3,3 kHz | **Corrigido na v0.19.1** (corte por nota; B1.1) |
| 3. Escada de treinos curtos com teto fixo 5 | **Corrigido na v0.19.1** (min(5, N − 1); seção 11) |
| 4. Ranking com entrada marcada | **Continua.** Caixa "Aparecer no ranking semanal" pré-marcada (`defaultChecked`) e padrão `true` no banco; posição por pontos absolutos; aba "Ranking" na comunidade. Contradiz o `CLAUDE.md` do próprio LifeFit ("nada de ranking") e o contrato do Thomas (seção 1.1, item 3: "desligado por padrão") |
| 5. Meta de movimento igual para todos | **Continua** (7.000 passos ou 30 minutos ativos); é pergunta ao profissional responsável, não erro |
| 6. Vibração e nota fora de sincronia nos níveis 3 e 4 | **Continua** (até 15 ms; provavelmente imperceptível; não testado) |

Observações novas de 2026-10-20: (a) as notificações têm três ritmos (`pouco`: até 4 convites por dia com 120 minutos entre eles; `normal`: 8 e 60 minutos; `bastante`: 14 e 30 minutos; `src/lib/assistant/reminders.ts`, função `pace`), com trava no servidor e nenhum envio fora do horário em que a pessoa está acordada, mas o **padrão é `bastante`** (migration `20261016001200_notificacoes.sql`); lembretes de tarefa, da equipe e da hora da academia ficam fora do teto. O LUDO recomenda padrão `pouco` (13.3 do núcleo: "até uma por dia" quando o dono não disser), e para menor de idade o padrão mais protetivo é exigência do ECA Digital (B8); (b) na festa do fim do treino, o botão "Contar como foi" fica desabilitado enquanto o treino grava e o link de sair só aparece depois de gravado: numa gravação lenta a pessoa fica presa na festa (a regra do núcleo é "Pular" e "Continuar" desde o primeiro quadro); a falha reabilita o botão. Severidade média; (c) marcos `[1, 5, 10, 25, 50, 100, 150, 200, 300, 500]`, tela final na ordem do núcleo, toque que pula, frase para leitor de tela e nenhum confete com movimento reduzido: conferem.

### B1.10 Parecer sobre o som do diário da DEMÉTER (2026-10-20)

Pedido: DEMÉTER v1.2, seção 2 (contrato com o LUDO, item 5) e seção 19.3, e ponto 10 da ficha dela. O protótipo do diário toca dó5 (523 Hz) e sol5 (784 Hz) em onda triângulo, com filtro passa-baixa em 3 kHz e vibração de 20 ms, e a DEMÉTER perguntou se passa do teto de 3,3 kHz da casa.

**Cálculo (medido por cálculo em 2026-10-20, não ouvido):** a onda triângulo tem harmônicos ímpares com amplitude 1/k². Em dó5: 3º em 1.570 Hz (19,1 dB abaixo da fundamental), 5º em 2.616 Hz (28,0 dB abaixo), 7º em 3.663 Hz (33,8 dB abaixo, **acima do teto**), 9º em 4.709 Hz (38,2 dB abaixo, acima do teto). Em sol5: 3º em 2.352 Hz (19,1 dB abaixo), 5º em 3.920 Hz (28,0 dB abaixo, **acima do teto**), 7º em 5.488 Hz (33,8 dB abaixo, acima do teto). Um filtro passa-baixa em 3 kHz de 1ª ordem atenua o 7º de dó5 em cerca de 4,0 dB e o 5º de sol5 em cerca de 4,3 dB (2ª ordem: 5,1 e 5,9 dB): o que passa do teto fica entre 34 e 39 dB abaixo da fundamental, atenuado, não zerado. A DEMÉTER tinha razão.

**Parecer:** (1) gere cada nota só com os harmônicos que cabem abaixo de 3.300 Hz, como o LifeFit faz desde a v0.19.1 (`createPeriodicWave`; B1.1): dó5 com os harmônicos 1, 3 e 5 e sol5 com 1 e 3, com margem de 0,5% para a variação de ±5 cents; (2) o filtro em 3 kHz pode ficar como segurança, mas não substitui o corte por nota; (3) a quinta subindo (dó5 para sol5) é consonante, está na pentatônica de Dó maior e é a mesma dupla do nível 1 do LifeFit (B4.2), então os dois apps soam da mesma família; (4) a vibração de 20 ms está dentro do clique de 10 a 20 ms (B3), opcional e independente do som; (5) é recompensa da escala micro (seção 11 do núcleo): sem partícula, cada nota até 250 ms, ataque de 3 a 4 ms, queda natural, a mesma festa para qualquer conteúdo anotado, e nenhuma em crise ou depois de menção a compensação (regra da DEMÉTER, que o LUDO aplica). Critério de aceite para o Thomas: análise de espectro do som direto sem energia acima de 3.300 Hz além do limiar (hipótese: 60 dB abaixo do pico), e a nota ouvida no aparelho com e sem o filtro sem diferença perceptível.

---

## B5. VALORES PARA IMPLEMENTAÇÃO (JSON)

```json
{
  "versao_esquema": "1.1",
  "fonte": "LifeFit v0.19.0, commit 18f795e, medido no código (calibração da v0.17.1)",
  "conferencia_2026_10_20": "LifeFit v0.22.0, commit 398ee2d: valores iguais aos da v0.19.0; harmonicos cumprido pelo codigo desde a v0.19.1 (commit b80ce41)",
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

**SUBSTITUÍDO em 2026-10-20** (a frase "A chave `harmonicos` é requisito da v1.0 (B1.1) que o código ainda não cumpre"): o LifeFit cumpre `harmonicos` desde a v0.19.1 (B1.1), e a chave `conferencia_2026_10_20` registra a reconferência na v0.22.0. `versao_esquema` continua "1.1" porque nenhuma chave do esquema mudou de sentido; a chave nova é informativa e pode ser ignorada por quem implementa.

---

## B6. EVIDÊNCIA DE 2024 A 2026 (conferida em 2026-10-20)

Tudo aqui foi conferido pelo resumo ou por página secundária, porque os sites das editoras (ScienceDirect, OUP, Taylor & Francis, PubMed, JMIR) não abriram nesta sessão; a busca na web trouxe os resumos. Rótulo de força em cada fato. Nenhum destes estudos valida a receita sensorial desta base (notas, milissegundos, partículas, vibração): eles tratam de gamificação em geral, e a regra do núcleo continua: promessa de resultado é proibida (seção 19), e a métrica honesta é a ação.

### B6.1 Atividade física

- **Apps com e sem gamificação, 36 ensaios randomizados** (EClinicalMedicine 2024;76:102798): +489 passos por dia (IC 95% de 64 a 914) a favor dos apps gamificados; efeito pequeno ([ScienceDirect](https://www.sciencedirect.com/science/article/pii/S2589537024003778), resumo) [SECUNDÁRIA].
- **Pessoas com doença cardiovascular, 6 ensaios** (JMIR Serious Games 2025;13:e64410): g = 0,32 (IC 95% de 0,19 a 0,45; intervalo de predição de 0,02 a 0,62), cerca de 697 passos por dia; no acompanhamento depois da intervenção, g = 0,20 com intervalo de predição cruzando zero: o efeito encolhe quando a intervenção para ([JMIR](https://www.sciencedirect.com/org/science/article/pii/S2291927925000145), resumo) [SECUNDÁRIA].
- **Idosos, 8 ensaios, 1.454 pessoas** (Chen, Jang, Li, Zong e Yu, JMIR Aging 2025;8:e78686): intervenções gamificadas por celular aumentaram passos e minutos de atividade moderada a vigorosa ([JMIR Aging](https://aging.jmir.org/2025/1/e78686), resumo) [SECUNDÁRIA]. É a primeira evidência agregada com idosos que esta base registra; não testa a escada nem a receita sensorial, e a seção 9.3 do núcleo (adaptar a cada pessoa) continua valendo.
- **Revisão ampla com idosos, 75 estudos** (Hong & Choi, Gerontechnology): a gamificação aumenta engajamento e adesão de idosos; para desempenho, saúde e bem-estar a evidência é mista ([Gerontechnology](https://journal.gerontechnology.org/currentIssueContent.aspx?aid=4979), resumo) [SECUNDÁRIA; ano de publicação não confirmado].
- **Crianças e adolescentes:** um preprint de 2025 com 8 estudos e 569 participantes relata diferença média padronizada de 0,64 para atividade física ([ResearchGate](https://www.researchgate.net/publication/394112554_Effectiveness_of_Gamification_Interventions_to_Improve_Physical_Activity_and_Sedentary_Behavior_in_Children_and_Adolescents_Systematic_Review_and_Meta-Analysis_Preprint)) [NÃO CONFIRMADO: preprint sem revisão por pares, só o resumo, 2026-10-20]. Bravo-Aparicio e colegas (2025), videogames ativos e prazer em idosos: resultado agregado não visto [NÃO CONFIRMADO, 2026-10-20].
- **Leitura do LUDO:** a gamificação ajuda um pouco e enquanto dura. Planeje o que acontece quando a novidade passa (seção 9.3, Koivisto & Hamari) e meça a ação, não a promessa.

### B6.2 Saúde mental

- **Apps para depressão, 38 estudos, 8.110 pessoas** (Six e colegas, JMIR Mental Health 2021;8(11):e32199): efeito pequeno dos apps em geral (g = −0,27); a presença de gamificação não previu o resultado (P = 0,38) nem a adesão (P = 0,40) ([JMIR Mental Health](https://mental.jmir.org/2021/11/e32199), resumo) [SECUNDÁRIA]. Reforça a regra do núcleo: em saúde mental, premiar a ação de cuidado, nunca o humor, e considerar não gamificar.
- **Jovens, preprint de 2026** (27 estudos, N = 28.777, g = −0,28) [NÃO CONFIRMADO: preprint, só o resumo, 2026-10-20].
- **"Lacuna entre engajamento e eficácia"** (revisão de 2026 na revista *Information*): mais uso do app não produz melhor resultado terapêutico de forma confiável, e perseguir engajamento pela gamificação pode não ajudar e levanta questões éticas (resumo pela busca; URL não guardada) [SECUNDÁRIA]. É o mesmo princípio da seção 14 do núcleo: tempo de tela não é métrica de sucesso.

### B6.3 Sequências (streaks)

- **Silverman & Barasch, "On or Off Track: How (Broken) Streaks Affect Consumer Decisions"**, Journal of Consumer Research, 2023: a sequência engaja enquanto intacta e a quebra derruba o esforço ([Universidade do Colorado](https://www.colorado.edu/business/faculty-research/2023/04/19/or-track-how-broken-streaks-affect-consumer-decisions)) [SECUNDÁRIA]. Já citada na seção 9.1 do núcleo.
- **Experimento de campo com o app "one sec"** (relatado em 2025 e 2026): destacar a sequência positiva motivou a manter, e destacar a negativa ajudou a quebrar padrões indesejados; mas o feedback de sequência criou metas que concorreram com o objetivo original da pessoa (resumo pela busca; autoria e URL não guardadas) [SECUNDÁRIA no resumo; NÃO CONFIRMADO no detalhe].
- **Congelamento de sequência:** os números do Duolingo são relato da empresa, não estudo controlado; em 2026-10-20 não achei estudo controlado sobre congelamentos. A regra do núcleo (sequência semanal com perdão, nunca zerar sem aviso) continua como decisão de projeto pela regra mais protetora, não como resultado de pesquisa.

### B6.4 Fontes antigas reconferidas (ponto 9 da ficha)

- **Nunes & Drèze 2006**, Journal of Consumer Research 32(4), p. 504 a 512 ("The Endowed Progress Effect"): 300 cartões de fidelidade de um lava-rápido, em abril de 2004; cartão de 10 casas com 2 carimbos dados contra cartão de 8 casas vazio (mesma distância até o prêmio): 34% contra 19% completaram em 9 meses; a persistência acompanha o progresso relativo, e um motivo para o "presente" aumenta o efeito (resumo e páginas que reproduzem o estudo; a OUP não abriu) [SECUNDÁRIA]. Confirma o uso na seção 9.1 (progresso dotado).
- **Gagnon & Peretz 2003:** ver B1.2 (SUBSTITUÍDO em 2026-10-20).
- **Kao 2020**, Entertainment Computing, vol. 34 ([DOI 10.1016/j.entcom.2020.100359](https://doi.org/10.1016/j.entcom.2020.100359); resumo pelo Semantic Scholar): quatro versões de um jogo (nenhum, médio, alto e extremo "juice"); médio e alto superaram nenhum e extremo em experiência, motivação intrínseca, tempo de jogo e desempenho [SECUNDÁRIA]. Confirma a leitura do núcleo (seção 10: qualidade acima de quantidade; o extremo piora). Trabalho posterior do mesmo grupo (CHI 2024, segundo a busca): "juice" ligado ao sucesso real da pessoa aumentou os motivos para jogar; amplificação sem relação com o desempenho reduziu [SECUNDÁRIA no resumo; NÃO CONFIRMADO no detalhe].

---

## B7. PLATAFORMAS E ACESSIBILIDADE (conferidas em 2026-10-20)

### B7.1 WCAG 2.2: os critérios que a recompensa sensorial toca

Textos lidos no repositório oficial do W3C ([w3c/wcag](https://github.com/w3c/wcag), pastas `understanding/22/` e os textos dos critérios) em 2026-10-20, porque o site w3.org não abriu nesta sessão [OFICIAL]. A WCAG 2.2 é Recomendação do W3C desde 5 de outubro de 2023 e foi republicada em 12 de dezembro de 2024 com correções editoriais ([W3C WAI, notícia](https://www.w3.org/WAI/news/2024-12-12/wcag2updates/), resumo pela busca) [SECUNDÁRIA].

| Critério | Nível | O que exige | Onde entra no LUDO |
| :---- | :---- | :---- | :---- |
| 1.4.2 Controle de áudio | A | Áudio que começa sozinho e dura mais de 3 s precisa de pausa ou parada, ou de controle de volume independente do sistema | Grande final até cerca de 3 s (B1.7); som desligável com controle visível (seção 12) |
| 1.4.6 Contraste reforçado | AAA | 7:1 para texto; 4,5:1 para texto grande | Alvo com idosos (B2.1) |
| 2.2.2 Pausar, parar, ocultar | A | Movimento ou piscar que começa sozinho, dura mais de 5 s e aparece junto com outro conteúdo precisa de pausa, parada ou ocultação | Festa de 3 a 4 s (B2.2), laço que para sozinho (B2.3) e saída desde o primeiro quadro (seção 11) |
| 2.3.1 Três flashes ou abaixo do limiar | A | Nada pisca mais de três vezes em qualquer intervalo de um segundo, ou fica abaixo dos limiares geral e de vermelho; vale para a página inteira | B2.5 |
| 2.3.3 Animação por interação | AAA | Animação disparada por interação pode ser desligada, salvo quando essencial | `prefers-reduced-motion` e controle próprio de movimento (seção 12) |
| 2.5.8 Tamanho do alvo (mínimo) | AA, novo na 2.2 | Alvo de 24 por 24 px CSS, com exceções (espaçamento, alvo equivalente, texto em linha, agente de usuário, essencial) | "Pular" e "Continuar" grandes e focáveis (seção 11) |
| 4.1.3 Mensagens de status | AA | Mudança de status é anunciada pela tecnologia assistiva sem receber foco | Frase do leitor de tela na festa (B2.6) e anúncio sem roubar o foco (caso 9 da bateria) |

### B7.2 `prefers-reduced-motion`

Página do MDN lida no repositório `mdn/content` em 2026-10-20 [OFICIAL]: a consulta de mídia é "Baseline, amplamente disponível" desde janeiro de 2020. Onde a pessoa liga: no iPhone e iPad, Ajustes > Acessibilidade > Movimento > Reduzir movimento; no Android 9 e posteriores, Configurações > Acessibilidade > Remover animações; há opção equivalente no macOS, no Windows e nos ambientes Linux. É detecção, não garantia: a pessoa pode não conhecer a opção, por isso o app tem controle próprio de movimento (seção 12). O LifeFit lê a consulta (`REDUCED` em `exercise-stage.tsx`) e tira o confete, mas não tem o controle próprio.

### B7.3 Vibração

Ver B3 (suporte conferido em 2026-10-20). Resumo: Safari do iPhone não vibra; Firefox para Android diz que vibra e não vibra; Chrome só dentro de um gesto. A vibração é sempre enfeite opcional, nunca informação.

### B7.4 Notificações e lojas

- **Apple, App Review Guidelines, 4.5.4** (página lida em 2026-10-20) [OFICIAL]: a notificação push não pode ser exigida para o app funcionar; não pode levar informação sensível, pessoal ou confidencial; e não pode ser usada para promoção ou marketing direto, a menos que a pessoa tenha aceitado de forma explícita, com linguagem clara, e possa desligar. A regra 13.3 do núcleo já é mais estrita (nenhuma culpa, nada à noite, desligar com um toque).
- **Android 13 (API 33) e posteriores** ([developer.android.com](https://developer.android.com/develop/ui/views/notifications/notification-permission), lido em 2026-10-20) [OFICIAL]: permissão de execução `POST_NOTIFICATIONS`; sem ela, nada é mostrado. A recomendação do Android é pedir em contexto, depois de a pessoa entender para que serve, não na abertura do app.
- **Web Push no iPhone e no iPad:** só a partir do iOS e iPadOS 16.4 e só para app web adicionado à tela de início (manifesto com `display` standalone ou fullscreen), com o pedido de permissão dentro de um gesto da pessoa (documentação de fornecedores de push; a página do WebKit não abriu nesta sessão) [SECUNDÁRIA]. No LifeFit, Web Push com VAPID opcional (`CLAUDE.md` do LifeFit).

### B7.5 Háptica nativa

Apple, Human Interface Guidelines, "Playing haptics" (versão Markdown da página, lida em 2026-10-20) [OFICIAL]: usar os padrões do sistema com o significado que eles já têm; manter a consistência (o mesmo padrão para o mesmo significado); complementar som e imagem com intensidade e nitidez compatíveis e sincronizadas; evitar excesso; preferir toques curtos; permitir desligar. Android, "Haptics design principles" (lida em 2026-10-20) [OFICIAL]: háptica clara, rica ou zumbida; "entre háptica zumbida e nenhuma, escolha nenhuma". Os dois conjuntos já estão resumidos em B3; nada mudou de sentido.

---

## B8. LEI E PADRÕES ENGANOSOS (Brasil, conferido em 2026-10-20)

O LUDO não decide lei: o MURDOCK decide (núcleo, seção 2.2). Esta subseção existe para o LUDO saber o que perguntar e para não desenhar o que a lei já proíbe. O Planalto, o Senado, a Câmara e o Diário Oficial não abriram nesta sessão; o que está marcado [OFICIAL via MURDOCK] veio da base de conhecimento do MURDOCK v1.1 (seção J2, conferida por ele no Planalto em 2026-10-19), e o resto é [SECUNDÁRIA]. Em peça formal, o MURDOCK reconfere o texto literal.

### B8.1 ECA Digital (Lei 15.211, de 17 de setembro de 2025)

- **Vigência:** desde 17/03/2026 (art. 41-A, incluído pela Lei 15.352/2026) [OFICIAL] (conferido em 2026-10-24: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm, art. 41-A, "Esta Lei entra em vigor em 17 de março de 2026.", redação da Lei 15.352/2026; a Legjur também confirma). Fiscalização efetiva prevista para janeiro de 2027 ([Mayer Brown, abril de 2026](https://www.mayerbrown.com/pt/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies)) [SECUNDÁRIA].
- **Âmbito (art. 1º):** produto ou serviço de tecnologia da informação direcionado a crianças e adolescentes **ou de acesso provável** por eles (atratividade, facilidade de acesso ou risco significativo), onde quer que seja operado [OFICIAL via MURDOCK]. Um app de saúde que aceita menores entra, com aplicação graduada pelo porte e pelo risco (art. 39).
- **Art. 2º, IV, caixa de recompensa:** funcionalidade de jogo eletrônico que permite comprar, mediante pagamento, itens virtuais consumíveis ou vantagens aleatórias, sem conhecimento prévio do conteúdo nem garantia de utilidade (pagamento, aleatoriedade e expectativa de vantagem) ([jus.com.br](https://jus.com.br/artigos/114033/loot-boxes-e-a-regulacao-juridica-das-microtransacoes-em-jogos-eletronicos-necessidade-de-protecao-ao-consumidor) e Nota Técnica MJ 55/2026) [OFICIAL] (conferido em 2026-10-24: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm; "funcionalidade disponível em certos jogos eletrônicos que permite a aquisição, mediante pagamento" de itens virtuais ou vantagens aleatórias, sem conhecimento prévio do conteúdo).
- **Art. 20:** "São vedadas as caixas de recompensa (loot boxes) oferecidas em jogos eletrônicos direcionados a crianças e a adolescentes ou de acesso provável por eles, nos termos da respectiva classificação indicativa." ([Vade Mecum Previdenciário](https://www.vademecumprevidenciario.com.br/legislacao/art/lei_00152112025-20) e [Legjur](https://www.legjur.com/legislacao/art/lei_00152112025-20) reproduzem o texto; o Planalto não abriu) [OFICIAL] (conferido em 2026-10-24 no Planalto: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm). Leitura do LUDO: a vedação da lei é da caixa paga e aleatória; o LUDO vai além e veta recompensa aleatória para crianças mesmo sem pagamento (seção 9.2 do núcleo), por regra própria, não por lei.
- **Arts. 6º e 8º:** dever de não adotar design que induza uso compulsivo; **art. 7º:** configuração padrão mais protetiva; **art. 17:** ferramentas de supervisão parental (inclusive limitar e monitorar o tempo de uso, inciso IV; regulamento no § 1º e melhor interesse no § 2º; [Legjur, art. 17](https://www.legjur.com/legislacao/art/lei_00152112025-17)); **art. 18:** configurações-padrão no nível mais protetivo, com limitação de notificações e de recompensas, geolocalização e recomendações restritas; **arts. 22 e 26:** sem perfilamento de menor para publicidade; **art. 35:** sanções (advertência, multa de até 10% do faturamento, limitada a R$ 50 milhões por infração; suspensão e proibição só pelo Judiciário); **art. 39:** aplicação graduada [OFICIAL via MURDOCK para o conjunto; o texto literal do art. 18 não foi obtido por mim: NÃO CONFIRMADO no literal, tentativa de 2026-10-20]. **SUBSTITUÍDO em 2026-10-24** pelo item logo abaixo: o conteúdo atribuído ao art. 18 está no art. 17, § 4º; o art. 18 trata das ferramentas de supervisão parental.
- **Arts. 6º, 7º, 8º, 17, 18, 22, 26, 35 e 39, lidos no Planalto em 2026-10-24 [OFICIAL]** (https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm): **art. 6º:** medidas razoáveis, desde a concepção e ao longo da operação, para prevenir e mitigar riscos (exploração, violência, indução a comportamento nocivo, publicidade predatória, pornografia). **Art. 7º:** "garantir, por padrão, a configuração no modelo mais protetivo disponível em relação à privacidade". **Art. 8º, IV:** "desenvolver desde a concepção e adotar por padrão configurações que evitem o uso compulsivo". **Art. 17, caput e IV:** ferramentas acessíveis de supervisão parental, inclusive "limitar e monitorar o tempo de uso". **Art. 17, § 4º:** "As configurações-padrão das ferramentas de supervisão parental deverão adotar o mais alto nível de proteção disponível", com, entre outras garantias: II, evitar ou conter o que estende o uso artificialmente, como reprodução automática, "recompensas pelo tempo de uso" e "notificações e outros recursos que possam resultar em uso excessivo"; III, ferramentas para acompanhar se o uso é saudável; IV, ver e limitar o tempo de uso na hora; V, controle sobre recomendação personalizada, com opção de desligar; VI, restringir geolocalização e avisar antes de rastrear (incisos VII a IX não lidos). **Art. 18:** as ferramentas de supervisão parental devem permitir aos pais: I, ver e gerenciar conta e privacidade; II, restringir compras; III, identificar os adultos com quem a criança fala; IV, ver métricas do tempo total de uso; V, ligar e desligar salvaguardas; VI, tudo em português; § 1º, informação clara, adequada à idade, sem incentivar desligar salvaguardas; § 2º, vedado manipular a interface para comprometer a autonomia ou a escolha, "especialmente se resultar no enfraquecimento das ferramentas de supervisão parental". **Art. 22:** vedado perfilamento para publicidade a criança e adolescente (inclusive análise emocional e realidade aumentada ou virtual). **Art. 26:** vedado criar perfil comportamental de criança e adolescente para publicidade. **Art. 35:** advertência com até 30 dias para corrigir; multa de até 10% do faturamento do grupo no Brasil (sem faturamento, R$ 10 a R$ 1.000 por usuário cadastrado), limitada a R$ 50 milhões por infração; suspensão temporária; proibição (quem aplica a suspensão e a proibição não foi lido nesta rodada). **Art. 39:** os arts. 6º, 17, 18, 19, 20, 27, 28, 29, 31, 32 e 40 se aplicam conforme o produto, o grau de intervenção no conteúdo, o número de usuários e o porte. **Leitura para o LUDO:** o limite de notificações e de recompensa por tempo de uso para menor vem do art. 17, § 4º, II (configuração-padrão da supervisão parental), somado ao art. 8º, IV (uso compulsivo); a consequência abaixo não muda, só a remissão.
- **Decreto 12.880, de 18/03/2026:** regulamenta a lei; o art. 23 exige medidas efetivas (verificação de idade) para impedir o acesso de menores a caixas de recompensa, ou uma versão sem a funcionalidade ([Mayer Brown](https://www.mayerbrown.com/pt/insights/publications/2026/04/enforcement-of-brazils-eca-digital-introduces-new-obligations-for-companies); Nota Técnica MJ 55/2026) [SECUNDÁRIA].
- **Aplicação em 2026:** a Nota Técnica 55/2026 do Ministério da Justiça (outubro de 2026) pediu à ANPD que monitore jogos com caixas de recompensa que não implementaram verificação de idade ([gov.br/mj](https://www.gov.br/mj/pt-br/assuntos/noticias-1/mjsp-pede-a-anpd-que-monitore-jogos-eletronicos-com-caixas-de-recompensa-que-nao-implementaram-verificacao-de-idade/NotaTcnican55.pdf); o PDF não abriu) [SECUNDÁRIA]; a 1ª Vara da Infância e da Juventude do DF (TJDFT, 16/06/2026) condenou a Riot Games a R$ 15 milhões por dano moral coletivo pela oferta de caixas de recompensa a menores [SECUNDÁRIA].
- **Consequência para o LUDO** (menor de idade ou app de acesso provável): nenhuma caixa de recompensa, paga ou gratuita; notificações e recompensas no nível mais protetivo por padrão (menos, não mais: o padrão `bastante` do LifeFit precisa virar `pouco` para menor); nenhum ranking público; tempo de uso limitado; nenhum perfilamento. Toda mecânica para esse público passa pelo MURDOCK antes (núcleo, seção 2.2).

### B8.2 Marco Legal dos Games (Lei 14.852, de 3 de maio de 2024, em vigor desde 06/05/2024)

Art. 2º: âmbito (jogos eletrônicos, inclusive aplicativos e dispositivos); art. 5º: definição de jogo eletrônico, que exclui apostas e máquinas de jogos de fortuna; art. 3º, § 2º: a classificação indicativa considera os riscos das microtransações; art. 15: interesse superior da criança, canais de escuta e proibição de fomentar negligência, exploração ou violência; art. 16: salvaguardas para jogos com troca de mensagens. Não há artigo sobre caixas de recompensa nessa lei ([Legjur](https://www.legjur.com/legislacao/nivel/lei_00148522024/capitulo-iii-da-protecao-das-criancas-e-dos-adolescentes), [Câmara](https://www.camara.leg.br/noticias/1058707-entra-em-vigor-marco-legal-da-industria-de-jogos-eletronicos), [Senado](https://www12.senado.leg.br/noticias/materias/2024/05/06/marco-legal-dos-jogos-eletronicos-entra-em-vigor); o Planalto não abriu) [SECUNDÁRIA]. Consequência: um app de saúde gamificado não é "jogo eletrônico" para essa lei por padrão, mas a classificação indicativa e os deveres com menores valem por analogia e, de forma direta, pelo ECA Digital.

### B8.3 LGPD e ANPD

Art. 14 da LGPD (melhor interesse; consentimento de um dos pais para criança) e Enunciado ANPD 1/2023 (bases legais para menores, com o melhor interesse prevalecendo): já no núcleo, seção 9.2. Guia de cookies da ANPD: caixa pré-marcada não é consentimento [OFICIAL via MURDOCK, J1, 2026-10-19]; vale como analogia para "aparecer no ranking" pré-marcado. Edital de pesquisa da ANPD sobre design manipulativo: resultado não encontrado em 2026-10-20 [NÃO CONFIRMADO].

### B8.4 Código de Defesa do Consumidor e padrões enganosos

- **CDC:** art. 6º, IV (proteção contra métodos comerciais coercitivos ou desleais e práticas abusivas), art. 37, § 2º (publicidade abusiva, inclusive a que explora a deficiência de julgamento da criança, o medo ou a superstição) e art. 39 (práticas abusivas). O texto da lei não foi reaberto em 2026-10-20 (Planalto fechado); fica como conhecimento anterior [NÃO CONFIRMADO no literal, tentativa de 2026-10-20]. O MURDOCK confirma antes de citar em peça.
- **Norma específica sobre padrões enganosos:** não há, até 2026-10-20. O Senado publicou o Texto para Discussão 359 (abril de 2026; opinião dos autores, não posição do Senado) ([senado.leg.br](https://www2.senado.leg.br/jspui/handle/id/864841)) [SECUNDÁRIA]; artigos no ConJur de [março](https://www.conjur.com.br/2026-mar-06/dark-patterns-no-e-commerce-brasil-esta-atrasado-em-relacao-a-europa/) e [maio de 2026](https://www.conjur.com.br/2026-mai-21/dark-patterns-e-o-paradoxo-do-consentimento-na-lgpd/) chamam a fiscalização de incipiente e defendem que a ANPD olhe o desenho das interfaces (opinião) [SECUNDÁRIA]; apresentação do IBRAC (junho de 2026) cita varredura do ICPEN com 642 sites e apps, 75% com ao menos um padrão manipulativo ([IBRAC](https://ibrac.org.br/wp-content/uploads/2026/07/Apresentacao-_-Dark-patterns.pdf)) [SECUNDÁRIA]; o Idec explica a troca do termo "dark patterns" por "padrões enganosos" ([Idec](https://idec.org.br/dicas-e-direitos/deceptive-patterns-voce-ja-ouviu-falar-de-padroes-enganosos)) [SECUNDÁRIA].
- **CONAR:** o Anexo X do Código (apostas) foi atualizado em 27/08/2026, em vigor desde 27/09/2026, com mais exigências de advertência, responsabilidade de influenciadores e proteção de menores; não há guia do CONAR sobre caixas de recompensa ([Demarest](https://www.demarest.com.br/conar-reforca-exigencias-para-publicidade-no-mercado-de-apostas/)) [SECUNDÁRIA]. Vale para o HERMES e o PARKER quando um anúncio tocar recompensa; para o LUDO, a regra é a de sempre: nada que pareça aposta (seção 4).
- **Referência operacional:** o relatório da FTC de 2022 (núcleo, 13.2) continua a lista prática de padrões a recusar [OFICIAL, já na base]. O MURDOCK v1.1 tem a mesma regra para interfaces (cancelamento escondido, contagem regressiva falsa, opção pré-marcada, culpa para quem recusa: proibidos) e diz que "o LUDO tem a mesma regra para gamificação".


## B9. Conferência com rede de 2026-10-24 (DÉDALO, brief comum, grupo SAÚDE_EDUCAÇÃO)

| Item | Antes | Depois | Força | URL | Conferido em |
| :---- | :---- | :---- | :---- | :---- | :---- |
| B8.1 vigência (art. 41-A) | [OFICIAL via MURDOCK] | 17/03/2026, redação da Lei 15.352/2026 | [OFICIAL] | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm | 2026-10-24 |
| B8.1 art. 2º, IV | [SECUNDÁRIA] | Confirmado (pagamento, aleatoriedade, conteúdo desconhecido) | [OFICIAL] | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm | 2026-10-24 |
| B8.1 art. 20 | [SECUNDÁRIA] | Confirmado, literal | [OFICIAL] | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm | 2026-10-24 |
| B8.1 art. 18 (ponto 18 da ficha) | "configurações-padrão no nível mais protetivo, com limitação de notificações e de recompensas" [NÃO CONFIRMADO no literal] | **Fato diferente:** o art. 18 lista as ferramentas de supervisão parental (I a VI, §§ 1º e 2º); o conteúdo antigo está no art. 17, § 4º, II, IV, V e VI | [OFICIAL] | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm | 2026-10-24 |
| B8.1 arts. 6º, 7º, 8º, 17, 22, 26, 35, 39 | [OFICIAL via MURDOCK] | Lidos; art. 35 traz também a multa por usuário (R$ 10 a R$ 1.000) sem faturamento; art. 39 lista os artigos graduados | [OFICIAL] | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/L15211.htm | 2026-10-24 |

**Pendente depois de 2026-10-24** (seção 6.2 da ficha v1.6; a cota de WebFetch do ambiente acabou nesta rodada):

- Decreto 12.880/2026 (art. 23) no Planalto: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12880.htm (provável) e o DOU (https://www.in.gov.br/web/dou). Não tentado.
- Marco Legal dos Games: https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14852.htm. Não tentado.
- CDC (arts. 6º, IV, 37, § 2º, e 39): https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm. Não tentado.
- LGPD, art. 14: https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm. Não tentado.
- ECA Digital, art. 1º (âmbito) e art. 17, § 4º, VII a IX: não pedidos na leitura de 2026-10-24.
- Nota Técnica MJ 55/2026 (PDF), ANPD, WCAG 2.2 no w3.org, WebKit (Web Push no iOS 16.4), ISO 24500, e os textos integrais de Nunes & Drèze 2006, Gagnon & Peretz 2003, Kao 2020 e das meta-análises de 2021 a 2025: URLs na seção 6.2 da ficha v1.6. Não tentados.
