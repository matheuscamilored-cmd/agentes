# ZÊUXIS · Receitas de movimento v1.0 (30/12/2026)

Movimento em três camadas (Thomas 15.0, "site vivo"): **entrada** da primeira tela, o que acontece **com a
rolagem**, e a **interação** que a pessoa faz. Toda receita aqui:

- mexe só em `transform`, `opacity`, `clip-path`, `background-size` ou variável CSS (nunca em largura, altura ou
  margem, que fazem a página pular);
- usa a mola da casa (`mola.py --css`) ou uma curva curta, nunca `linear` em coisa que se move;
- **para com "reduzir movimento"** (o bloco do fim vale para todas) e o `provar_template.mjs` confere (P8 e P11);
- funciona sem JavaScript ou tem reserva quando o navegador não tem o recurso.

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
(está na `landing_base.html`). Aqui o `linear` é certo: quem dá o ritmo é o dedo. `animation-timeline` é Baseline
desde 27/10/2026. Padrão do Morrow (a noite que vira manhã) e da vitrine da Digital Owl.

## 4. Paralaxe em camadas

```css
@supports (animation-timeline: view()) {
  .camada-fundo { animation: subir linear both; animation-timeline: view(); }
  @keyframes subir { from { transform: translateY(12%); } to { transform: translateY(-12%); } }
}
```
No máximo 3 camadas e 12% de deslocamento: mais que isso enjoa. A sensação de "entrar" do VANTA sem 3D.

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
Está pronto na `landing_base.html`.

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
Loop infinito: só com o bloco de reduzir movimento (senão o P8 reprova). A corujinha da Digital Owl.

## 13. Faixa que corre (logos, palavras)

```css
.faixa { display: flex; gap: 48px; width: max-content; animation: correr 30s linear infinite; }
.faixa:hover, .faixa:focus-within { animation-play-state: paused; }
@keyframes correr { to { transform: translateX(-50%); } }   /* conteúdo duplicado, a segunda metade com aria-hidden */
```
Logo de cliente só com autorização (MURDOCK).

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
- Movimento que não diz nada: se tirar e ninguém sentir falta, tira.
- Biblioteca de animação para o que o CSS faz (GSAP, Framer Motion e Lenis só se o Thomas pedir, com o peso medido).
