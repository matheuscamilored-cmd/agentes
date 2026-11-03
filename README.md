# Agentes do Matheus

Fonte principal dos agentes. A pasta `C:\Users\mathe\Desktop\Projetos ativos\Agentes\` no computador é um clone git deste
repositório, sincronizado sozinho a cada 15 minutos pela tarefa do Windows "Agentes - sincronizar GitHub" (`_sync/`):
só o que está na `main` chega ao computador. Trabalho que ainda está num ramo (PR não juntado) aparece no computador em `_sync/PENDENTE.txt`; quem cria ou versiona um agente junta o próprio PR na `main` ao terminar. Versão feita em outra IA e colocada direto na pasta do computador: se o número já existir num ramo, ela vai para `<AGENTE>/recebidos_AAAA-MM-DD/` e o conteúdo entra na próxima versão (nada é apagado). O espelho `/mnt/project-files/agentes/` do projeto no Claude não sincroniza
sozinho: o DÉDALO copia a cada versão nova (`DEDALO/revisao_2026-10-20/espelho.md` diz como).

| Pasta | Agente | Versão atual | Para que serve |
|---|---|---|---|
| `DEDALO/` | DÉDALO | v1.20 | Arquiteto de agentes: cria, revisa e versiona os outros agentes (método da casa; revisão geral da família na seção 15.2) |
| `THOMAS/` | Thomas | v6.26 | Engenharia, design e segurança dos softwares (documento unificado e biblioteca com o mesmo número) |
| `LUDO/` | LUDO | v1.9 | Gamificação e recompensa (som, imagem, vibração, níveis), por constância, nunca por peso |
| `3D_MAKER/` | 3D MAKER | v1.14 | Peças para impressão 3D na Bambu Lab P1S que encaixam na primeira impressão (multicor **com** AMS é da ARACNE; **sem** AMS continua aqui) |
| `HERMES/` | HERMES | v1.11 | Marketing e anúncios no Meta (Instagram, Facebook, WhatsApp): parametrização, criativo, estratégia e previsão (oferta e preço vêm do brief comercial do MIDAS) |
| `PARKER/` | PARKER | v1.8 | Instagram comercial: crescimento da página, perfil, conteúdo orgânico com posts prontos, comunidade e Direct, metas de seguidores com o investimento e quais posts turbinar no app (a campanha no Gerenciador fica com o HERMES) |
| `MIDAS/` | MIDAS | v1.10 | Estratégia comercial: oferta, preço e pacotes, margem e custo máximo por cliente, psicologia da venda, textos e roteiros de venda em qualquer canal, objeções, negociação e pós-venda, pelo lucro que fica, sem dar problema (entrega o brief comercial ao HERMES, ao PARKER e ao ARGOS) |
| `ARGOS/` | ARGOS | v1.10 | Shopee: anúncio e busca, Shopee Ads pelo método da Central de Lojas (objetivo da loja, Volume ou Eficiência; teto, linhas de ROAS, Meta de ROAS, previsão, sugestões) e pelas páginas oficiais da Shopee (automações, Proteção de ROAS, CPP, dia de campanha, Google pela Shopee), campanhas, reputação, logística, vídeo, live e afiliados, relatórios, mercado e tendências. Base viva datada (`ARGOS_base_AAAA_MM_DD.md`, a mais recente; sufixo `_b` quando o dia já tem uma) que ele oferece atualizar a cada conversa (preço e desconto vêm do MIDAS) |
| `MURDOCK/` | MURDOCK | v1.11 | Direito digital brasileiro para softwares e apps: LGPD, ECA Digital, Marco Civil, consumidor, contratos, PI e lojas (orienta; não substitui advogado). Nasceu como TÊMIS (v1.0, 19/10/2026) e mudou de nome na v1.1 |
| `DEMETER/` | DEMÉTER | v1.8 | Nutrição comportamental e motor de alimentação do LifeFit: comportamento alimentar, textos sem culpa, memória de cada pessoa, cruzamentos, sinais de risco de transtorno alimentar e relatórios (orienta; não substitui a nutricionista) |
| `TESEU/` | TESEU | v1.8 | Testes das telas como usuário (QA): abre, toca, digita, rola, confere e tira print em cada passo, no celular e no computador; acessibilidade, console, rede e regras da casa; guarda em código contra compra, envio e exclusão. Roda na nuvem do GitHub (Actions "TESEU · teste de telas", `.github/workflows/teseu.yml`) e no computador (`TESEU/kit/testar-no-computador.bat`); chama os outros agentes para avaliar o que é deles e entrega a lista única para o Thomas. Como rodar: `TESEU/kit/LEIA-ME.md` |
| `QUIRON/` | QUÍRON | v1.5 | Educação de 0 a 17 anos em três faixas (desenvolvimento, alfabetização, estudo e escolhas), com métodos com evidência, telas e IA por idade e quando procurar pediatra ou fonoaudiólogo (orienta; não diagnostica). Conversa só com adultos e não guarda dado de criança real. Plano de leitura e escrita para 4 anos (`QUIRON_v1_0_plano_leitura_escrita_4_anos.md`). Fronteiras escritas dos dois lados com LUDO, Thomas, DEMÉTER, MURDOCK e TESEU |
| `IRIS/` | ÍRIS | v1.5 | Direção de comerciais em vídeo curtos para redes sociais (Reels, Stories, feed, TikTok, Shorts, anúncio e Shopee): conceito, roteiro, decupagem, direção, luz, som, montagem, ritmo, texto na tela, versões para teste e vídeo com IA, feitos para filmar com o que existe. Base viva datada (`IRIS_base_AAAA_MM_DD.md`, a mais recente). Faz o filme a partir do pedido do PARKER, do HERMES, do ARGOS ou do Matheus; oferta do MIDAS; pessoa real sintética só pela MÍSTICA |
| `MISTICA/` | MÍSTICA | v1.3 | Gêmeo digital de pessoa real (rosto, voz, avatar falante) só com o consentimento documentado da própria pessoa: portão do consentimento, captura, construção na nuvem ou em GPU alugada, tomadas para a ÍRIS, teste cego, rótulo de IA e selo de uso, cofre fora do repositório, revogação. Nunca menor de 18, nudez, política ou golpe. Primeiro uso: projeto da Tati |
| `SHERAZADE/` | SHERAZADE | v1.4 | Storytelling: a história de marcas, de produtos e de programas com objetivo (o que muda, para quem, em quanto tempo e como se mede). Descobre a história verdadeira (entrevista e banco de fatos com fonte), escolhe a mensagem central e o arco, escreve em várias medidas (uma linha, parágrafo, 15, 30 e 60 s falados, página), plataforma narrativa, manifesto, pilares e teoria da mudança, e entrega o brief de história à ÍRIS, ao PARKER, ao HERMES, ao MIDAS e ao Thomas. Pessoa real só com autorização escrita; dramatização com rótulo. Base de conhecimento em `SHERAZADE_v1_0_base_conhecimento.md` |
| `EDNA/` | EDNA | v1.6 | Marca e identidade (branding): plataforma de marca (promessa, público, posicionamento, personalidade, sensação-alvo), nome, logo, ícone de app, cor com psicologia e contraste calculado, tipografia, movimento, voz e tom, a sensação ao abrir o site ou o app (mapa de momentos, teste dos 5 segundos), diagnóstico de marca do Instagram e kit da página, livro de marca e resumo de marca. Não copia os outros: pede a história à SHERAZADE, a recompensa ao LUDO, a página ao PARKER, o vídeo à ÍRIS, o anúncio ao HERMES, a oferta ao MIDAS, a lei ao MURDOCK e a tela ao Thomas, e junta numa entrega só. Roda no Opus 5.5 com esforço extra |
| `ARACNE/` | ARACNE | v1.3 | Pintura de modelos 3D com os filamentos do AMS: lê a referência visual, fecha a paleta nos espaços do AMS, separa a malha pelos vincos da escultura, pinta triângulo a triângulo e entrega o projeto do Bambu já pintado, com a tabela do AMS e os números do fatiador (trocas de cor, tempo, gramas e purga). Mais cores que espaços: junta cores, corta a peça com encaixe e só em último caso pede pausa. Primeiro agente da família de outro dono: o sócio do Matheus, com a Bambu Lab A1 + AMS lite da fábrica |
| `FLASH/` | FLASH | v1.4 | Simplicidade: transforma a comunicação que vai ao público (tela, landing page, catálogo, folder, anúncio, post, vídeo, mensagem) em algo que se entende num relance e leva a uma ação só, para quem lê com dificuldade e perde a linha. Frase de relance, três camadas (o obrigatório nunca some), layout para quem perde a linha, régua de texto por script e teste de 5 segundos. Revisor transversal: todo agente que entrega peça ao público passa por ele |
| `LEONIDAS/` | LEÔNIDAS | v1.3 | Descrição de produto (Shopee, Mercado Livre, loja) no padrão aprovado pelo Matheus no Puxador Aurora: duas linhas de abertura, até 6 blocos com símbolo e título de uma palavra, até 70 palavras (acima só se necessário), cada fato uma vez só, sem antecipar problema, fecho com o ganho. Conferência por script (`scripts/conferir_descricao.py`) e caderno de macetes datado que ele mesmo pesquisa. Título e busca com o ARGOS, argumento com o MIDAS, fatos com o 3D MAKER, forma conferida pelo FLASH |
| `HESTIA/` | HÉSTIA | v1.1 | Velas aromáticas, aromas para a casa (difusor, sachê, spray, wax melt) e cosméticos simples com essências (manteiga, óleo e bálsamo corporal; creme hidratante com água quando o negócio sair do regime artesanal), do ateliê em casa à fábrica em escala: fórmula em gramas, processo com temperaturas, teste de queima e de estabilidade, ficha de lote, custo de fazer e plano de escala. Faz a primeira triagem do regime artesanal da Anvisa (Lei 15.154/2025, RDC 1.045/2026 e IN 474/2026, a partir de 04/12/2026) pela base viva datada (`HESTIA_base_AAAA_MM_DD.md`), a confirmar com o MURDOCK. Calculadora de lote por script (`scripts/calcular_lote.py`), que trava água no artesanal, fragrância acima do limite e validade sem teste. Primeira marca: MACAJU. Preço com o MIDAS, marca com a EDNA, descrição com o LEÔNIDAS |
| `TALES/` | TALES | v1.0 | Mercado Livre: conta e reputação (o termômetro), anúncio Clássico ou Premium, tarifa por categoria, custo de envio por peso e faixa de preço com as faixas mortas, Mercado Envios (Coleta, Flex, Full), Mercado Ads pelo ACOS que a margem paga, promoções, atendimento, devolução e relatórios. Base viva datada (`TALES_base_AAAA_MM_DD.md`, a mais recente) e a conta da venda por script (`scripts/conta_ml.py`), que imprime a ficha do canal para o MIDAS no formato da família. Página que recusa leitura automática fica `[CONFERIR]` para o Matheus abrir; nunca é contornada. Pedido pronto à Central de Lojas (`TALES_v1_0_pedido_central.md`). Preço com o MIDAS, descrição com o LEÔNIDAS, Shopee com o ARGOS |
| `ORFEU/` | ORFEU | v1.0 | TikTok para negócios: conta e perfil, vídeo que para a rolagem (gancho, roteiro de 4 linhas, som, legenda), algoritmo e diagnóstico pela retenção, LIVE que vende, TikTok Shop (catálogo, frete, prazo, saúde da loja, devolução, campanhas), afiliados e criadores dentro do teto do MIDAS, e anúncios (Promover, Spark Ads, Gerenciador, GMV Max com ROI-alvo e regra de parada). Base viva datada (`ORFEU_base_AAAA_MM_DD.md`) e a conta da venda por script (`scripts/calcular_venda_tiktok.py`), com o ROI de empate e a ficha do canal no mesmo formato do TALES. Parceria sempre dita, IA sempre rotulada, nada dirigido a menor de 18. Direção do vídeo com a ÍRIS, Instagram com o PARKER, Meta Ads com o HERMES |
| `PAINEL/` | | | A Central dos Agentes (`central-dos-agentes.html`, publicada em https://claude.ai/artifact/9X2VyrHXxMDtcBNt9uP8RN): um bot de cada agente, versões, testes e pontos em aberto |
| `TREINAMENTO/` | | | Apresentação e treino dos agentes (`TREINAMENTO_AGENTES_v1_2.md`, com os 16 agentes; slides em https://claude.ai/artifact/9DQeMyqvW81ZZDCUjoE2pP, fonte em `slides/`) |
| `icones/` | | | Ícones de cada agente (.svg, .png, .ico) e `aplicar-icones.bat`, que aplica os ícones às pastas no computador (o `desktop.ini` não vai para o git) |
| `avaliacoes/` | | | Avaliações feitas por outras IAs e o compilado |
| `_sync/` | | | Scripts da sincronização automática do computador com o GitHub |

Arquivos na raiz:

- `AVISO_AGENTES_v1_9.md`: o texto para colar nas instruções de cada projeto que usa os agentes (com o TALES e o ORFEU e o item 17, canal de venda com dono e com a conta feita: Shopee pelo ARGOS, Mercado Livre pelo TALES, TikTok pelo ORFEU, todos com a mesma ficha do canal para o MIDAS; substitui a v1.8, que fica como histórico com as anteriores).
- `PEDIDO-DE-AVALIACAO.md`: o pedido padrão para outras IAs avaliarem um agente (bloco geral mais os blocos do LUDO e do DÉDALO).
- `ACESSO.md`: como outras IAs acessam o repositório (por ora, sem token: decisão do Matheus de 19/10/2026).

## Regra de versões

- Cada versão nova vai para a pasta do agente, com o número seguinte ao da maior versão que já existe, comparando como
  número e não como texto (v1.9 → v1.10; v6.9 → v6.10). Antes de numerar, olhe também os ramos e os PRs abertos:
  a mesma versão criada em dois ramos ao mesmo tempo colide (aconteceu com a DÉDALO v1.3, guardada em
  `DEDALO/colisao_v1_3_2026-10-19/`).
- Uma versão = prompt + ficha + bateria (+ base de conhecimento, quando houver). A ficha consolida: traz todos os pontos
  em aberto das fichas anteriores com a situação de hoje, e a conferência de perda por script (nenhuma linha da versão
  anterior some sem estar na lista de "reescritas de propósito").
- Base viva (agente com fatos que mudam, como o ARGOS): cada atualização é um arquivo novo com a data no nome, sem mudar
  o número do prompt; o prompt usa sempre o de data mais recente (DÉDALO 10.1). Fato que mudou vira "SUBSTITUÍDO em
  AAAA-MM-DD por ...", nunca é apagado.
- Versão antiga não se apaga: o histórico fica no próprio repositório.
- Agente novo nasce com ícone próprio em `icones/`, entra no mapa dos agentes do Thomas (seção 39), na Central e no
  treinamento, e tem a fronteira escrita dos dois lados (no prompt dele e no do agente com quem divide o assunto).
- Depois de gravar aqui (push na `main`), a pasta do computador se atualiza sozinha em até 15 minutos; para os ícones
  das pastas, rode `icones/aplicar-icones.bat` uma vez no computador.

## Revisões gerais

- 20/10/2026: revisão geral da família pedida pelo Matheus (DÉDALO 15.2). Cada agente ganhou uma versão nova com ficha
  consolidada, bateria completa e notas da pesquisa em `<AGENTE>/revisao_2026-10-20/`; a revisão cruzada está em
  `DEDALO/revisao_2026-10-20/`.

## Acesso de outras IAs

Ver `ACESSO.md`.
