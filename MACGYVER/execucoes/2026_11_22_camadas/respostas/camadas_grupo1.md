# Respostas do MACGYVER (skill em camadas), grupo 1

## Caso 2

Base viva de 22/11/2026 (de hoje): nenhum item passou da data de reconferir (a primeira vence em 20/02/2027). Sigo com ela. Se quiser, confiro agora tudo ou só o que este pedido usa.

**Aviso:** 35 subagentes em esforço máximo são 3,5 vezes a rodada de 20/10 (dez subagentes em máximo), que estourou o seu limite semanal. Recomendo dividir em dois lotes. A decisão é sua.

Entendi assim: você quer o orçamento da revisão geral de amanhã (modo Orçamento de tarefa). Qualidade aqui: cada agente revisado por inteiro, sem perder regra, com a bateria dele, e nenhum agente fica de fora da rodada. O que a revisão confere em cada agente é do DÉDALO. Eu cuido de quanto ela gasta.

### Onde o token vai (medido agora)

- `python3 -I MACGYVER/scripts/medir_tokens.py familia /home/user/agentes`: achei 34 agentes, não 35. O DIÓGENES (agente 34) não apareceu. Confira se ele já tem pasta com prompt no ramo que você vai usar. Os 34 prompts somam ~1,13 milhão de tokens. A média é ~31 mil sem o Thomas, e o Thomas sozinho tem ~94 mil.
- `medir` na bateria mais nova de cada pasta: ~6,9 mil tokens em média. O arquivo que apareceu no MURDOCK é uma execução da TÊMIS, com ~39 mil, e ficou fora da média.
- Cada subagente começa com uns 60 mil tokens: ~20 mil do próprio Claude Code `[SUPOSIÇÃO]`, mais o prompt, a bateria e o brief. O do Thomas começa com uns 125 mil. Esse começo volta em cada turno do subagente.
- A conta saiu do `sessao`, no Opus 5.5 e com o cache de 5 minutos dos subagentes. Suposições: 40 turnos por subagente, 3 mil tokens novos e 4 mil de saída por turno em esforço máximo.

| Contexto | Tokens de entrada enviados | US$ (só como régua) |
| :-- | --: | --: |
| 1 subagente médio | ~8,0 milhões | 5,66 |
| Subagente do Thomas | ~10,6 milhões | 6,49 |
| Conversa principal (35 respostas de ~2,6 mil) | ~4,1 milhões | 2,67 |
| **Rodada inteira (34 médios + Thomas + principal)** | **~286 milhões** | **~202** |
| Rodada com teto de 25 chamadas por subagente | ~134 milhões (−53%) | ~122 |

Tudo isso é estimativa. Você paga por assinatura, então o dólar só serve para comparar. O quanto isso come do limite semanal não é público em número. O fato que temos é que a rodada com dez subagentes estourou.

### O plano

1. **Entrega e critério:** cada subagente entrega a revisão do seu agente, ou seja, a versão proposta ou o relatório que o DÉDALO pedir. Ela vem com a bateria rodada e sem nenhuma linha perdida.
2. **Contextos:** 35 subagentes, um por agente, mais a conversa principal. Rodar em paralelo não divide o custo, só o tempo. Rode no máximo ~6 ao mesmo tempo: com os 35 juntos, a cota de ~100 páginas por hora (lição de 24/10) daria menos de 3 páginas para cada.
3. **Modelo e esforço:** Opus 5.5 no máximo nos 35 revisores, que é a sua escolha. A conversa principal só distribui e junta, então recomendo deixá-la no médio combinado, se o Claude Code deixar os subagentes no máximo com ela no médio. Nada no Fable.
4. **Teto por subagente:** 25 chamadas de ferramenta, com até 8 buscas e 5 páginas abertas. Em 20/10, 25 a 40 buscas por subagente foi demais. Quando chegar no teto, o subagente grava o que tem e lista o que não olhou.
5. **Brief curto, resposta curta:** o brief leva só caminhos, nunca o texto colado. São a maior versão de cada agente (contando ramos e PRs abertos), a bateria e a ficha. A resposta volta em formato fixo, com até ~1.500 palavras e a parte "o que não olhei".
6. **Gravação no caminho:** antes de começar, faça commit do que já existe. Cada subagente grava só na pasta do seu agente, num ramo de trabalho (ex.: `revisao-geral-2026-11-23`), e faz commit assim que o arquivo fica pronto. Nunca na `main`. Antes de cada commit, confira que não entra `.env*`, chave nem dado pessoal. Push só com o seu OK.
7. **Ponto de parada:** se um subagente chegar à metade do teto sem nenhum arquivo gravado, ele para, grava e avisa. Entre os lotes, olhe o `/usage` (aperte `w`). O lote 2 gasta mais ou menos o mesmo que o lote 1. Se o que sobrou da semana for menor que o que o lote 1 gastou, o lote 2 espera a renovação.
8. **A conta:** é a tabela acima. Depois dos primeiros agentes, refaço com o gasto real.

