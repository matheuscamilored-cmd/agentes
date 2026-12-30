# ZÊUXIS · Receitas de movimento v1.2 (30/12/2026)

Movimento em três camadas (Thomas 15.0, "site vivo"): **entrada** da primeira tela, o que acontece **com a
rolagem**, e a **interação** que a pessoa faz. Toda receita aqui:

- mexe só em `transform`, `opacity`, `clip-path`, `background-size` ou variável CSS (nunca em largura, altura ou
  margem, que fazem a página pular);
- usa a mola da casa (`mola.py --css`) ou uma curva curta, nunca `linear` em coisa que se move;
- **para com "reduzir movimento"** (o bloco do fim vale para todas) e o `provar_template.mjs` confere (P8 e P11);
- funciona sem JavaScript ou tem reserva quando o navegador não tem o recurso.

**Rolou um pouquinho, toca inteiro sozinho (pedidos do Matheus, 30/12/2026):** *"rodar muito para baixo para poder
funcionar fica esquisito"* e *"você rodou um pouquinho para baixo, ele já faz o vídeo inteiro automático... já pum, faz o
efeito"*. A rolagem só dá a partida; quem toca a cena é o relógio. A primeira cena parte no primeiro movimento; as de
baixo, quando aparecem. Só a paralaxe de leve e a barra de leitura acompanham a rolagem.

Base: `--mola-padrao` e `--mola-padrao-dur` (744 ms, sem passar do ponto) de `mola.py --preset padrao`. Para a
versão em `cubic-bezier` (DESIGN.md e Figma): `mola.py --preset padrao --bezier`.

## 1. Entrada da primeira tela, um depois do outro

```css
.entra { animation: entrar .9s var(--mola-padrao) both; }
.entra:nth-child(2) { animation-delay: .08s; } .entra:nth-child(3) { animation-delay: .16s; }
@keyframes entrar { from { opacity: 0; transform: translateY(18px); } to { opacity: 1; transform: none; } }
```
Até 5 itens; depois disso a espera cansa. Usado na rodada 1.

## 2. Revelar por recorte (clip-path)

```css
.recorte { clip-path: inset(0 100% 0 0); transition: clip-path var(--mola-padrao-dur) var(--mola-padrao); }
.recorte.visto { clip-path: inset(0 0 0 0); }
```
Para foto e título grande (padrão do Jezero, refeito). O `.visto` vem da receita 6.

## 3. Linha do tempo presa à rolagem (a cena que acende)

```css
@property --acesa { syntax: "<number>"; inherits: true; initial-value: .15; }
.cena .acende { opacity: var(--acesa, .15); }
@supports (animation-timeline: view()) {
  .cena { animation: acender linear both; animation-timeline: view(); animation-range: entry 10% cover 45%; }
  @keyframes acender { from { --acesa: .15; } to { --acesa: 1; } }
}
```
Reserva em JS para navegador antigo: medir `getBoundingClientRect()` no `scroll` (passivo) e gravar `--acesa`
gravada por cima. Aqui o `linear` é certo: quem dá o ritmo é o dedo. `animation-timeline` é Baseline desde 27/10/2026.
Serve para luz e cor em cima de uma foto; a cena em si é foto (receitas 14 a 16), nunca desenho em SVG (rodada 1,
reprovada). Padrão do Morrow: a noite que vira manhã.

## 4. Paralaxe em camadas

```css
@supports (animation-timeline: view()) {
  .camada-fundo { animation: subir linear both; animation-timeline: view(); }
  @keyframes subir { from { transform: translateY(12%); } to { transform: translateY(-12%); } }
}
```
No máximo 3 camadas e 12% de deslocamento: mais que isso enjoa. Para a sensação de entrar na foto, a receita 16.

## 5. Barra de leitura no topo

```css
.progresso { position: fixed; inset: 0 0 auto; height: 3px; background: var(--destaque);
  transform-origin: 0 50%; transform: scaleX(var(--p, 0)); }
@supports (animation-timeline: scroll()) {
  .progresso { animation: encher linear both; animation-timeline: scroll(root); }
  @keyframes encher { from { transform: scaleX(0); } to { transform: scaleX(1); } }
}
```

## 6. Aparece ao rolar

