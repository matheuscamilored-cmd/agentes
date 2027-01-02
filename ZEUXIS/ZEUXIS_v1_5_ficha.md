# ZÊUXIS v1.5 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.5 (2027-01-01).** É a ficha da v1.4 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.4 para a v1.5 (2027-01-01), manifesto e pontos

**Pedido.** O Matheus, em 01/01/2027, 21h20: *"Dá outro nome para as capas, não estou conseguindo baixar elas, todas as capas estão com o mesmo nome. (...) Daqui pra frente sempre vem com um nome diferente."* E pediu: *"salva isso nos agentes"*.

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.5 e a nota de 01/01/2027. |
| 20 | Um item, com a regra inteira. |

**Conferência.** `DEDALO/scripts/conferir_perda.py` da v1.4 para a v1.5: só a linha da versão saiu.

**Manifesto.** `ZEUXIS/ZEUXIS_v1_5.md` (70151 bytes, 514 linhas, SHA-256 `6ac6a85b398d25c2`), feita a partir de `ZEUXIS/ZEUXIS_v1_4.md` (69261 bytes, SHA-256 `1eb8def456c0e507`); nada apagado.

**Em aberto.** O formato do nome é leitura da casa; o pedido dele é que nunca se repita.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ZÊUXIS v1.4 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.4 (2026-12-30).** É a ficha da v1.3 copiada inteira, mais esta seção 00 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 00. O que mudou da v1.3 para a v1.4 (2026-12-30), manifesto e pontos

**Pedido.** O Matheus, testando a landing da Digital Owl (30/12/2026, 16:40): *"O do estabelecimento ali que se monta de dentro do celular, ele tem que ser meio que automático, né? Que você rodou um pouquinho para baixo, ele já faz o vídeo inteiro automático, tá? Porque senão fica meio esquisito, fica bugado. O outro também, o primeiro também. Se eu jogou um pouquinho para baixo, já pum, faz o efeito."*

| Onde | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.4 e a nota de 30/12/2026. |
| 13, "Pouca rolagem e movimento macio" | Reescrita: nenhuma cena segue a rolagem; ela só dá a partida. A regra antiga mandava a sequência de fotos deslizar atrás da rolagem, e foi isso que ele achou bugado. |
| 13, "Três camadas"; 8 (tabela de imagem), 9 (exemplo da rodada 6), 10 (passo 7 e três caminhos), 20 (item do movimento) | Só a expressão "presa à rolagem" ou "anda com a rolagem", trocada por "toca quando aparece". |
| 13, item novo | Olhar o último quadro parado (a borda do saco de pão rasgou com `avanca` 0,16). |
| `modelos/landing_base.html` | A sequência de fotos toca sozinha em 3,4 s, mistura os quadros e se arma de novo. |
| `modelos/ANIMACOES.md` v1.2 | Abertura, receitas 15 e 16 e a lista do que não fazer. |
| `modelos/DESIGN_modelo.md`, rodada 7 (LEIA-ME) | Uma frase do movimento; a história das três versões da cena. |

**Conferência.** `DEDALO/scripts/conferir_perda.py ZEUXIS/ZEUXIS_v1_3.md ZEUXIS/ZEUXIS_v1_4.md`: 8 linhas fora, todas da tabela acima. Molde da landing com 47 quadros de verdade: parado antes da hora, começa em 0,1 s, termina em 3,4 s e se arma de novo, em 390 e 1440 px; com reduzir movimento fica a foto parada. Landing da rodada 7: 100 e 100 nos scripts, um toque de 30 px basta, sem erro em 360, 390, 820, 844 e 1440 px. Testes rodados de novo: conferir_template 49, design_md 23, provar_template 24; os outros quatro scripts não mudaram.

**Manifesto.** `ZEUXIS/ZEUXIS_v1_4.md` (69261 bytes, 511 linhas, SHA-256 `1eb8def456c0e507`), a partir de `ZEUXIS/ZEUXIS_v1_3.md` (67742 bytes, SHA-256 `1ab4efbafdbd000f`).

**Pontos em aberto.** O "aprovado" dele na rodada 7 com as cenas automáticas; o teste num celular simples de verdade.

- *Hipótese desta versão:* com toda cena tocando sozinha, ele não volta a reclamar de rolagem.
- *Como vamos saber:* na próxima resposta dele sobre a landing e na próxima página com cena.
- *Resultado:* sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou nos destinos).