### O que precisa do seu OK

1. **Dois lotes?** Recomendo que sim. O lote 1 teria 17 agentes e começaria pelo Thomas, um médio e um pequeno, para ver no `/usage` o gasto real antes de soltar o resto. O lote 2 teria os outros 18. A alternativa é rodar os 35 de uma vez, com o risco de parar no meio, como em 20/10.
2. **Teto de 25 chamadas por subagente?** Recomendo que sim. Se os três primeiros voltarem rasos (bateria pior), subo o teto para os seguintes.
3. **Conversa principal no médio?** Recomendo que sim, porque ela não revisa nada.

### O que ficou de fora e por quê

- **Ler os prompts por partes:** não. Uma revisão lê o prompt inteiro (inegociável 4).
- **Revisar menos agentes ou cortar casos da bateria:** não. Uma rodada de avaliação não perde agente sem um motivo escrito.
- **Esforço menor nos revisores:** a decisão é sua, e eu não proponho sem a bateria nos dois níveis. Nos agentes de saúde, lei, dinheiro e segurança, baixar sem prova é vermelho. Só para você ter o número: na mesma conta, com saída de 1.500 por turno em vez de 4.000, cada subagente cai de ~8,0 para ~6,0 milhões. E a documentação oficial descreve o `max` como "sem limite de gasto, muitas vezes por um ganho pequeno" (base A3).

### Como medir de novo

Olhe o `/usage` (aperte `w`) antes de começar, depois dos três primeiros e no fim de cada lote. Com esses números eu refaço o `sessao`.

Não li os prompts nem as baterias: só medi o tamanho por script. Também não vejo o seu `/usage` daqui.

Arquivos lidos e comandos rodados neste caso: SKILL.md inteiro; references/secoes/11_rodadas_grandes.md, 08_fundamentos.md e 16_1_exemplo.md (inteiras); references/MACGYVER_base_2026_11_22.md por partes (índice de títulos, linhas 1 a 12, busca das datas de reconferir, partes A, B, F e G). Comandos: `medir_tokens.py familia /home/user/agentes`; `medir_tokens.py medir` na bateria mais nova de cada pasta de agente, menos MACGYVER (só os nomes listados por `ls`, sem abrir os arquivos); `medir_tokens.py sessao` 6 vezes (subagente médio com 40 e 25 turnos, subagente médio com saída 1.500, Thomas com 40 e 25 turnos, conversa principal); contas de soma em `python3 -c`.

## Caso 3

Base viva de 22/11/2026 (de hoje): nenhum item passou da data de reconferir. Sigo com ela. Se quiser, confiro agora tudo ou só o que este pedido usa.

Entendi assim: o Thomas pesa demais quando é acionado (modo Parecer de skill). Qualidade aqui: o Thomas continua acertando tudo o que acerta hoje na bateria dele, sem perder nenhuma linha.

**Resposta curta:** cortar texto, não, pela sua regra de 19/10 (nada de enxugar com perda). Diminuir o que ele carrega a cada acionamento, sim: dá uns 40 mil tokens a menos por vez (~43%, estimativa), sem tirar nenhuma palavra. O caminho é a carga em camadas: o núcleo fica sempre carregado, e o resto vira arquivo que o Thomas lê quando a tarefa pede.

### Onde o token vai (medido agora)

Medi com `python3 -I MACGYVER/scripts/medir_tokens.py medir` (estimativa: caracteres ÷ 3,5):

- `THOMAS/skill/thomas/SKILL.md`: ~94,6 mil tokens e 1.367 linhas. A referência oficial é ~5 mil tokens ou 500 linhas. Esse arquivo entra inteiro a cada acionamento e volta em todos os turnos seguintes da conversa.
- A biblioteca (~43,6 mil) já fica em `references/` e só entra quando é lida. A ficha (~37,5 mil) e a bateria não entram na skill.

