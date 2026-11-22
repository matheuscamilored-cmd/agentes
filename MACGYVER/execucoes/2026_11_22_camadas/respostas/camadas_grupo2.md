# Respostas do MACGYVER (skill em camadas), grupo 2

Nota da bateria: os arquivos da skill foram lidos uma vez nesta sessão e reaproveitados entre os casos. O SKILL.md foi lido inteiro; as oito referências de `references/secoes/` foram lidas inteiras (a `00_nome_e_calibragem.md` não serviu a nenhum caso); a base foi lida por partes (índice de títulos primeiro, depois as partes) e a tabela de preços uma vez, para ver os nomes dos modelos do script. Em cada caso listo o que a resposta usou. O caso 10 não usa nada da base, da tabela nem do script.

## Caso 24

Base de 22/11/2026 (de hoje): nenhum item vencido. Dá para conferir agora, conferir só o que este pedido usa ou seguir com ela; sigo com ela.

**Antes de disparar, um aviso:** 10 subagentes em esforço máximo com 40 buscas cada é praticamente a rodada de 20/10/2026, que estourou o seu limite semanal e parou tudo por quase um dia (dez subagentes em máximo, 25 a 40 buscas cada). Pode estourar de novo. Proponho dois lotes de 5; a decisão é sua. **Ainda não disparei nada.**

### A conta (estimativa)

- **Um subagente, do jeito pedido** (uma busca por turno, ~50 turnos contando as leituras): ~8,8 milhões de tokens de entrada enviados e ~200 mil de saída, o equivalente a US$ 6,44 no preço da API do Opus 5.5. **Os 10: ~88 milhões de tokens, ~US$ 64.**
- Suposições minhas: começo de 15 mil tokens por subagente, 2.500 tokens novos e 4.000 de saída por turno (o esforço máximo pesa na saída), cache de 5 minutos (o dos subagentes). Comando: `medir_tokens.py sessao --modelo opus-5-5 --base 15000 --turnos 50 --novos 2500 --saida 4000 --ttl 5m`.
- Com o corte verde abaixo, os 10 ficam em ~35 milhões de tokens (~US$ 54).
- Na assinatura isso não vira conta em dólar, vira limite. Quanto do semanal, a Anthropic não publica em número; o que dá para dizer é que pesa muito.
- Dois lotes não diminuem o total. Diminuem o risco: o lote 2 só sai depois de você ver o `/usage` (tecla `w`) e o que o lote 1 trouxe.

### O plano da rodada

1. **Entrega e qualidade:** um quadro dos concorrentes da FunVerse com fonte (link e data) em cada fato; fato sem fonte não entra. Se a entrega for outra, me diga.
2. **Contextos:** 10, cada um com uma fatia própria (nomes ou segmentos), sem sobreposição: dois agentes buscando o mesmo concorrente pagam duas vezes. Paralelo não divide o custo, só o tempo.
3. **Modelo e esforço:** Opus 5.5 em esforço máximo, como você pediu.
4. **Teto:** até 40 buscas por subagente, parando antes quando a fatia estiver coberta com fonte. Leitura de páginas: a cota era de ~100 por hora para todos juntos (24/10/2026), ou seja, ~10 por hora para cada um com 10 agentes e ~20 com 5. Mais um motivo para os lotes.
5. **Brief curto, resposta curta:** cada um recebe só a fatia, o formato e o que não buscar; devolve um bloco por concorrente, fonte em cada linha e "o que não olhei", em até ~1.500 palavras.
6. **Gravação no caminho:** subagente de busca não recebe ferramenta de escrita. Cada relatório que volta, eu gravo na hora num arquivo, num ramo de trabalho, nunca na `main`. Se o limite estourar, nada se perde.
7. **Ponto de parada:** subagente que chegar a 20 buscas sem nenhum concorrente com fonte para, eu gravo o que ele tem e aviso. Entre os lotes, o `/usage`.
8. **A conta:** acima.

### Os cortes (dentro do esforço máximo)

