# Rodada 1 · Landing da Digital Owl (antes e depois) · 30/12/2026

**Pedido simulado:** "Faz uma landing para a Digital Owl, que faz site e landing page sob encomenda. O contato é o WhatsApp."
**Marca usada:** a da memória do projeto (letreiro "digital" fino + "owl" pesado em verde-menta, Unbounded 300/900,
corujinha menta de olhos amarelos, conceito aprovado "Vitrine apagada"). Preço, prazo e região **não** foram dados:
a página não inventa nenhum dos três.

| | `antes.html` (o que uma IA genérica entrega) | `depois.html` (ZÊUXIS v1.0) |
| :-- | :-- | :-- |
| `conferir_template.py` (estático) | **0/100**, 10 falhas, 7 avisos | **100/100**, 0 falhas, 0 avisos |
| `provar_template.mjs` (Chromium 390 e 1440 px) | **0/100**, 7 falhas, 4 avisos | **100/100**, 0 falhas, 0 avisos |
| Peso do HTML | 2,7 KB + Tailwind por CDN (bloqueado) | 35 KB, tudo dentro, só a fonte vem de fora |
| Famílias de letra | 3 (Poppins, Montserrat, Raleway) | 1 com nome (Unbounded) + a do sistema + a mono do sistema |
| Números de vitrine | "+500 clientes", "até 300%" sem fonte | nenhum (não há número real ainda) |
| Depoimentos | 2 inventados, com 5 estrelas | nenhum (MURDOCK: só cliente real, com autorização) |

## O que o `antes` errou (achados das duas ferramentas)

- Sem `lang`, zoom travado (`maximum-scale=1`), foto sem `alt` e quebrada (picsum), lorem no rodapé.
- Emoji como ícone no site (🚀 ⭐ e os cartões): no software é SVG com a palavra ao lado (Thomas 16.1; FLASH 13.14
  não pede emoji em site).
- "Cara de IA" (T13): "transforme seu negócio", "próximo nível", "solução completa", "de ponta", "inovador" e o
  degradê roxo-azul com texto em degradê. A pergunta da casa: **passaria pelo concorrente se trocasse o logo?** Passava.
- `alert()` no envio do formulário, campos sem rótulo e com letra de 14 px (o iPhone dá zoom), `outline: none` sem
  `:focus-visible`.
- Animação `pulse` infinita que não para com "reduzir movimento", rolagem de lado de 89 px a 390 px, texto de 11 px
  em #555 (2,62:1), botões de 36 a 39 px de altura.

## O que o `depois` faz (e por quê)

1. **Uma ideia só, a da campanha aprovada:** a vitrine que acende. A cena em SVG (loja, letreiro ABERTO, corujinha
   que pisca, celular com o site, aviso "Pedido novo pelo site · 23:41 · loja fechada") começa apagada e acende
   conforme a página desce (`animation-timeline: view()`, Baseline desde 27/10/2026; reserva em JS para navegador
   antigo). Com "reduzir movimento", já aparece acesa e parada.
2. **Movimento em camadas** (Thomas 15.0, "site vivo"): entrada da primeira tela, barra de leitura no topo
   (`scroll()`), blocos que aparecem ao rolar, botões e cartões com a mola `--mola-padrao` gerada pelo `mola.py`
   (744 ms, sem passar do ponto), sublinhado amarelo que corre embaixo de "também de noite".
3. **Interação de verdade:** a faixa "Arraste e compare" é um `<input type="range">` com rótulo: funciona no
   dedo, no mouse, no teclado e no leitor de tela (`aria-valuetext` diz "N% com site").
4. **Texto de gente:** "Sua loja aberta também de noite.", "Três conversas, e a loja está no ar.", "O preço sai na
   primeira conversa, antes de começar." O prazo virou "combinado na primeira conversa" porque ainda não existe.
5. **Piso de qualidade:** alvos de 44 px ou mais (até o logotipo), corpo do texto em 17 px e nada abaixo de 12 px, contraste medido
   nos 7 pares declarados em `<meta name="zeuxis:pares">`, foco visível em amarelo, link "Pular para o conteúdo"
   que aparece no Tab, `rel` e `aria-label` certos, sem `alert`.
6. **Do jeito da casa e não da aura:** dos templates estudados vieram padrões (rótulo mono numerado 01 a 06, uma
   palavra destacada no título, uma cor de destaque só, grão discreto, cena que muda com a rolagem). Nada foi copiado:
   o código é nosso, a cena é nossa e a marca é a da Digital Owl.

## O que as ferramentas ganharam nesta rodada

A rodada achou 4 defeitos nos próprios scripts, todos corrigidos com teste novo:

| Script | Defeito | Correção |
| :-- | :-- | :-- |
| `conferir_template.py` | contava `--fundo-2` e `--fundo-3` (cores) como famílias de letra | só lê `--f-*`, `--font-*`, `--fonte-*` |
| `conferir_template.py` | não via `alert()` dentro de `onsubmit="..."` | lê também os atributos `on*` |
| `conferir_template.py` | depoimento inventado sem `<blockquote>` passava | pega o jeito `"frase" — Nome` sem `data-real` |
| `provar_template.mjs` | com `scroll-behavior: smooth`, a rolagem do teste não saía do lugar e a foto da página saía vazia | rola com `behavior: 'instant'` e ganhou o **P11** (texto que segue invisível depois de rolar tudo) |
| `provar_template.mjs` | contava o "Pular para o conteúdo" (1 px, escondido) como alvo pequeno | ignora o escondido só para a vista |

Testes: `conferir_template.py --testar` 34 de 34, `provar_template.mjs --testar` 15 de 15.

## Telas

- `telas/antes/primeira-tela-1440.jpg`, `primeira-tela-390.jpg`, `tela-1440.jpg`, `tela-390.jpg` (página inteira)
- `telas/depois/primeira-tela-1440.jpg`, `primeira-tela-390.jpg`, `comparar-1440.jpg`, `tela-1440.jpg`, `tela-390.jpg`

## Para virar página de verdade (o que falta do Matheus)

- [CONFERIR] preço de cada tipo, prazo e região de atendimento (memória `campanha-sites-landing-pages`).
- Domínio e onde publicar (Vercel, como os outros sites dele).
- Antes de ir ao ar: MURDOCK olha a página (sem depoimento, sem promessa de resultado) e o Matheus aprova.

## Como repetir

```
python3 ZEUXIS/scripts/conferir_template.py ZEUXIS/rodadas/r1-landing-digital-owl/depois.html
node ZEUXIS/scripts/provar_template.mjs ZEUXIS/rodadas/r1-landing-digital-owl/depois.html --rede --jpg --saida /tmp/telas
```
