# Rodada 4 · Raio-x das referências e acervo · 30/12/2026

**Pedido real do Matheus (30/12/2026, 14:18 e 14:20):** abrir os templates da aura (Morrow, VANTA, Moonlet v2,
Phosphor, Jezero, Squeeze Club) e a página de componentes, e varrer Dribbble, 21st.dev/inspiration, os templates de
landing do v0 e a busca de sites de imobiliária do Behance, "para criarmos nossa identidade".
**Como foi lido:** no Chrome dele (aba aberta e fechada pelo ZÊUXIS), sem entrar em conta e sem clicar em nada que
grave. Os templates da aura são páginas que rodam dentro de um `iframe` com o HTML inteiro: o ZÊUXIS leu esse HTML
na própria página (DOMParser) e contou letras, cores, animações e seções. Os termos da aura foram lidos por inteiro.

## Resultado

- **32 fichas no acervo** (`ZEUXIS/acervo/`, índice em `INDICE.md`), cada uma com a licença em palavras:
  12 livres (MIT ou ISC), 2 de crédito (HTML5 UP, Figma Community), 13 só ideia, 4 pagas, 1 desconhecida.
  `acervo.py conferir`: 32 fichas, 0 falhas, 0 avisos.
- **A licença da aura decide tudo:** pelos termos (lidos em 30/12/2026, empresa DESIGNCODE IO, Singapura), o
  template da comunidade é do autor e a aura não dá licença a terceiros; o que a IA da aura gera é de quem gerou,
  pode parecer com o de outros, e imitar marca que existe é proibido. **Para nós, tudo da aura é só ideia.**
- **O que vira identidade nossa** (abaixo) já está na landing da rodada 1, no carrossel da rodada 2, nos modelos e
  no prompt.

## O que se repete nos 6 templates da aura

> **Trocado na v1.1 (30/12/2026):** a coluna "o jeito da casa" abaixo é a da v1.0. O Matheus reprovou o que saiu dela. Hoje a
> cena é **foto do cliente ou imagem gerada hiper-realista** (nunca desenho em SVG), sem rótulo mono numerado, sem palavra
> colorida no título. Os itens 3 e 4 da identidade, mais abaixo, também saíram. Vale a seção 10.3 do prompt.

| Padrão | Onde aparece | O jeito da casa |
| :-- | :-- | :-- |
| Uma cena que muda com a rolagem, em capítulos | todos (Three.js em 5 dos 6) | SVG ou foto em camadas + `animation-timeline: view()`; 3D só se o Thomas pedir e o peso couber |
| Trilho de capítulos com ponto de progresso, ou pílula numerada 01–09 | Morrow, VANTA, Moonlet, Phosphor | rótulo mono numerado em cada seção (`01 Como funciona`) e barra de leitura no topo |
| Rótulo mono em caixa-alta, bem espaçado | todos | `.rotulo` da landing_base, fonte mono do sistema (não conta como família) |
| Uma cor de destaque só | todos | um `--destaque` no DESIGN.md; o resto em tons da tinta |
| Título com uma palavra destacada (itálico serifado ou cor) | Morrow, Phosphor, Squeeze | `<strong>` com peso e cor do destaque; nunca texto em degradê (T13) |
| Número grande com legenda mono pequena | Moonlet, Jezero, Phosphor | só com número de verdade e `data-fonte` (T23) |
| Tela de carregamento ("preparing 04/04") | VANTA, Moonlet | fora: o piso da casa é abrir rápido, sem tela de espera |
| Convite para interagir ("arraste para girar") | Morrow, Jezero, Squeeze | interação de verdade e acessível (a faixa de comparar da rodada 1 é um `input range`) |
| Botão de som ou "desligar efeitos" | Moonlet, Squeeze | som sempre começa desligado; botão "menos movimento" é bem-vindo |
| Grão por cima | VANTA, Phosphor | grão em SVG a 5% na tela; nunca em peça PNG (pesa, rodada 2) |

**Peso:** os templates da aura levam de 43 KB (só os scripts de embrulho que todos têm) a 810 KB de script
embutido (VANTA). A landing da rodada 1 tem 35 KB no total e nota 100.

## O que cada galeria acrescenta

- **Dribbble:** painel rico (grade de cartões com um número cada), marca (é da EDNA), palavra colorida que gira no
  título, detalhe mono no celular.
- **21st.dev:** separa por tipo (landing, componente, tela de app, efeito, ícone, tema) e mostra **fluxos** de
  cadastro de produtos reais, que servem de referência de passos. Cada componente tem a licença do autor.
- **v0 (templates de landing):** a prova da regra "cara de IA". A maioria é a mesma página: escura, brilho roxo,
  "Unleash the Power of AI", fileira de números sem fonte. Se o rascunho parecer com esta galeria, refazer.
- **Behance (imobiliária):** letra de vitrine enorme e fina sobre foto, rótulos minúsculos, contador "03/09",
  tira de miniaturas, abas por ambiente, título em duas cores, palavra gigante em contorno atrás.

## A identidade que sai daqui (regra do ZÊUXIS, seção 10 do prompt)

1. **Uma ideia por página**, tirada do produto (a vitrine que acende; a noite que vira manhã), nunca um efeito solto.
2. **Movimento em 3 camadas**: entrada da primeira tela, o que acontece com a rolagem, e a interação que a pessoa
   faz. Tudo para com "reduzir movimento".
3. **Uma cor de destaque, uma família com nome, e a mono do sistema** para rótulo e dado.
4. **Rótulos mono numerados** dão o ritmo; o título tem uma palavra destacada.
5. **Profundidade, textura e luz discretas**: camadas, grão leve (só na tela, nunca em PNG), brilho que segue o assunto.
6. **Nada que a pessoa não pediu e não é verdade**: sem depoimento inventado, sem número sem fonte, sem tela de
   carregamento.
**Pergunta final de toda peça:** passaria pelo concorrente se trocasse o logo? Se sim, refazer.

## Como repetir (o radar do ZÊUXIS)

```
python3 ZEUXIS/scripts/acervo.py buscar "rolagem"          # acha as fichas que falam de rolagem
python3 ZEUXIS/scripts/acervo.py listar --licenca livre     # só o que dá para usar com o aviso
python3 ZEUXIS/scripts/acervo.py novo --nome "..." --fonte https://... --tipo template --licenca so-ideia --categoria landing-produto --tags "..."
python3 ZEUXIS/scripts/acervo.py conferir                   # confere tudo e regera o INDICE.md
```

Ficha com mais de 180 dias ganha aviso (A7): a referência é revista ou sai.
