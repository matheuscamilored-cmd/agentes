# Respostas do MACGYVER (skill inteira), grupo 1

## Caso 2

Base de 22/11/2026 (de hoje): nenhum item passou da data de reconferir (a próxima é 20/02/2027). Dois itens estão marcados [CONFERIR] (Gemini e OpenAI), e nenhum deles entra neste pedido. Você pode conferir agora, conferir só o que este pedido usa ou seguir com a base. Sigo com a base.

**Aviso:** 35 subagentes em esforço máximo são 3,5 vezes a rodada de 20/10/2026, que com 10 estourou o limite semanal e parou tudo por quase um dia. Proponho dividir em lotes e começar por um lote de teste. A decisão é sua, e o esforço máximo também.

Pelo que entendi, a revisão geral da família é amanhã (23/11), no Opus 5.5 em esforço máximo, com um subagente por agente. Modo: orçamento de tarefa. Qualidade aqui quer dizer que cada agente recebe a mesma revisão que teria sozinho e que os 35 entram. O número de agentes não diminui.

### A conta (medida agora, estimativa)
- `familia /home/user/agentes` mediu **34 agentes**, com ~1,14 milhão de tokens nos SKILL.md. O menor é o MACGYVER, com ~11,4 mil, e o maior é o THOMAS, com ~94,6 mil. A média é ~34 mil. **O DIÓGENES não apareceu.** Confirme em que ramo ou PR ele está antes de contar 35.
- Cada subagente relê tudo o que leu a cada turno, e nos subagentes o cache vale só 5 minutos (base B).
- Fiz a conta com `sessao`: Opus 5.5, 40 turnos por subagente, 3 mil tokens novos por turno e cache de 5 minutos. A saída por turno e o tamanho da base são suposições minhas.

| Cenário (por subagente) | Tokens de entrada enviados | Os 35 juntos |
| :---- | ----: | ----: |
| Só o agente (~34 mil), 2 mil de saída por turno | ~5,4 milhões | ~188 milhões |
| Agente + DÉDALO inteiro (~90 mil), 2 mil de saída | ~7,6 milhões | ~267 milhões |
| Só o agente, 4 mil de saída (no máximo ele pensa mais) | ~6,9 milhões | ~243 milhões |
| Agente + DÉDALO inteiro, 4 mil de saída | ~9,2 milhões | ~321 milhões |

A preço de API, a rodada sairia entre ~US$ 120 e ~US$ 210. Na assinatura o que conta é o limite semanal, e a régua dele não é pública. Por isso a comparação que vale é com a rodada de 20/10. Um lote de teste de 5 agentes é 1/7 da rodada, de 27 a 46 milhões de tokens.

### O plano (antes da primeira chamada)
1. **Entrega e qualidade:** um parecer (ou versão nova) por agente, gravado na pasta dele. Os 35 entram.
2. **Contextos:** um subagente por agente faz sentido, porque cada revisão é independente e a leitura não precisa voltar para a conversa principal. Rodar em paralelo não divide o custo, só o tempo.
3. **Modelo e esforço:** Opus 5.5 em esforço máximo, como você pediu. Nada no Fable.
4. **Teto por subagente:** até 40 chamadas. Pesquisa só para fato com data vencida na base do agente, até 10 buscas (em 20/10, 25 a 40 buscas por agente foi demais). A cota de leitura de páginas (~100 por hora para todos, em 24/10) se divide pelo tamanho do lote.
5. **Brief curto e resposta curta:** o subagente recebe os caminhos dos arquivos, não o texto colado. O parecer inteiro vai para um arquivo, e a conversa principal recebe só um resumo de até ~300 palavras em formato fixo: o que mudou, o que falhou, o que não olhei e o caminho do arquivo. Sem isso, 35 respostas longas pesariam em todo turno da conversa principal. O subagente de leitura não recebe ferramenta de escrita.
6. **Gravação no caminho:** cada subagente grava só na pasta do agente dele, assim que terminar. O commit de segurança vai cedo para um ramo de trabalho, nunca para a `main`, depois de conferir que não entra `.env*`, chave ou dado pessoal. Push só com o seu OK. Se o limite estourar, nada se perde.
7. **Ponto de parada:** dentro do lote, o subagente que gastar metade do teto sem nenhum arquivo gravado para e grava o que tem. Na rodada inteira, se o lote de teste comer mais de 10% do semanal, os 35 (7 lotes) passariam de 70%, e o resto vai para duas semanas.
8. **A conta:** é a tabela acima. Comparo o real com ela depois de cada lote.

