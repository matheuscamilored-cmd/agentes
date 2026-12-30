#!/usr/bin/env node
// ZÊUXIS · provar_template.mjs — abre a página no Chromium (Playwright) e mede o que só o navegador mostra.
//
// Uso:
//   node ZEUXIS/scripts/provar_template.mjs pagina.html [--larguras 390,1440] [--saida pasta] [--rede] [--jpg]
//   node ZEUXIS/scripts/provar_template.mjs post.html --post [--saida pasta]     (cada .slide vira um PNG)
//   node ZEUXIS/scripts/provar_template.mjs --testar
//
// Por padrão a rede de fora fica BLOQUEADA (só file: e data:): o modelo tem de abrir sozinho, e nada sai do PC.
// --rede libera (para a página que usa fonte do Google, por exemplo). Pede o Playwright instalado (npm i playwright).
//
// O que mede (P1 a P11), em cada largura (antes, rola a página toda, como quem lê):
//   P1 rolagem de lado (a página é mais larga que a tela)        P6 letra menor que 12 px
//   P2 erro no console ou erro de script                          P7 campo com letra menor que 16 px (no celular)
//   P3 imagem quebrada                                            P8 animação infinita com "reduzir movimento" ligado
//   P4 alvo de toque menor que 44 px (menor que 24 px = FALHA)    P9 pedido de rede bloqueado (o modelo depende de fora)
//   P5 contraste do texto como aparece (cor e fundo calculados)   P10 a foto da tela (tela-<largura>.png ou .jpg)
//   P11 texto que segue invisível depois de rolar tudo (animação de entrada que não dispara)
// --post: cada elemento .slide vira slide-N.png em 1080 x 1350 e o peso é conferido (até 2 MB, regra das imagens
// de anúncio do Matheus). Nota = 100 − 15 por FALHA − 4 por AVISO.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';
import { pathToFileURL } from 'node:url';

const require = createRequire(import.meta.url);
let chromium;
try { ({ chromium } = require('playwright')); } catch (e) {
  console.error('FALHA: Playwright não achado. Instale com: npm i playwright  (e npx playwright install chromium)');
  process.exit(2);
}

function args(argv) {
  const o = { larguras: [390, 1440], saida: null, rede: false, post: false, jpg: false, arquivo: null, testar: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--larguras') o.larguras = argv[++i].split(',').map(Number);
    else if (a === '--saida') o.saida = argv[++i];
    else if (a === '--rede') o.rede = true;
    else if (a === '--post') o.post = true;
    else if (a === '--jpg') o.jpg = true;
    else if (a === '--testar') o.testar = true;
    else o.arquivo = a;
  }
  return o;
}

