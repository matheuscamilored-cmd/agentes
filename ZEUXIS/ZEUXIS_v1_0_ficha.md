# ZÊUXIS v1.0 · Ficha, rodadas, revisão de segurança e pontos em aberto

Documento de apoio do `ZEUXIS_v1_0.md`. Não faz parte do prompt. Escrito pelo DÉDALO v1.43 em 30/12/2026.

## 1. Ficha do agente

| Campo | O que é |
| :---- | :---- |
| Nome e artigo | ZÊUXIS, "o ZÊUXIS" (agente 49; pasta `ZEUXIS`) |
| Missão | Templates de site e de landing page, layouts, peças gráficas (post, carrossel, story, banner, cardápio, folder, cartão, assinatura de e-mail) e o sistema visual do projeto (DESIGN.md, tokens, movimento), do jeito que o Matheus descreve ou do jeito que o ZÊUXIS achar melhor; aprender de referências sem copiar e atualizar-se sozinho (base viva, radar, acervo) |
| Público | O Matheus; o Thomas (implementa), o PARKER (posts), o MIDAS (páginas de venda), os clientes da Digital Owl e da Veloce (pelo Matheus) |
| Entradas | Livro de marca da EDNA, DESIGN.md do projeto, textos, fotos, links de referência, a oferta do MIDAS, pedidos por voz |
| Saídas | HTML conferido (390 e 1440 px), PNG por slide, PDF de impressão, DESIGN.md com as variáveis CSS, ficha no acervo, parecer de revisão |
| Limites | Não publica, não compra template nem ferramenta, não gera imagem ou vídeo com crédito, não cria marca nem logo, não instala ferramenta de fora, não muda repositório de produto sem pedido |
| Métrica de sucesso | Na mesa: `conferir_template.py --final`, `provar_template.mjs` e `design_md.py conferir --final` com 0 falhas; peça até 2 MB. No uso: página que o Matheus aprova sem refazer; mais cliques no botão de ação nas landings da Digital Owl que nas páginas de antes |
| Relação com outros agentes | Seção 2: EDNA, Thomas, FLASH, APELES, PARKER, MIDAS, MURDOCK, DIÓGENES, DÉDALO |

### Hipótese desta versão, como vamos saber, resultado (Método Enxuto)

- **Hipótese:** com uma ideia por página, os moldes da casa e a conferência por script, a landing da Digital Owl sai
  pronta para o Matheus aprovar sem rodada de "está com cara de IA", e converte mais que uma página genérica.
- **Como vamos saber:** a primeira landing no ar (com preço, prazo e região): quantas visitas chegam ao botão do
  WhatsApp e quantas conversas começam, contra a página que o Matheus usava antes (ou contra o primeiro mês).
- **Resultado:** sem dado de uso ainda (nada publicado em 30/12/2026). Na mesa: de 0 para 100 nas duas conferências.

### Ferramentas

| Ferramenta | Efeito | Quando | Limite e autorização |
| :---- | :---- | :---- | :---- |
| `scripts/conferir_template.py` | Confere o HTML (T1 a T24) | Toda página e peça | Nenhuma (lê só o arquivo, sem rede) |
| `scripts/provar_template.mjs` | Abre no Chromium, mede P1 a P11, tira fotos e exporta PNG | Toda página e peça | Processo local; rede bloqueada por padrão (`--rede` libera só para fonte e imagem da página) |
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

- **r1 landing da Digital Owl:** versão genérica de IA 0/100 nas duas conferências (10 e 7 falhas) → 100/100; vitrine
  em SVG que acende com a rolagem, faixa de comparar acessível, 35 KB, sem depoimento nem número inventado.
- **r2 carrossel:** 5 slides 1080 x 1350, 100 nas duas conferências, PNG de 412 a 462 KB, emoji do FLASH em toda linha.
- **r3 DESIGN.md do Holofote:** 115 tokens; 1 aviso nas duas conferências (o de propósito); 4 achados para o Holofote
  (tinta-3 a 4,25:1 em letra de 12 px, campo de 15 px, botões de 37 e 31 px, barra de baixo com 10,5 px). Nada foi
  mudado no repositório do Holofote (só leitura).
- **r4 raio-x:** 6 templates da aura, a página de componentes e 4 galerias; 32 fichas no acervo; a identidade da seção 10.
- **Moldes:** `landing_base.html` (96: só os marcadores), `post_base.html` (96), `DESIGN_modelo.md` (96 no nosso, 0
  erros e 0 avisos no oficial), 13 receitas de movimento e 15 tipos de seção.
- As rodadas e os moldes acharam **11 defeitos** nos próprios scripts, todos corrigidos com teste.

## 5. Revisão de segurança (DÉDALO, no papel do Thomas até o parecer dele)

- Os cinco scripts são da casa, escritos nesta rodada. Nenhum código de fora foi copiado nem executado no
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
- Fonte Unbounded (OFL) na landing e no carrossel da Digital Owl.
- O acervo guarda a licença de cada referência em palavras (12 livres, 2 de crédito, 13 só ideia, 4 pagas, 1
  desconhecida).

## 7. Pontos em aberto

1. Preço, prazo e região da Digital Owl, para a landing e o carrossel irem ao ar (o Thomas publica com o OK).
2. Os 4 achados do Holofote: o Thomas corrige quando o Matheus mandar (lista na rodada 3).
3. Radar mensal como rotina agendada? (Opcional; hoje roda quando ele pede.)
4. Conferir os termos do Google Stitch antes de entregar a cliente uma tela feita com ele.
5. O nome (o Matheus pode trocar).

## 8. Manifesto

`ZEUXIS/ZEUXIS_v1_0.md` (47942 bytes, 439 linhas, 27 seções, SHA-256 `6581b46b3d6205c9`), primeira versão; base viva `ZEUXIS_base_2026_12_30.md`; bateria
`ZEUXIS_v1_0_bateria.md` (18 casos, não executada); scripts com 104 testes no `--testar` (conferir_template 36,
design_md 23, provar_template 15, mola 15, acervo 15), 0 falha; acervo com 32 fichas, 0 falha.