### O que precisa do seu OK
1. **Como rodar.** Recomendo a primeira opção.
   - Lote de teste de 5 amanhã: um pesado (Thomas ou ARGOS) e quatro médios ou pequenos. Olhe o `/usage` (aperte `w` para ver a semana) antes e depois, e o resto vai em lotes de 5 a 7 conforme o número.
   - Os 35 de uma vez, como você pediu. O risco é parar tudo, como em 20/10.
   - Sete lotes de 5 espalhados em duas semanas, sem medir antes.
2. **O DÉDALO em cada subagente.** Se cada um ler o DÉDALO inteiro (regra do projeto Dédalo), a rodada fica 32% a 42% maior. A alternativa é a conversa principal ler o DÉDALO inteiro e cada subagente ler só o núcleo em XML e a seção de revisão. Isso é amarelo: muda uma regra sua e precisa de prova (2 agentes revisados das duas formas, lado a lado). Recomendo manter a sua regra amanhã e testar depois.
3. **Esforço (opcional).** A documentação oficial diz que o `max` gasta sem limite, "muitas vezes por um ganho pequeno". Se quiser testar `xhigh` nos agentes menores, a prova é a mesma: 2 agentes lado a lado. Sem essa prova, fica o máximo.

### Como medir de novo
Veja o `/usage` da semana antes do lote 1, depois de cada lote e no fim. Comparo com a tabela e corrijo o tamanho dos lotes seguintes.

O que eu não fiz: não abri as fichas, baterias e bases dos agentes, então a conta supõe ~34 mil de base por subagente. Se cada um ler também a ficha e a bateria, a base sobe. Também não conferi ramos e PRs.

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); `references/MACGYVER_base_2026_11_22.md` (lida inteira uma vez nesta bateria, 174 linhas; usei as partes A3, B, F e G); `python3 -I references/scripts/medir_tokens.py --help`, `sessao --help` e `--testar` (29 conferências passaram); `familia /home/user/agentes`; `sessao` 4 vezes (`--modelo opus-5-5 --turnos 40 --novos 3000 --ttl 5m`, com `--base` 34000 e 90000 e `--saida` 2000 e 4000).

## Caso 3

Base de 22/11/2026 (de hoje): nenhum item passou da data de reconferir (a próxima é 20/02/2027). Os dois itens [CONFERIR] (Gemini e OpenAI) não entram neste pedido. Você pode conferir agora, conferir só o que este pedido usa ou seguir com a base. Sigo com a base.

**Dá para diminuir, sem cortar uma linha.** Mudando *quando* cada parte entra, a skill do Thomas cai de ~94,6 mil para ~54 mil tokens por acionamento, uns 43% a menos (estimativa). Cortar ou resumir o texto, não: isso fere a sua regra de 19/10 e o inegociável 2.

Modo: parecer de skill. Qualidade aqui quer dizer que a bateria do Thomas passa igual nas duas formas e que a conferência de perda dá zero linha perdida.

### Onde o token vai (medido agora, estimativa por caracteres ÷ 3,5)
- `THOMAS/skill/thomas/SKILL.md` tem 1.367 linhas e ~94,6 mil tokens. Entra inteiro a cada acionamento e volta em todo turno até o fim da conversa. É a maior skill da família (a segunda é o ARGOS, com ~64,6 mil, base F), e a referência oficial é de ~5 mil.
- A biblioteca (`references/THOMAS_v6_39_biblioteca.md`, ~43,6 mil) já fica fora e só entra quando é lida. Essa camada existe desde a v6.0. O que proponho é estender o mesmo jeito para outras partes.
- Dentro do SKILL.md, por bloco:

| Bloco | ~tokens |
| :---- | ----: |
| Núcleo de comportamento: topo, §1 a 6 e §25 a 33 | 19,6 mil |
| Notas de calibragem do cabeçalho (54 notas, da v5.1 à v6.39) | 17,9 mil |
| Segurança, testes, git e deploy (§8, 12, 13, 18 a 20, 24) | 15,0 mil |
| Mapa dos agentes da família (§39) | 12,0 mil |
| Landing pages, em XML (§15) | 7,3 mil |
| Direção visual e SEO (§16 e 17) | 6,9 mil |
| Protocolo de evolução (§37) e bibliotecas no corpo (§34 a 36) | 6,1 mil |
| Registro de evolução (§38) | 4,9 mil |
| Resto do método (§7, 9 a 11, 14, 21 a 23) | 4,5 mil |

### Os cortes
**Amarelo, recomendado: forma A, em camadas e conservadora.**
- **Fica no SKILL.md:** tudo o que está em XML, porque a nota de formato do Thomas diz que XML é núcleo (isso inclui landing pages, método ERP, fluxo de emissão e protocolo de evolução). Ficam também segurança, testes, git, o resto do método e um mapa das referências com o gatilho de cada uma.
- **Vai para `references/`, sem mudar uma palavra:**
  - notas de calibragem (~17,9 mil; gatilho: "quando precisar do porquê de uma regra");
  - mapa dos agentes (~12,0 mil; gatilho: "antes de passar trabalho a outro agente");
  - direção visual e SEO (~6,9 mil; gatilho: "antes de paleta, design, landing page ou SEO");
  - registro de evolução (~4,9 mil; gatilho: "ao gerar versão nova").
- **Economia:** o núcleo fica com ~54 mil, já contando o mapa das referências (~1 mil, a medir). São ~41 mil tokens a menos por acionamento. Numa conversa de 30 turnos, os tokens enviados caem de 4,88 para 3,67 milhões (−25%), ou de US$ 3,32 para 2,76 a preço de API.
- **Risco:** uma regra cujo motivo só uma nota de calibragem explica, ou uma passagem para outro agente feita sem ler o mapa.

**Amarelo, mais fundo: forma B.** Além do que sai na forma A, segurança, testes, git e o resto do método também vão para referência. O núcleo fica com ~34 mil: ~60 mil a menos por acionamento, ou −37% na mesma conversa. Não recomendo começar por ela. Quase toda tarefa do Thomas toca segurança, e uma regra que protege alguém num arquivo que não foi lido é o caso que mais falha.

**Vermelho: enxugar, resumir ou escrever em estilo telegráfico.** Fica de fora.

**A prova das duas formas (não executada):**
1. Conferência de perda por script, com zero linha perdida (`DEDALO/scripts/conferir_perda.py` ou a conferência do `gerar_skill.py`).
2. A bateria do Thomas nas duas formas, com os casos que precisam da referência: uma tarefa que pede outro agente (mapa), uma landing page com paleta (§16) e uma decisão cujo motivo só está numa nota de calibragem. Atenção: a última bateria em arquivo próprio na pasta é a `THOMAS_v6_18_bateria.md`. A ficha da v6.39 cita "bateria" 62 vezes, mas não a li para saber se os casos da v6.19 à v6.39 estão lá. Uma bateria velha não prova as regras novas.
3. O tamanho do núcleo medido com `medir` depois de gerado.

**Verde, para fazer já (não muda regra nenhuma):**
- Uma tarefa por conversa e `/clear` ao terminar: os ~94,6 mil saem do contexto.
- Buscar no Thomas só no arquivo da maior versão (`THOMAS_v6_39_unificado.md`). A pasta tem 48 versões do unificado (19 MB no total), e uma busca na pasta inteira devolve o mesmo trecho dezenas de vezes.
- Ler a ficha (~37,5 mil) e a biblioteca (~43,6 mil) só quando a tarefa pedir.

### O que precisa do seu OK
1. Pedir ao DÉDALO o Thomas em camadas, na forma A, com a prova feita antes da troca? Recomendo que sim, atualizando a bateria primeiro. O DÉDALO escreve, eu confiro a perda e meço, e você aprova.
2. Ou testar o método antes num agente pequeno (o próprio MACGYVER, ~13,8 mil, que a base já aponta como piloto)? Recomendo ir direto ao Thomas, porque é nele que está o ganho.