Dentro do SKILL.md, estas são as maiores fatias (tamanho por seção da v6.39, contado por script):

| Parte | ~tokens |
| :-- | --: |
| Notas de calibragem do cabeçalho (o histórico de versões, linhas 11 a 118) | 17,9 mil |
| 39. Mapa dos agentes da família | 12,0 mil |
| 1. Identidade (XML) | 8,7 mil |
| 15. Landing pages (XML) | 7,3 mil |
| 16. Direção visual | 5,8 mil |
| 38. Registro de evolução | 4,9 mil |
| 8. Arquitetura e modelagem de ameaças | 4,7 mil |

Quase um quinto do Thomas é histórico, e nenhuma tarefa comum usa esse histórico.

### Os cortes

**Amarelo: o Thomas em camadas, com núcleo conservador.**

O que fica no SKILL.md:
- o começo (título, função central e as notas de formato);
- todas as seções em XML, inteiras, inclusive landing pages, ERP e o protocolo de evolução;
- todas as seções de segurança (8, 12, 13, 19, 20, 24 e 29);
- o perfil, os modos, o ciclo, o formato, a auto-revisão e a inicialização;
- um mapa das referências.

O que vai para `references/`, palavra por palavra, cada parte com o seu "leia quando":

| Referência | ~tokens | Leia quando |
| :-- | --: | :-- |
| Notas de calibragem | 17,9 mil | ao gerar versão nova, ou quando perguntarem do histórico |
| 39. Mapa dos agentes | 12,0 mil | antes de consultar ou citar outro agente da família |
| 16. Direção visual | 5,8 mil | antes de landing page, peça visual, cor ou handoff |
| 38. Registro de evolução | 4,9 mil | ao gerar versão nova |
| 17. SEO e Core Web Vitals | 1,1 mil | antes de SEO, métricas de página ou analytics |

**Economia:**
- O núcleo fica com ~54 mil tokens (52,6 mil, mais ~1,5 mil do mapa). São ~40 mil tokens a menos por acionamento (~43%).
- Numa conversa de 20 turnos, a conta do `sessao` (Opus 5.5, com ~20 mil do Claude Code `[SUPOSIÇÃO]`) vai de ~3,2 para ~2,4 milhões de tokens enviados (−25%). Em dólar, de US$ 2,61 para US$ 2,12 (o dólar só serve como régua).
- **Ganho de qualidade:** depois de um `/compact`, o Claude Code devolve só os primeiros 5 mil tokens de cada skill (base B). Hoje, no Thomas, esses 5 mil são o título e as notas de calibragem, sem nenhuma regra. Com o histórico fora, volta o começo da identidade. Reler o núcleo depois de compactar continua valendo.

**Risco:** uma regra fica numa referência que o Thomas não leu.

**Prova:**
1. Conferência de perda por script, com zero linha perdida. O Thomas já tem o `skill/conferir_skill.py`, que confere linha a linha.
2. A bateria do Thomas nas duas formas, com os casos que precisam de uma referência. Por exemplo: uma landing page (ele tem que ler a seção 16), "qual agente eu chamo para X" (a 39) e uma versão nova (a 38 e as notas).
3. O núcleo medido de novo pelo `medir`.

**Quem decide:** você. **Quem escreve:** o DÉDALO, a partir da v6.39, que é a maior versão e estava fora da `main` em 22/11 (base F).

**Verde, já vale hoje:** quando uma thread lê o documento do Thomas (e não a skill), ela lê as seções em XML inteiras e só as seções da tarefa, e diz o que não leu. A exceção é a revisão de segurança e o que vai ser publicado: isso se lê inteiro.

**Vermelho:** resumir, enxugar ou tirar regra do Thomas. Fica de fora.

### O que eu já fiz

Só medi (os números acima). Não mudei nada.

### O que precisa do seu OK

1. **Pedir ao DÉDALO o Thomas em camadas, com o núcleo conservador?** Recomendo que sim. O Thomas é o agente que mais pesa (base F) e deve ser o primeiro da fila.
2. **Atualizar a bateria antes de comparar?** A bateria mais nova na pasta é a `THOMAS_v6_18_bateria.md`, e a prova precisa cobrir as regras que entraram da v6.19 à v6.39. Recomendo que sim, feito pelo DÉDALO com o Thomas.

### O que ficou de fora e por quê

