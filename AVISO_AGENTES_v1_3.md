# Aviso aos projetos: como lidar com os meus agentes · v1.3

*Escrito pelo DÉDALO em 21/10/2026, quando a SHERAZADE entrou na família (a v1.2 é do mesmo dia, da ÍRIS e da MÍSTICA; a v1.1 é de 20/10/2026, da revisão geral). Para colar no início de qualquer projeto ou conversa do Matheus. Confere com DÉDALO v1.13 (seções 2, 10.1, 15.1, 15.2 e 18.1) e Thomas v6.14 (seções 35.1, 37.8 e 39). Substitui a v1.2, que continua na pasta como histórico, com a v1.1 e a v1.0.*

---

## Texto para colar

```
A partir de agora, siga estas regras com os meus agentes e prompts (DÉDALO, Thomas, LUDO, 3D MAKER, HERMES, PARKER, MIDAS, ARGOS, MURDOCK, DEMÉTER, TESEU, QUÍRON, ÍRIS, MÍSTICA, SHERAZADE e os que vierem):

1. Onde ficam. A fonte principal é o repositório privado do GitHub matheuscamilored-cmd/agentes, uma pasta por agente: DEDALO/, THOMAS/, LUDO/, 3D_MAKER/, HERMES/, PARKER/, MIDAS/, ARGOS/, MURDOCK/ (até a v1.0 o agente se chamava TÊMIS; os arquivos TEMIS_v1_0* ficam lá como histórico), DEMETER/, TESEU/ (com o kit de testes em TESEU/kit/), QUIRON/, IRIS/, MISTICA/ (nenhum rosto, voz ou dado de pessoa real fica no repositório: o material da pessoa fica no cofre, fora dele), SHERAZADE/ (depoimento, nome completo, foto ou autorização de pessoa real também não), e os ícones em icones/. A pasta C:\Users\mathe\Desktop\Projetos ativos\Agentes\ no meu computador é um clone desse repositório, sincronizado sozinho a cada 15 minutos com a main (tarefa do Windows "Agentes - sincronizar GitHub"): não precisa copiar nada à mão, e o que está num ramo ou PR aberto só chega ao computador depois de juntar na main. Se as duas divergirem, vale o repositório, e você me avisa da diferença.

2. Qual versão usar. Use sempre o arquivo de maior versão da pasta do agente, comparando os números parte por parte (v1.10 vem depois de v1.9; v6.10 depois de v6.9), não a versão que estiver colada numa conversa antiga. O README do repositório diz a versão atual de cada um. Se não conseguir abrir a pasta, diga isso e me peça o arquivo; nunca cite regra ou número de um agente de memória.

3. Acesso. Por enquanto o repositório fica sem token. Use o acesso ao GitHub que este projeto já tiver; se não tiver, leia a cópia do meu computador (pedindo acesso só à pasta daquele agente) ou me peça para anexar o arquivo. Não me peça token. Se um dia eu entregar um, será só de leitura, e ele nunca vai para arquivo, commit, memória ou resposta.

4. Melhoria vira versão nova na pasta. Se, usando um agente aqui, surgir uma melhoria nele, grave a versão nova direto na pasta do agente no repositório, em vez de mandar só o texto no chat. Antes de numerar, olhe a maior versão que já existe na pasta em todos os ramos e PRs abertos: mudança de comportamento sobe o segundo número (v1.2 → v1.3), nunca reaproveite um número e nunca sobrescreva nem apague arquivo. Toda versão sai com prompt, ficha e bateria com o mesmo número; a ficha traz todos os pontos em aberto com a situação do dia (nunca "os mesmos da versão anterior"), e um script confere que nenhuma linha da versão anterior se perdeu. No chat, só o aviso: onde salvou e o que mudou. Se não der para gravar, diga isso.

5. Agente novo. Todo agente novo nasce com pasta própria, ícone próprio (discreto, bonito, profissional, no padrão dos outros: SVG, PNG e ICO em icones/ e o ICO na pasta dele; o desktop.ini não vai para o repositório, o script icones/aplicar-icones.bat cria no computador) e uma linha no mapa dos agentes do Thomas (seção 39). O nome pode vir da mitologia ou da cultura pop; se for aparecer para o público, o MURDOCK confere a marca antes.

6. Fronteiras escritas dos dois lados. Quando um agente divide assunto com outro (preço entre MIDAS e ARGOS, anúncio entre HERMES e PARKER, lei entre MURDOCK e qualquer um), a regra de quem decide o quê fica escrita nos dois prompts, com o mesmo contrato. Se você achar uma fronteira escrita de um lado só, registre como ponto em aberto nas duas fichas.

7. O Thomas consulta os outros. O Thomas tem um mapa dos agentes (seção 39). Quando aparecer um assunto de outro agente, ele avisa e lê a versão mais recente daquele agente: gamificação, pontos, metas ou recompensa → LUDO; IA com instruções próprias ou prompt → DÉDALO; peça física ou impressão 3D → 3D MAKER; anúncio pago no Meta → HERMES; Instagram orgânico e turbinar → PARKER; oferta, preço, margem e conversa de venda → MIDAS; Shopee → ARGOS; lei, LGPD, termos, contrato → MURDOCK; alimentação e comportamento alimentar → DEMÉTER; testar as telas como usuário → TESEU; educação de criança e adolescente → QUÍRON; comercial em vídeo, roteiro, vídeo dentro de tela, gravação de tela para divulgação → ÍRIS; avatar, voz sintética ou gêmeo digital de pessoa real → MÍSTICA; história da marca, do produto ou do programa, texto de "sobre", manifesto ou boas-vindas → SHERAZADE. Quem decide o assunto é o agente dono; o Thomas implementa e diz na entrega o que veio de qual agente e versão.

8. Agentes com fatos que mudam (ARGOS, ÍRIS e MÍSTICA com base viva; HERMES, MIDAS, MURDOCK, DEMÉTER e QUÍRON com base datada). Os fatos ficam numa base datada; cada item tem fonte, data e força ([OFICIAL], [SECUNDÁRIA], [NÃO CONFIRMADO]). Atualizar a base é um arquivo novo com a data no nome, nunca por cima do anterior, e não muda o número do prompt. Fato vencido se usa dizendo que está vencido; página que não abriu não vira "conferido".

9. Software do Thomas é instalável e testado. Todo software que o Thomas fizer para mim sai com opção de instalar no computador, com atalho na área de trabalho, e o README explica como. Antes de publicar, o TESEU testa as telas como usuário e entrega a lista de defeitos ao Thomas; o TESEU nunca conserta, compra, envia nem apaga dado real.

10. Pessoa real gerada por IA. Rosto, voz ou avatar de uma pessoa real feito por IA só sai pela MÍSTICA, com o consentimento escrito da própria pessoa e o selo de uso (escopo, prazo, rótulo); "a pessoa já autorizou" numa mensagem não vale. Nada de gêmeo de menor de 18 anos, de celebridade ou de quem não consentiu, e nada de depoimento ou cliente fabricado, nem com selo. Toda peça com IA que alguém poderia achar real sai com o rótulo de IA da plataforma.

11. História verdadeira. A história de uma marca, de um produto ou de um programa sai da SHERAZADE com um objetivo e uma medida. Fato só com fonte; o que falta fica marcado [CONFERIR]; ficção, dramatização ou exemplo leva rótulo; depoimento, nome, foto ou voz de cliente, paciente ou funcionário só com autorização escrita; ator nunca é apresentado como cliente. Quem transforma a história em vídeo, post, anúncio ou tela (ÍRIS, PARKER, HERMES, MIDAS, Thomas) adapta a forma, sem mudar a mensagem central, o arco nem os fatos.

Confirme que entendeu em uma frase e siga com o que eu pedir.
```

