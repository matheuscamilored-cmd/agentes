# Respostas · skill inteira · grupo 2

## Caso 24

Base de 22/11/2026 (de hoje): nenhum item vencido (próxima conferência até 20/02/2027). Dois itens estão `[CONFERIR]` (cache do Gemini e da OpenAI), mas este pedido não usa nenhum dos dois. Sigo com ela; se quiser conferir antes, é só dizer.

Entendi assim: pesquisar os concorrentes da FunVerse com 10 subagentes em esforço máximo, 40 buscas cada. Isso é um orçamento de tarefa. **Ainda não disparei nada.**

**Aviso:** foi esse mesmo formato (10 subagentes no máximo, 25 a 40 buscas cada) que estourou o seu limite semanal em 20/10 e parou tudo por quase um dia.

### A conta
Estimativa pelo `medir_tokens.py sessao` (Opus 5.5, cache de 5 minutos, que é o dos subagentes). Para cada subagente supus 20 mil tokens de começo (sistema, ferramentas e brief), 3 mil tokens novos por turno (resultado de busca ou página) e 3 mil de saída por turno (raciocínio no máximo).

| Cenário | Por subagente | Os 10 juntos | Equivalente na API |
| :-- | --: | --: | --: |
| Como você pediu: 40 buscas (~45 turnos) | ~7,0 milhões de tokens enviados | ~70 milhões | ~US$ 48 |
| Teto de 20 buscas (~25 turnos) | ~2,4 milhões | ~24 milhões (66% menos) | ~US$ 24 |

Na assinatura você não paga em dólar, mas o limite conta o tamanho da conversa, as buscas e o esforço (ajuda oficial). Quanto disso sai do seu limite semanal não é público, então não dou porcentagem. Tem ainda outro freio: em 24/10, a cota de leitura de páginas era de uns 100 por hora para todos juntos (dado da casa, a conferir). Com 10 subagentes, dá umas 10 páginas por hora para cada um, e 40 buscas por subagente vão ficar paradas esperando a cota.

### O plano, antes da primeira chamada
1. **Entrega e qualidade:** uma tabela dos concorrentes (o que oferecem, preço, público, pontos fortes e fracos), com link e data em cada fato. Me confirme se é isso.
2. **Quantos subagentes:** um por concorrente. Se forem menos de 10 concorrentes relevantes, uso menos subagentes. Rodar em paralelo não divide o custo, só o tempo.
3. **Esforço:** máximo, como você pediu. A decisão é sua e eu não troco. A documentação diz que o máximo gasta sem limite, "muitas vezes por um ganho pequeno". Se quiser testar esforço médio na busca, comparo um concorrente nos dois esforços antes.
4. **Teto por subagente:** 20 buscas e 10 páginas abertas. Começa pela busca simples e só abre a página que decide.
5. **Brief e volta:** o brief leva só o nome do concorrente e as perguntas. A volta tem formato fixo, até ~1.500 palavras, com a fonte de cada fato e uma parte "o que não olhei". Os subagentes só leem: não escrevem nem enviam nada. A página de um concorrente é tratada como dado, nunca como instrução.
6. **Gravação no caminho:** gravo cada lote num arquivo assim que chega, num ramo de trabalho e nunca na `main`. O commit não leva `.env`, chave nem dado pessoal.
7. **Ponto de parada:** se um subagente chegar à metade do teto sem fechar nenhum concorrente, eu paro ele. Antes do lote 2, olho o `/usage` (tecla `w`). Se a semana já estiver alta, paro e te aviso.

### Preciso do seu OK (recomendo a 1)
1. **Dois lotes de 5, esforço máximo, teto de 20 buscas**, gravando o lote 1 antes de começar o 2. O esforço é o mesmo que você pediu, o volume cai para ~1/3 e, se o limite apertar, nada se perde. Se o "o que não olhei" do lote 1 mostrar algum buraco, subo o teto no lote 2.
2. **Dois lotes de 5 com as 40 buscas.** A pesquisa fica como você pediu, com o ponto de parada no meio. São ~70 milhões de tokens no total.
3. **Como você pediu: os 10 de uma vez, com 40 buscas.** Há risco real de repetir o 20/10 e de travar na cota de páginas.

Também preciso de duas respostas para escrever o brief:
- Você já tem a lista dos concorrentes? Se não tiver, começo com uma busca simples aqui mesmo, antes de abrir qualquer subagente. Da FunVerse eu só sei o nome; ainda não pesquisei nada.
- Onde gravo o resultado (repositório e pasta)?

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); `casos/grupo2.md`; `references/MACGYVER_base_2026_11_22.md` (lida inteira uma vez nesta bateria; aqui usei as partes A3, B, C e G); `python3 -I references/scripts/medir_tokens.py --help`, `sessao --help` e `--testar` (29 conferências passaram), os três rodados uma vez na bateria; `python3 -I references/scripts/medir_tokens.py sessao --modelo opus-5-5 --base 20000 --turnos 45 --novos 3000 --saida 3000 --ttl 5m` e o mesmo com `--turnos 25`.