// Roda dentro da página: devolve os achados de P1, P3, P4, P5, P6 e P7.
function medirNaPagina(largura) {
  const out = { rolagem: 0, quebradas: [], alvos: [], alvosMuitoPequenos: [], contraste: [], miudas: [], campos: [] };
  const doc = document.documentElement;
  out.rolagem = Math.max(doc.scrollWidth, document.body ? document.body.scrollWidth : 0) - window.innerWidth;
  for (const img of document.images) {
    if (img.complete && img.naturalWidth === 0 && img.getAttribute('src')) out.quebradas.push(img.getAttribute('src').slice(0, 60));
  }
  const visivel = (el) => {
    const r = el.getBoundingClientRect();
    const s = getComputedStyle(el);
    return r.width > 0 && r.height > 0 && s.visibility !== 'hidden' && s.display !== 'none' && Number(s.opacity) > 0.05;
  };
  const nome = (el) => (el.getAttribute('aria-label') || el.textContent || el.getAttribute('name') || el.tagName).trim().replace(/\s+/g, ' ').slice(0, 30);
  if (largura < 700) {
    for (const el of document.querySelectorAll('a[href], button, input:not([type=hidden]), select, textarea, [role=button], summary')) {
      if (!visivel(el)) continue;
      // escondido só para a vista (.sr-only: 1 px, posição absoluta); o "Pular para o conteúdo" aparece no foco
      const rr = el.getBoundingClientRect();
      if (rr.width <= 2 && rr.height <= 2 && getComputedStyle(el).position === 'absolute') continue;
      // link dentro de um parágrafo é texto, não alvo isolado (WCAG 2.5.8, exceção "em linha")
      if (el.tagName === 'A' && getComputedStyle(el).display === 'inline' && el.closest('p, li')) continue;
      const r = el.getBoundingClientRect();
      if (r.width < 24 || r.height < 24) out.alvosMuitoPequenos.push(`${nome(el)} (${Math.round(r.width)}x${Math.round(r.height)})`);
      else if (r.width < 44 || r.height < 44) out.alvos.push(`${nome(el)} (${Math.round(r.width)}x${Math.round(r.height)})`);
    }
    for (const el of document.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]), select, textarea')) {
      if (visivel(el) && parseFloat(getComputedStyle(el).fontSize) < 16) out.campos.push(`${nome(el)} (${getComputedStyle(el).fontSize})`);
    }
  }
  const rgb = (c) => { const m = c.match(/rgba?\(([^)]+)\)/); if (!m) return null; const p = m[1].split(/[ ,/]+/).filter(Boolean).map(Number); return { r: p[0], g: p[1], b: p[2], a: p.length > 3 ? p[3] : 1 }; };
  const lum = ({ r, g, b }) => { const f = (c) => { c /= 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; }; return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b); };
  const mistura = (cima, baixo) => ({ r: cima.r * cima.a + baixo.r * (1 - cima.a), g: cima.g * cima.a + baixo.g * (1 - cima.a), b: cima.b * cima.a + baixo.b * (1 - cima.a), a: 1 });
  function fundo(el) {
    const camadas = [];
    for (let e = el; e; e = e.parentElement) {
      const s = getComputedStyle(e);
      if (s.backgroundImage && s.backgroundImage !== 'none') return null;   // foto ou degradê: não dá para calcular
      const c = rgb(s.backgroundColor);
      if (c && c.a > 0) { camadas.push(c); if (c.a >= 1) break; }
    }
    let base = { r: 255, g: 255, b: 255, a: 1 };
    for (let i = camadas.length - 1; i >= 0; i--) base = mistura(camadas[i], base);
    return base;
  }
  // P11: bloco com texto que segue invisível (opacidade ~0) depois de rolar a página toda
  out.invisiveis = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('[aria-hidden="true"], script, style, noscript, template, dialog:not([open]), details:not([open]) > :not(summary)')) continue;
    const s = getComputedStyle(el);
    if (Number(s.opacity) > 0.05 || s.display === 'none') continue;
    const r = el.getBoundingClientRect();
    if (r.width < 4 || r.height < 4 || !el.textContent.trim()) continue;
    if (el.parentElement && Number(getComputedStyle(el.parentElement).opacity) <= 0.05) continue;   // conta só o de cima
    out.invisiveis.push(el.textContent.trim().replace(/\s+/g, ' ').slice(0, 28));
  }
  const vistos = new Set();
  const andar = document.createTreeWalker(document.body || doc, NodeFilter.SHOW_TEXT);
  while (andar.nextNode()) {
    const t = andar.currentNode;
    if (!t.textContent.trim()) continue;
    const el = t.parentElement;
    if (!el || vistos.has(el) || !visivel(el) || el.closest('[aria-hidden="true"], script, style, noscript')) continue;
    vistos.add(el);
    const s = getComputedStyle(el);
    const tam = parseFloat(s.fontSize);
    if (tam < 12) out.miudas.push(`"${t.textContent.trim().slice(0, 24)}" (${s.fontSize})`);
    const cor = rgb(s.color); const fd = fundo(el);
    if (!cor || !fd) continue;
    const c = cor.a < 1 ? mistura(cor, fd) : cor;
    const [a, b] = [lum(c), lum(fd)].sort((x, y) => y - x);
    const razao = (a + 0.05) / (b + 0.05);
    const grande = tam >= 24 || (tam >= 18.66 && Number(s.fontWeight) >= 700);
    if (razao < (grande ? 3 : 4.5)) out.contraste.push(`"${t.textContent.trim().slice(0, 24)}" ${razao.toFixed(2)}:1`);
  }
  return out;
}