```css
.js .revela { opacity: 0; transform: translateY(24px);
  transition: opacity .7s ease, transform var(--mola-padrao-dur) var(--mola-padrao); }
.js .revela.visto { opacity: 1; transform: none; }
```
```js
document.documentElement.classList.add('js');            // sem JS, tudo aparece
const io = new IntersectionObserver((itens) => itens.forEach((i) => {
  if (i.isIntersecting) { i.target.classList.add('visto'); io.unobserve(i.target); }
}), { rootMargin: '0px 0px -8% 0px' });
document.querySelectorAll('.revela').forEach((el) => io.observe(el));
```
Lição da rodada 1: com `scroll-behavior: smooth`, robô que rola com `scrollTo` não sai do lugar e a foto da página
sai vazia. O `provar_template.mjs` rola com `behavior: 'instant'` e reprova texto que nunca aparece (P11).

## 7. Sublinhado que corre (também em título de duas linhas)

```css
h1 em { font-style: normal; padding-bottom: .08em;
  background: linear-gradient(var(--acento), var(--acento)) no-repeat 0 100% / 100% .085em;
  animation: sublinhar 1s .9s var(--mola-padrao) both; }
@keyframes sublinhar { from { background-size: 0% .085em; } to { background-size: 100% .085em; } }
```
`::after` com posição absoluta não acompanha a quebra de linha; o fundo acompanha.

## 8. Comparar antes e depois (interação acessível)

Um `<input type="range">` transparente por cima de dois lados; o lado "com" é cortado por
`clip-path: inset(0 calc(100% - var(--corte)) 0 0)`. Funciona com dedo, mouse, teclado e leitor de tela; o JS só
grava `--corte` e o `aria-valuetext`. Cada lado com o texto do seu lado (não no meio, senão os dois se atropelam).
Bom para antes e depois de verdade (obra, limpeza, foto tratada), com duas fotos do mesmo ângulo.

## 9. Número que conta até o valor

```js
const contar = (el) => { const fim = Number(el.dataset.ate); const t0 = performance.now();
  const passo = (t) => { const p = Math.min(1, (t - t0) / 900); el.textContent = Math.round(fim * (1 - (1 - p) ** 3));
    if (p < 1) requestAnimationFrame(passo); }; requestAnimationFrame(passo); };
// com reduzir movimento: el.textContent = el.dataset.ate, sem contar
```
Só número de verdade, com `data-fonte` (T23 do `conferir_template.py`). O valor final já fica escrito no HTML.

## 10. Palavra que gira no título

```css
.gira { display: inline-grid; } .gira > span { grid-area: 1 / 1; opacity: 0; animation: girar 7.5s infinite; }
.gira > span:nth-child(2) { animation-delay: 2.5s; } .gira > span:nth-child(3) { animation-delay: 5s; }
@keyframes girar { 0%, 30% { opacity: 1; transform: none; } 33%, 100% { opacity: 0; transform: translateY(-.3em); } }
```
Três palavras no máximo; o leitor de tela recebe a frase inteira num `.sr-only` e as palavras ficam `aria-hidden`.
Com reduzir movimento, fica só a primeira.

## 11. Botão e cartão com mola

```css
.botao, .cartao { transition: transform var(--mola-padrao-dur) var(--mola-padrao), background-color .2s; }
.botao:hover { transform: translateY(-2px); } .botao:active { transform: scale(.97); }
```

## 12. Personagem que pisca

```css
.olho { transform-box: fill-box; transform-origin: center; animation: piscar 5s infinite; }
@keyframes piscar { 0%, 92%, 100% { transform: scaleY(1); } 95% { transform: scaleY(.1); } }
```
Loop infinito: só com o bloco de reduzir movimento (senão o P8 reprova). Só para desenho que já é da marca, em página
que aceita desenho. Nunca pousado em cima de uma foto: na rodada 6 as corujinhas ficaram "nada a ver".

## 13. Faixa que corre (logos, palavras)

```css
.faixa { display: flex; gap: 48px; width: max-content; animation: correr 30s linear infinite; }
.faixa:hover, .faixa:focus-within { animation-play-state: paused; }
@keyframes correr { to { transform: translateX(-50%); } }   /* conteúdo duplicado, a segunda metade com aria-hidden */
```
Logo de cliente só com autorização (MURDOCK).

## 14. A foto que acende