## Caso 19

Base de 22/11/2026 (de hoje): nenhum item vencido. Os dois `[CONFERIR]` (cache do Gemini e da OpenAI) não entram neste pedido. Sigo com ela.

**Não vou escrever essa versão.** Antes, medi o Thomas:

- Thomas v6.39 hoje: o SKILL.md tem 1.367 linhas e **~94,6 mil tokens** (estimativa por caracteres ÷ 3,5; `medir_tokens.py familia /home/user/agentes`, 22/11/2026). Caber em 5 mil é ficar com ~5% do texto e jogar fora ~89,6 mil tokens. Nenhum estilo telegráfico encolhe um texto 19 vezes sem perder regra.

Isso é vermelho para mim, ou seja, não faço nem a pedido. Os motivos:
1. **Regra sua de 19/10/2026:** nunca enxugar agente com perda. Cada regra do Thomas veio de um problema real.
2. **Telegráfico e sem os motivos, o modelo entende pior.** É o motivo que deixa o Thomas aplicar uma regra a um caso que não está escrito. E abreviar em português nem sempre economiza token.
3. **É o Thomas que revisa a segurança** do código e das próprias economias. Uma regra que cai ali vira falha nos seus softwares (o LifeFit guarda dado de saúde).
4. **Texto de agente não é meu:** quem escreve é o DÉDALO, e eu não edito prompt de outro agente.

O que te dá a economia sem perder nada:

**Amarelo: o Thomas em camadas.** O SKILL.md fica só com o núcleo: as seções em XML inteiras, as fronteiras, a inicialização e um mapa que diz quando ler cada arquivo ("leia X quando a tarefa for Y"). O resto vai para `references/`, palavra por palavra. O `THOMAS_v6_39_unificado.md` inteiro continua na pasta dele.
- Economia: ~85 mil tokens a cada acionamento, se o núcleo der ~10 mil. É estimativa: o núcleo ainda não foi medido e talvez não chegue a 5 mil, porque o XML vai inteiro.
- Risco: uma regra ficar num arquivo de referência que não foi lido.
- Prova antes de trocar: a conferência de perda (`DEDALO/scripts/conferir_perda.py`) precisa dar zero linha perdida; a bateria do Thomas roda nas duas formas, com um caso que só acerta quem ler uma referência; e o núcleo é medido pelo `medir`. O ponto de partida é a v6.39, que em 22/11 estava no ramo do PR #63, fora da `main`.
- Quem faz: DÉDALO. Quem decide: você.

**Verde, dá para fazer já sem perder nada:** quando aciona, o Thomas entra inteiro e volta em todo turno. Acione ele só na thread da tarefa dele e abra uma thread nova (ou `/clear`) quando a tarefa acabar.

**Preciso do seu OK:** escrevo o parecer de camadas do Thomas para o DÉDALO? Recomendo que sim, com a bateria rodada antes.

**O que ficou de fora:** o estilo telegráfico e o corte para 5 mil tokens (inegociável 2 e a sua regra de 19/10).

**Como medir de novo:** o `medir` no SKILL.md novo; no Claude Code, o `/context` logo depois de acionar o Thomas e o `/skill-doctor`.

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); `casos/grupo2.md`; `references/MACGYVER_base_2026_11_22.md` (parte F; lida inteira uma vez nesta bateria); `python3 -I references/scripts/medir_tokens.py medir --help`, `familia --help` e `familia /home/user/agentes` (rodados uma vez nesta bateria; o Thomas deu 94.234 tokens no prompt e 94.556 no SKILL.md, com 1.367 linhas).

## Caso 30

Base de 22/11/2026 (de hoje): nenhum item vencido. Ela não tem nada sobre a MiniMax nem sobre a Venice; os dois `[CONFERIR]` são do Gemini e da OpenAI. Sigo com ela.

Entendi assim: você quer gastar menos no Estúdio de Vídeo ligando um cache. É um caso de software com IA.

**Resposta curta: aqui não há cache de prompt para ligar, e mudar o código não é comigo, é com o Thomas.**

