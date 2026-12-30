#!/usr/bin/env node
// ZÊUXIS · provar_template.mjs — abre a página no Chromium (Playwright) e mede o que só o navegador mostra.
//
// Uso:
//   node ZEUXIS/scripts/provar_template.mjs pagina.html [--larguras 390,1440] [--saida pasta] [--rede] [--jpg] [--pacotes pasta/node_modules]
//   node ZEUXIS/scripts/provar_template.mjs post.html --post [--saida pasta]     (cada .slide vira um PNG)
//   node ZEUXIS/scripts/provar_template.mjs --testar
//
// A pasta da página é servida em 127.0.0.1 só durante o teste (desde a v1.1): módulo ES e sequência de fotos não abrem por file://.
// --pacotes: o que a página pede a cdn.jsdelivr.net/npm/<pacote>@<versão>/ sai dessa pasta local (npm i three@0.186.0),
// e uma cena com biblioteca é testada sem rede. O Chromium abre com WebGL por software: a imagem é a mesma, a velocidade não.
//
// Por padrão a rede de fora fica BLOQUEADA (só a pasta da página e data:): o modelo tem de abrir sozinho, e nada sai do PC.
// --rede libera (para a página que usa fonte do Google, por exemplo). Pede o Playwright instalado (npm i playwright).
//
// O que mede (P1 a P12), em cada largura (antes, rola a página toda, como quem lê):
//   P1 rolagem de lado (a página é mais larga que a tela)        P6 letra menor que 12 px
//   P2 erro no console ou erro de script                          P7 campo com letra menor que 16 px (no celular)
//   P3 imagem quebrada                                            P8 animação infinita com "reduzir movimento" ligado
//   P4 alvo de toque menor que 44 px (menor que 24 px = FALHA)    P9 pedido de rede bloqueado (o modelo depende de fora)
//   P5 contraste do texto como aparece (cor e fundo calculados;
//      em cima de cena, foto ou vídeo, medido nos pixels, v1.1)   P10 a foto da tela (tela-<largura>.png ou .jpg)
//   P11 texto que não apareceu em nenhum ponto da rolagem, nem parando nele até 6 s (animação que não dispara); frase que aparece
//       no meio de uma cena presa e some depois conta como vista, e o contraste dela se confere no olho
//   P12 a imagem da primeira tela (foto, <canvas>, vídeo ou foto de fundo) ocupa menos de 35% dela (v1.1)
// --post: cada elemento .slide vira slide-N.png em 1080 x 1350 e o peso é conferido (até 2 MB, regra das imagens
// de anúncio do Matheus). Nota = 100 − 15 por FALHA − 4 por AVISO.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import http from 'node:http';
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
  const o = { larguras: [390, 1440], saida: null, rede: false, post: false, jpg: false, pacotes: null, arquivo: null, testar: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--larguras') o.larguras = argv[++i].split(',').map(Number);
    else if (a === '--saida') o.saida = argv[++i];
    else if (a === '--pacotes') o.pacotes = argv[++i];
    else if (a === '--rede') o.rede = true;
    else if (a === '--post') o.post = true;
    else if (a === '--jpg') o.jpg = true;
    else if (a === '--testar') o.testar = true;
    else o.arquivo = a;
  }
  return o;
}

const TIPOS = { '.html': 'text/html', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.json': 'application/json', '.svg': 'image/svg+xml',
  '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.woff2': 'font/woff2', '.mp4': 'video/mp4' };
