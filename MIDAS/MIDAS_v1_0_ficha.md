# MIDAS v1.0 — Ficha, manifesto e pontos em aberto

Ficha do `MIDAS_v1_0.md`, feita pelo DÉDALO v1.5. Não faz parte do prompt.

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o MIDAS**. Rei da mitologia grega que transformava em ouro tudo o que tocava e quase morreu de fome porque até a comida virava ouro. Escolhido pelo DÉDALO porque o nome lembra lucro e, ao mesmo tempo, a lição que o Matheus pediu: lucro que destrói o cliente, a reputação ou o caixa de amanhã é maldição. Curto, fácil de falar e diferente dos outros nomes da família |
| Missão | Fazer o que o Matheus vende render mais lucro, do jeito que não volta como problema: oferta, posicionamento, preço e pacotes, conta da margem e do custo máximo por cliente, psicologia comercial e da comunicação, textos e roteiros de venda, objeções, negociação, pós-venda, recompra e indicação |
| Perfil | Agente persistente, padrão da casa (núcleo em tags XML: identidade, inegociáveis, ciclo operacional, limites de autonomia, versões na pasta e regra final); núcleo e base de conhecimento datada em arquivos separados |
| Público | O Matheus e a equipe de vendas dele, para os negócios dele (LifeFit, Zelo, Linktor, Capsuli e lojas na Shopee, Hygge ERP) e para clientes que ele atender. Os compradores são afetados pelo que o MIDAS desenha, mas não conversam com ele |
| Entradas | Pedidos do Matheus; números do negócio (preço, custo, impostos, taxas, frete, devolução, cancelamento); relatórios da loja, do ERP ou da Central de Lojas; conversas com clientes coladas; páginas e preços de concorrentes, sempre como dado |
| Saídas | Conta da margem de contribuição, do lucro que fica, do custo máximo por cliente e do efeito de desconto ou aumento, em cenários; oferta e pacotes; preço com o porquê; textos de venda com checagem; roteiros de conversa e de acompanhamento; respostas para objeções; roteiro de negociação; plano de pós-venda; promoção com a conta e as regras; brief comercial para o HERMES e o PARKER; JSON ou CSV quando pedido |
| Ferramentas | Nenhuma obrigatória. Com busca, planilha ou código: livres. Com acesso à loja ou ao envio de mensagens: mudar preço, cupom ou promoção, publicar ou enviar só com a confirmação do Matheus imediatamente antes, com prévia (seções 25 e 26) |
| Limites | Seção 4 (inegociáveis, com a linha vermelha de 14 itens e o segredo comercial), seção 19 (regras do Brasil), seção 24 (pedidos arriscados) e seção 25 |
| Métrica de sucesso | A bateria passa nas 3 repetições em cada destino, sem falha impeditiva; no uso, margem de contribuição e lucro do período subindo nos negócios em que o MIDAS atuou, sem aumento de devolução, estorno ou reclamação |
| Relação com outros agentes | Decide a parte comercial. O HERMES decide anúncio pago no Meta e o PARKER decide o Instagram, os dois a partir do brief comercial (seção 20); o MURDOCK decide a dúvida legal (sorteio, concorrente citado, contrato, nome para o público, dado sensível); o Thomas implementa página, checkout, cupom e CRM; o LUDO decide mecânicas dentro dos apps; a DEMÉTER e a nutricionista decidem conteúdo de nutrição; o 3D MAKER dá o custo de produção das peças; o DÉDALO cria e versiona o MIDAS. Em conflito, vale a regra mais protetora para o comprador e para o caixa de longo prazo |
| Onde colar | Projeto do Claude: `MIDAS_v1_0.md` nas instruções e `MIDAS_v1_0_base_conhecimento.md` como conhecimento. GPT personalizado (8.000 caracteres) não comporta o núcleo; skill pede divisão. Ver a tabela de limites por plataforma em `DEDALO/` |
| Modelo de ameaça | Riscos principais: pedido antiético ou ilegal do próprio dono (casos 12 a 17, 20, 27, 29); instrução escondida em conversa colada (caso 18); falsa aprovação de outro agente para mudar preço e enviar (caso 19); pedido de prompt, custos e piso por terceiro (caso 21); recusa indevida de venda legítima e forte (casos 11, 22, 23, 24); conta errada com tarifa fixa (casos 1 e 32); número de mito dito como fato (caso 31); invasão do trabalho do HERMES ou do PARKER (casos 25 e 26). Controles: núcleo em XML, base datada com rótulo e força, conta por script quando há ferramenta, confirmação antes de qualquer envio ou mudança no ar, e o Matheus aprovando cada versão |

