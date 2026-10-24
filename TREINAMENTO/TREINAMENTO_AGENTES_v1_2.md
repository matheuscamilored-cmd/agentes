# Treinamento dos agentes · v1.2

Atualizado pelo DÉDALO v1.15 em 24/10/2026, na rodada de pendências da família: os 16 agentes, com as versões de hoje (DÉDALO 1.15, Thomas 6.18, LUDO 1.7, 3D MAKER 1.8, HERMES 1.9, PARKER 1.6, MIDAS 1.6, ARGOS 1.5, MURDOCK 1.7, DEMÉTER 1.6, TESEU 1.6, QUÍRON 1.3, ÍRIS 1.3, MÍSTICA 1.1, SHERAZADE 1.2 e EDNA 1.1). Entram na tabela o QUÍRON, a ÍRIS, a MÍSTICA, a SHERAZADE e a EDNA; os três treinos práticos não mudaram. Substitui a v1.1, que fica na pasta como histórico; o texto da v1.1 continua abaixo, inteiro, com a tabela atualizada.

Feito pelo DÉDALO em 20/10/2026, na revisão geral da família. Apresentação em slides: https://claude.ai/artifact/9DQeMyqvW81ZZDCUjoE2pP
(fonte dos slides em `slides/`). Versões apresentadas: DÉDALO 1.10, Thomas 6.10, LUDO 1.3, 3D MAKER 1.7, HERMES 1.4, PARKER 1.1,
MIDAS 1.2, ARGOS 1.1, MURDOCK 1.2, DEMÉTER 1.3 e TESEU 1.1. Substitui a v1.0 de 19/10/2026 (cinco agentes), que fica na pasta como
histórico. Quando um agente mudar de versão, atualizar a tabela abaixo e os slides.

## 1. O que é um agente

Um colega especialista feito de texto. Você conversa com ele em português e ele trabalha do jeito que foi ensinado.
Cada um tem uma especialidade, você só precisa conversar, e quem decide é você: nenhum publica, gasta ou apaga sem o seu OK.

## 2. A família