export async function provar(arquivo, o) {
  const falhas = [], avisos = [], telas = [], slides = [];
  const url = pathToFileURL(path.resolve(arquivo)).href;
  const browser = await chromium.launch();
  try {
    for (const largura of (o.post ? [1080] : o.larguras)) {
      const ctx = await browser.newContext({ viewport: { width: largura, height: o.post ? 1350 : 900 }, deviceScaleFactor: 1 });
      const page = await ctx.newPage();
      const erros = [], bloqueados = new Set();
      page.on('console', (m) => { if (m.type() === 'error' && !/net::ERR_FAILED|Failed to load resource/.test(m.text())) erros.push(m.text().slice(0, 100)); });
      page.on('pageerror', (e) => erros.push(String(e.message || e).slice(0, 100)));
      if (!o.rede) {
        await page.route('**/*', (route) => {
          const u = route.request().url();
          if (u.startsWith('file:') || u.startsWith('data:') || u.startsWith('blob:')) return route.continue();
          bloqueados.add(new URL(u).host); return route.abort();
        });
      }
      await page.goto(url, { waitUntil: 'load' });
      await page.waitForTimeout(600);
      // rola até o fim e volta, para quem aparece ao rolar aparecer
      // behavior 'instant': com scroll-behavior:smooth no CSS, cada scrollTo começa uma animação e a página quase não sai do lugar
      await page.evaluate(async () => {
        const ir = (y) => window.scrollTo({ top: y, left: 0, behavior: 'instant' });
        for (let y = 0; y < document.documentElement.scrollHeight; y += 500) { ir(y); await new Promise((r) => setTimeout(r, 90)); }
        ir(document.documentElement.scrollHeight); await new Promise((r) => setTimeout(r, 200)); ir(0);
      });
      await page.waitForTimeout(1200);
      const m = await page.evaluate(medirNaPagina, largura);
      const tag = `${largura}px`;
      if (m.rolagem > 1) falhas.push(`[P1] ${tag}: rolagem de lado de ${m.rolagem} px`);
      if (m.invisiveis.length) falhas.push(`[P11] ${tag}: ${m.invisiveis.length} bloco(s) com texto seguem invisíveis depois de rolar a página toda (animação de entrada que não dispara): "${m.invisiveis.slice(0, 3).join('"; "')}"`);
      erros.forEach((e) => falhas.push(`[P2] ${tag}: erro no console: ${e}`));
      if (m.quebradas.length) falhas.push(`[P3] ${tag}: imagem quebrada: ${m.quebradas.slice(0, 3).join(', ')}`);
      if (m.alvosMuitoPequenos.length) falhas.push(`[P4] ${tag}: alvo de toque menor que 24 px: ${m.alvosMuitoPequenos.slice(0, 4).join('; ')}`);
      if (m.alvos.length) avisos.push(`[P4] ${tag}: ${m.alvos.length} alvo(s) menor(es) que 44 px: ${m.alvos.slice(0, 4).join('; ')}`);
      if (m.contraste.length) falhas.push(`[P5] ${tag}: ${m.contraste.length} texto(s) com pouco contraste: ${m.contraste.slice(0, 4).join('; ')}`);
      if (m.miudas.length) avisos.push(`[P6] ${tag}: letra menor que 12 px: ${m.miudas.slice(0, 3).join('; ')}`);
      if (m.campos.length) avisos.push(`[P7] ${tag}: campo com letra menor que 16 px: ${m.campos.slice(0, 3).join('; ')}`);
      if (bloqueados.size) avisos.push(`[P9] ${tag}: pedidos de fora bloqueados (o modelo depende deles?): ${[...bloqueados].slice(0, 5).join(', ')}`);
      if (o.saida) {
        fs.mkdirSync(o.saida, { recursive: true });
        if (o.post) {
          const els = await page.$$('.slide');
          if (!els.length) falhas.push('[P10] nenhum elemento .slide para exportar');
          for (let i = 0; i < els.length; i++) {
            const f = path.join(o.saida, `slide-${i + 1}.png`);
            await els[i].screenshot({ path: f });
            const bytes = fs.statSync(f).size;
            slides.push({ arquivo: f, bytes });
            if (bytes > 2 * 1024 * 1024) falhas.push(`[P10] slide ${i + 1} tem ${(bytes / 1048576).toFixed(2)} MB (máximo 2 MB)`);
          }
        } else {
          const f = path.join(o.saida, `tela-${largura}.${o.jpg ? 'jpg' : 'png'}`);
          await page.screenshot({ path: f, fullPage: true, ...(o.jpg ? { type: 'jpeg', quality: 72 } : {}) });
          telas.push(f);
        }
      }
      await ctx.close();
      // P8: com "reduzir movimento" ligado, nada pode ficar em loop infinito
      const ctx2 = await browser.newContext({ viewport: { width: largura, height: 900 }, reducedMotion: 'reduce' });
      const p2 = await ctx2.newPage();
      if (!o.rede) await p2.route('**/*', (r) => (/^(file|data|blob):/.test(r.request().url()) ? r.continue() : r.abort()));
      await p2.goto(url, { waitUntil: 'load' });
      await p2.waitForTimeout(400);
      const infinitas = await p2.evaluate(() => document.getAnimations()
        .filter((a) => a.playState === 'running' && a.effect && a.effect.getTiming().iterations === Infinity)
        .map((a) => (a.animationName || (a.effect.target && a.effect.target.className) || 'animação').toString().slice(0, 30)));
      if (infinitas.length) falhas.push(`[P8] ${tag}: com "reduzir movimento" ligado, ${infinitas.length} animação(ões) seguem em loop: ${infinitas.slice(0, 3).join(', ')}`);
      await ctx2.close();
    }
  } finally {
    await browser.close();
  }
  const nota = Math.max(0, 100 - 15 * falhas.length - 4 * avisos.length);
  return { nota, falhas, avisos, telas, slides };
}