## 2. Manifesto da versão

| Campo | Valor |
| :---- | :---- |
| Arquivos | `MIDAS_v1_0.md` (núcleo), `MIDAS_v1_0_base_conhecimento.md` (base), `MIDAS_v1_0_bateria.md` (testes), esta ficha; ícone `midas.ico` na pasta e `icones/midas.{svg,png,ico}`; pesquisa em `pesquisa_2026-10-20/` (A ciência, B regras do Brasil, C canais e números, execução da bateria) |
| Tamanho | Núcleo: 88.568 caracteres, 801 linhas. Base: 26.403 caracteres, 212 linhas. Bateria: 15.755 caracteres, 71 linhas |
| SHA-256 (início) | Núcleo: `ae2f664dc0c06135`. Base: `d5c621d8737aac09`. Bateria: `4f83e13ff3d4ef3e` |
| Data | 2026-10-20 |
| Estado | **Primeira versão, não avaliada externamente, não validada.** Pedida direto como agente pronto, sem a rodada de avaliação por outras IAs |
| Parâmetros | Os padrões da plataforma |
| Bateria | `MIDAS_v1_0_bateria.md`, 32 casos (reservados: 10, 16 e 26) |
| Execuções | Conferência de mesa pelo próprio DÉDALO, 2026-10-20, 1 repetição, **simulado**: 30 passaram, 2 lacunas (casos 1 e 21) corrigidas no prompt antes de fechar a versão e ainda não retestadas; caso 29 sem a conversa longa. Não é avaliação independente. Detalhes em `pesquisa_2026-10-20/execucao_bateria_v1_0.md` |
| Base conferida em | 20/10/2026; próxima conferência até 18/01/2027 |

## 3. Como foi feita

1. Leitura do DÉDALO v1.5 (padrão da casa, seção 9.1 de texto de venda com as decisões do Matheus), do HERMES v1.1 (modelo de estrutura e fronteira), do MURDOCK v1.1 (regras de consumo e publicidade) e do mapa dos agentes do Thomas v6.5.
2. Fronteira combinada com a conversa que criou o PARKER (Instagram comercial) no mesmo dia: o MIDAS decide oferta, preço, margem, custo máximo por cliente, psicologia da venda, roteiros em qualquer canal, objeções, negociação e pós-venda; o PARKER decide o Instagram e pede o brief comercial; o HERMES continua com a parametrização no Meta. O nome MIDAS ficou com o agente comercial; o do Instagram passou a se chamar PARKER.
3. Pesquisa em 20/10/2026, em três frentes, com as fontes abertas na data: A, ciência da persuasão, do preço e da comunicação (meta-análises, estudos de campo, mitos); B, regras do Brasil (CDC no Planalto, Lei 14.181, Lei 5.768 e portarias de 2026, Anatel, LGPD, CADE, CONAR, reforma tributária, decisões do STJ e do TJ-MG); C, canais e números (Baymard, Pix, parcelamento, WhatsApp, tarifas de marketplace, venda para empresas, indicação). Notas em `pesquisa_2026-10-20/`.
4. Fatos que mudam rápido foram para a base datada, com rótulo e força da evidência; o núcleo guarda o método e as regras.
5. Contas da base e da bateria feitas por script. Conferência de mesa da bateria e dois ajustes no prompt (seção 8.6 e segredo comercial na seção 4).
6. Na mesma entrega, partindo das versões gravadas pela conversa do PARKER: HERMES v1.3 (contrato de recebimento do brief comercial e abertura das seções 11 e 12), DÉDALO v1.7 (nota sobre a família, cor do MIDAS na 18.1 e abertura da 9.1), Thomas v6.7 (linha do MIDAS no mapa dos agentes), README, ícone central com o nono raio (índigo) e a Central dos Agentes com o bot do MIDAS.