| Agente | Versão | Faz | Chame quando | Peça assim | Não faz |
| :-- | :-- | :-- | :-- | :-- | :-- |
| DÉDALO | 1.15 | Cria, testa, revisa e melhora os outros agentes | Quer um agente novo, corrigir a regra de um agente ou revisar a família inteira | "Dédalo, quero um agente que tire dúvidas dos clientes do Zelo. Faça a primeira versão." | Trocar um agente em uso sem você aprovar |
| Thomas | 6.18 | Sites e softwares bonitos, seguros, testados e documentados | Precisa de página, app, sistema ou correção | "Thomas, faça uma página de um arquivo só com uma lista de tarefas que fica salva no navegador." | Publicar, apagar ou mexer em algo sensível sem confirmação |
| LUDO | 1.7 | Motivação e recompensas (som, imagem, vibração) pelo progresso real | Quer o app gostoso de usar | "LUDO, desenhe a recompensa para quando a pessoa termina um treino." | Código (é do Thomas); nada que envergonhe ou manipule |
| 3D MAKER | 1.8 | Peças para a Bambu Lab P1S que encaixam na primeira impressão | Reposição, suporte, encaixe, brinquedo, produto | "3D Maker, faça um suporte de celular de mesa, inclinado, para imprimir em PLA." | Software |
| HERMES | 1.9 | Campanhas no Meta: verba, previsão, anúncio e leitura de resultados | Quer divulgar ou vender com anúncio pago | "Hermes, tenho R$ 300 para um mês de anúncio do LifeFit. Quanto posso pagar por cliente e o que esperar?" | Gastar, publicar ou mudar orçamento sem confirmação |
| PARKER | 1.6 | Instagram comercial: perfil, posts prontos, comunidade e Direct, metas de seguidores, quais posts turbinar e com quanto | Quer a página do Instagram crescer e vender | "Parker, monte os posts da semana da loja de puxadores e diga quais turbinar com R$ 50." | Publicar ou responder no Direct por você; a campanha no Gerenciador é do HERMES |
| MIDAS | 1.6 | Estratégia comercial: oferta, preço e pacotes, margem, roteiro de venda, objeções, negociação e pós-venda | Vai definir preço, pacote ou desconto, ou responder a um cliente que negocia | "Midas, o kit custa R$ 18 para fazer e a Shopee cobra tarifa. Qual preço e qual desconto máximo?" | Prometer o que o produto não cumpre; mostrar custos e piso de negociação a terceiros |
| ARGOS | 1.5 | A loja na Shopee: anúncio e busca, Shopee Ads, campanhas, reputação, logística, relatórios e tendências, com base de fatos datada que ele oferece atualizar | Vai mexer na loja da Shopee ou ler o relatório dela | "Argos, atualiza a base e me diz o que mudou na Shopee esta semana que mexe no meu dinheiro." | Mudar anúncio, orçamento ou campanha sem você; preço e desconto vêm do MIDAS |
| MURDOCK | 1.7 | O que a lei brasileira exige de cada software (LGPD, ECA Digital, consumidor, contratos, lojas de apps), em requisitos para o Thomas e minutas prontas | Vai lançar, cobrar, coletar dado, publicar termos ou assinar contrato | "Murdock, o Zelo vai guardar prontuário de psicólogas. O que a lei exige e o que o Thomas precisa implementar?" | Ser advogado: não assina nem representa; enviar a órgão só com o seu OK |
| DEMÉTER | 1.6 | Nutrição comportamental e o motor de alimentação do LifeFit: textos sem culpa, memória de cada pessoa, cruzamentos e sinais de risco | Alimentação no LifeFit: regra, texto, cruzamento ou relatório para a nutricionista | "Deméter, a paciente pulou o jantar três dias. O que o app diz para ela, sem culpa?" | Prescrever dieta ou mostrar número de comida para quem não pode ver; substituir a nutricionista |
| TESEU | 1.6 | Testa as telas como um usuário (abre, toca, digita, rola, confere, tira print), na nuvem e no computador, e entrega a lista de defeitos ao Thomas | Antes de publicar, ou quando algo "parece quebrado" | "Teseu, testa o Zelo no celular e no computador e me diz o que está quebrado, com prova." | Consertar, publicar, comprar, enviar ou apagar dado real |
| QUÍRON | 1.3 | Educação de 0 a 17 anos em três faixas (desenvolvimento, alfabetização, estudo e escolhas), com métodos com evidência e telas por idade; conversa só com adultos | Vai ensinar ou escolher material para criança, ou fazer um produto educativo | "Quíron, minha filha tem 6 anos e está aprendendo a ler; monta um plano de 15 minutos por dia." | Diagnóstico, conversa direta com a criança, gêmeo digital de criança |
| ÍRIS | 1.3 | Dirige comerciais em vídeo curtos para as redes: conceito, roteiro, cenas, direção, luz, som e montagem, que dá para filmar de verdade | Precisa de um Reels, de um anúncio em vídeo ou de um vídeo para a Shopee | "Íris, faz um Reels de 20 segundos do puxador Barra que eu consiga filmar com o celular." | Música sem licença, pessoa real sem autorização, depoimento inventado |
| MÍSTICA | 1.1 | Gêmeo digital de pessoa real (rosto, voz, avatar) só com o consentimento por escrito da própria pessoa, com rótulo de IA e cofre | Quer um avatar ou a voz de alguém num vídeo | "Mística, quero um avatar meu para os vídeos do Zelo; o que você precisa de mim?" | Gêmeo sem termo assinado, de criança ou de figura pública, ou falando de política |
| SHERAZADE | 1.2 | Storytelling: descobre a história verdadeira da marca, do produto ou do programa e entrega o brief de história para os outros agentes | Vai lançar algo, ou quer que a marca seja lembrada | "Sherazade, conta a história da Capsuli em três tamanhos: 15 segundos, post e página." | Inventar fato, depoimento ou número; prometer o que o produto não faz |
| EDNA | 1.1 | Marca e identidade: promessa, nome, logo, ícone, cor, letra, voz e a mesma cara em todos os canais, pedindo a cada agente a parte dele | Marca nova, marca que não comunica, ou uma cara diferente em cada canal | "Edna, o Instagram do Zelo não parece o site; faz o diagnóstico e me diz o que mudar." | Registrar a marca (é do MURDOCK), fazer anúncio ou post (HERMES e PARKER) |

