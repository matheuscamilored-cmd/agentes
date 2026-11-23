# MÉLIÈS · Base viva de 23/11/2026

Base do `MELIES_v1_0.md`. Fatos que mudam: as regras de leitura e de área segura que o script usa, as ferramentas de vídeo por código do mercado e a skill que inspirou o agente, as versões das ferramentas. Cada item com a força (**executado**, **lido na fonte**, **de memória**) e a data. **Reconferir até 23/02/2027**; item vencido se usa marcado como vencido.

## A. Regras que viraram barreira no script

| # | Regra | Valor no script | Fonte e força |
| :-- | :---- | :---- | :---- |
| A1 | Duração de anúncio | Até 15 s (`LIMITE_ANUNCIO`); institucional pode passar | Regra do Matheus (18/11/2026, memória do projeto) |
| A2 | Área segura do Reels e Stories em 1080x1920 | 14% em cima, 35% embaixo, 6% nos lados, mais a coluna de botões da direita (o script reserva 8% a mais à direita) | ÍRIS, base de 24/10/2026, A1.3 (**lido** nesta sessão; a ÍRIS tirou da página de ajuda do Meta) |
| A3 | Leitura | Até 17 caracteres por segundo de texto parado | ÍRIS, base de 24/10/2026, A7.2 (guias de legendagem, **de memória** na ÍRIS) |
| A4 | Pisca-pisca | No máximo 3 vezes por segundo | ÍRIS A7.1, WCAG 2.x critério 2.3.1 (**de memória** na ÍRIS) |
| A5 | Contraste | 4,5:1 para texto pequeno; 3:1 para título grande (o script barra abaixo de 3:1 e avisa entre 3 e 4,5 em letra abaixo de 6% da altura) | WCAG 2.x, critérios 1.4.3 e 1.4.6 (**de memória**) |
| A6 | Tamanho mínimo da letra no 9:16 | 3,5% da altura (cerca de 67 px em 1920) | Escolha desta versão, a partir do tamanho de legenda dos Reels (**de memória**); a ÍRIS pode mudar |
| A7 | Vídeo final | MP4 H.264 (`libx264`), cor 4:2:0, `+faststart`, AAC 192 kbps; largura e altura pares | Formato aceito por Meta, TikTok, Shopee, Mercado Livre e WhatsApp (**de memória**); tamanho par é exigência do H.264 4:2:0 (**executado**: o script barra ímpar) |
| A8 | fps aceitos | 24, 25, 30, 50, 60 | Escolha desta versão |

## B. A skill de fora que inspirou o MÉLIÈS

| # | Item | Valor |
| :-- | :---- | :---- |
| B1 | Nome e fonte | *hyperframes*, da HeyGen, repositório `heygen-com/hyperframes` (cerca de 1,4 milhão de usos no ranking que o Matheus mandou em 23/11/2026) |
| B2 | Commit lido | `0a685496add1da8027b10cf67dd698e799675c75` (23/11/2026), em quarentena, sem instalar e sem executar nada |
| B3 | Veredito do DIÓGENES | **BLOQUEAR** (1 crítico, 29 altos, 17 médios, 5 info). Crítico: `scripts/plugin-cli.test.mjs` lê credencial e chama endereço no mesmo arquivo. Altos: comando do sistema montado em texto (8), arquivo `.npmrc` (5), pastas do usuário (`~/`, `C:\Users`) (7), "em silêncio" no texto (5), chamada a serviço de IA com a chave no endereço, comentário escondido que o modelo lê. Manifesto sha256 `e51e3f694200b75bbebadc1ec63785a74a77362c2371330f1045ee87a38bb808` (81 arquivos) |
| B4 | O que ela faz | Vídeo como página HTML com uma linha do tempo de animação, renderizada quadro a quadro procurando cada instante (não grava a tela andando); pede para escrever a especificação com números antes do código; lista padrões proibidos; contrato de tempo das camadas; ferramentas para instalar plugins, buscar imagens e gerar voz com chave de serviço de fora |
| B5 | Por que não instalar | O crítico e os altos acima, mais dependência de biblioteca de animação e de serviços de fora com chave. A parte útil é ideia, e ideia se reescreve (DIÓGENES 11.7) |
| B6 | O que a casa tem no lugar | `renderizar.mjs` + `lib/palco.js`: sem biblioteca de animação, sem rede, sem chave; composição em JSON; regras da ÍRIS como barreira |
| B7 | Crédito | Nota de calibragem da v1.0 do MÉLIÈS e esta parte B |

## C. Outras ferramentas de vídeo por código (para comparar, nada instalado)

| Ferramenta | O que é | Por que não agora | Força |
| :---- | :---- | :---- | :---- |
| Remotion | Vídeo em React, render por quadro | Licença paga para empresa a partir de certo tamanho; dependências grandes; MURDOCK e Thomas antes | **De memória** |
| Motion Canvas | Animação por código em TypeScript | Feita para explicação técnica; mais uma pilha para manter | **De memória** |
| FFmpeg puro (`drawtext`) | Texto por cima de vídeo pelo ffmpeg | Bom para legenda simples; ruim para layout e medida de texto | **Executado** (o ffmpeg 6.1.1 está na nuvem) |
| Estúdio de Vídeo (repositório `videomaker`) | Gera clipe por IA (MiniMax, Venice) | É do Matheus; o MÉLIÈS compõe por cima do clipe, não gera | Memória do projeto |

## D. Versões das ferramentas

| Ferramenta | Versão | Força |
| :---- | :---- | :---- |
| Playwright / Chromium | 1.63.0 na nuvem; 1.56.1 no kit do TESEU | **Executado** na nuvem em 23/11/2026 |
| ffmpeg / ffprobe | 6.1.1 na nuvem (`libx264`, `aac`) | **Executado** em 23/11/2026 |
| Fonte padrão | Inter (instalada na nuvem); no Windows, cai para a fonte do sistema se a Inter não estiver lá | **Executado** na nuvem |
| `renderizar.mjs` | 1.0 (23/11/2026), 20 conferências no `--testar`; exemplo de 8 s em 1080x1920 renderizado em 16 s (240 quadros) | **Executado** em 23/11/2026 |
