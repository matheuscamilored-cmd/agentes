# ARISTÓTELES · base viva de 21/12/2026

Documento de apoio do `ARISTOTELES_v1_0.md`: os fatos que mudam. Selos: **[MEDIDO]** nas rodadas da casa,
**[OFÍCIO]** prática de roteiro, **[SECUNDÁRIA]** dito por terceiros, **[CONFERIR]** ainda não confirmado.
Vence em 60 dias (19/02/2027).

## A. Ritmos de voz medidos

| Voz | Palavras por segundo de fala | Como foi medido |
| :-- | :-- | :-- |
| Voz-guia Kokoro (`br3`, HERGÉ `voz_kokoro.py`) | **2,84** | EP. 1 do Repara no Fundo v1.1: 303 palavras em 106,7 s de fala (123,0 s com 16,3 s de pausa), tempos do `falas.json` [MEDIDO] |
| Narração padrão (sem medida da voz) | 2,6 (≈156 por minuto) | Padrão do `medir_fala.py`; o HERGÉ aceita de 2,4 a 3,8 [OFÍCIO] |
| Voz final (ElevenLabs ou outra) | medir na primeira gravação | `medir_fala.py --ritmo` com o número medido |

## B. Réguas de partida da casa (até existir a régua do canal)

| Medida | Régua | De onde vem |
| :-- | :-- | :-- |
| Terror "atropelado" x aprovado | 169 x 148 palavras por minuto; 1,7% x 13,9% do tempo em silêncio; 2 x 19 pausas; 21 x 14 cortes por minuto | `raio_x.py`, EP. 1 v1.0 (reprovado, 17/12/2026: "atropelado") x v1.1 [MEDIDO] |
| Terror, alvo | abaixo de ~165 palavras por minuto e 10% a 15% do tempo em silêncio | as duas medidas acima; confirmar nos próximos episódios [MEDIDO, 1 par] |
| Gancho | até 12 palavras (14 no máximo); nota ≥ 60 no `nota_gancho.py` | HERGÉ 8.19/8.22, projeto-canais (12 a 14 palavras) [OFÍCIO] |
| Fôlego | até 18 palavras sem respiro; frase de mais de 30 é falha | `medir_fala.py` [OFÍCIO] |
| Retenção, gancho | perda nos primeiros 3 s (curto) abaixo de 35 pontos vai bem, acima de 50 é grave; perda nos primeiros 30 s (longo) abaixo de 25 vai bem, acima de 40 é grave | curto: ponto de partida da casa [CONFERIR com os números do canal]; longo: youtube-agent-skill [SECUNDÁRIA] |
| Taxa de pulo do Reels | abaixo de 40% vai bem, acima de 55% é grave | ponto de partida da casa [CONFERIR]; o EP. 2 da Regras das 3h dobrou o pulo de 23% para 46% com a abertura de resumo (Fórmula 3H) [MEDIDO] |
| CTR no longo | abaixo de 4%, o clique é o problema | projeto-canais [SECUNDÁRIA] |

## C. Regras de ofício da série (as do `conferir_serie.py`)

- Pista paga pelo menos 2 episódios depois de plantada; aberta há mais de 8, aviso; no máximo 5 abertas. [OFÍCIO, ManjuForge]
- Relação: até o EP. 3, até 15 pontos por episódio; até o EP. 6, 10; depois, 5. [OFÍCIO, ManjuForge]
- No máximo 2 episódios seguidos só de construção; no máximo 5 personagens por episódio curto. [OFÍCIO, ManjuForge]
- Bíblia revisada a cada 5 episódios. [OFÍCIO, ManjuForge]
- Voto: verdade decidida antes; as duas opções com custo; caminho de cada opção escrito antes do episódio ir ao ar. [OFÍCIO, claude-stickman-shorts; Fórmula 3H; rodada 1]
- Volta dos caminhos: cada frase igual vale para todas as chegadas. [OFÍCIO, story-skills]

## D. Plataformas (o que toca o roteiro)

- YouTube Studio exporta a curva de retenção em CSV (Análises > o vídeo > Engajamento > gráfico > baixar). [SECUNDÁRIA, youtube-agent-skill; CONFERIR o caminho atual no Studio em português]
- Instagram e TikTok mostram a curva no app, sem exportar; o Reels mostra a taxa de pulo. [CONFERIR no app dele]
- Produção em massa sem valor próprio é tratada como conteúdo inautêntico no YouTube (o ponto de vista próprio no roteiro é a defesa). [SECUNDÁRIA, projeto-canais; ver NYX]
- Pedir voto e comentário pode ser rebaixado como isca de engajamento: o voto vai dentro da história, uma vez. [Fórmula 3H, OFICIAL + SECUNDÁRIA]

## E. O que cada repositório de fora trouxe (21/12/2026)

| Peça | Repositório (commit) | Licença | O que veio, reescrito |
| :-- | :-- | :-- | :-- |
| Memória de série e conferidor | mengxiujie/ManjuForge (e6a42b2) | MIT-0 | Os arquivos de memória, o conferidor que diz qual arquivo contradiz qual, as regras da seção C |
| Revisão crítica | mira1di/dramaturg (f9359c3) | MIT | Não reescrever, citar ou calar, entender antes de julgar, gravidade antes do elogio, lentes ditas, caminhos com custo, painel de leitores |
| Fala | ThomasPraun/spoken-script (050761f) | MIT | Os quatro testes, orçamento de palavras, humanizar, teste da troca, passada oral, nunca "probabilidade de IA" |
| Gancho e retenção | Jakeschincariol/youtube-agent-skill (a2feb21) | MIT | Nota pelo elo mais fraco, gancho, quedas e sangria, um conserto só, "o problema é a capa" |
| Temporada ramificada | SyedBahjat/claude-stickman-shorts (2fb64aa) | MIT | Escrever todos os caminhos antes do EP. 1 |
| Raio-x | zenstory-ai/drama-skills (14bc730) | MIT | Medir a referência e separar o que se repete do que é de um só |
| Dramaturgia de série | jtydhr88/screenwriting-skills (8111087) | MIT (resumo de livros) | Só as ideias: motor, cena que vira valor, subtexto, antagonista, estrutura |
| Base em pt-BR | VincFreitas/projeto-canais (85b11ed) | PolyForm Shield 1.0.0 | Só as ideias, com crédito: vícios de IA em português, mapa de pronúncia, aberturas genéricas, ponto de vista, diagnóstico em ordem, dobrar/manter/ajustar/abandonar |
| Volta dos caminhos e permissão | danjdewhurst/story-skills (f71b80e) | MIT | Conferir cada frase contra todas as chegadas; nunca dizer "uso justo" |
| Prioridade e retomada | XucroYuri/how-to-make-script (68d1792) | MIT (o pacote não se instala) | Médico de roteiro com prioridade; ponto de retomada |

Clone `arzikaa604-droid/youtube-agent` copia a descrição do youtube-agent-skill: nunca usar.

## F. Fontes de ofício

Aristóteles, *Poética* (peripécia, reconhecimento, causa); Hitchcock (a bomba debaixo da mesa: suspense x surpresa), já na Fórmula 3H; Lee Child (a pergunta que o leitor quer ver respondida), já na Fórmula 3H. As ideias de livros de roteiro que vieram pelo screenwriting-skills estão escritas com palavras nossas, sem citar texto protegido.