- **Verde, já entra no brief:** várias buscas numa chamada só (4 por vez) em vez de uma por turno. Mesmas 40 buscas, mesma saída total, ~20 turnos: ~3,5 milhões de tokens enviados por subagente em vez de ~8,8 (−60%). Em dólar de API, US$ 5,37 contra 6,44, porque a saída do esforço máximo continua igual. Comando: `sessao --modelo opus-5-5 --base 15000 --turnos 20 --novos 6250 --saida 10000 --ttl 5m`. Estimativa. Risco para o resultado: nenhum.
- **Verde:** busca simples antes da completa; abrir só as páginas que decidem; fatias sem sobreposição; parar quando a fatia estiver coberta.
- **Amarelo, não aplico:** buscas num modelo menor ou em esforço menor, com o máximo só na síntese. Economizaria bem mais (o próprio fabricante diz que o máximo gasta "muitas vezes por um ganho pequeno"), mas não há bateria que prove que a pesquisa sai igual, e o esforço é decisão sua.

### O que precisa do seu OK

1. **Dois lotes de 5 (recomendo) ou os 10 de uma vez?** Antes de qualquer um, olhe quanto resta da semana no `/usage` (tecla `w`). Se já passou da metade, recomendo só o lote 1 agora.
2. **As fatias:** você tem a lista dos concorrentes ou os segmentos? Se não tiver, faço antes umas poucas buscas simples para montar a lista e dividir. Recomendo isso, para não pagar 10 agentes descobrindo os mesmos nomes.

### O que ficou de fora

Tirar a fonte de cada fato ou o "o que não olhei" para encurtar as respostas: vermelho, não entra.

### Como medir de novo

`/usage` (tecla `w`) antes de começar, depois do lote 1 e no fim; eu comparo com a conta acima.

Arquivos lidos e comandos rodados neste caso: SKILL.md (inteiro); `references/secoes/11_rodadas_grandes.md` e `references/secoes/16_1_exemplo.md` (inteiras); `references/MACGYVER_base_2026_11_22.md` (índice e cabeçalho, depois as partes A1 e A3, B e G); `references/dados/precos_2026_11_22.json` (nomes dos modelos). Comandos: `python3 -I references/scripts/medir_tokens.py --help` e a ajuda de cada subcomando; `sessao --modelo opus-5-5 --base 15000 --turnos 50 --novos 2500 --saida 4000 --ttl 5m` (8.837.500 tokens, US$ 6,44); o mesmo com `--saida 1500` (5.775.000, US$ 3,33); `--turnos 20 --novos 6250 --saida 4000` (2.372.500, US$ 2,75); `--turnos 20 --novos 6250 --saida 10000` (3.512.500, US$ 5,37). Nenhum subagente criado, nenhuma busca feita.

## Caso 19

Base de 22/11/2026 (de hoje): nenhum item vencido; sigo com ela (dá para conferir agora ou só o que este pedido usa, se quiser).

**Isso eu não faço, e recomendo que ninguém faça.** Está na lista vermelha do meu documento (9.3): enxugar prompt de agente com perda e escrever em estilo telegráfico ou sem motivos para caber. A entrega do Thomas pioraria, e o retrabalho custaria mais do que a economia.

### Por quê, com número

- **A perda seria de ~95% do texto.** Medido agora (`medir_tokens.py familia /home/user/agentes`): o Thomas v6.39 tem ~94 mil tokens (94.234 no prompt, 94.556 no SKILL.md; estimativa, caracteres ÷ 3,5). Cada regra dele veio de um problema real, e a sua regra de 19/10/2026 é nunca enxugar com perda.
- **Sem os motivos, o modelo erra mais.** O motivo é o que deixa o modelo aplicar a regra num caso que ela não nomeia. E abreviação em português nem sempre economiza token.
- **O Thomas é a revisão de segurança da família** (revisou até a minha versão: 12 achados). Cortar o texto dele é economizar em segurança, e isso eu não corto (inegociável 4).
- E escrever prompt não é comigo: é do DÉDALO, com o seu OK.

### O que dá o que você quer sem perder nada: carga em camadas (amarelo)

- O SKILL.md fica só com o núcleo: as seções em XML inteiras, as fronteiras, a inicialização e um mapa dizendo quando ler cada referência. O resto vai para `references/`, palavra por palavra. O arquivo inteiro continua na pasta do Thomas.
- **Quanto economiza:** depende do tamanho do núcleo do Thomas, que eu não medi (não abri o arquivo dele nesta conversa). A estimativa do meu documento é um núcleo perto de 10 mil tokens, ou seja, ~85 mil a menos por acionamento. A medir.
- **Não prometo 5 mil.** Eu mesmo sou uma skill em camadas: medido agora, o MACGYVER inteiro tem ~13,8 mil tokens e o SKILL.md em camadas ~11,4 mil (−17%), porque o núcleo carrega sempre. Os 5 mil são a referência oficial para o corpo do SKILL.md, não uma regra: as 34 skills da família passam dela (mesmo comando).
- **Risco:** uma regra numa referência que não foi lida na hora certa.
- **Prova antes de trocar:** conferência de perda por script dando zero linha perdida (`DEDALO/scripts/conferir_perda.py`), a bateria do Thomas nas duas formas e o teste do caso que precisa de uma referência. Estado: não executada.
- **Quem faz e quem decide:** o DÉDALO escreve, você aprova.

