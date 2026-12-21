# Ferramentas de roteiro do GitHub · avaliação v1.1

21/12/2026 · DÉDALO (escolha), DIÓGENES (busca e conferência), MACGYVER (o que ler e o que não ler).
Pedido do Matheus: "procure por skill, plugins ou qualquer outra ferramenta de criação de roteiros no github para baixarmos e instalarmos no claude (ou replicarmos de forma melhorada)".

**O que mudou da v1.0 para a v1.1** (pedido dele: "os grandes de mais para ler não pode ser descartados"): os 8 repositórios que a conferência tinha parado por tamanho ou por crítico foram lidos de novo, em partes, só o texto (seção "Os grandes, lidos em partes"). Saíram mais três peças úteis (itens 8, 9 e 10), uma delas **em português**. Decisão dele em 21/12: agente novo ARISTÓTELES.

## Resumo em 5 linhas

1. 22 buscas no GitHub, uns 120 repositórios vistos, 18 baixados em quarentena e conferidos pelo `buscar_skills.py conferir` do DIÓGENES.
2. Nenhum passa para instalar direto. Depois da leitura em partes, 16 ficam em **THOMAS** (leitura inteira + parecer antes) e 2 em **BLOQUEAR** de verdade (a v1.0 dizia 9 e 9; eram 10 THOMAS e 8 BLOQUEAR). Quase todos estão em inglês ou chinês; um está em português (projeto-canais).
3. A casa já cobre bem o vídeo curto vertical (HERGÉ até a v1.11, Estrutura de Vídeos v1.0, SHERAZADE v1.8, NYX, Fórmula 3H). O que falta está em **série longa, revisão crítica do roteiro, fala que não soa a IA e leitura de números**.
4. Dez coisas úteis vêm para dentro, todas **recriadas em português** (licenças MIT, MIT-0 e Apache permitem copiar com crédito, mas o texto delas não serve como está).
5. Recomendação: um **agente novo de roteiro e dramaturgia** (número 45, nome sugerido ARISTÓTELES, da *Poética*) que junta as peças e conversa com HERGÉ, SHERAZADE, NYX, ÍRIS e SELDON. **Ele escolheu essa opção em 21/12.**

## O que a casa já tem (não refazer)

| Já temos | Onde |
|---|---|
| Molde dos 7 tempos, escrever do fim para o começo, voto falado | Estrutura de Vídeos v1.0, SHERAZADE 8.9 |
| Gancho com "mas", ritmo de suspense, palavras que derrubam alcance, laço, seguidor de série | HERGÉ 8.19 a 8.24 e `kit/conferir.py` 1.9 |
| Bíblia de série (personagens, cores, paleta) e pista plantada | HERGÉ, Fórmula 3H |
| Canais dark, YPP, custo, risco de voz de IA | NYX e `calcular_canal.py` |
| Comercial em vídeo, história de marca | ÍRIS, SHERAZADE |

## O que veio de fora, um por um

Veredito da conferência: BLOQUEAR = não entra como está; THOMAS = só depois da leitura inteira e do parecer do Thomas (19.1). Estrelas no GitHub não provam qualidade nem segurança.

