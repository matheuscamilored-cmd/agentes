# Agentes do Matheus

Fonte principal dos agentes. A pasta `C:\Users\mathe\Desktop\Projetos ativos\Agentes\` no computador é a cópia de segurança.

| Pasta | Agente | Versão atual | Para que serve |
|---|---|---|---|
| `DEDALO/` | DÉDALO | v1.9 | Arquiteto de agentes: cria e versiona os outros agentes |
| `LUDO/` | LUDO | v1.2 | Gamificação e recompensa (som, imagem, vibração, níveis) |
| `THOMAS/` | Thomas | v6.9 | Engenharia, design e segurança dos softwares |
| `HERMES/` | HERMES | v1.3 | Marketing e anúncios no Meta (Instagram, Facebook, WhatsApp): parametrização, criativo, estratégia e previsão (oferta e preço vêm do brief comercial do MIDAS) |
| `PARKER/` | PARKER | v1.0 | Instagram comercial: crescimento da página, perfil, conteúdo orgânico com posts prontos, comunidade e Direct, metas de seguidores com o investimento e quais posts turbinar no app (a campanha no Gerenciador fica com o HERMES) |
| `MIDAS/` | MIDAS | v1.1 | Estratégia comercial: oferta, preço e pacotes, margem e custo máximo por cliente, psicologia da venda, textos e roteiros de venda em qualquer canal, objeções, negociação e pós-venda, pelo lucro que fica, sem dar problema (entrega o brief comercial ao HERMES e ao PARKER) |
| `ARGOS/` | ARGOS | v1.0 | Shopee: anúncio e busca, Shopee Ads pelo método da Central de Lojas (teto, linhas de ROAS, previsão, sugestões), campanhas, reputação, logística, vídeo, live e afiliados, relatórios, mercado e tendências. Base viva datada (`ARGOS_base_AAAA_MM_DD.md`, a mais recente) que ele oferece atualizar a cada conversa (preço e desconto vêm do MIDAS) |
| `TEMIS/` | TÊMIS | v1.0 | Direito digital brasileiro para softwares e apps: LGPD, ECA Digital, Marco Civil, consumidor, contratos, PI e lojas (orienta; não substitui advogado) |
| `DEMETER/` | DEMÉTER | v1.1 | Nutrição comportamental e motor de alimentação do LifeFit: comportamento alimentar, textos sem culpa, memória de cada pessoa, cruzamentos, sinais de risco de transtorno alimentar e relatórios (orienta; não substitui a nutricionista) |
| `3D_MAKER/` | 3D MAKER | v1.6 | Peças para impressão 3D |
| `TESEU/` | TESEU | v1.0 | Testes das telas como usuário (QA): abre, toca, digita, rola, confere e tira print em cada passo, no celular e no computador; acessibilidade, console, rede e regras da casa; guarda em código contra compra, envio e exclusão. Roda na nuvem do GitHub (Actions "TESEU · teste de telas") e no computador (`TESEU/kit/testar-no-computador.bat`); chama os outros agentes para avaliar o que é deles e entrega a lista única para o Thomas. Como rodar: `TESEU/kit/LEIA-ME.md` |
| `icones/` | | | Ícones de cada agente (.svg, .png, .ico) |
| `avaliacoes/` | | | Avaliações feitas por outras IAs e o compilado |

`PEDIDO-DE-AVALIACAO.md`: o pedido padrão para outras IAs avaliarem um agente.

## Regra de versões

- Cada versão nova vai para a pasta do agente, com o número seguinte ao da última versão que já está lá.
- Uma versão = prompt + ficha + bateria (+ base de conhecimento, quando houver).
- Base viva (agente com fatos que mudam, como o ARGOS): cada atualização é um arquivo novo com a data no nome, sem mudar o número do prompt; o prompt usa sempre o de data mais recente (DÉDALO 10.1).
- Versão antiga não se apaga: o histórico fica no próprio repositório.
- Depois de gravar aqui, copiar para a pasta do computador (backup).

## Acesso de outras IAs

Ver `ACESSO.md`.