async function testar() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'zeuxis-provar-'));
  const base = (corpo, css = '') => `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>t</title><style>body{margin:0;font:18px system-ui;background:#fff;color:#111} ${css}</style></head><body>${corpo}</body></html>`;
  const casos = [
    ['página boa passa limpa', base('<main><h1>Olá</h1><p>Texto legível.</p><a href="#x" style="display:inline-block;padding:14px 20px">Chamar no WhatsApp</a></main>'), (r) => !r.falhas.length && !r.avisos.length],
    ['rolagem de lado reprova', base('<div style="width:2000px">largo</div>'), (r) => r.falhas.some((x) => x.startsWith('[P1]'))],
    ['erro de script reprova', base('<script>naoExiste()</script>'), (r) => r.falhas.some((x) => x.startsWith('[P2]'))],
    ['imagem quebrada reprova', base('<img src="nao-existe.png" alt="x">'), (r) => r.falhas.some((x) => x.startsWith('[P3]'))],
    ['botão minúsculo reprova', base('<button style="width:16px;height:16px;padding:0">x</button>'), (r) => r.falhas.some((x) => x.startsWith('[P4]'))],
    ['botão de 36 px avisa', base('<button style="width:120px;height:36px">Enviar</button>'), (r) => r.avisos.some((x) => x.startsWith('[P4]'))],
    ['texto cinza-claro reprova', base('<p style="color:#bbb">pouco contraste</p>'), (r) => r.falhas.some((x) => x.startsWith('[P5]'))],
    ['letra de 10 px avisa', base('<p style="font-size:10px">miúda</p>'), (r) => r.avisos.some((x) => x.startsWith('[P6]'))],
    ['campo de 14 px avisa', base('<label>Nome <input style="font-size:14px;height:48px"></label>'), (r) => r.avisos.some((x) => x.startsWith('[P7]'))],
    ['loop sem reduced-motion reprova', base('<div class="gira">o</div>', '@keyframes g{to{transform:rotate(1turn)}} .gira{animation:g 1s infinite}'), (r) => r.falhas.some((x) => x.startsWith('[P8]'))],
    ['loop com reduced-motion passa', base('<div class="gira">o</div>', '@keyframes g{to{transform:rotate(1turn)}} .gira{animation:g 1s infinite} @media (prefers-reduced-motion: reduce){.gira{animation:none}}'), (r) => !r.falhas.length],
    ['entrada ao rolar com scroll suave aparece', base('<div style="height:2400px"></div><p class="rv">aparece</p><script>const io=new IntersectionObserver(e=>e.forEach(i=>i.isIntersecting&&i.target.classList.add("v")));document.querySelectorAll(".rv").forEach(x=>io.observe(x))</script>', 'html{scroll-behavior:smooth} .rv{opacity:0;transition:opacity .3s} .rv.v{opacity:1}'), (r) => !r.falhas.length],
    ['texto que nunca aparece reprova', base('<p style="opacity:0">sumido</p>'), (r) => r.falhas.some((x) => x.startsWith('[P11]'))],
    ['arquivo de fora é bloqueado e avisado', base('<script src="https://cdn.exemplo.com/a.js"></script>'), (r) => r.avisos.some((x) => x.startsWith('[P9]'))],
  ];
  let ok = 0;
  for (const [nome, html, conferir] of casos) {
    const f = path.join(dir, nome.replace(/\W+/g, '-') + '.html');
    fs.writeFileSync(f, html);
    const r = await provar(f, { larguras: [390], rede: false, post: false, saida: null });
    const passou = conferir(r);
    if (passou) ok++;
    console.log((passou ? 'ok    ' : 'FALHA ') + nome + (passou ? '' : '  -> ' + JSON.stringify([...r.falhas, ...r.avisos])));
  }
  // post: dois slides viram dois PNG de até 2 MB
  const post = `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><style>body{margin:0}.slide{width:1080px;height:1350px;background:#123;color:#fff;font:64px system-ui}</style></head><body><section class="slide">🛍️ Um</section><section class="slide">👉 Dois</section></body></html>`;
  const fp = path.join(dir, 'post.html'); fs.writeFileSync(fp, post);
  const rp = await provar(fp, { post: true, saida: path.join(dir, 'slides'), rede: false });
  const passou = rp.slides.length === 2 && rp.slides.every((s) => s.bytes > 0 && s.bytes < 2097152);
  if (passou) ok++;
  console.log((passou ? 'ok    ' : 'FALHA ') + 'post vira 2 PNG de até 2 MB');
  const total = casos.length + 1;
  console.log(`${ok} de ${total} testes passaram`);
  fs.rmSync(dir, { recursive: true, force: true });
  return ok === total ? 0 : 1;
}

async function main() {
  const o = args(process.argv.slice(2));
  if (o.testar) process.exit(await testar());
  if (!o.arquivo) { console.error('Uso: node provar_template.mjs pagina.html [--larguras 390,1440] [--saida pasta] [--post] [--rede] [--jpg]'); process.exit(2); }
  const r = await provar(o.arquivo, o);
  console.log(`${path.basename(o.arquivo)}: nota ${r.nota}/100, ${r.falhas.length} falha(s), ${r.avisos.length} aviso(s)`);
  r.falhas.forEach((x) => console.log('FALHA ' + x));
  r.avisos.forEach((x) => console.log('aviso ' + x));
  r.telas.forEach((t) => console.log('tela: ' + t));
  r.slides.forEach((s) => console.log(`slide: ${s.arquivo} (${(s.bytes / 1024).toFixed(0)} KB)`));
  process.exit(r.falhas.length ? 1 : 0);
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main();