| # | Repositório (commit) | Licença | Conferência | O que é | O que é útil e vem para dentro |
|---|---|---|---|---|---|
| 1 | mengxiujie/ManjuForge (e6a42b2) | MIT-0 | THOMAS (0 crítico) | Motor de série de microdrama em chinês: 7 arquivos de memória e um conferidor de 22 itens entre arquivos | **Memória de série**: fichas com o que nunca muda e o que muda a cada episódio, tabela de pistas (plantada, quando, quando paga, nunca antes de 2 episódios), mapa de relações, resumo; conferidor que diz "qual arquivo contradiz qual e como consertar"; os 24 tropeços medidos (ex.: abertura preta, vilão ausente, relação que anda rápido demais, 3 episódios seguidos sem alívio) |
| 2 | mira1di/dramaturg (f9359c3) | MIT | THOMAS (0 crítico) | Dramaturgo crítico: diagnostica estrutura, causa, vontade do personagem, informação, motivos | **Modo revisão do roteiro**: nunca reescreve o texto do autor; toda crítica com citação e lugar ou fica calada; primeiro diz o que a obra quer, depois julga; gravidade travada antes de elogiar; não mede por "3 atos" sem dizer que usou essa lente; modos plano, episódio, obra inteira, pergunta e **painel de leitores** (encaixa no SELDON) |
| 3 | ThomasPraun/spoken-script (050761f) | MIT | THOMAS (0 crítico) | Roteiro para falar em voz alta, em inglês e espanhol, com medidor | **Fala que não soa a IA**: lista de vícios (lista de três forçada, "não é X, é Y", fechamento genérico, saudação), teste de troca ("qualquer criador diria isso sobre qualquer assunto?"), passada oral (fôlego, pontuação como partitura, número escrito como se fala), orçamento de palavras por segundo; `script_stats.py` vira medidor em **pt-BR** (não existe o arquivo de português) |
| 4 | Jakeschincariol/youtube-agent-skill (a2feb21) | MIT | THOMAS (0 crítico) | 11 skills de YouTube, 6 scripts Python pequenos; mesmo autor do kit de Instagram que já viramos PARKER v1.13 | **Nota do gancho pelo elo mais fraco** (60% média + 40% a pior nota: gancho que vaza vaza no ponto morto) e **leitor da retenção exportada do YouTube Studio** (`retention.py`: vazamento nos 30 s, quedas bruscas com a fala daquele ponto, sangria lenta no meio, e "o vídeo está bom, o problema é a capa"). Os regex são de inglês: reescrever para português e para a Fórmula 3H. Atenção: `arzikaa604-droid/youtube-agent` é cópia com a mesma descrição, nunca usar |
| 5 | SyedBahjat/claude-stickman-shorts (2fb64aa) | MIT | THOMAS (0 crítico; antes BLOQUEAR só pelo tamanho) | Shorts de boneco palito "Você decide", voto A ou B, próximo episódio segue o vencedor | **Temporada ramificada escrita antes do EP. 1** (as pistas pagam qualquer que seja o voto vencedor) e abertura "a maioria de vocês escolheu..." para o @regrasdas3h. O motor Remotion não vem (o HERGÉ já tem o dele) |
| 6 | zenstory-ai/drama-skills (14bc730) | MIT | THOMAS (0 crítico em 2 partes; antes BLOQUEAR só pelo tamanho; tem código que chama APIs pagas) | 13 skills de microdrama em chinês, da ideia ao corte final | **Raio-x de vídeo de referência na mesma régua**: medir duração, cortes, densidade de fala e gancho do fim de um vídeo que deu certo e pôr lado a lado com o nosso; separar o que é técnica repetida em vários vídeos do que é só daquele. Só a ideia, reescrita em cima do `medir_ritmo` do HERGÉ |
| 7 | jtydhr88/screenwriting-skills (8111087) | MIT | THOMAS (0 crítico) | 27 skills de roteiro de cinema, TV e teatro, em chinês, resumidas de 47 livros (McKee, Truby, Field, Snyder, Egri) | **Dramaturgia de série longa**: motor da série (o que gera conflito episódio após episódio), cena que vira um valor (antes e depois), diálogo com subtexto, personagem e antagonista, estrutura de episódio e temporada. O texto é resumo de livros com direito autoral: só as ideias, escritas por nós |
| 8 | VincFreitas/projeto-canais (85b11ed) | PolyForm Shield 1.0.0: uso próprio e comercial liberado, proibido fazer produto que concorra com ele | THOMAS (os 4 críticos são alarme falso, ver abaixo) | Pipeline de canal dark **em português**: pesquisa, roteiro, voz, vídeo e postagem | **Base em pt-BR para as peças 3 e 4**: banco de 22 fórmulas de gancho (até 12 palavras, verdadeiro e entregue no vídeo, o fato mais estranho, nunca a mesma fórmula duas vezes seguidas); auditor do roteiro (gancho até 14 palavras, sem abertura genérica como "oi", "hoje eu trago", "você sabia", com tensão; Gancho, Problema, Solução, Prova e Chamada; palavra da chamada em maiúsculas, "Comenta GELO"); lista de vícios de texto de IA em português ("mergulhe", "desvende", "não é apenas X, é Y", "no mundo de", "prepare-se para", "é crucial", "além disso"); ponto de vista próprio obrigatório; **mapa de pronúncia** (a voz lê "1970" e "km/h" errado: a legenda mostra o texto e a voz lê a leitura); diagnóstico de vídeo que não foi, nesta ordem: demanda, motivo para clicar (CTR abaixo de 4%), ideia nova, entrega (queda antes de 30 s), contexto do canal, e decisão por linha: dobrar, manter, ajustar ou abandonar; referência: copiar só a técnica, nunca a obra. Por causa da licença, **só as ideias, escritas por nós, com crédito**; nada do código |
| 9 | danjdewhurst/story-skills (f71b80e) | MIT | THOMAS (os 13 críticos são alarme falso, ver abaixo) | 25 skills de romance com uma linha de comando própria | **Volta dos caminhos na temporada ramificada**: quando dois caminhos do voto se juntam de novo, cada frase do episódio é conferida contra **todas** as chegadas (lugar, ferimento, objeto, o que foi revelado); separar o que o público sabe do que o personagem sabe; todo caminho alcançável e todo final resolvido. E o cuidado com **pessoa real, citação e permissão**: nunca dizer que um trecho "é uso justo", dizer que pode precisar de permissão e que quem decide é o advogado (vai para o MURDOCK) |
| 10 | XucroYuri/how-to-make-script (68d1792) | MIT | BLOQUEAR para instalar (o `.claude/settings.json` libera `rm`, `curl` e edição sem perguntar); o texto passa | 30 skills de roteiro em chinês com um roteador | **Médico de roteiro com prioridade** (o que consertar primeiro, segundo e terceiro, em vez de uma lista solta) e **ponto de retomada da memória** (um resumo curto do estado da série para outra conversa continuar sem reler tudo, o que o MACGYVER pede). O resto repete os itens 1 e 7 |

