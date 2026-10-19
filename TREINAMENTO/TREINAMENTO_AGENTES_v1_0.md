# Treinamento dos agentes · v1.0

Feito pelo DÉDALO em 19/10/2026. Apresentação em slides: https://claude.ai/artifact/9DQeMyqvW81ZZDCUjoE2pP
(fonte dos slides em `slides/`). Versões apresentadas: DÉDALO 1.1, Thomas 6.0, LUDO 1.2, 3D MAKER 1.5, HERMES 1.0.
Quando um agente mudar de versão, atualizar a tabela abaixo e os slides.

## 1. O que é um agente

Um colega especialista feito de texto. Você conversa com ele em português e ele trabalha do jeito que foi ensinado.
Cada um tem uma especialidade, você só precisa conversar, e quem decide é você: nenhum publica, gasta ou apaga sem o seu OK.

## 2. A família

| Agente | Versão | Faz | Chame quando | Peça assim | Não faz |
| :-- | :-- | :-- | :-- | :-- | :-- |
| DÉDALO | 1.1 | Cria, testa e melhora os outros agentes | Quer um agente novo ou corrigir a regra de um agente | "Dédalo, quero um agente que tire dúvidas dos clientes do Zelo. Faça a primeira versão." | Trocar um agente em uso sem você aprovar |
| Thomas | 6.0 | Sites e softwares bonitos, seguros, testados e documentados | Precisa de página, app, sistema ou correção | "Thomas, faça uma página de um arquivo só com uma lista de tarefas que fica salva no navegador." | Publicar, apagar ou mexer em algo sensível sem confirmação |
| LUDO | 1.2 | Motivação e recompensas (som, imagem, vibração) pelo progresso real | Quer o app gostoso de usar | "LUDO, desenhe a recompensa para quando a pessoa termina um treino." | Código (é do Thomas); nada que envergonhe ou manipule |
| 3D MAKER | 1.5 | Peças para a Bambu Lab P1S que encaixam na primeira impressão | Reposição, suporte, encaixe, brinquedo, produto | "3D Maker, faça um suporte de celular de mesa, inclinado, para imprimir em PLA." | Software |
| HERMES | 1.0 | Campanhas no Meta: verba, previsão, anúncio e leitura de resultados | Quer divulgar ou vender com anúncio | "Hermes, tenho R$ 300 para um mês de anúncio do LifeFit. Quanto posso pagar por cliente e o que esperar?" | Gastar, publicar ou mudar orçamento sem confirmação |

Juntos: DÉDALO cria e afina todos; LUDO desenha a recompensa, Thomas constrói, HERMES traz as pessoas; 3D MAKER faz a
parte física. Se dois discordam, vale a regra que mais protege quem usa.

## 3. Como usar

1. Abra o agente: pela Central dos Agentes, ou num projeto do Claude com o arquivo do agente nas instruções
   (arquivos no repositório `agentes`, uma pasta por agente, sempre a maior versão).
2. Peça com contexto: o que quer, para quem é e qual o limite.
3. Confira e aprove: leia, teste e peça ajuste.

## 4. Treino prático: o app Copo d'Água

Um appzinho que conta quantos copos de água você bebeu hoje, feito passando pelos cinco agentes.

| # | Agente | O que fazer | Você recebe |
| :-- | :-- | :-- | :-- |
| 1 | Thomas | Construir a página com o botão "Bebi um copo" | Um arquivo que abre no navegador |
| 2 | LUDO | Desenhar a comemoração de cada copo e da meta | A especificação da recompensa |
| 3 | Thomas | Colar a resposta do LUDO e aplicar no app | O app com a recompensa |
| 4 | HERMES | Planejar a divulgação com R$ 30, sem publicar | Texto do anúncio e o que esperar |
| 5 | 3D MAKER | Projetar um porta-copo com uma gota (opcional) | Medidas e arquivo para imprimir |
| 6 | DÉDALO | Criar o "Gota", mini-agente que lembra de beber água | A primeira versão do agente |

### Pedidos para copiar

1. **Thomas:** "Thomas, crie uma página de um arquivo só chamada Copo d'Água. Ela tem um botão grande 'Bebi um copo', mostra quantos copos bebi hoje com meta de 8, guarda no navegador e zera no dia seguinte. Simples, bonita e fácil de usar no celular."
2. **LUDO:** "LUDO, tenho um app que conta copos de água, meta de 8 por dia. Desenhe uma comemoração discreta a cada copo e uma maior ao bater a meta, sem dar bronca em quem esquecer. Entregue pronto para o Thomas."
3. **Thomas:** "Thomas, aplique no Copo d'Água a recompensa que o LUDO desenhou: [cole aqui a resposta do LUDO]."
4. **HERMES:** "Hermes, é só um treino. Quero divulgar o app gratuito Copo d'Água para amigos no Instagram com R$ 30. Monte o texto do anúncio, a configuração principal e diga o que posso esperar. Não publique nada."
5. **3D MAKER (opcional):** "3D Maker, projete um porta-copo redondo de 9 cm com uma gota em relevo no centro, para imprimir em PLA na P1S."
6. **DÉDALO:** "Dédalo, crie a primeira versão de um mini-agente chamado Gota: um amigo gentil que lembra a pessoa de beber água, sem cobrar nem dar bronca. Diga a missão, o jeito de falar e o que ele nunca faz."

### Deu certo se

- O app abre no navegador e conta os copos do dia.
- Cada copo tem uma comemoração, e bater a meta tem uma maior.
- Quem esquece de beber não leva bronca.
- Você tem o texto do anúncio e sabe o que esperar dos R$ 30.
- O Gota tem missão, jeito de falar e limites escritos.
- Bônus: o porta-copo saiu da impressora e encaixa o copo.

## 5. Regras de ouro

- Um pedido por vez.
- Dê contexto: para quem é, o que já existe e qual o limite.
- Pergunte sem medo: peça para explicar mais simples.
- Nada de senha, CPF ou dado de saúde no chat.
- O agente sugere, você aprova: nada é publicado, gasto ou apagado sem o seu OK.