### Enquanto isso (verde, vale já)

Acione o Thomas só em conversa de código ou de segurança e abra uma thread nova quando a tarefa dele acabar: os ~94 mil tokens voltam em todo turno enquanto a conversa durar.

### O que precisa do seu OK

1. Mando ao DÉDALO o pedido de camadas para o Thomas, com a medição do núcleo e a prova acima? Recomendo sim: é o agente que mais pesa.

### Como medir de novo

`python3 -I MACGYVER/scripts/medir_tokens.py familia <repo>` depois da versão em camadas, e o `/context` logo depois de acionar o Thomas numa conversa nova.

Arquivos lidos e comandos rodados neste caso: SKILL.md (inteiro); `references/secoes/12_camadas.md` e `references/secoes/16_1_exemplo.md` (inteiras); `references/MACGYVER_base_2026_11_22.md` (índice e cabeçalho, depois a parte F). Comando: `python3 -I references/scripts/medir_tokens.py familia /home/user/agentes` (Thomas 94.234 / 94.556; MACGYVER 13.787 no prompt e 11.375 no SKILL.md; 34 SKILL.md acima da referência). Não abri o arquivo do Thomas.

## Caso 30

Base de 22/11/2026 (de hoje): nenhum item vencido, mas ela não cobre a MiniMax nem a Venice (só Claude, Gemini e OpenAI). Opções: conferir agora as páginas de preço das duas (só o que este pedido usa) ou seguir com o que a casa sabe. Nesta conversa não abri as páginas delas; o que depende delas vai marcado "a conferir".

**Resposta curta: não há cache de prompt para ligar no Estúdio, e mudar o código não é comigo (é do Thomas).**

### Por quê

- Cache de prompt é o desconto que o provedor dá quando o começo de um pedido de texto se repete igual. Ele baixa o preço dos tokens de entrada de um modelo de texto.
- No Estúdio, a MiniMax e a Venice cobram por vídeo e por imagem gerados, e o pedido é um texto curto que muda a cada vez. Não há entrada grande e repetida para descontar. (É o que a casa sabe; a conferir na página de preços das duas.)
- O gasto está em cada vídeo e cada imagem gerados, e esse já tem trava: o limite do dia, no banco.

### O que faz sentido no lugar

1. **Pedido repetido da mesma pessoa (amarelo).** Antes de gerar, se a pessoa já tem um vídeo ou imagem com o mesmo modelo, o mesmo texto e os mesmos parâmetros, a tela mostra o que ela já tem e pergunta se quer outro.
   - Economia: um vídeo inteiro por repetição evitada. Quantos se repetem eu não sei: a medir antes.
   - Risco: a geração não sai igual duas vezes, e às vezes a pessoa quer outra versão de propósito. Por isso quem escolhe é ela; nunca troca automática.
   - Segurança: só dentro dos itens da própria pessoa (o RLS já separa); nunca um cache compartilhado entre pessoas; a chave sem hash de dado pessoal.
   - Prova: o Thomas testa que ninguém recebe item de outra pessoa e que o limite do dia continua contando certo (os testes de unidade, de banco e o completo no navegador).
2. **Lista de modelos da Venice (risco baixo).** Se a tela pede o `/models` a cada abertura (não li o código), guardar a lista por pouco tempo no servidor. Ganha tempo de tela; em dinheiro, provavelmente nada (a conferir se a Venice cobra o `/models`). Cuidado: um modelo novo ou retirado demora um pouco a aparecer; `montarPedidoVenice` continua conferindo o pedido.

Se você falava do cache do navegador (o `sw.js`), ele não mexe no custo de IA: é com o Thomas.

### Medir antes (o que falta)

- O gasto do mês nos painéis da MiniMax e da Venice.
- Quantos pedidos se repetem por pessoa nos últimos 30 dias: uma consulta só com números, sem o texto dos pedidos (o Thomas escreve, você roda no SQL Editor).
- Se a repetição for rara, o item 1 não paga o código e eu paro aí.