---

# ZÊUXIS v1.3 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.3 (2026-12-30).** É a ficha da v1.2 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.2 para a v1.3 (2026-12-30), manifesto e pontos

**Pedido.** Do Matheus em 30/12/2026, no projeto Buscador de casa: *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.3 |
| 11 | Destaque de texto e fundo de bloco em tokens separados nos dois temas |
| 20 | Um item novo |

**De onde veio.** Conversas, relatórios e memória do projeto, relidos em 30/12/2026. Só o método veio para cá: nenhum endereço, bairro onde a família mora ou visitou, renda, nome ou dado de criança.

**Manifesto.** `ZEUXIS/ZEUXIS_v1_3.md` (67742 bytes, 508 linhas, SHA-256 `1ab4efbafdbd000f`), a partir de `ZEUXIS/ZEUXIS_v1_2.md` (66684 bytes, SHA-256 `2c6b81cdb16fd7a6`).

**Conferência.** `DEDALO/scripts/conferir_perda.py ZEUXIS/ZEUXIS_v1_2.md ZEUXIS/ZEUXIS_v1_3.md`: só a linha da versão.

**Ponto em aberto.** `provar_template.mjs` ainda não roda os dois temas sozinho; até lá, a conferência é pelo print de cada um.

- *Hipótese desta versão:* nenhuma página da casa sai ilegível num dos temas.
- *Como vamos saber:* na próxima página publicada com tema claro e escuro.
- *Resultado:* sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou).

---

# ZÊUXIS v1.2 · Ficha, manifesto, mudanças e pontos em aberto

> **Ficha consolidada da v1.2 (2026-12-30).** É a ficha da v1.1 copiada inteira, mais esta seção 0 do topo. O que valia antes continua valendo, salvo o que ela disser.

## 0. O que mudou da v1.1 para a v1.2 (2026-12-30), manifesto e pontos

**Pedido.** Pedido do Matheus em 30/12/2026, no projeto Curso (curso pronto para leigo pôr uma página no ar, vendido pela Hotmart): *"Revisa tudo que a gente já fez aqui, vê o que é interessante subir para os agentes e sobe para os agentes."*

| Seção | Mudança |
| :---- | :---- |
| Linha 3 e nota de calibragem | Versão 1.2 e a nota de 30/12/2026. |
| 3 | O que o Matheus decidiu nas páginas do Curso e o que ainda espera resposta. |
| 14 | Página de quem já pagou; vitrine de templates em recorte. |
| 16 | Template que o cliente final edita sozinho. |
| 20 | Um item novo. |

**De onde veio.** Conversas, código e memória do projeto Curso, relidos em 30/12/2026. Entrou como regra o que o Matheus decidiu ou aprovou; o que ainda está em prova está marcado no texto.

**Conferência.** `DEDALO/scripts/conferir_perda.py ZEUXIS/ZEUXIS_v1_1.md ZEUXIS/ZEUXIS_v1_2.md`: nada apagado além da linha da versão.

**Manifesto.** `ZEUXIS/ZEUXIS_v1_2.md` (66684 bytes, 504 linhas, SHA-256 `2c6b81cdb16fd7a6`), a partir de `ZEUXIS/ZEUXIS_v1_1.md` (65113 bytes, SHA-256 `ddc72fbef20fe5c0`).

**Pontos em aberto.** A resposta do Matheus sobre a entrada nova do site do Curso, a interação no começo das páginas premium e as 11 páginas refeitas.

- *Hipótese desta versão:* a próxima página de entrada ou vitrine sai limpa na primeira versão.
- *Como vamos saber:* na resposta do Matheus sobre a entrada nova do Curso e na próxima vitrine.
- *Resultado:* sem dado ainda.

**Estado.** Estável, não validada (a bateria não rodou de novo).

---

# ZÊUXIS v1.1 · Ficha, rodadas, revisão de segurança e pontos em aberto

Documento de apoio do `ZEUXIS_v1_1.md`. Não faz parte do prompt. Escrito pelo DÉDALO v1.45 em 30/12/2026.

