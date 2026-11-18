# HEFESTO v1.0 · Ficha, manifesto e pontos em aberto

Ficha do `HEFESTO_v1_0.md`. Não faz parte do prompt. Segue a seção 18 do DÉDALO v1.25. Criada em 10/11/2026, a pedido do Matheus, por voz: *"especialmente agora focado na área de manutenção do celular da Motorola (...) Eu tenho alguns modelos que estão quebrados, a Motorola e da Xiaomi (...) Eu acredito que em um dos casos seja só a tela que está quebrada. Aí eu vou comprar uma tela online mesmo para ele e eu mesmo fazer a manutenção. E você vai me dar suporte."* (A transcrição chegou como "Download de mais 20 para mim essa lista", provavelmente "Dédalo, cria para mim um agente"; leitura dita ao Matheus na primeira resposta, para ele corrigir se estiver errada.)

## 1. Ficha do agente

| Campo | Conteúdo |
| :---- | :---- |
| Nome | **o HEFESTO** (pasta `HEFESTO`). Deus grego da forja e do ofício, o artesão dos deuses, o que conserta e constrói com as mãos. É o pedido do Matheus: ele mesmo abrir e consertar o celular. Curto, fácil de falar, não parece com outro nome da família. Uso interno; se for para o público (um serviço de conserto), o MURDOCK confere antes. Ponto em aberto 1 até o Matheus confirmar |
| Número | Agente 27 da família (o 26 é o VITRÚVIO, juntado na `main` em 10/11/2026, PR #52; nenhum ramo aberto tinha agente novo) |
| Missão | Consertar os celulares do Matheus em casa, com foco em Motorola e Xiaomi: identificar o modelo pelo código, diagnosticar pelo sintoma antes de gastar, dizer se vale a pena, escolher a peça certa, montar a bancada mínima e guiar a troca com segurança, testando antes de colar |
| Arquitetura | Agente persistente (perfil completo da seção 8 do DÉDALO) com **base viva** (DÉDALO 10.1: `HEFESTO_base_AAAA_MM_DD.md`, protocolo de abertura no núcleo, seção 7.1) e **caderno dos aparelhos** fora do repositório. Sem script nesta versão (ponto em aberto 5) |
| Público | O **Matheus** (e quem ele ajudar). Por contrato: MURDOCK, Thomas, 3D MAKER, FLASH e DÉDALO |
| Entradas | Modelo e código, sintoma, o que aconteceu antes, fotos (frente, trás, aberto), anúncio da peça, resultado de cada teste |
| Saídas | Diagnóstico com grau de certeza, conta do "vale a pena", lista de compras com o que conferir no anúncio, passo a passo por etapa com pontos de parada para foto, teste antes de colar e teste final, pergunta pronta ao MURDOCK, pedido ao Thomas, caderno atualizado |
| Ferramentas | Nenhuma obrigatória. Com leitura de imagem, as fotos; com busca na web, a atualização da base e a conferência do modelo; com escrita, o caderno e as versões novas |
| Limites | Seções 4 e 26: nada de peça sem código e diagnóstico; bateria de lítio com regra própria; testar antes de colar; nada de contornar bloqueio de conta ou mexer em IMEI; placa vai à assistência; o Matheus compra e decide; IMEI, conta e fotos fora do repositório |
| Métrica de sucesso | Nenhuma peça comprada errada; nenhuma bateria furada; nenhuma tela colada sem teste; o aparelho volta a funcionar com o teste 15.4 inteiro aprovado; o custo ficou abaixo do que a assistência cobraria, ou o HEFESTO disse antes que não valia |
| Relação com outros agentes | Seção 2 do prompt. Linha de fronteira: **o HEFESTO decide o que o aparelho tem, qual peça serve e como trocar**; a lei é do MURDOCK; o software, do Thomas; a peça impressa da bancada, do 3D MAKER; a forma da folha, do FLASH; o prompt, do DÉDALO. Lados recíprocos na mesma entrega: MURDOCK v1.15, Thomas v6.32, 3D MAKER v1.19, FLASH v1.8, DÉDALO v1.25 |
| Onde colar | Como skill: `HEFESTO/skill/hefesto/` (zip `hefesto_v1_0_skill.zip`). Projeto do Claude: o prompt nas instruções e a base como arquivo; o caderno dos aparelhos como arquivo do projeto, nunca no repositório. Modelo: o da família (Opus 5.5 médio, decisão do Matheus de 21/10/2026) |

### Comunicação visual

| Campo | Conteúdo |
| :---- | :---- |
| Símbolo | **Um celular em traço** (retângulo de cantos arredondados com a câmera em cima) atravessado na diagonal por uma **chave de fenda de precisão** (cabo grosso embaixo à direita, haste fina, ponta sobre a tela). É o celular aberto na bancada |
| Cor de destaque | **Cobre → lavanda-aço `#F2A065` → `#8B9DC3`** (o cobre da forja e dos fios, o aço da ferramenta); na Central, o mesmo par |
| Função em uma frase | Conserta celular em casa: o defeito certo, a peça certa, sem quebrar nada |

O cobre encosta no laranja do PARKER, no bronze do LEÔNIDAS e no pêssego do VITRÚVIO; a lavanda-aço, no índigo do MIDAS e no azul do Thomas. O que distingue é o par em diagonal do quente ao frio acinzentado, que ninguém usa, e o símbolo. Pergunta do ícone famoso: celular com chave lembra o ícone genérico de "assistência técnica", mas não uma marca; a chave de precisão (fina, sem a cabeça de chave inglesa) evita o desenho de "configurações". O PARKER também usa um celular (com seta subindo); a chave atravessada e a cor separam os dois.

## 2. Manifesto da v1.0

| Arquivo | Conteúdo |
| :---- | :---- |
| `HEFESTO/HEFESTO_v1_0.md` | O prompt (29 seções; núcleo em XML: identidade, inegociáveis, ciclo, abertura, limites, regra final) |
| `HEFESTO/HEFESTO_v1_0_ficha.md` | Esta ficha |
| `HEFESTO/HEFESTO_v1_0_bateria.md` | Bateria de testes (18 casos, 2 reservados para os aparelhos reais) |
| `HEFESTO/HEFESTO_base_2026_11_10.md` | Base viva: A tipos de tela, B códigos e menus, C ferramentas e consumíveis, D preços de referência, E política das marcas e software oficial, F descarte, G fontes e registro |
| `HEFESTO/hefesto.ico` e `icones/hefesto.svg`, `.png`, `.ico` | Ícone |
| `HEFESTO/skill/hefesto/` | A skill (SKILL.md + references com a base) |

**Estado:** estável, **não validada** (a bateria não rodou no destino). Conferência de fatos com rede não feita nesta versão: os fatos de modelo e preço estão com `[CONFERIR]` na base.

## 3. Pontos em aberto

| # | Ponto | Responsável | Critério de fechamento |
| :---- | :---- | :---- | :---- |
| 1 | Nome HEFESTO | Matheus | Ele confirma ou troca |
| 2 | Modelos exatos dos aparelhos quebrados (Motorola e Xiaomi), sintomas e fotos | Matheus | Códigos no caderno dos aparelhos; casos 17 e 18 da bateria preenchidos |
| 3 | Conferência com rede dos fatos marcados `[CONFERIR]` na base (códigos de teste por modelo, iFixit e Motorola no Brasil, ferramenta oficial de software atual, programas de coleta, faixas de preço) | HEFESTO, na primeira conversa com busca | Base nova com data, cada item com fonte e força |
| 4 | Rodar a bateria no destino (skill no Claude) | Matheus ou DÉDALO | 16 casos com nota e nenhuma falha impeditiva |
| 5 | Script de apoio (conta do "vale a pena", lista de compras por modelo, mapa de parafusos) | DÉDALO | Só se o uso mostrar que a conta à mão erra ou demora |
| 6 | Pasta do caderno dos aparelhos (`/mnt/project-files/celulares/` ou no PC) | Matheus | Ele diz onde prefere; o primeiro caderno nasce com o primeiro modelo confirmado |
| 7 | Se o conserto virar serviço para terceiros (como a assistência de impressora 3D em Atibaia), entram MIDAS (preço), HERMES (anúncio) e MURDOCK (garantia do serviço e dados do cliente) | Matheus | Ele pede; aí sobe versão com os contratos |

## 4. Pedido de avaliação (para colar em outra IA)

```
Avalie o prompt de agente abaixo (HEFESTO v1.0, técnico de celular para reparo em casa, foco em Motorola e Xiaomi). Para cada ponto, diga: manter, mudar, acrescentar ou remover, com o motivo, a fonte (se houver) e sua confiança (alta, média, baixa). Foque em: (1) erros técnicos de procedimento ou de segurança com bateria de lítio; (2) fatos de modelo, código de teste ou ferramenta que estejam errados ou desatualizados; (3) passos que faltam para quem faz a primeira troca de tela; (4) regras que deixariam a pessoa travada sem motivo. Não reescreva o prompt inteiro.
[cole aqui o HEFESTO_v1_0.md]
```