const tipoDe = (f) => TIPOS[path.extname(f).toLowerCase()] || 'application/octet-stream';
// Só lê dentro da raiz: caminho com .. ou atalho para fora volta null.
function dentro(raiz, rel) {
  try {
    const r = fs.realpathSync(raiz), f = fs.realpathSync(path.join(r, rel));
    return f.startsWith(r + path.sep) && fs.statSync(f).isFile() ? f : null;
  } catch { return null; }
}
async function servirPasta(raiz) {
  const s = http.createServer((q, r) => {
    let f = null;
    try { f = dentro(raiz, decodeURIComponent(new URL(q.url, 'http://x').pathname)); } catch { /* endereço torto */ }
    if (!f) { r.writeHead(404); return r.end(); }
    r.writeHead(200, { 'content-type': tipoDe(f) }); fs.createReadStream(f).pipe(r);
  });
  await new Promise((ok) => s.listen(0, '127.0.0.1', ok));
  return { origem: `http://127.0.0.1:${s.address().port}`, fechar: () => new Promise((ok) => { s.closeAllConnections?.(); s.close(ok); }) };
}
// Rede: a pasta da página, data: e blob: passam; o jsdelivr sai da pasta de pacotes; o resto é bloqueado e anotado.
async function trancar(page, o, origem, bloqueados) {
  await page.route('**/*', (route) => {
    const u = route.request().url();
    if (u.startsWith(origem + '/') || /^(data|blob):/.test(u)) return route.continue();
    const m = o.pacotes && u.match(/^https:\/\/cdn\.jsdelivr\.net\/npm\/((?:@[^/]+\/)?[^@/]+)(?:@[^/]+)?\/([^?#]+)/);
    const f = m && dentro(o.pacotes, `${m[1]}/${m[2]}`);
    if (f) return route.fulfill({ path: f, contentType: tipoDe(f), headers: { 'access-control-allow-origin': '*' } });
    if (o.rede) return route.continue();
    bloqueados?.add(new URL(u).host); return route.abort();
  });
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
  // texto em cima de cena, foto ou vídeo sem fundo sólido no meio: o fundo só existe nos pixels (medirSobreCena)
  const midias = [...document.querySelectorAll('canvas, img, video')].filter(visivel);
  out.sobreCena = 0;
  function sobreCena(el) {
    for (let e = el; e; e = e.parentElement) {
      if (e === document.body || e === doc) break;
      const c = rgb(getComputedStyle(e).backgroundColor);
      if (c && c.a >= 1) return false;
    }
    const r = el.getBoundingClientRect();
    return midias.some((m) => {
      if (m.contains(el)) return false;
      let fixa = false;
      for (let e = m; e; e = e.parentElement) if (getComputedStyle(e).position === 'fixed') fixa = true;
      const q = m.getBoundingClientRect();
      return fixa ? q.width >= innerWidth * 0.5 : (q.left < r.right && r.left < q.right && q.top < r.bottom && r.top < q.bottom);
    });
  }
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
  // P12: a maior imagem da primeira tela (a página está no topo)
  out.motivo = !!document.querySelector('meta[name="zeuxis:imagem"]')?.content.trim();
  out.imagem = 0;
  for (const el of document.querySelectorAll('img, canvas, video, body *')) {
    const midia = /^(IMG|CANVAS|VIDEO)$/.test(el.tagName) && !/\.svg(\?|$)/i.test(el.currentSrc || el.src || '');
    const foto = /url\("?(?!data:image\/svg)/.test(getComputedStyle(el).backgroundImage);
    if ((!midia && !foto) || !visivel(el)) continue;
    const r = el.getBoundingClientRect();
    const w = Math.min(r.right, innerWidth) - Math.max(r.left, 0), h = Math.min(r.bottom, innerHeight) - Math.max(r.top, 0);
    if (w > 0 && h > 0) out.imagem = Math.max(out.imagem, (w * h) / (innerWidth * innerHeight));
  }
  // P11: bloco com texto que segue invisível (opacidade ~0) depois de rolar a página toda
  out.invisiveis = [];
  for (const el of document.querySelectorAll('body *')) {
    if (el.closest('[aria-hidden="true"], script, style, noscript, template, dialog:not([open]), details:not([open]) > :not(summary)')) continue;
    const s = getComputedStyle(el);
    if (Number(s.opacity) > 0.05 || s.display === 'none' || window.__zxVistos?.has(el)) continue;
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
    const cor = rgb(s.color);
    if (cor && sobreCena(el)) { el.setAttribute('data-zx-cena', String(out.sobreCena++)); continue; }
    const fd = fundo(el);
    if (!cor || !fd) continue;
    const c = cor.a < 1 ? mistura(cor, fd) : cor;
    const [a, b] = [lum(c), lum(fd)].sort((x, y) => y - x);
    const razao = (a + 0.05) / (b + 0.05);
    const grande = tam >= 24 || (tam >= 18.66 && Number(s.fontWeight) >= 700);
    if (razao < (grande ? 3 : 4.5)) out.contraste.push(`"${t.textContent.trim().slice(0, 24)}" ${razao.toFixed(2)}:1`);
  }
  return out;
}

// Contraste em cima da cena: leva cada texto ao meio da tela, apaga as letras, fotografa e compara com a cor delas.
// Reprova quando mais de 20% dos pixels atrás do texto ficam abaixo do mínimo.
async function medirSobreCena(page, quantos) {
  const ruins = [];
  for (let i = 0; i < Math.min(quantos, 60); i++) {
    const alvo = page.locator(`[data-zx-cena="${i}"]`);
    await alvo.evaluate((el) => el.scrollIntoView({ block: 'center', behavior: 'instant' }));
    await page.waitForTimeout(900);
    const d = await alvo.evaluate((el) => {
      const r = document.createRange(); r.selectNodeContents(el);
      const q = r.getBoundingClientRect(), s = getComputedStyle(el), tam = parseFloat(s.fontSize);
      const x = Math.max(0, q.left), y = Math.max(0, q.top);
      const d = { x, y, width: Math.min(innerWidth, q.right) - x, height: Math.min(innerHeight, q.bottom) - y, cor: s.color,
        texto: el.textContent.trim().replace(/\s+/g, ' ').slice(0, 24), minimo: tam >= 24 || (tam >= 18.66 && Number(s.fontWeight) >= 700) ? 3 : 4.5 };
      const e = document.createElement('style'); e.id = 'zx-sem-letra';
      e.textContent = '*{color:transparent !important;text-shadow:none !important;transition:none !important}'; document.head.append(e);
      return d;
    });
    if (d.width >= 2 && d.height >= 2) {
      const png = (await page.screenshot({ clip: { x: d.x, y: d.y, width: d.width, height: d.height } })).toString('base64');
      const parte = await page.evaluate(async ({ png, cor, minimo }) => {
        const bits = Uint8Array.from(atob(png), (c) => c.charCodeAt(0));
        const im = await createImageBitmap(new Blob([bits], { type: 'image/png' }));
        const g = new OffscreenCanvas(im.width, im.height).getContext('2d'); g.drawImage(im, 0, 0);
        const p = g.getImageData(0, 0, im.width, im.height).data;
        const f = (c) => { c /= 255; return c <= 0.04045 ? c / 12.92 : ((c + 0.055) / 1.055) ** 2.4; };
        const lum = (r, g2, b) => 0.2126 * f(r) + 0.7152 * f(g2) + 0.0722 * f(b);
        const [r, g3, b, a = 1] = cor.match(/[\d.]+/g).map(Number);
        let baixo = 0, n = 0;
        for (let k = 0; k < p.length; k += 4 * 7) {
          const L = lum(p[k], p[k + 1], p[k + 2]), T = lum(...[r, g3, b].map((v, j) => v * a + p[k + j] * (1 - a)));
          n++; if ((Math.max(L, T) + 0.05) / (Math.min(L, T) + 0.05) < minimo) baixo++;
        }
        return baixo / n;
      }, { png, cor: d.cor, minimo: d.minimo });
      if (parte > 0.2) ruins.push(`"${d.texto}" (${Math.round(parte * 100)}% do fundo abaixo de ${d.minimo}:1)`);
    }
    await page.evaluate(() => document.getElementById('zx-sem-letra')?.remove());
  }
  await page.evaluate(() => window.scrollTo({ top: 0, behavior: 'instant' }));
  return ruins;
}

export async function provar(arquivo, o) {
  const falhas = [], avisos = [], telas = [], slides = [];
  const pasta = path.dirname(path.resolve(arquivo));
  const servidor = await servirPasta(pasta);
  const url = `${servidor.origem}/${encodeURIComponent(path.basename(arquivo))}`;
  let browser;
  try {
    browser = await chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
    for (const largura of (o.post ? [1080] : o.larguras)) {
      const ctx = await browser.newContext({ viewport: { width: largura, height: o.post ? 1350 : 900 }, deviceScaleFactor: 1 });
      const page = await ctx.newPage();
      const erros = [], bloqueados = new Set();
      page.on('console', (m) => { if (m.type() === 'error' && !/net::ERR_FAILED|Failed to load resource/.test(m.text())) erros.push(m.text().slice(0, 100)); });
      page.on('pageerror', (e) => erros.push(String(e.message || e).slice(0, 100)));
      await trancar(page, o, servidor.origem, bloqueados);
      await page.goto(url, { waitUntil: 'load' });
      await page.waitForTimeout(600);
      // rola até o fim e volta, para quem aparece ao rolar aparecer
      // behavior 'instant': com scroll-behavior:smooth no CSS, cada scrollTo começa uma animação e a página quase não sai do lugar
      await page.evaluate(async () => {
        const ir = (y) => window.scrollTo({ top: y, left: 0, behavior: 'instant' });
        const vistos = window.__zxVistos = new WeakSet();   // P11: quem ficou legível em algum ponto da rolagem
        const olhar = () => { for (const el of document.querySelectorAll('body *')) { if (vistos.has(el) || Number(getComputedStyle(el).opacity) < 0.6) continue; const r = el.getBoundingClientRect(); if (r.bottom > 0 && r.top < innerHeight) vistos.add(el); } };
        for (let y = 0; y < document.documentElement.scrollHeight; y += Math.min(500, innerHeight * 0.5)) { ir(y); await new Promise((r) => setTimeout(r, 90)); olhar(); }
        ir(document.documentElement.scrollHeight); await new Promise((r) => setTimeout(r, 200));
        // cena que toca no próprio tempo: quem ainda não apareceu ganha uma segunda passada, parando onde ele está (até 6 s por parada, 24 s ao todo)
        const some = [...document.querySelectorAll('body *')].filter((el) => !vistos.has(el) && Number(getComputedStyle(el).opacity) <= 0.05 && el.textContent.trim() && !el.closest('[aria-hidden="true"], script, style, noscript, template, dialog:not([open]), details:not([open]) > :not(summary)'));
        const fim = Date.now() + 24000, falta = () => some.some((el) => { if (vistos.has(el)) return false; const r = el.getBoundingClientRect(); return r.width > 3 && r.bottom > 0 && r.top < innerHeight; });
        for (let y = innerHeight * 0.25; some.length && y < document.documentElement.scrollHeight && Date.now() < fim; y += innerHeight * 0.5) {
          ir(y); const ate = Date.now() + 6000;
          do { await new Promise((r) => setTimeout(r, 120)); olhar(); } while (falta() && Date.now() < Math.min(ate, fim));
        }
        ir(0);
      });
      await page.waitForTimeout(1200);
      const m = await page.evaluate(medirNaPagina, largura);
      const tag = `${largura}px`;
      const naCena = m.sobreCena ? await medirSobreCena(page, m.sobreCena) : [];
      if (naCena.length) falhas.push(`[P5] ${tag}: ${naCena.length} texto(s) pouco legível(is) em cima da cena: ${naCena.slice(0, 4).join('; ')}`);
      if (m.rolagem > 1) falhas.push(`[P1] ${tag}: rolagem de lado de ${m.rolagem} px`);
      if (m.invisiveis.length) falhas.push(`[P11] ${tag}: ${m.invisiveis.length} bloco(s) com texto seguem invisíveis depois de rolar a página toda (animação de entrada que não dispara): "${m.invisiveis.slice(0, 3).join('"; "')}"`);
      erros.forEach((e) => falhas.push(`[P2] ${tag}: erro no console: ${e}`));
      if (m.quebradas.length) falhas.push(`[P3] ${tag}: imagem quebrada: ${m.quebradas.slice(0, 3).join(', ')}`);
      if (m.alvosMuitoPequenos.length) falhas.push(`[P4] ${tag}: alvo de toque menor que 24 px: ${m.alvosMuitoPequenos.slice(0, 4).join('; ')}`);
      if (m.alvos.length) avisos.push(`[P4] ${tag}: ${m.alvos.length} alvo(s) menor(es) que 44 px: ${m.alvos.slice(0, 4).join('; ')}`);
      if (m.contraste.length) falhas.push(`[P5] ${tag}: ${m.contraste.length} texto(s) com pouco contraste: ${m.contraste.slice(0, 4).join('; ')}`);
      if (m.miudas.length) avisos.push(`[P6] ${tag}: letra menor que 12 px: ${m.miudas.slice(0, 3).join('; ')}`);
      if (m.campos.length) avisos.push(`[P7] ${tag}: campo com letra menor que 16 px: ${m.campos.slice(0, 3).join('; ')}`);
      if (!o.post && !m.motivo && m.imagem < 0.35) avisos.push(`[P12] ${tag}: a imagem ocupa ${Math.round(m.imagem * 100)}% da primeira tela (menos de 35%): deixe a foto da cena maior ou escreva o motivo em <meta name="zeuxis:imagem">`);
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
      await trancar(p2, o, servidor.origem, null);
      await p2.goto(url, { waitUntil: 'load' });
      await p2.waitForTimeout(400);
      const infinitas = await p2.evaluate(() => document.getAnimations()
        .filter((a) => a.playState === 'running' && a.effect && a.effect.getTiming().iterations === Infinity)
        .map((a) => (a.animationName || (a.effect.target && a.effect.target.className) || 'animação').toString().slice(0, 30)));
      if (infinitas.length) falhas.push(`[P8] ${tag}: com "reduzir movimento" ligado, ${infinitas.length} animação(ões) seguem em loop: ${infinitas.slice(0, 3).join(', ')}`);
      await ctx2.close();
    }
  } finally {
    await browser?.close();
    await servidor.fechar();
  }
  const nota = Math.max(0, 100 - 15 * falhas.length - 4 * avisos.length);
  return { nota, falhas, avisos, telas, slides };
}

async function testar() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'zeuxis-provar-'));
  const base = (corpo, css = '') => `<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>t</title><meta name="zeuxis:imagem" content="teste sem imagem"><style>body{margin:0;font:18px system-ui;background:#fff;color:#111} ${css}</style></head><body>${corpo}</body></html>`;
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
    ['frase que só aparece no meio da rolagem passa', base('<div style="height:4000px"><p class="fr" style="position:sticky;top:40px;opacity:0">no meio</p></div><script>addEventListener("scroll",()=>{const f=scrollY/(document.documentElement.scrollHeight-innerHeight);document.querySelector(".fr").style.opacity=f>.3&&f<.7?1:0})</script>'), (r) => !r.falhas.some((x) => x.startsWith('[P11]'))],
    ['cena que toca sozinha depois da rolagem passa', base('<div style="height:2000px"><p class="fr" style="position:sticky;top:40px;opacity:0">chegou</p></div><script>let t;addEventListener("scroll",()=>{if(scrollY>60&&!t)t=setTimeout(()=>{document.querySelector(".fr").style.opacity=1},1800);if(scrollY<20){clearTimeout(t);t=0;document.querySelector(".fr").style.opacity=0}})</script>'), (r) => !r.falhas.some((x) => x.startsWith('[P11]'))],
    ['texto que nunca aparece reprova', base('<p style="opacity:0">sumido</p>'), (r) => r.falhas.some((x) => x.startsWith('[P11]'))],
    ['arquivo de fora é bloqueado e avisado', base('<script src="https://cdn.exemplo.com/a.js"></script>'), (r) => r.avisos.some((x) => x.startsWith('[P9]'))],
    ['texto claro em cima de cena clara reprova', base('<canvas id="c" style="position:fixed;inset:0;width:100%;height:100%;z-index:-1"></canvas><h1 style="color:#fff">Sumiu</h1><script>const g=document.getElementById("c").getContext("2d");g.fillStyle="#e8e0d8";g.fillRect(0,0,999,999)</script>'), (r) => r.falhas.some((x) => x.startsWith('[P5]') && x.includes('em cima da cena'))],
    ['texto claro em cima de cena escura passa', base('<canvas id="c" style="position:fixed;inset:0;width:100%;height:100%;z-index:-1"></canvas><h1 style="color:#fff">Aparece</h1><script>const g=document.getElementById("c").getContext("2d");g.fillStyle="#0a0f2c";g.fillRect(0,0,999,999)</script>'), (r) => !r.falhas.length],
    ['primeira tela sem imagem avisa', base('<h1>Só texto</h1>').replace(/<meta name="zeuxis:imagem"[^>]*>/, ''), (r) => r.avisos.some((x) => x.startsWith('[P12]'))],
    ['cena em tela cheia passa no P12', base('<canvas style="position:fixed;inset:0;width:100%;height:100%;z-index:-1"></canvas><h1>Com cena</h1>').replace(/<meta name="zeuxis:imagem"[^>]*>/, ''), (r) => !r.avisos.length && !r.falhas.length],
    ['módulo ES da mesma pasta abre', base('<p id="p">antes</p><script type="module">import { ok } from "./mod.js"; if (!ok) throw new Error("x")</script>'), (r) => !r.falhas.length && !r.avisos.length],
    ['arquivo fora da pasta não é servido', base('<img src="/..%2f..%2fetc/passwd" alt="x">'), (r) => r.falhas.some((x) => x.startsWith('[P3]'))],
    ['pacote do jsdelivr sai da pasta local', base('<script type="module">import { ok } from "https://cdn.jsdelivr.net/npm/pacote@1.0.0/index.js"; if (!ok) throw new Error("x")</script>'), (r) => !r.falhas.length && !r.avisos.length],
  ];
  fs.writeFileSync(path.join(dir, 'mod.js'), 'export const ok = true;');
  fs.mkdirSync(path.join(dir, 'node_modules', 'pacote'), { recursive: true });
  fs.writeFileSync(path.join(dir, 'node_modules', 'pacote', 'index.js'), 'export const ok = true;');
  let ok = 0;
  for (const [nome, html, conferir] of casos) {
    const f = path.join(dir, nome.replace(/\W+/g, '-') + '.html');
    fs.writeFileSync(f, html);
    const r = await provar(f, { larguras: [390], rede: false, post: false, saida: null, pacotes: path.join(dir, 'node_modules') });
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
  if (!o.arquivo) { console.error('Uso: node provar_template.mjs pagina.html [--larguras 390,1440] [--saida pasta] [--post] [--rede] [--jpg] [--pacotes pasta]'); process.exit(2); }
  const r = await provar(o.arquivo, o);
  console.log(`${path.basename(o.arquivo)}: nota ${r.nota}/100, ${r.falhas.length} falha(s), ${r.avisos.length} aviso(s)`);
  r.falhas.forEach((x) => console.log('FALHA ' + x));
  r.avisos.forEach((x) => console.log('aviso ' + x));
  r.telas.forEach((t) => console.log('tela: ' + t));
  r.slides.forEach((s) => console.log(`slide: ${s.arquivo} (${(s.bytes / 1024).toFixed(0)} KB)`));
  process.exit(r.falhas.length ? 1 : 0);
}

if (import.meta.url === pathToFileURL(process.argv[1]).href) main();