**O que mudou da v1.0:** a cena da página passou a ser foto do cliente ou imagem gerada hiper-realista; 3D em código só se o
Matheus pedir; mascote só com papel na cena; cena que toca sozinha com pouca rolagem; a escada de onde vem a imagem (o GPT
dele antes de qualquer crédito); a câmera que anda dentro da foto; comparação lado a lado antes de mostrar.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | ZÊUXIS, "o ZÊUXIS" (agente 49; pasta `ZEUXIS`) |
| Missão | Templates de site e de landing page, layouts, peças gráficas (post, carrossel, story, banner, cardápio, folder, cartão, assinatura de e-mail) e o sistema visual do projeto (DESIGN.md, tokens, movimento), do jeito que o Matheus descreve ou do jeito que o ZÊUXIS achar melhor; aprender de referências sem copiar e atualizar-se sozinho (base viva, radar, acervo) |
| Público | O Matheus; o Thomas (implementa), o PARKER (posts), o MIDAS (páginas de venda), os clientes da Digital Owl e da Veloce (pelo Matheus) |
| Entradas | Livro de marca da EDNA, DESIGN.md do projeto, textos, fotos, links de referência, a oferta do MIDAS, pedidos por voz |
| Saídas | HTML conferido (390 e 1440 px), PNG por slide, PDF de impressão, DESIGN.md com as variáveis CSS, ficha no acervo, parecer de revisão |
| Limites | Não publica, não compra template nem ferramenta, não gasta crédito em imagem ou vídeo sem o OK e um número (no GPT do Matheus gera sem custo extra), não cria marca nem logo, não instala ferramenta de fora, não muda repositório de produto sem pedido |
| Métrica de sucesso | Na mesa: `conferir_template.py --final`, `provar_template.mjs` e `design_md.py conferir --final` com 0 falhas; peça até 2 MB. No uso: página que o Matheus aprova sem refazer (das páginas que ele viu, nenhuma passou de primeira ainda); mais cliques no botão de ação nas landings da Digital Owl que nas páginas de antes |
| Relação com outros agentes | Seção 2: EDNA, Thomas, FLASH, APELES, PARKER, MIDAS, MURDOCK, DIÓGENES, DÉDALO |

### Hipótese desta versão, como vamos saber, resultado (Método Enxuto)

- **Resultado da hipótese da v1.0** ("com ideia, molde e conferência por script, ele aprova sem rodada de cara de IA"):
  **errada**. As rodadas 1 e 2 tinham 100 nos scripts e ele reprovou as duas. O script mede piso, não beleza.
- **Hipótese da v1.1:** com foto hiper-realista fazendo a cena, uma ideia com um contraste grande e a folha lado a lado, a
  primeira versão que ele vê já é aceita, com ajustes e sem recomeço.
- **Como vamos saber:** a próxima página pedida por ele (não a Digital Owl): quantas voltas até o "aprovado" e se alguma
  volta pede para refazer a cena. Meta: até 2 voltas, nenhuma refazendo a cena.
- **Resultado até aqui:** rodada 6, "ficou muito melhor as imagens"; rodada 7, um pedido de ajuste (zoom mais suave), feito.
  Ainda sem o "aprovado" e sem dado de uso: nada foi publicado.

### Ferramentas

| Ferramenta | Efeito | Quando | Limite e autorização |
| :---- | :---- | :---- | :---- |
| `scripts/conferir_template.py` | Confere o HTML (T1 a T26) | Toda página e peça | Nenhuma (lê só o arquivo, sem rede) |
| `scripts/provar_template.mjs` | Abre no Chromium, mede P1 a P12, tira fotos e exporta PNG | Toda página e peça | Processo local; rede bloqueada por padrão (`--rede` libera só para fonte e imagem da página) |
| `scripts/lado_a_lado.mjs` | Folha com as referências, a rodada anterior e a nossa | Antes de mostrar | Não grava dentro de repositório (leva print de terceiros) |
| `scripts/profundidade.py` | Mapa de profundidade, encaixe de duas fotos e ordem das luzes | Cena com câmera dentro da foto | Bibliotecas e modelo fora do repositório; só o modelo Small |
| Ponte GPT e ChatGPT do Matheus | Gera a foto da cena | Toda página e peça sem foto do cliente | Autorizado por ele em qualquer projeto, só para rodar o prompt e pegar a imagem; não mexe na conta, não compra |
| `scripts/design_md.py` | Monta, confere (D1 a D15) e exporta o DESIGN.md | Projeto novo ou revisão do visual | Nenhuma |
| `scripts/mola.py` | A mola em `linear()` e a `cubic-bezier` mais próxima | Movimento | Nenhuma |
| `scripts/acervo.py` | Fichas de referência e o índice | Link novo, radar | Grava só dentro de `acervo/` |
| Lint oficial do DESIGN.md (`@google/design.md` 0.5.0, Apache-2.0) | Segunda opinião | Depois do `design_md.py` | Fora do repositório (`/tmp`), instalado com `--ignore-scripts` |
| Navegador (ULISSES, ou o do Matheus quando ele pede) | Lê referência | Raio-x e radar | Sem entrar em conta, sem clicar em nada que grave |
| Busca na web | Licença, preço, recurso novo do CSS | Base vencida ou fato novo | Fonte e data anotadas |