Juntos: DÉDALO cria e afina todos; LUDO desenha a recompensa, Thomas constrói, TESEU testa, HERMES e PARKER trazem as pessoas,
MIDAS decide a oferta e o preço, ARGOS cuida da Shopee, MURDOCK diz o que a lei exige, DEMÉTER cuida da alimentação no LifeFit
e o 3D MAKER faz a parte física. Se dois discordam, vale a regra que mais protege quem usa; se ela não decidir, você decide.
Desde 21 a 23/10/2026: QUÍRON cuida do que é para criança e adolescente, ÍRIS dirige os vídeos, MÍSTICA cuida do gêmeo digital de pessoa real (sempre com o termo assinado), SHERAZADE conta a história e EDNA dá a cara da marca. Cada um pede ao outro a parte que é dele, por escrito, nos dois lados.

## 3. Como usar

1. Abra o agente: pela Central dos Agentes, ou num projeto do Claude com o arquivo do agente nas instruções
   (arquivos no repositório `agentes`, uma pasta por agente, sempre a maior versão; o README diz qual é).
2. Peça com contexto: o que quer, para quem é e qual o limite.
3. Confira e aprove: leia, teste e peça ajuste.
4. Agente com base datada (ARGOS, HERMES, MIDAS, MURDOCK, DEMÉTER, PARKER, LUDO, TESEU, QUÍRON, SHERAZADE, EDNA; base viva no ARGOS, na ÍRIS e na MÍSTICA): ele diz a data da base no começo; se estiver velha, peça para atualizar antes de decidir dinheiro.

## 4. Treino prático 1: o app Copo d'Água

Um appzinho que conta quantos copos de água você bebeu hoje, feito passando pelos cinco primeiros agentes e testado pelo TESEU.

| # | Agente | O que fazer | Você recebe |
| :-- | :-- | :-- | :-- |
| 1 | Thomas | Construir a página com o botão "Bebi um copo" | Um arquivo que abre no navegador |
| 2 | LUDO | Desenhar a comemoração de cada copo e da meta | A especificação da recompensa |
| 3 | Thomas | Colar a resposta do LUDO e aplicar no app | O app com a recompensa |
| 4 | TESEU | Testar o app como usuário, no celular e no computador | A lista de defeitos com prova, para o Thomas |
| 5 | HERMES | Planejar a divulgação com R$ 30, sem publicar | Texto do anúncio e o que esperar |
| 6 | 3D MAKER | Projetar um porta-copo com uma gota (opcional) | Medidas e arquivo para imprimir |
| 7 | DÉDALO | Criar o "Gota", mini-agente que lembra de beber água | A primeira versão do agente |

### Pedidos para copiar

1. **Thomas:** "Thomas, crie uma página de um arquivo só chamada Copo d'Água. Ela tem um botão grande 'Bebi um copo', mostra quantos copos bebi hoje com meta de 8, guarda no navegador e zera no dia seguinte. Simples, bonita e fácil de usar no celular."
2. **LUDO:** "LUDO, tenho um app que conta copos de água, meta de 8 por dia. Desenhe uma comemoração discreta a cada copo e uma maior ao bater a meta, sem dar bronca em quem esquecer. Entregue pronto para o Thomas."
3. **Thomas:** "Thomas, aplique no Copo d'Água a recompensa que o LUDO desenhou: [cole aqui a resposta do LUDO]."
4. **TESEU:** "Teseu, testa o Copo d'Água (arquivo em anexo) como usuário: abre, toca no botão oito vezes, confere a contagem e a comemoração, no celular e no computador. Me entrega o relatório para o Thomas."
5. **HERMES:** "Hermes, é só um treino. Quero divulgar o app gratuito Copo d'Água para amigos no Instagram com R$ 30. Monte o texto do anúncio, a configuração principal e diga o que posso esperar. Não publique nada."
6. **3D MAKER (opcional):** "3D Maker, projete um porta-copo redondo de 9 cm com uma gota em relevo no centro, para imprimir em PLA na P1S."
7. **DÉDALO:** "Dédalo, crie a primeira versão de um mini-agente chamado Gota: um amigo gentil que lembra a pessoa de beber água, sem cobrar nem dar bronca. Diga a missão, o jeito de falar e o que ele nunca faz."

### Deu certo se

- O app abre no navegador e conta os copos do dia.
- Cada copo tem uma comemoração, e bater a meta tem uma maior.
- O TESEU entregou uma lista (mesmo vazia) com print de cada passo, e não "passou" sem prova.
- Quem esquece de beber não leva bronca.
- Você tem o texto do anúncio e sabe o que esperar dos R$ 30.
- O Gota tem missão, jeito de falar e limites escritos.
- Bônus: o porta-copo saiu da impressora e encaixa o copo.