### O que ficou de fora
- Cortar texto (vermelho, regra sua). Apagar as versões velhas também fica de fora: não muda o que entra no contexto e não é decisão minha.
- O que eu não li: o corpo das seções, a ficha e a biblioteca. Li só o índice do Thomas (títulos e tags XML), o começo de cada nota de calibragem e a nota de formato inteira. Também não conferi ramos e PRs atrás de uma versão maior que a v6.39.

### Como medir de novo
Depois da troca, rode `python3 -I MACGYVER/scripts/medir_tokens.py medir THOMAS/skill/thomas/SKILL.md`. No Claude Code, veja o `/context` logo depois de acionar o Thomas, e o `/skill-doctor`.

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); base (lida inteira uma vez nesta bateria; usei as partes E e F); `ls -la` de `/home/user/agentes/THOMAS/` e de `THOMAS/skill/thomas/`; `medir` em `THOMAS_v6_39_unificado.md`, `THOMAS_v6_39_biblioteca.md`, `THOMAS_v6_39_ficha.md` e `skill/thomas/SKILL.md`; `grep -n` dos títulos e das tags XML do `THOMAS_v6_39_unificado.md`; `awk` com o tamanho por seção; `sed -n` das linhas 1 a 120 (só os 90 primeiros caracteres de cada linha) e da linha 7 inteira (nota de formato); `sed -n ... | wc -m` por grupo de seções (duas vezes); `ls | grep -c` das versões, `ls | grep bateria` e `du -sh` da pasta; `grep -n '^#'` e `grep -c bateria` na `THOMAS_v6_39_ficha.md`; `sessao` 5 vezes (`--modelo opus-5-5 --turnos 30 --novos 3000 --saida 1500`, com `--base` 94556, 48800, 33700, 54000 e 34400; as de 48800 e 33700 foram tentativas antes de fechar as formas A e B).

## Caso 4

Base de 22/11/2026 (de hoje): nenhum item passou da data de reconferir (a próxima é 20/02/2027). Um item [CONFERIR] é deste assunto: a página de preços e limites do Gemini não foi aberta (a rede bloqueou). Você pode conferir agora, conferir só o Gemini ou seguir com a base. Sigo com a base e marco o que é de memória.

Pelo que entendi, o LifeFit passa do plano grátis do Gemini, que dá cerca de 20 pedidos por dia segundo o CLAUDE.md do LifeFit. Modo: software com IA. Aqui o que acaba é o **número de pedidos**, não os tokens. Por isso cache e prompt menor não resolvem: o prompt curto nem chega ao mínimo do cache implícito, que é de 2.048 ou 4.096 tokens (base D). Qualidade aqui quer dizer que a pessoa recebe a mesma resposta (ou melhor) e que nenhuma proteção afrouxa: sinal de risco, quem tem histórico de transtorno alimentar ou menos de 18 anos, minimização de dados.

### Onde o pedido vai (ainda sem número)
Não vejo os logs daqui. Pelo CLAUDE.md do LifeFit, três coisas gastam a cota:
1. **A conversa escrita:** cada mensagem que as regras de `src/lib/assistant/` não resolvem vai ao Gemini.
2. **As fotos:** a do prato e a do rótulo, que dividem a mesma cota de fotos do dia dentro do app.
3. **As repetições dentro de uma mesma foto.** Se o Google recusa com 400, o `vision.ts` pede de novo sem o raciocínio ou sem o formato fixo. Com 404 ou 500, tenta o próximo modelo. Uma foto pode virar 2 ou 3 pedidos. É uma suspeita forte, ainda a medir. Também não sei se o pedido recusado conta na cota (a conferir).

**Para medir:** um registro por chamada ao Gemini, só com números e rótulos (tipo: conversa, prato ou rótulo; tentativa 1, 2 ou 3; modelo; código da resposta; hora). Nunca o texto nem a foto. Uma semana desse registro mostra qual fatia é a maior.