## 2. Por que ZÊUXIS

Pintor grego do século V a.C.: as uvas que enganaram os pássaros e a Helena composta de cinco modelos, as duas
metades do ofício (fazer o olho acreditar e compor do zero a partir de muitas referências). O nome já estava no plano
de 26/11/2026 (avaliação dos 7 sites de design). Nenhum agente usa o nome. Ponto em aberto: o Matheus pode trocar.

## 3. Identidade visual

| Campo | Valor |
| :---- | :---- |
| Símbolo | Uma janela de página com blocos de layout (linhas de texto, um botão aceso) e uma imagem selecionada, com a linha tracejada e as quatro alças de quem desenha |
| Cor de destaque | Lima → fúcsia `#C6F36B` → `#D946EF`, brilho `#D946EF` |
| Encosta em | PALAMEDES (lavanda → lima), APELES (menta → rosa) e MURDOCK (rosa → fúcsia) usam um dos tons; o par lima → fúcsia e a janela com alças são só do ZÊUXIS |
| Arquivos | `icones/zeuxis.svg`, `.png` (512 px), `.ico` (256 a 16 px) e `ZEUXIS/zeuxis.ico`; conferido a 256, 64, 32 e 16 px, no fundo escuro e no branco |
| Função em uma frase | Quem desenha a página e a peça, do nosso jeito, e confere antes de mostrar |

## 4. As rodadas (ver `rodadas/LEIA-ME.md`)

- **r1 e r2** (landing e carrossel da Digital Owl com desenho em SVG): 100 nos scripts, reprovadas pelo Matheus.
- **r3 DESIGN.md do Holofote:** 115 tokens; 4 achados para o Holofote (tinta-3 a 4,25:1, campo de 15 px, botões de 37 e
  31 px, barra de baixo com 10,5 px). Nada foi mudado no repositório do Holofote (só leitura).
- **r4 raio-x:** 6 templates da aura, a página de componentes e 4 galerias; 32 fichas no acervo.
- **r5** (a loja em 3D no código): "melhorou bastante, mas evita esse 3D".
- **r6** (sete fotos hiper-realistas com a corujinha): "ficou muito melhor... essas corujinhas, nada a ver".
- **r7** (onze fotos, sem coruja, câmera dentro da foto, landing e 5 slides): 100 e 100 nos scripts; ele pediu o zoom mais
  suave e com menos rolagem, e foi feito no mesmo dia. É o exemplo a seguir.
- As rodadas da v1.0 acharam **11 defeitos** nos próprios scripts, todos corrigidos com teste.
- **Moldes:** `landing_base.html` (92 e 92), `post_base.html` (92 e 96), 0 falha (os avisos são o que o molde pede para
  preencher); `DESIGN_modelo.md` (96 no nosso, 0 erros e 0 avisos no oficial); 16 receitas de movimento.

## 5. Revisão de segurança (DÉDALO, no papel do Thomas até o parecer dele)

- **v1.1:** `camera.js`, `lado_a_lado.mjs` e `profundidade.py` são da casa, escritos do zero. O modelo de profundidade (99 MB,
  baixado do Hugging Face) e as bibliotecas dele rodam numa pasta à parte, fora do repositório; a foto não sai do
  computador. O `provar_template.mjs` agora abre a página por um servidor local em `127.0.0.1`, preso à pasta dela (teste:
  arquivo de fora da pasta não é servido).