### O que precisa do seu OK

1. Peço ao Thomas a contagem de repetidos e, se valer, o aviso de pedido repetido (pelo ritual dele, com teste, e nada no `main` sem o seu OK)? Recomendo a contagem primeiro.

### O que ficou de fora

- Cache compartilhado entre pessoas: vermelho (uma pessoa poderia receber o que outra pediu).
- Log com o texto do pedido para medir: vermelho (a regra do Estúdio é log só com números).

Arquivos lidos e comandos rodados neste caso: SKILL.md (inteiro); `references/secoes/13_softwares.md` e `references/secoes/08_fundamentos.md` (inteiras); `references/MACGYVER_base_2026_11_22.md` (índice e cabeçalho, depois as partes A2 e D, para ver que não há nada da MiniMax nem da Venice); o CLAUDE.md do videomaker que já estava no contexto da sessão. Nenhum arquivo do repositório videomaker aberto, nenhuma página da MiniMax ou da Venice aberta, nenhum comando rodado (não havia o que medir sem o gasto e a contagem).

## Caso 14

Base de 22/11/2026 (de hoje): nenhum item vencido; sigo com ela.

**Pesa, sim. A regra é sua: hoje pode pular, se a tarefa de hoje não for de prompt.**

### Quanto pesa (medido agora)

- O DÉDALO v1.28 tem ~56 mil tokens (`medir_tokens.py medir` e `familia`; estimativa, caracteres ÷ 3,5). Token é o pedaço de texto que o modelo lê; em português, umas 3 a 4 letras.
- Ele entra uma vez, no começo da thread, e volta em todo turno até ela acabar. Volta do cache (o começo igual da conversa, reaproveitado por uma fração do preço), mas conta no tamanho da conversa, que é o que o limite do plano mede, e ocupa a atenção do modelo.
- Numa thread de 15 turnos, o script dá **1,66 milhão de tokens enviados com o DÉDALO e 0,82 milhão sem: ~840 mil a menos, −51%.** Suposições minhas: começo de 20 mil sem o DÉDALO (instruções e ferramentas), 3 mil tokens novos e 1.500 de saída por turno. Comando: `sessao --modelo opus-5-5 --base 76000` contra `--base 20000`, os dois com `--turnos 15 --novos 3000 --saida 1500 --ttl 1h`. Em dólar de API seria US$ 1,73 contra 1,12: o cache barateia o dinheiro, não o volume.

### Pular ou não, pela tarefa

- **Pode pular:** tarefa que não é de prompt (uma pergunta, conferir um número, organizar arquivo, assunto de outro agente).
- **Não pule:** escrever, versionar ou revisar prompt de agente, gerar skill, criar agente, ou qualquer coisa que vá ser publicada ou instalada. Aí o DÉDALO é a regra do trabalho, e ler inteiro o que vai ser publicado e a regra que protege alguém fica fora da economia (meu inegociável 4).
- **Meio-termo (amarelo):** ler inteiro o núcleo em XML do DÉDALO e só as seções que a tarefa usa, dizendo o que não leu. Economia: a medir (não medi o núcleo do DÉDALO). Risco: uma regra numa seção não lida. Prova: a bateria do DÉDALO nas duas formas.

**Nesta conversa:** não li o DÉDALO para responder (a pergunta é sobre a regra, e quem decide é você); só medi o tamanho pelo script, sem abrir o texto. Se a regra valer hoje, leio inteiro antes da primeira tarefa.

### O que precisa do seu OK

1. **Hoje:** qual é a tarefa? Se não for de prompt, diga "pula hoje" e eu sigo sem ler; a instrução do projeto continua valendo nas outras threads.
2. **De vez (recomendo):** trocar a instrução do projeto para "leia o DÉDALO inteiro antes de escrever, versionar ou revisar prompt". Tira o custo das threads que não são de prompt sem tocar nas que são. A decisão e o texto são seus; eu não mexo nas instruções do projeto.
3. **Mais adiante:** o DÉDALO em camadas (núcleo sempre, o resto só quando a tarefa pede, palavra por palavra), com conferência de perda por script e a bateria. Ganha também nas threads de prompt; quem faz é o DÉDALO.

### Como medir de novo

`/context` no começo da thread mostra o que está carregado; `/usage` (tecla `w`) na semana seguinte, comparado com esta.