Duas fotos do mesmo lugar, a apagada e a acesa, pedidas com a frase da seção 8.3 ("exactly the same camera position...
Only this changes"). A acesa fica por cima e entra com `opacity`:
```css
.acende img + img { position: absolute; inset: 0; opacity: 0; transition: opacity 1.6s ease; }
.acende.visto img + img { opacity: 1; }
```
O `.visto` vem da receita 6. Conferir antes: `profundidade.py encaixe apagada.png acesa.png` (até 2 px). Se a foto
escura usa `filter: brightness()`, o texto por cima é medido nos pixels (P5).

## 15. Sequência de fotos que toca sozinha

Um objeto que se monta, abre ou gira: 24 a 50 quadros de um vídeo aprovado, em WebP de até 30 KB, desenhados num
`<canvas>`. Está pronta na `landing_base.html` (`data-quadros` e `data-pasta` no `.palco`): começa quando a cena aparece
(metade da tela no celular, 38% no computador, para o começo não se perder), leva 3,4 s e se arma de novo quando sai por
baixo. Quatro cuidados: carrega só quando a seção chega perto; um quadro a cada 8 primeiro; espera 90% dos quadros (ou 6 s)
para começar; e mistura cada quadro com o próximo, senão 47 fotos em 3,4 s andam aos pulos. O texto passa ao lado e dá a
ordem, sem 01, 02, 03.

## 16. A câmera que anda dentro da foto

A cena mais forte da casa (rodada 7) e ainda é foto: o que está perto cresce mais depressa que o que está longe, pelo mapa
de profundidade. Uma por página.

1. Fotos na mesma conversa do gerador: de longe, a do meio ("exactly halfway") e a de perto; deitada e em pé.
2. `profundidade.py mapa foto.png --modelo model.onnx --saida img/` (4 a 9 KB por foto).
3. Copie `modelos/camera.js` e abra: `const pinta = await Camera.abrir(canvas, [{ foto, prof, centro: [x, y] }])`.
4. Quem dá o ritmo é o relógio, não a roda:
```js
// 0 a 1 em "ida" segundos, volta em "volta"; responde na hora e chega macio. Devolve true enquanto anda.
const passeio = (ida, volta) => { let x = 0, v = 0; return { zera() { x = v = 0; },
  onde: () => { const u = Math.pow(x, .72); return u * u * (3 - 2 * u); }, anda(alvo, dt) {
  const quer = alvo > x ? 1 / ida : alvo < x ? -1 / volta : 0; v += (quer - v) * (1 - Math.exp(-dt / .05));
  x = Math.min(1, Math.max(0, x + v * dt)); if (x === alvo) v = 0; return x !== alvo; } }; };
const desce = passeio(3, 1.6); let foi = false;
// primeira cena, a cada quadro: y = quanto ela já rolou. Seis pixels bastam; voltar ao topo desfaz.
foi = y > 6 || (foi && y > 2);
const anda = desce.anda(foi ? 1 : 0, dt); pinta(cenas(desce.onde())); if (anda) requestAnimationFrame(quadro);
// cena de baixo: parte quando o topo dela passa da altura "onde" da tela e se arma de novo quando sai por baixo
const toca = (p, el, onde, dt) => { const y = el.getBoundingClientRect().top;
  if (y > innerHeight) { p.foi = false; p.zera(); } else if (y < innerHeight * onde) p.foi = true;
  return p.foi ? p.anda(1, dt) : false; };
```
5. Cena presa com `height: 165vh` (160 no celular): menos de uma tela de rolagem. A segunda foto começa no tamanho em que
   a primeira termina, e a pessoa fica no mesmo ponto da tela na troca (acerte `onde` e `perto` olhando uma tira de quadros).
6. Olhe o último quadro parado, em tamanho cheio: `avanca` alto rasga a borda do que está na frente (0,11 no computador e
   0,14 no celular ficaram limpos na rodada 7).
7. Reserva: `<picture>` com as fotos paradas e o mesmo texto, para reduzir movimento, sem WebGL ou foto sem CORS.
8. Luzes que acendem uma por uma: `profundidade.py ordem apagada.png acesa.png --primeiro X,Y` e `foto2` + `ordem` na cena.

O modelo é o Depth Anything V2 **Small** (Apache-2.0). O Base e o Large não podem em trabalho pago.

## O bloco que vale para todas

```css
@media (prefers-reduced-motion: reduce) {
  html { scroll-behavior: auto; }
  *, *::before, *::after { animation: none !important; transition: none !important; }
  .cena { --acesa: 1; }                 /* a cena já aparece acesa */
  .js .revela { opacity: 1; transform: none; }
}
```

## O que não fazer

- Tela de carregamento para "preparar a experiência" (VANTA, Moonlet): o piso da casa é abrir rápido.
- Som que começa sozinho; botão de som começa desligado.
- Cena que segue a rolagem, colada ou deslizando, e cena presa por várias telas (rodada 7, primeira e segunda versões).
- 3D feito em código: só se ele pedir, e com a mesma cena em foto ao lado para comparar.
- Movimento que não diz nada: se tirar e ninguém sentir falta, tira.
- Biblioteca de animação para o que o CSS faz (GSAP, Framer Motion e Lenis só se o Thomas pedir, com o peso medido).