- Os cinco scripts da v1.0 são da casa. Nenhum código de fora foi copiado nem executado no
  repositório: o lint oficial e o spec do DESIGN.md ficaram em quarentena (`/tmp/fora`), instalados com
  `--ignore-scripts` e rodados de lá.
- Sem rede nos scripts Python (nenhum importa `urllib`, `requests`, `socket` ou `subprocess`). O
  `provar_template.mjs` bloqueia toda requisição que não é `file:`, `data:` ou `blob:` (lista os hosts bloqueados);
  `--rede` libera para a página que usa fonte do Google.
- O `acervo.py novo` monta o nome do arquivo só com letras, números e hífen, dentro de `acervo/<categoria>/`.
- O `design_md.py` lê YAML com um leitor próprio e restrito (sem `yaml.load`), e o `css` escreve só variáveis.
- Os templates da aura foram lidos no Chrome do Matheus a pedido dele, pelo HTML de dentro, sem entrar em conta e
  sem clicar em nada que grave; a aba foi fechada.
- O que os moldes entregam: CSS dentro do HTML, nenhum script de fora, `noopener` nos links que abrem aba, nenhum
  `alert`, `confirm` ou `prompt`, `integrity` cobrado em script de fora (T12).

## 6. Licenças e créditos

- Formato DESIGN.md: `google-labs-code/design.md` (Apache-2.0); recriado no `design_md.py`, nenhum código copiado.
- Templates da aura (Morrow, VANTA Digital Atelier, Moonlet v2, Phosphor, Jezero, Squeeze Club): pelos termos
  (lidos por inteiro em 30/12/2026), o template é do autor e a aura não dá licença a terceiros: só ideia.
- Dribbble, Behance, 21st.dev, os templates do v0, minimal.gallery: só ideia.
- Depth Anything V2 **Small**: Apache-2.0. O Base e o Large são CC BY-NC 4.0 e não entram.
- Fotos das rodadas 6 e 7: geradas no GPT do Matheus; o rodapé da página diz que foram criadas com inteligência artificial.
- Fonte Unbounded (OFL) na landing e no carrossel da Digital Owl.
- O acervo guarda a licença de cada referência em palavras (12 livres, 2 de crédito, 13 só ideia, 4 pagas, 1
  desconhecida).

## 7. Pontos em aberto

0. O "aprovado" do Matheus na rodada 7, depois do ajuste do zoom; e o teste num celular simples de verdade.
1. Preço, prazo e região da Digital Owl, para a landing e o carrossel irem ao ar (o Thomas publica com o OK).
2. Os 4 achados do Holofote: o Thomas corrige quando o Matheus mandar (lista na rodada 3).
3. Radar mensal como rotina agendada? (Opcional; hoje roda quando ele pede.)
4. Conferir os termos do Google Stitch antes de entregar a cliente uma tela feita com ele.
5. O nome (o Matheus pode trocar).

## 8. O que saiu da v1.0 de propósito (`conferir_perda.py`: 57 linhas reescritas, nenhuma esquecida)

- **Cena em SVG e identidade do raio-x** (núcleo, 4, 6, 7, 8, 10.3, 11, 12 e 19): trocadas por foto hiper-realista; ele reprovou o
  resultado delas. A recusa a depoimento, número sem fonte e tela de carregamento continua.
- **Imagem por IA como degrau 5 e "não gera imagem"** (núcleo, 2, 8 e 24): a imagem passou a entrar em todo trabalho que o público
  vê, pela escada da 8.2. A trava do gasto continua igual: só com OK e um número.
- **Contagens e nomes** (18, 19, 21, 25 e 26): sete scripts, 140 testes, T1 a T26, P1 a P12, `camera.js`, 16 receitas, rodada 7 no
  exemplo.

## 9. Manifesto

`ZEUXIS/ZEUXIS_v1_1.md` (65113 bytes, 496 linhas, 27 seções, SHA-256 `ddc72fbef20fe5c0`), substitui a v1.0, que fica na
pasta; base viva `ZEUXIS_base_2026_12_30.md`; bateria `ZEUXIS_v1_1_bateria.md` (24 casos, não executada); scripts com 140
testes no `--testar` (conferir_template 49, provar_template 24, design_md 23, mola 15, acervo 15, profundidade 9,
lado_a_lado 5), 0 falha; acervo com 32 fichas, 0 falha.