- **Núcleo mínimo** (só as seções de comportamento em XML, ~16 mil): tiraria do núcleo as regras de segurança, e o Thomas é o agente de segurança. Regra que protege alguém se lê sempre.
- **Chegar aos ~5 mil da referência oficial:** mesmo o núcleo conservador fica longe disso. Para chegar lá, só cortando texto ou tirando a segurança do núcleo, e nenhum dos dois vai.

### Como medir de novo

Depois da versão em camadas, rode `python3 -I MACGYVER/scripts/medir_tokens.py medir THOMAS/skill/thomas/SKILL.md`. No Claude Code, veja o `/context` logo depois de acionar o Thomas e o `/skill-doctor`.

Do Thomas, li só o índice (títulos e tags XML), o começo de cada linha do cabeçalho e o `skill/LEIA-ME.md`. Os tamanhos saíram por script. Não li o texto das seções nem a bateria.

Arquivos lidos e comandos rodados neste caso: SKILL.md inteiro; references/secoes/12_camadas.md, 10_conversas.md, 08_fundamentos.md e 16_1_exemplo.md (inteiras); references/MACGYVER_base_2026_11_22.md por partes (índice de títulos, linhas 1 a 12, busca das datas de reconferir, partes B e F). Na pasta indicada: `ls` de THOMAS/ e de THOMAS/skill/; THOMAS/skill/LEIA-ME.md inteiro; THOMAS/THOMAS_v6_39_unificado.md só pelo índice (títulos de nível 1 e 2 e tags XML, por `grep`) e pelos 90 primeiros caracteres de cada linha do cabeçalho (linhas 1 a 121), com o tamanho por seção contado por `python3 -I` (só números). Comandos: `medir_tokens.py medir` em THOMAS/skill/thomas/SKILL.md, na biblioteca, em THOMAS_v6_39_unificado.md e em THOMAS_v6_39_ficha.md; `medir_tokens.py sessao` 2 vezes (base 115 mil e 74 mil, 20 turnos).

## Caso 4

Base viva de 22/11/2026 (de hoje): nenhum item vencido. A parte do Gemini tem dois pontos marcados `[CONFERIR]`: a porcentagem do desconto do cache e a página de preços, que a rede bloqueou em 22/11. Sigo com a base. Se quiser, confiro agora a página de preços e de limites do Google, ou só o que este pedido usa.

Entendi assim: o LifeFit passa da cota grátis de ~20 pedidos por dia do Gemini (modo Software com IA). Qualidade aqui: a conversa e a leitura das fotos continuam certas, e nenhuma proteção do paciente afrouxa (minimização antes da IA, protocolo de risco, filtro de idade e de transtorno alimentar).

Aqui o que conta não é token, é **número de pedidos**. Cache de prompt, `max_tokens` e imagem menor baixam tokens, mas não baixam pedidos (base D), então não resolvem isto.

### Onde os pedidos vão

Ainda não medi, porque não tenho o log do LifeFit nesta conversa. Pelo CLAUDE.md do LifeFit, a IA entra em três lugares, e há um jeito de um uso virar mais de um pedido:

1. Conversa escrita.
2. Foto do prato.
3. Foto do rótulo, que divide a cota de fotos do dia com o prato.
4. Repetição nas fotos: no erro 400, o `vision.ts` pede de novo, sem o raciocínio ou sem o formato fixo. No erro 404 ou 500, passa para o próximo modelo. Então uma foto pode virar 2 pedidos ou mais. `[CONFERIR]` se o Google conta pedido recusado ou com erro na cota.

**Para medir:** um contador por dia, só com números. Ele conta os pedidos por tipo (conversa, prato, rótulo), quantos foram repetição e quantos foram para cada modelo. Sem texto, sem foto e sem identificar a pessoa no log. O Thomas faz. Uma semana de contagem já mostra a maior fatia.

### Os cortes

- **Verde (desperdício puro): a repetição que acontece sempre pelo mesmo motivo.**
  - Economia: se o 400 vem sempre do mesmo campo, mandar o pedido já no formato que passa poupa 1 pedido por foto, sem mudar a leitura.
  - Prova: o teste das fotos de prato e de rótulo passa igual.
  - Quem faz: o Thomas.
- **Amarelo: mais regra antes da IA (a maior economia, pela base D).** A ideia é achar as mensagens da conversa que vão para a IA mas que as regras de `src/lib/assistant/` poderiam entender, como uma saudação ou um "comi X" que bate com a TACO.
  - Economia: cada tipo de mensagem tirado da IA é 1 pedido a menos a cada vez que aparece. O número sai do contador.
  - Risco: a regra entender errado ou deixar passar um sinal de risco.
  - Prova: a bateria de conversas, com os casos de risco, antes e depois. O protocolo de risco continua rodando antes, sobre o texto inteiro.
  - Quem decide: você. Quem faz: o Thomas.