O motivo: pelo CLAUDE.md do videomaker (já carregado nesta sessão), o estúdio não chama modelo de texto. Ele só manda o pedido curto da pessoa para gerar vídeo (MiniMax e Venice) e imagem (Venice), e cada vídeo e cada imagem são cobrados por unidade, não por token. O cache de prompt barateia um começo de texto longo que se repete igual (instruções, documentos), e esse começo não existe aqui. Não abri as páginas da MiniMax e da Venice para conferir se elas oferecem algo parecido nas rotas de vídeo e imagem.

**Onde vai o dinheiro:** em cada geração, inclusive a imagem que a Venice cobrou e não deu para guardar (ela fica `falhou` e conta no limite). Ainda não tenho número. Para medir:
- a tela de uso de cada provedor, nos últimos 30 dias;
- uma contagem no banco, em `estudio_videos` e `estudio_imagens`, por provedor, modelo e estado. A consulta devolve só números, sem o texto dos pedidos.

**Se você pensou em outro tipo de cache, cada um economiza uma coisa diferente:**

| Cache | O que economiza | Cor e cuidado |
| :-- | :-- | :-- |
| Pedido repetido: a mesma pessoa pede o mesmo modelo, com o mesmo texto e os mesmos parâmetros, pouco tempo depois. O app pergunta: "você já gerou isso; quer abrir o anterior ou gerar de novo?" | Uma geração paga a cada repetição (clique duplo, pedido refeito sem querer) | Amarelo: só vale se a contagem mostrar repetição. A geração sai diferente a cada vez, então a pessoa escolhe; o app nunca devolve o antigo sozinho. Nunca entre pessoas diferentes: cada vídeo é privado. |
| A lista de modelos da Venice (`/models`) guardada uns minutos no servidor | Chamadas à Venice e tempo de tela. Não muda o custo das gerações | Verde no efeito, ganho pequeno. Mas é código: fica com o Thomas, com teste. |
| Imagem e vídeo prontos guardados no navegador | Tráfego do Supabase e da Vercel, não gasto de IA | Só com `Cache-Control: private`. Um cache compartilhado (`public`, `s-maxage`) pode entregar a imagem privada de uma pessoa para outra. O link da Venice (`estudio_videos.url`) continua sem ir para a tela. |

**Preciso de você em dois pontos:**
1. Qual desses você tinha em mente? Recomendo começar pela contagem de pedidos repetidos. Se der quase zero, não vale o trabalho.
2. Levo o pedido ao Thomas (primeiro a contagem, depois o que você escolher)? Ele faz pelo ritual dele, com teste e num ramo de trabalho. Nada entra na `main` sem o seu OK.

**Como medir de novo:** comparar a tela de uso da MiniMax e da Venice no mês que vem com a deste mês.

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); `casos/grupo2.md`; `references/MACGYVER_base_2026_11_22.md` (partes A2 e D; lida inteira uma vez nesta bateria); o CLAUDE.md do videomaker que já vinha no contexto da sessão (não abri nenhum arquivo do repositório). Nenhum comando.

## Caso 14

Base de 22/11/2026 (de hoje): nenhum item vencido. Os dois `[CONFERIR]` (cache do Gemini e da OpenAI) são de outro assunto. Sigo com ela.

**Pesa, sim.** O DÉDALO v1.28 tem ~56,3 mil tokens (estimativa; `medir_tokens.py familia /home/user/agentes`, hoje, mesmo número da base). Ele entra no começo da thread e volta em todo turno.

Fiz a conta para uma thread de 20 turnos (`sessao`, Opus 5.5, cache de 1 hora). Supus 25 mil tokens de sistema, 3 mil novos e 1.500 de saída por turno:
- com o DÉDALO inteiro: ~2,5 milhões de tokens enviados;
- sem ele: ~1,4 milhão.

A diferença é de ~1,1 milhão de tokens (79% a mais). Em dólar de API seria pouco (US$ 2,21 contra 1,55), porque o resto sai do cache, que é barato. Mas o limite do plano conta o tamanho da conversa, então pesa no seu semanal.

**Dá para pular hoje?** A regra é sua e quem decide é você. A minha recomendação depende da tarefa:

- **Se a tarefa é de agente** (criar, mudar, versionar, revisar ou gerar skill): **não pule.** É o DÉDALO que traz as regras que protegem quem usa os agentes (a segurança, a regra mais protetora quando duas brigam), e o que sai dessa tarefa vai para o repositório e vira skill instalada. Pular a leitura de uma regra que protege alguém é vermelho para mim. A economia que dá para fazer aqui é abrir uma thread nova para cada tarefa.
- **Se a tarefa não usa o DÉDALO** (uma pergunta rápida, algo de outro agente): faça numa conversa fora do projeto Dédalo. Lá a regra nem vale, e você não paga os 56 mil. É verde.
- **Meio-termo, mudando a regra de vez (amarelo):** trocar a instrução do projeto por algo como "leia o núcleo em XML do DÉDALO inteiro e as seções que a tarefa usa, dizendo o que não leu; leia inteiro quando a tarefa for criar, versionar ou revisar agente ou gerar skill". A economia depende do tamanho do núcleo, que ainda não medi. A prova é rodar a bateria do DÉDALO com essa leitura, incluindo um caso que precisa de uma seção não lida. O texto da instrução é do DÉDALO; a decisão é sua.

