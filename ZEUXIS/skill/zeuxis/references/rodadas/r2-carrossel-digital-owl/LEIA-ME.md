# Rodada 2 · Carrossel da Digital Owl "A vitrine que acende" · 30/12/2026

**Pedido simulado:** "Faz um carrossel de 5 slides para o Instagram da Digital Owl, para levar ao WhatsApp."
**Peça:** `carrossel.html` (5 elementos `.slide` de 1080 x 1350, formato 4:5), exportada por
`provar_template.mjs --post` para `slides/slide-1.png` a `slide-5.png`.

| Conferência | Resultado |
| :-- | :-- |
| `conferir_template.py --tipo post` | **100/100** (toda linha de texto de slide começa com emoji, FLASH 13.14) |
| `provar_template.mjs --post` | **100/100**, 5 PNG de 412 a 462 KB (o teto da casa é 2 MB por imagem) |

## O roteiro dos 5 slides

| # | Papel | Texto (cada linha com o emoji do dicionário do FLASH 13.14) |
| :-- | :-- | :-- |
| 1 | Capa, a vitrine apagada | ⏰ Sua loja fecha às 18h. / 👀 A internet não fecha. |
| 2 | O problema, com hora | 23:41 (o número é a imagem) / 📍 Alguém perto de você procura o que você vende. / ❓ Sem site, a sua loja não aparece. / 👉 E ele compra de quem aparece. |
| 3 | Como funciona | 💬 Três conversas, e a loja abre. / 1️⃣ 2️⃣ 3️⃣ os passos |
| 4 | O que entra | 📦 Três tamanhos de site. / 🛍️ página da loja, landing page, vitrine / ✅ Todos feitos para o celular. |
| 5 | A vitrine acesa e a chamada | 💰 O preço sai na primeira conversa. / 👉 (11) 99461-9133 / 📤 Manda para quem tem loja. |

A busca do slide 2 ("aberto agora perto de mim", "Loja do concorrente · ABERTO · SITE", "A sua loja · NÃO APARECE")
é desenho de tela, não linha de texto: fica em `aria-hidden` e sem emoji. Marca e contador "01 / 05" ficam em
`<span>`, fora da regra.

## Legenda para o post (FLASH 13.14)

```
⏰ Sua loja fecha às 18h. A internet não fecha.
📍 Tem gente procurando o que você vende agora, perto de você.
💬 Em três conversas no WhatsApp a sua loja ganha site.
💰 O preço sai na primeira conversa, antes de começar.
👉 Chame no (11) 99461-9133.
📤 Manda para quem tem loja e ainda não tem site.
```

## O que esta rodada ensinou (já está no prompt e nos scripts)

- **Número em tecla (1️⃣ 2️⃣ 3️⃣):** o `conferir_template.py` não reconhecia (é dígito + U+FE0F + U+20E3) e
  reprovava os passos. Corrigido, com teste ("passo com número em tecla passa"); 35 de 35.
- **Cena desenhada embaixo atropela a barra de progresso:** a cena fica a 150 px do pé, com chão próprio, e a barra
  e o "arraste" ficam sempre livres.
- **Texto de slide em uma linha quando cabe:** "max-width" de 22 caracteres quebrava frases curtas em duas e o slide
  2 estourava a altura. Medida da peça é a altura do slide, não a da página.
- **Grão (ruído) em peça exportada em PNG pesa:** a textura de grão da landing não entrou no carrossel. PNG de
  ruído não comprime; se precisar de textura, exportar em JPEG (`provar_template.mjs --jpg` vale só para a tela).

## Antes de postar (o que falta do Matheus)

- Aprovar o texto e o número do WhatsApp; MURDOCK não tem o que barrar aqui (sem promessa, sem número inventado).
- PARKER decide a hora de postar e se vira anúncio (aí o HERMES entra e a imagem segue até 2 MB).

## Como repetir

```
python3 ZEUXIS/scripts/conferir_template.py ZEUXIS/rodadas/r2-carrossel-digital-owl/carrossel.html --tipo post
node ZEUXIS/scripts/provar_template.mjs ZEUXIS/rodadas/r2-carrossel-digital-owl/carrossel.html --post --rede --saida /tmp/slides
```