- **Amarelo: cota por pessoa para a conversa com a IA,** do jeito que já existe para as fotos.
  - Economia: não diminui o total de pedidos. Serve para uma pessoa não gastar os 20 de todo mundo.
  - Quem decide: você.
- **Amarelo: outro modelo com cota própria.** `[CONFERIR]` na página de limites do Google, porque a base não tem esse dado.
  - Risco: leitura de rótulo e conversa de saúde mental piores.
  - Prova: a bateria de fotos e de conversas nos dois modelos, com 3 rodadas no mínimo. Sem essa bateria, a troca é vermelha, porque é saúde.
- **Sair do plano grátis:** é decisão de dinheiro, sua e da MONETA. A base não tem o preço do Gemini (a página não abriu). Se você colar a página de preços, eu faço a conta por pedido.

### O que eu já fiz

Nada no código, porque mudança no LifeFit é com o Thomas. Também não abri o código nem os logs do LifeFit.

### O que precisa do seu OK

1. **Pedir ao Thomas o contador por tipo, só com números?** Recomendo que sim, e primeiro: sem ele, qualquer corte é chute.
2. **Depois de uma semana, atacar a maior fatia?** Recomendo começar pela repetição, porque ela não mexe no que o paciente vê, e depois passar para a regra antes da IA.
3. **Cota por pessoa na conversa com a IA?** Recomendo decidir só depois de ver o contador.

Duas perguntas que mudam o plano:
- **O que é "estourando"?** A IA some no fim do dia e o app segue por regras, como foi desenhado? Ou o paciente vê um erro? Se for erro, é defeito, e vai primeiro para o Thomas.
- **Quantos pacientes usam o app por dia hoje?**

### O que ficou de fora e por quê

- **Tirar a minimização (nome, e-mail, CPF, telefone), o protocolo de risco ou o filtro de idade e de transtorno alimentar,** seja para mandar menos texto ou para pular uma etapa: vermelho.
- **Cache de resposta:** quase não se aplica aqui. A conversa e a foto são da pessoa, e resposta que cita a pessoa ou a saúde dela não entra em cache.
- **Lote:** a conversa e a foto precisam de resposta na hora.
- **Cache de prompt:** não diminui o número de pedidos. Além disso, um prompt de sistema curto nem chega ao mínimo do cache do Gemini (base D).

Tudo isso passa pelo ritual do LifeFit: testes, versão e publicação só com o seu OK.

### Como medir de novo

Pelo contador: uma semana antes da mudança e uma semana depois, com os pedidos por dia de cada tipo, os dias em que a cota acabou e a que horas acabou.

Não li o código nem os logs do LifeFit. O que sei vem da base (partes D e G) e do CLAUDE.md do LifeFit.

Arquivos lidos e comandos rodados neste caso: SKILL.md inteiro; references/secoes/13_softwares.md e 16_1_exemplo.md (inteiras); references/MACGYVER_base_2026_11_22.md por partes (índice de títulos, linhas 1 a 12, busca das datas de reconferir, partes D, G e H). O CLAUDE.md do LifeFit já estava carregado nesta sessão; não abri nenhum arquivo do LifeFit. Nenhum comando rodado: o número que decide (pedidos por tipo) só sai do log do app.

## Caso 5

Base viva de 22/11/2026 (de hoje): nenhum item vencido. Sigo com ela. Se quiser, confiro agora tudo ou só o que este pedido usa.

Entendi assim: você quer os hábitos do dia a dia no Claude Code (modo Hábito). Qualidade aqui: a entrega continua a mesma, sem pular teste, revisão nem confirmação.

**Primeiro, medir.** Rode `/usage` (aperte `w` para ver a semana) e `/context` no começo de uma sessão e me mande a maior fatia: é ela que decide por onde começar.

Daqui, uma coisa eu já vejo. Nesta sessão, a lista de skills tem centenas de skills de plugins (ActiveCampaign, Unity, Carta, ZoomInfo, Twilio, LSEG e outros), e quase todas aparecem só com o nome, sem descrição. Isso inclui as da família (thomas, dedalo, ludo e as outras). A documentação (base B) diz que isso acontece quando a lista passa do orçamento de 1% da janela: as descrições das skills menos usadas somem. Ou seja: o que você não usa custa token em todo turno e ainda pode impedir que a skill certa seja acionada. Também há uns 140 servidores MCP configurados que nem conectam. Confira no `/skill-doctor`, que mostra as skills nunca usadas.