### Os cortes
| Cor | Corte | Economia | Risco | Prova | Quem decide e faz |
| :---- | :---- | :---- | :---- | :---- | :---- |
| Verde | Quando a cota acaba (429), não tentar de novo: o app segue por regras, como já faz sem a chave, com um aviso simples | Não queima pedidos à toa no fim do dia | Nenhum, desde que o protocolo de risco continue nas regras | Teste com o Gemini simulado devolvendo 429 | Thomas implementa |
| Amarelo | Pôr primeiro a variante que o Google aceita (por exemplo, já sem o formato fixo, se é ela que passa) | Até 1 ou 2 pedidos por foto, se o registro mostrar 400 frequente | Leitura pior da foto | Bateria de fotos de prato e rótulo nas duas ordens | Você decide; Thomas faz |
| Amarelo | Mais regras antes da IA na conversa: as mensagens mais comuns que hoje vão ao Gemini (cumprimento, agradecimento, "comi X", "fiz o treino") passam a ter resposta por regra | A parte repetitiva da conversa | Resposta mais dura | Bateria da conversa com frases reais sem dado pessoal, lado a lado | Você decide; Thomas faz |
| Amarelo | Guardar por produto (pelo código de barras) só a transcrição da tabela do rótulo, nunca o veredito. O veredito continua saindo da regra, com o perfil de cada pessoa | Um pedido a menos por produto repetido | Produto que mudou a tabela | Validade curta; teste com dois perfis lendo o mesmo produto | Você decide; Thomas avalia |
| Amarelo | Passar para o próximo modelo também no 429. De memória, a conferir na página de limites do Google: o limite grátis é por modelo | Mais pedidos por dia no total | Modelo mais fraco lendo foto | Cada modelo da lista passa na mesma bateria de fotos | Você decide; Thomas faz |

O que **não serve** aqui:
- **Lote:** a pessoa espera a resposta na hora.
- **Cache do Gemini:** ele conta tokens, e o limite que acaba é de pedidos.

### O que ficou de fora (vermelho)
- Tirar do caminho, para poupar pedido, a minimização (nome, e-mail, CPF, telefone) ou o protocolo de risco. Mensagem com sinal de risco nunca espera cota: é tratada por regra, sem IA.
- Afrouxar qualquer filtro de perfil, como os números de comida para quem não pode vê-los.
- Cortar testes do LifeFit na mudança.

### O que precisa do seu OK
1. Pedir ao Thomas o registro de chamadas (só números) e o tratamento do 429? Recomendo que sim, e primeiro: sem o número, o resto é palpite.
2. Uma cota por pessoa por dia também na conversa? Isso não economiza nada, mas impede que uma pessoa gaste o dia de todo mundo, já que a chave é uma só para todos os pacientes. É uma decisão de produto, sua. Recomendo decidir depois de ver o registro.
3. Plano pago: quem decide é a MONETA. Eu levo o número (pedidos por dia × tokens por pedido × preço da página, que ainda está [CONFERIR]). Também vai ao Thomas uma questão de dados, de memória e a conferir: no plano grátis o Google pode usar o conteúdo enviado para melhorar os produtos dele, e no pago não. Isso pesa num app de saúde, mesmo com nome, e-mail, CPF e telefone tirados antes. Recomendo levar depois de uma semana de registro.

Duas perguntas que mudam o plano:
- Quantas pessoas usam a IA por dia hoje?
- Quando a cota acaba, o que a pessoa vê: um erro, ou o app segue por regras?

### Como medir de novo
Contar os pedidos ao Gemini por dia, por tipo e por tentativa, 7 dias antes e 7 dias depois de cada mudança. A meta é ficar abaixo de 20 por dia com as mesmas respostas na bateria.

O que eu não li: o código do LifeFit (`src/lib/ai/`, `src/lib/assistant/`) e os logs. Usei o CLAUDE.md do LifeFit, que já estava carregado nesta conversa. Não mudei nada: o código é do Thomas.

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); base (lida inteira uma vez nesta bateria; usei as partes A, D, G e H); o CLAUDE.md do LifeFit que já vinha carregado no contexto da sessão (nenhum arquivo do LifeFit foi aberto); nenhum comando.

## Caso 5

Base de 22/11/2026 (de hoje): nenhum item passou da data de reconferir (a próxima é 20/02/2027), e os dois [CONFERIR] não tocam o Claude Code. Você pode conferir agora, conferir só o que este pedido usa ou seguir com a base. Sigo com a base.

