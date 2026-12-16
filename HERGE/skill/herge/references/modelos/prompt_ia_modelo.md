# Prompts para a rota de IA · <série> · <episódio> · v0.1 (HERGÉ v1.0, seção 10)

> Rota B (IA) ou C (híbrida). Antes de gerar qualquer coisa paga: ler o saldo, dar UM número de custo e esperar o
> OK do Matheus. Uma tomada por plano; nunca gerar de novo "para tentar" sem OK novo. Os modelos de imagem e de
> vídeo mudam todo mês: o que usar sai da base viva do dia (e da ÍRIS).

## 1. Folha de referência (gerar primeiro, uma vez por série)

```
Flat 2D character model sheet, clean line art with uniform <7> px dark outline (<#1D2433>), solid flat colors only,
no gradients, no texture, no shading except one hard-edged flat shadow. Character: <descrição do molde: cabeça
redonda, coque, pele #8D5524, blusa turquesa #2EC4B6 com gola branca, calça #1D2433>. Show: front, 3/4, side,
back; expressions: neutral, happy, surprised, sad, angry, thinking. Plain light background <#F4EFE6>.
Palette strictly: <lista de HEX da bíblia>. No text, no logos, no watermark.
```

## 2. Imagem inicial de cada plano (com a folha de referência anexada)

```
Same character as the reference sheet, same outline and palette. Scene: <cena da bíblia>. Framing 9:16 vertical:
face between 25% and 40% of the height, main object between 45% and 52%, the band from 52% to 70% of the height
kept simple and empty (caption area), nothing important below 70%. <ação congelada no primeiro instante>.
Flat solid colors from this palette only: <HEX>. No gradients, no text.
```

## 3. Imagem → vídeo (o movimento só; a imagem inicial fica travada)

```
Animate only: <um verbo principal, do começo ao fim do plano, ex.: "she leans closer and her eyes widen">.
Camera: <slow push-in | static | small pan>. Keep the flat style, outline and colors exactly as the first frame.
No new objects, no morphing, no text. Duration <N> s.
```

## 4. Conferência de cada plano gerado

- `python3 kit/conferir.py paleta quadro.png biblia.json` em 2 ou 3 quadros do plano: ≥ 85% dos pixels lisos dentro
  da paleta e sem degradê; o que falhar volta corrigido (repintar na edição ou gerar de novo com OK).
- Folha de quadros com o rótulo coberto: o personagem tem a mesma cara do plano anterior?
- Custo: o número exato gasto, com o saldo antes e depois.