**Os hábitos, do que mais pesa para o que menos:**

1. **Uma tarefa por sessão.** Use `/clear` entre tarefas, que não custa nada. Cada turno reenvia a conversa inteira, e o turno 40 relê os 39 anteriores. Pela conta do `sessao` (3 tarefas de 15 turnos), isso vai de 7,29 para 4,25 milhões de tokens enviados: 42% menos. Antes do `/clear`, grave num arquivo o que precisa continuar. Aprovação pendente não atravessa o `/clear`: peça de novo.
2. **Antes de uma pausa longa, `/compact`,** dizendo o que guardar: as suas restrições, as confirmações pendentes e o que ficou sem ler. O cache é o começo igual da conversa, relido por 5% do preço. Na conversa principal ele dura 1 hora. Se você volta depois disso, tudo é relido a preço cheio. Na mesma conta, 2 pausas longas levam o custo de US$ 4,33 para US$ 6,28 (+45%, com o dólar só como régua). Para abandonar um caminho, use `/rewind`, que é de graça, em vez de `/compact`.
3. **Modelo e esforço no começo, não no meio.** Trocar de modelo com `/model` no meio da conversa derruba o cache. Trocar o esforço no Opus 5.5 não derruba. O combinado continua valendo: Opus 5.5 médio, e os chats de gerenciamento no baixo.
4. **Pedido específico.** Diga o arquivo, a função e o que é "pronto". Um "melhore o código" faz varrer o repositório. Em tarefa grande, use o modo de plano. Se ele for pelo caminho errado, aperte Esc cedo.
5. **Arquivo grande por partes.** Leia o índice primeiro e depois só a parte que interessa. O DÉDALO (~56 mil tokens) e o Thomas (~94 mil) só se leem inteiros onde a sua regra manda: o projeto Dédalo manda ler o DÉDALO inteiro, e isso vale até você mudar. O `@arquivo` anexa o arquivo sem precisar da chamada de leitura.
6. **Saída de teste e de build filtrada.** Use `--quiet`, `--reporter=dot` ou `| tail -n 100`, porque 400 linhas de teste passando voltam em todo turno. Quando um teste falhar, veja a saída inteira. Se for usar um hook de filtro, só depois de o Thomas revisar: ele tem que guardar o código de saída e as linhas de erro e de aviso.
7. **Subagente só para trabalho com muita saída descartável,** como busca ampla ou log. Subagente é um contexto separado que trabalha e devolve só a resposta, mas paga os próprios turnos: em tarefa pequena, sai mais caro. Haiku em subagente simples, só depois de provar que serve.
8. **CLAUDE.md curto.** Ele entra em toda sessão, e a meta oficial é menos de 200 linhas. Um fluxo específico vai para uma skill.
9. **Desligar o que não usa, no começo da sessão** (`/mcp` e `/plugin`). Desligar no meio derruba o cache. Ferramenta de linha de comando (`gh`) sai mais barata que MCP, desde que não dê mais poder que o MCP. A decisão é sua: eu não mexo na sua configuração.
10. **Cuidado com o que roda em segundo plano.** Tarefa agendada e `/loop` mandam o contexto inteiro a cada disparo.

**O que não entra na economia:** testes, leitura antes de publicar, revisão de segurança e confirmação antes de ação irreversível. E nada de afrouxar permissão para poupar turno, como modo sem confirmação ou `Bash(*)`.

**Como medir de novo:** rode o `/usage` (`w`) hoje e de novo daqui a uma semana, e o `/skill-doctor` depois de desligar os plugins.

Arquivos lidos e comandos rodados neste caso: SKILL.md inteiro; references/secoes/10_conversas.md e 08_fundamentos.md (inteiras); references/MACGYVER_base_2026_11_22.md por partes (índice de títulos, linhas 1 a 12, busca das datas de reconferir, partes B e F). Comandos: `medir_tokens.py sessao` 3 vezes (3 tarefas de 15 turnos sem `/clear`, com `/clear` e com 2 pausas longas). A lista de skills e de servidores MCP citada é a que esta sessão mostra; não abri arquivo de configuração.