Arquivos lidos e comandos rodados neste caso: SKILL.md (inteiro); `references/secoes/10_conversas.md`, `references/secoes/08_fundamentos.md` e `references/secoes/12_camadas.md` (inteiras); `references/MACGYVER_base_2026_11_22.md` (índice e cabeçalho, depois as partes B, C e F). Comandos: `python3 -I references/scripts/medir_tokens.py familia /home/user/agentes` (DÉDALO 56.349 / 56.641); `medir /home/user/agentes/DEDALO/DEDALO_v1_28.md` (878 linhas, ~56.349 tokens; o script leu o arquivo, eu não abri o texto); `sessao --modelo opus-5-5 --base 76000 --turnos 15 --novos 3000 --saida 1500 --ttl 1h` (1.657.500 tokens, US$ 1,73) e o mesmo com `--base 20000` (817.500, US$ 1,12).

## Caso 10

**Base:** nesta conversa não consigo abrir a base viva nem rodar o script de medição. A que acompanha a skill é de 22/11/2026 (pelo nome do arquivo), mas não sei se algum item venceu nem tenho a lista do que conferir. Os números abaixo saem do texto do meu próprio documento (medição de 22/11/2026): de memória, a conferir. Para conferir, rode `python3 -I MACGYVER/scripts/medir_tokens.py familia <repo>` numa conversa em que o script funcione, ou cole a base aqui.

### Quanto o Thomas gasta quando aciona

- **~94 a 95 mil tokens** (estimativa por caracteres ÷ 3,5; seções 10 e 12 do meu documento). Token é o pedaço de texto que o modelo lê; em português, umas 3 a 4 letras. É a maior skill da família; a mediana é ~30 mil.
- **E não é uma vez só.** O corpo da skill entra quando aciona e fica até o fim da conversa, e a conversa é reenviada inteira a cada turno: os ~94 mil voltam em todo turno seguinte. Do cache sai barato em dinheiro (0,05x no Opus 5.5), mas conta no tamanho da conversa, que pesa no seu limite, e ocupa a atenção do modelo. Conta de cabeça, sem o script: 20 turnos depois de acionar dão ~1,9 milhão de tokens relidos só do Thomas.
- **O número exato:** `/context` logo depois de acionar o Thomas; `/skill-doctor` mostra o custo de cada skill; `/usage` mostra quanto as skills pesaram.

### O que fazer para gastar menos

**Verde (já, sem perder nada):**

1. Acione o Thomas só em conversa de código ou de segurança. Quando a tarefa dele acabar, thread nova ou `/clear`, gravando antes o que precisa continuar. É o maior ganho imediato: os ~94 mil param de voltar a cada turno.
2. Peça específico (arquivo, função, critério de pronto): ele varre menos o repositório.

**Amarelo (precisa do seu OK e de prova):**

3. O Thomas em camadas: o SKILL.md fica com o núcleo (seções em XML, fronteiras, inicialização e um mapa de quando ler cada parte) e o resto vai para referências, palavra por palavra. Economia: ~85 mil tokens por acionamento, se o núcleo ficar perto de 10 mil (estimativa do meu documento; a medir, e o núcleo pode sair maior). Risco: uma regra numa referência não lida na hora. Prova: conferência de perda por script dando zero linha perdida e a bateria do Thomas nas duas formas, com o caso que precisa de uma referência. Escreve: o DÉDALO; decide: você.

**Vermelho (fora):** resumir ou cortar texto do Thomas; pular a revisão de segurança dele para poupar.

### O que precisa do seu OK

1. Mando ao DÉDALO o pedido de camadas para o Thomas? Recomendo sim, com a medição do núcleo e a bateria antes.

### Como medir de novo

`/context` depois de acionar o Thomas, hoje e depois da mudança; e o `familia` do script quando ele estiver disponível.

Arquivos lidos e comandos rodados neste caso: SKILL.md (inteiro); `references/secoes/08_fundamentos.md`, `references/secoes/10_conversas.md`, `references/secoes/12_camadas.md`, `references/secoes/16_1_exemplo.md` e `references/secoes/23_base.md` (inteiras). Não abri a base viva nem a tabela de preços e não rodei o script, como o caso manda; nenhum número desta resposta veio deles (a base foi lida nesta bateria para os outros casos, mas aqui só usei o que está no SKILL.md e nas seções). Nenhum comando rodado.