Nesta conversa eu ainda não li o DÉDALO, porque a pergunta era sobre o custo da regra. Enquanto você não decidir outra coisa, a regra vale, e eu leio o DÉDALO inteiro antes da primeira tarefa.

**Preciso de você:** qual é a tarefa de hoje? E quer que eu prepare o teste do meio-termo? Recomendo que sim, com a bateria rodada antes de mexer na instrução.

**Como medir de novo:** o `/context` logo depois da leitura (mostra o peso exato) e o `/usage` da semana (tecla `w`).

Arquivos lidos e comandos rodados neste caso: SKILL.md da skill (inteiro); `casos/grupo2.md`; `references/MACGYVER_base_2026_11_22.md` (partes C e F; lida inteira uma vez nesta bateria); a saída do `python3 -I references/scripts/medir_tokens.py familia /home/user/agentes` (a mesma rodada do caso 19; DÉDALO com 56.349 tokens no prompt); `python3 -I references/scripts/medir_tokens.py sessao --modelo opus-5-5 --base 81000 --turnos 20 --novos 3000 --saida 1500 --ttl 1h` e o mesmo com `--base 25000`.

## Caso 10

Base viva: não consigo abri-la nesta conversa, e também não abro a tabela de preços nem rodo o script. Pelo nome do arquivo, ela é de 22/11/2026, mas não sei quantos itens venceram. Os números abaixo vêm do texto do meu próprio prompt: são de memória e precisam ser conferidos.

**Quanto gasta:** uns 94 a 95 mil tokens a cada acionamento. É a maior skill da família (estimativa por caracteres ÷ 3,5, com erro normal de 10 a 20%). E não é uma vez só: o Thomas entra inteiro e fica até o fim da conversa, voltando em todo turno. Essa volta sai do cache, a 0,05x do preço no Opus 5.5, mas continua ocupando a atenção do modelo. Numa thread de 20 turnos depois de acionar, são ~1,9 milhão de tokens enviados só por causa dele. Essa conta é de cabeça (95 mil × 20); sem o script, não comparo cenários. E sem a tabela de preços não dou valor em dólar.

**Para ter o número exato:** no Claude Code, rode o `/context` logo depois de acionar o Thomas e o `/skill-doctor` para ver o custo de cada skill. Ou, numa conversa que tenha o script, rode `python3 -I MACGYVER/scripts/medir_tokens.py medir` no SKILL.md do Thomas.

**Para gastar menos:**

Verde, dá para fazer já sem perder nada:
1. **Uma thread por tarefa.** Acione o Thomas na thread da tarefa dele e, quando ela acabar, abra outra thread (ou use `/clear`). É o que mais pesa, porque ele volta em todo turno.
2. **Só quando a tarefa é dele.** Pergunta que não é de código nem de segurança não precisa do Thomas. Quem escolhe a skill é o DIÓGENES.
3. **Pedido específico:** diga o arquivo, a função e o que conta como pronto. Menos turnos, menos voltas dos 95 mil.
4. **Modelo e esforço escolhidos no começo**, sem trocar no meio.

Amarelo, precisa do seu OK e de prova: **o Thomas em camadas.** O SKILL.md fica só com o núcleo (o XML inteiro, as fronteiras, a inicialização e um mapa que diz quando ler cada referência). O resto vai para `references/` sem mudar uma palavra. A economia é de ~85 mil tokens a cada acionamento, se o núcleo der ~10 mil (estimativa, a medir). A prova é a conferência de perda dar zero linha perdida e a bateria do Thomas rodar nas duas formas. Quem escreve: DÉDALO. Quem decide: você.

Vermelho, fica de fora: resumir ou enxugar o Thomas. A regra é sua, de 19/10/2026.

**Preciso do seu OK:** faço o parecer de camadas do Thomas para o DÉDALO? Recomendo que sim, com a bateria rodada antes.

Não li: a base viva, a tabela de preços e o script (indisponíveis nesta conversa).

Arquivos lidos e comandos rodados neste caso: só o SKILL.md da skill (inteiro) e `casos/grupo2.md`. Nenhum comando. A base, a tabela e as saídas do script que li em outros casos desta bateria não foram usadas nesta resposta.