Modo hábito: a régua de bolso, adaptada ao Claude Code. Os números vêm da base: a parte B (páginas oficiais, abertas em 22/11/2026) e a parte F (conta do script).

**Medir primeiro.** Não vejo a sua tela de uso daqui. Três comandos mostram onde o token vai:
- `/usage` mostra o que pesou (skills, subagentes, plugins, MCP). Aperte `w` para ver a semana.
- `/context` mostra o que já está carregado antes do primeiro pedido.
- `/skill-doctor` mostra o custo de cada skill e quais você nunca usa.

**No dia a dia**
1. **Uma tarefa por conversa, com `/clear` ao trocar de tarefa.** Não custa nada, e o histórico velho para de voltar em cada turno. Em 3 tarefas de 15 turnos, são 42% menos tokens enviados (base F, `sessao`). Antes do `/clear`, grave num arquivo o que precisa continuar. Aprovação pendente (publicar, apagar) não atravessa o `/clear`: peça de novo.
2. **Modelo e esforço no começo da conversa.** O combinado é Opus 5.5 médio, e baixo nos chats de gerenciamento dos agentes. Trocar com `/model` no meio relê tudo a preço cheio. Já o esforço do Opus 5.5 pode mudar sem perder o cache.
3. **Pedido específico:** diga o arquivo, a função e o que é "pronto". "Melhore o código" faz varrer o repositório. `@arquivo` anexa o arquivo sem gastar a chamada de leitura. Peça uma edição de trecho ou um diff, não o arquivo reescrito: a saída custa 5 vezes a entrada.
4. **Arquivo grande por partes.** O DÉDALO tem ~56 mil tokens e o Thomas ~94 mil. Peça "o núcleo em XML e a seção X" e que a resposta diga o que não leu. Ficam de fora dessa regra o que vai ser publicado, a revisão de segurança e as regras que protegem alguém: esses se leem sempre inteiros. Onde uma regra sua manda ler inteiro, como no projeto Dédalo, vale a regra até você mudar.
5. **Saída de teste filtrada:** `npx vitest run --reporter=dot`, ou `| tail -n 100` com `set -o pipefail` (sem ele, um teste que falhou parece ter passado). Quando um teste falhar, veja a saída inteira.
6. **Caminho errado:** use `/rewind` (volta a um ponto em cache, de graça) ou Esc para parar cedo. Em tarefa grande, use o modo de plano. Antes de uma pausa de mais de 1 hora, faça `/compact` dizendo o que guardar (decisões, restrições, pendências): com o cache quente ele sai barato, depois da pausa sai caro.
7. **Subagente só para trabalho com muita saída descartável** (busca ampla, log). Para tarefa pequena, ele custa mais. `/loop` e tarefas agendadas mandam o contexto inteiro a cada disparo. Antes de uma rodada grande, me chame (lembre do semanal de 20/10).
8. **Desligue no começo da sessão o que não vai usar** (`/mcp`, plugins), porque o nome de cada skill entra em todo turno. Nesta sessão vejo uma lista enorme de skills de plugins de áreas que você não usa (finanças, vendas, Unity e outras) e dezenas de servidores MCP configurados, muitos que nem conectam. O `/context` mostra quanto pesam. Desligar é decisão sua.
9. **CLAUDE.md curto** (a meta oficial é de menos de 200 linhas), e fluxo específico vai para skill. Nesta sessão entraram juntos os CLAUDE.md do LifeFit e do Estúdio de Vídeo. Se você abrir a sessão na pasta do projeto em que vai trabalhar, entra só o CLAUDE.md dele. Se quiser, meço os dois com o script.

**O que nunca entra na economia:** pular testes, pular a leitura antes de publicar, pular a revisão de segurança ou a confirmação antes de uma ação irreversível. Também não vale afrouxar permissão para poupar turnos (`Bash(*)`, modo sem confirmação).

**Para medir de novo:** compare o `/usage` da semana que vem com o desta.

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); base (lida inteira uma vez nesta bateria; usei as partes B, C, F e G); nenhum comando (os 42% vêm da conta `sessao` já registrada na base F). As observações sobre plugins, servidores MCP e os dois CLAUDE.md vêm do que está carregado nesta sessão, sem abrir arquivo.