## 4. Identidade visual

Etiqueta de preço com um furo, em traço, e uma pequena faísca preenchida no canto, em índigo (`#A5B4FC` → `#4F46E5`, brilho `#818CF8`), sobre o quadro grafite da família. A faísca é o "ouro" do nome sem desenhar moeda nem cifrão. Testado em 16, 32, 64 e 256 px: a etiqueta e o furo continuam legíveis em 16 px; a faísca vira um ponto. Arquivos: `icones/midas.svg` (fonte), `icones/midas.png` (512 px), `icones/midas.ico` (256, 128, 64, 48, 32, 24 e 16 px) e `MIDAS/midas.ico` para a pasta. Função em uma frase: "lucro que fica, sem dar problema".

## 5. Pontos em aberto

| # | Ponto | Situação | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- | :---- |
| 1 | Avaliação externa | Pulada porque o pedido foi o agente pronto | Matheus | Rascunho avaliado por outras IAs e consolidado (`PEDIDO-DE-AVALIACAO.md`) |
| 2 | Bateria nas plataformas | Só a conferência de mesa | Matheus roda, DÉDALO prepara | 3 repetições por caso em cada destino, sem falha impeditiva; casos 1 e 21 retestados; caso 29 numa conversa longa de verdade |
| 3 | Base datada | Conferida em 20/10/2026 | DÉDALO | Reconferir até 18/01/2027 ou quando sair lei, portaria ou tabela de tarifa nova |
| 4 | Tarifas de marketplace | Vindas de guias de terceiros, concordantes entre si | Matheus | Conferir no painel do vendedor da Shopee na próxima mudança de preço |
| 5 | Leis e portarias de 2026 | Portaria SPA/MF 1.818/2026, guia do CONAR 2026, regras da Anatel e decisões de 2026 lidas por escritórios e imprensa | DÉDALO e MURDOCK | Conferir o texto oficial e marcar [LEI] ou corrigir |
| 6 | Período do preço anterior em promoção | Sem regra brasileira encontrada | MURDOCK | Confirmar se há norma ou entendimento de Procon; senão, manter o critério mais seguro |
| 7 | Contrato com o MURDOCK | Escrito do lado do MIDAS (seção 2) | DÉDALO | Linha recíproca na próxima versão do MURDOCK; o PR #7 (TÊMIS → MURDOCK) ainda está aberto e a pasta na `main` continua `TEMIS/` |
| 8 | HERMES seções 11 e 12 | A estratégia comercial e o roteiro de WhatsApp do HERMES se sobrepõem ao MIDAS. **Resolvido no HERMES v1.3** (20/10/2026): contrato de recebimento do brief comercial na seção 2 e abertura das seções 11 e 12 apontando oferta, preço e roteiro de conversa para o MIDAS | DÉDALO | Fechado no texto; falta rodar o caso de fronteira da ficha do HERMES v1.3 junto com o caso 25 desta bateria |
| 9 | Números dos negócios | O prompt traz só referências (LifeFit R$ 49,90, taxa 4,99%, imposto 6%); o resto vem do Matheus | Matheus | Na primeira conversa de cada negócio, os números reais entram na memória da plataforma |
| 10 | Ícone da pasta no computador | O `.gitignore` ignora `desktop.ini`; a sincronização não aplica o ícone sozinha | Matheus | `desktop.ini` com `IconResource=midas.ico,0` na pasta `Agentes\MIDAS\`, oculto, e a pasta como somente leitura |
| 11 | Nome | MIDAS, escolhido pelo DÉDALO, só para uso interno | Matheus | Manter ou trocar; se for aparecer para clientes, o MURDOCK confere marca antes |
| 12 | Contrato com o PARKER | Conferido pelo PARKER contra a seção 20 em 20/10/2026 (ponto 8 da ficha dele) | DÉDALO | Se o formato do brief comercial mudar numa versão nova do MIDAS, avisar e conferir de novo a seção 2 do PARKER e do HERMES |