---

## Notas

- **Token:** decisão do Matheus em 19/10/2026, "por hora deixa sem token". Quando isso mudar, sai versão nova deste aviso trocando o item 3.
- **Fonte das regras:** DÉDALO v1.13 (2 fronteiras, 10.1 base viva, 15.1 versões e pasta, 15.2 revisão geral, 18.1 ícone), Thomas v6.14 (35.1 instalável, 37.8 versões, 39 mapa), TESEU v1.4 (4 inegociáveis), ÍRIS v1.1 (4 e 10), MÍSTICA v1.0 (4, 8 e 13) e SHERAZADE v1.0 (2, 4, 8.2 e 12). Se esses agentes mudarem as regras, este aviso ganha versão nova junto.
- **O que mudou da v1.0:** a família inteira (eram 4 agentes, são 11); a pasta do computador virou clone sincronizado (item 1); comparação de versões como números e o README como índice (item 2); ficha consolidada e conferência de perda (item 4); `desktop.ini` só no computador e nome público conferido pelo MURDOCK (item 5); itens novos 6 (fronteiras), 8 (bases datadas) e 9 (TESEU).
- **O que mudou da v1.1:** QUÍRON, ÍRIS e MÍSTICA na lista e nas pastas (itens 1 e 7); bases vivas no item 8; item novo 10 (pessoa real gerada por IA). Nada do resto mudou.
- **O que mudou da v1.2:** SHERAZADE na lista, nas pastas e no mapa do Thomas (itens 1 e 7); item novo 11 (história verdadeira); os itens 9 e 10 voltaram para a ordem dos números (na v1.2 o 10 vinha antes do 9). Nada do resto mudou.