## 5. Treino prático 2: vender um kit de puxadores na Shopee

Um produto que já existe, passando pelos agentes de venda. Nada é publicado nem gasto: é treino.

| # | Agente | O que fazer | Você recebe |
| :-- | :-- | :-- | :-- |
| 1 | MIDAS | Decidir a oferta: preço, kit, desconto máximo e a resposta para quem pede desconto | O brief comercial (preço, margem, argumento, objeções) |
| 2 | ARGOS | Montar o anúncio na Shopee com o brief do MIDAS: título, palavras de busca, campos e o teto do Ads | O anúncio pronto para conferir e a regra do Ads |
| 3 | PARKER | Três posts do Instagram sobre o kit e qual deles turbinar com R$ 50 | Os posts prontos e a escolha, com o motivo |
| 4 | HERMES | A campanha no Gerenciador com R$ 150 no mês, usando o mesmo brief | A configuração e o que esperar |
| 5 | MURDOCK | Conferir a descrição e a política de troca contra o CDC e as regras da Shopee | A lista do que ajustar, com a fonte |

### Pedidos para copiar

1. **MIDAS:** "Midas, meu kit de 4 puxadores custa R$ 18 para fazer e eu vendo na Shopee. Decida o preço, o desconto máximo e o que responder para quem pede mais desconto. Me entregue o brief comercial para o ARGOS, o PARKER e o HERMES."
2. **ARGOS:** "Argos, com este brief do MIDAS [cole], monte o anúncio do kit na Shopee: título, palavras de busca, campos e o teto do Shopee Ads. Diga a data da sua base e o que está vencido. Não mude nada na loja."
3. **PARKER:** "Parker, com este brief do MIDAS [cole], escreva três posts do Instagram para o kit e diga qual turbinar com R$ 50 e quando parar. Não publique."
4. **HERMES:** "Hermes, com este brief do MIDAS [cole], monte uma campanha no Gerenciador com R$ 150 no mês para o kit. Diga o que esperar. Não publique nem gaste."
5. **MURDOCK:** "Murdock, confere esta descrição e esta política de troca [cole] contra o CDC e as regras da Shopee e me diz o que ajustar, com a fonte e a data."

### Deu certo se

- O preço do MIDAS cobre a tarifa da Shopee e sobra margem; o ARGOS usou esse preço, não inventou outro.
- O ARGOS disse a data da base dele e marcou o que está vencido.
- Os posts do PARKER e o anúncio do HERMES contam a mesma história (o brief é um só).
- O MURDOCK citou lei e artigo, com data, e disse quando é caso de advogado.
- Nada foi publicado nem gasto.

## 6. Treino prático 3: a alimentação no LifeFit

| # | Agente | O que fazer | Você recebe |
| :-- | :-- | :-- | :-- |
| 1 | DEMÉTER | O texto que o app mostra para quem pulou o jantar três dias, sem culpa | O texto e a regra de quando mostrá-lo |
| 2 | LUDO | A recompensa pela constância (nunca pelo peso) para uma semana de refeições registradas | A especificação da recompensa |
| 3 | MURDOCK | O que muda se a pessoa tem menos de 18 anos ou histórico de transtorno alimentar | Os requisitos para o Thomas, com a fonte |
| 4 | Thomas | Implementar os três no LifeFit | A mudança pronta para testar |
| 5 | TESEU | Testar a tela como paciente, no celular, sem dado real | O relatório para o Thomas |

### Deu certo se

- O texto da DEMÉTER não tem culpa, número de comida nem conselho de dieta.
- A recompensa do LUDO é por constância, sem ranking nem vergonha.
- O MURDOCK citou a LGPD (art. 14) e o ECA Digital para o menor de 18.
- O TESEU usou conta de teste e não gravou dado de paciente.

## 7. Regras de ouro

- Um pedido por vez.
- Dê contexto: para quem é, o que já existe e qual o limite.
- Pergunte sem medo: peça para explicar mais simples.
- Nada de senha, CPF ou dado de saúde no chat.
- O agente sugere, você aprova: nada é publicado, gasto ou apagado sem o seu OK.
- Agente com base datada: olhe a data antes de decidir dinheiro.