### Os que não trazem nada novo (ou trazem pouco)

| Repositório | Conferência | Por quê |
|---|---|---|
| eternityspring/shuohao-skills (d40251d), Apache | BLOQUEAR (7 críticos verdadeiros: as 7 skills liberam Bash e escrita sem limite) | Mesma ideia do zenstory (microdrama), já coberta pelos itens 1 e 6 |
| doorlessai/stickman-video-director (d0a258a), MIT | THOMAS (os 5 críticos são alarme falso) | Motor de animação de boneco palito; roteiro não é o foco. Uma ideia vai para o HERGÉ numa próxima: guardar a prova da licença de cada som usado (eles guardam a página da licença de cada efeito) |
| UnderleveledBuilder/awesome-short-drama-skills (8bae537), CC0 | THOMAS (0 crítico em 15 partes) | Só uma lista de links; serviu de mapa |
| vyralcontent/content-skills (349e495), MIT | THOMAS | Gancho, legenda e chamada sem "isca de engajamento": PARKER e HERGÉ já têm |
| yaxeen/storytelling-skills (24ef3c1), MIT | THOMAS | Seis alavancas de psicologia no gancho; repete o que temos |
| rediumvex/viral-hooks-skill (e26b339), MIT | THOMAS | 100 fórmulas de gancho em inglês; o HERGÉ já tem as nossas |
| AgriciDaniel/claude-youtube (6b4b9d9), MIT | THOMAS (24 altos, scripts com rede) | Auditoria de canal com API; é assunto da NYX, não de roteiro |
| smixs/visual-skills (df65a20), CC-BY-4.0 | THOMAS | Sintaxe de prompt para Seedance, Kling e Veo: vai para MÉLIÈS e APELES numa próxima, não é roteiro |

## Os grandes, lidos em partes (v1.1)

O DIÓGENES para de conferir quando o pacote passa de 400 arquivos ou de 25 MB, para não ler pela metade e dizer que está limpo. Em vez de descartar, fizemos assim:

1. Clone só com o texto: `git clone --filter=blob:limit=300k --no-checkout` e depois só os arquivos de texto (`.md`, `.py`, `.js`, `.json`, `.yaml`, `.txt`, `.html`, `.csv` etc.). Vídeo, áudio e imagem ficam de fora: o roteiro não está neles.
2. Partes de até 350 arquivos e 20 MB, mantendo as pastas, e o `conferir` em cada parte.
3. Cada crítico que sobrou foi lido na linha, por uma pessoa (eu), para separar o perigo de verdade do alarme falso.

| Repositório | Texto lido | Partes | Resultado |
|---|---|---|---|
| SyedBahjat/claude-stickman-shorts | 161 arquivos, 1,2 MB | 1 | THOMAS, 0 crítico |
| zenstory-ai/drama-skills | 400 arquivos, 6,3 MB | 2 | THOMAS, 0 crítico |
| UnderleveledBuilder/awesome-short-drama-skills | 4.996 arquivos, 48 MB | 15 | THOMAS, 0 crítico |
| danjdewhurst/story-skills | 1.019 arquivos, 16 MB | 3 | 13 críticos, todos alarme falso: THOMAS |
| doorlessai/stickman-video-director | 1.166 arquivos (de 2.895), 19 MB | 4 | 5 críticos, todos alarme falso: THOMAS |
| VincFreitas/projeto-canais | 269 arquivos, 3,6 MB | 1 | 4 críticos, todos alarme falso: THOMAS |
| XucroYuri/how-to-make-script | 429 arquivos, 2,5 MB | 2 | 1 crítico verdadeiro (permissões), só para instalar |
| eternityspring/shuohao-skills | 116 arquivos, 2,2 MB | 1 | 7 críticos verdadeiros (Bash liberado) |

Os alarmes falsos, um por um:

- **story-skills**: "Never tell the user" é um bom conselho ("nunca diga que é uso justo"); os caracteres invisíveis de direção (bidi) em `story.js` e `import.js` estão numa regra que **apaga** esses caracteres; "Ignore the above" e os nomes de arquivo com bidi estão nos **testes** que conferem se o programa se defende disso. É um pacote cuidadoso com segurança.
- **stickman-video-director**: os caracteres bidi estão numa página de licença de som salva como prova (texto de site); a "instrução de fora" é um link para a documentação da ElevenLabs.
- **projeto-canais**: os "endereços de fora" são o link da documentação da Meta e o `127.0.0.1` do próprio programa; o "lê credencial e manda para fora" está nos **testes de segurança** que conferem que o token é escondido no log.
- Verdadeiros: o `settings.json` do how-to-make-script libera `rm`, `curl` e edição sem perguntar a quem instalar; as 7 skills do shuohao liberam Bash sem limite. Nos dois, as ideias podem vir; o pacote não se instala.

Correção da v1.0: o projeto-canais **tem licença** (PolyForm Shield 1.0.0, com resumo em português no topo do arquivo). Ela deixa usar e mudar para qualquer fim, inclusive monetizar os próprios canais, mas proíbe fazer um produto que concorra com o dele. Como a casa não vende o app dele, as ideias podem vir, reescritas e com crédito.

## Como fica dentro da casa (escolhido em 21/12)

Agente 45, **ARISTÓTELES** (a *Poética* é o primeiro livro de dramaturgia; combina com o SÓCRATES). Ele não toma o lugar de ninguém:

- **Faz**: roteiro de série longa (novelas com IA, Maré Morta, A Sétima Porta, episódios do O Rochedo e do @regrasdas3h), a memória da série com o conferidor, a revisão crítica de qualquer roteiro da casa, a passada "fala que não soa a IA" em pt-BR, a nota do gancho e a leitura da retenção.
- **Não faz**: o vídeo flat (HERGÉ), a história de marca (SHERAZADE), o canal dark e as contas (NYX), o comercial (ÍRIS), a simulação de público (SELDON faz o painel com o roteiro que ele entrega).
- **Scripts da casa, sem rede e com `--testar`**: `conferir_serie.py` (memória entre arquivos e volta dos caminhos do voto, itens 1, 5 e 9), `medir_fala.py` (palavras faladas, duração, frase sem fôlego, número em algarismo, vícios de IA em pt-BR, itens 3 e 8), `nota_gancho.py` (itens 4 e 8, em português), `ler_retencao.py` (CSV do YouTube Studio + legenda .srt, itens 4 e 8), `raio_x.py` (referência x nosso vídeo, item 6, ffmpeg).
- **Melhoria sobre os originais** (regra de 26/11): tudo em pt-BR e no nosso jeito (Fórmula 3H, Estrutura de Vídeos, "mas" na virada); um agente só no lugar de 60 skills soltas, lendo só a parte que o pedido precisa (MACGYVER); conferidores que dizem como consertar, não só "falhou".
- Ritual de agente novo: ícone próprio, mapa do Thomas, Central, AVISO, linha no `_skills/agentes.json`, zip da skill, bateria de casos e um PR no repo agentes.

Alternativa: espalhar as sete peças em versões novas de HERGÉ, SHERAZADE, NYX e SELDON, sem agente novo. Custa menos agora, mas o HERGÉ já está grande e a série longa não é vídeo flat.

## Como foi feito

- Buscas: screenwriting, screenplay, script writing, roteiro, YouTube script, reels, TikTok, gancho e retenção, dramaturgia, microdrama, UGC e terror, sempre "claude" ou "skill" junto.
- Quarentena em `/tmp/quar` (fora do repositório), clone raso, nada rodado de dentro dos pacotes. Conferência: `python3 -I DIOGENES/scripts/buscar_skills.py conferir --origem <dono/repo> --json`.
- Leitura por dentro só dos que passaram para a mesa: ManjuForge (memória e conferência), dramaturg (regras e modos), spoken-script (fluxo inteiro), youtube-agent-skill (yt-script, yt-shorts, yt-retention, hookscore), stickman-shorts (SKILL e STORY), zenstory (breakdown e write), screenwriting-skills (README e workflow).
- v1.1: os 8 parados foram lidos em partes, só o texto (seção acima); leitura por dentro do projeto-canais (escrever-roteiro, ganchos, viralização, auditoria, revisar desempenho, série, referência), do story-skills (interactive-fiction, editorial-review) e da lista de skills do how-to-make-script e do stickman-video-director.
- Não foi feito: leitura inteira de cada pacote e parecer do Thomas (só necessários para instalar o original, o que não recomendamos), nem bateria de casos.
