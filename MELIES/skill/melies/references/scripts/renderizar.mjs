#!/usr/bin/env node
// MÉLIÈS · renderizar.mjs — vídeo por código: composição (JSON ou HTML) → quadros conferidos → MP4.
//
//   node MELIES/scripts/renderizar.mjs conferir   <composicao.json|.html>
//   node MELIES/scripts/renderizar.mjs quadro     <composicao> <segundo> [--saida arquivo.png]
//   node MELIES/scripts/renderizar.mjs folha      <composicao> [--n 12] [--saida folha.png]
//   node MELIES/scripts/renderizar.mjs renderizar <composicao> [--saida video.mp4] [--audio arquivo] [--crf 18] [--forcar]
//   node MELIES/scripts/renderizar.mjs --testar
//
// Regras que o código garante (o prompt também manda, mas a barreira é aqui):
// - Cada quadro é desenhado pelo tempo t, nunca pelo relógio: a mesma composição dá o mesmo vídeo.
// - A composição não acessa a rede: só o servidor local da própria pasta responde; o resto é cortado e registrado.
// - Arquivo de fora da pasta da composição (caminho absoluto, "..", http) é recusado.
// - Antes de renderizar, o "conferir" roda; o que BLOQUEIA para o render (só passa com --forcar, e o relatório diz).
// Precisa de Node, Playwright (Chromium) e ffmpeg/ffprobe. Nada é instalado por este script.

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import http from 'node:http';
import crypto from 'node:crypto';
import { spawn, spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const VERSAO = 'MÉLIÈS renderizar.mjs 1.0 (23/11/2026)';
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const FORMATOS = { '9:16': [1080, 1920], '1:1': [1080, 1080], '4:5': [1080, 1350], '16:9': [1920, 1080] };
const FPS_OK = [24, 25, 30, 50, 60];
const LIMITE_ANUNCIO = 15;      // regra do Matheus: vídeo de anúncio até 15 segundos
const CPS_MAX = 17;             // ÍRIS: leitura confortável na tela, perto de 17 caracteres por segundo
const PISCAR_MAX = 3;           // nada piscando mais de 3 vezes por segundo (risco de crise fotossensível)
const ZONA_916 = { topo: 0.14, base: 0.35, lados: 0.06 }; // ÍRIS: o que os botões e a legenda do Reels/TikTok cobrem

function carregarPlaywright() {
  for (const base of [path.join(AQUI, 'x.js'), path.join(process.cwd(), 'x.js')]) {
    try { return createRequire(base)('playwright'); } catch { /* tenta a próxima */ }
  }
  try { return createRequire(import.meta.url)('playwright'); } catch { /* segue */ }
  console.error('Playwright não encontrado. Na nuvem do Claude Code ele já vem; no computador, use o kit do TESEU (npm install).');
  process.exit(2);
}

function temFfmpeg() {
  const r = spawnSync('ffmpeg', ['-version'], { encoding: 'utf8' });
  return r.status === 0;
}

const sha256 = (arq) => crypto.createHash('sha256').update(fs.readFileSync(arq)).digest('hex');

// ---------- composição ----------
export function lerComposicao(arq) {
  const caminho = path.resolve(arq);
  const pasta = path.dirname(caminho);
  if (caminho.endsWith('.html')) {
    const html = fs.readFileSync(caminho, 'utf8');
    const m = html.match(/<meta\s+name="melies"\s+content="([^"]+)"/i);
    if (!m) throw new Error('composição HTML sem <meta name="melies" content="largura=...;altura=...;fps=...;duracao=...">');
    const kv = Object.fromEntries(m[1].split(';').map((p) => p.split('=').map((s) => s.trim())));
    return { modo: 'html', caminho, pasta, nome: path.basename(caminho, '.html'), tipo: kv.tipo || 'livre', largura: Number(kv.largura), altura: Number(kv.altura), fps: Number(kv.fps || 30), duracao: Number(kv.duracao), camadas: [], formato: kv.formato || '' };
  }
  const c = JSON.parse(fs.readFileSync(caminho, 'utf8'));
  const [w, h] = c.formato && FORMATOS[c.formato] ? FORMATOS[c.formato] : [c.largura, c.altura];
  return { ...c, modo: 'json', caminho, pasta, nome: c.nome || path.basename(caminho, '.json'), tipo: c.tipo || 'livre', largura: Number(w), altura: Number(h), fps: Number(c.fps || 30), duracao: Number(c.duracao), camadas: c.camadas || [] };
}

const dentroDe = (pasta, abs) => abs === pasta || abs.startsWith(pasta + path.sep);

function arquivoSeguro(pasta, rel) {
  if (typeof rel !== 'string' || !rel) return { ok: false, motivo: 'sem arquivo' };
  if (/^[a-z]+:/i.test(rel) || rel.startsWith('/') || rel.startsWith('\\')) return { ok: false, motivo: `"${rel}" não é da pasta da composição (endereço ou caminho absoluto)` };
  const abs = path.resolve(pasta, rel);
  if (!abs.startsWith(pasta + path.sep)) return { ok: false, motivo: `"${rel}" sai da pasta da composição` };
  if (!fs.existsSync(abs)) return { ok: false, motivo: `"${rel}" não existe` };
  // Atalho (link simbólico) que aponta para fora da pasta também é "de fora": um arquivo de senha
  // poderia virar texto num quadro do vídeo.
  if (!dentroDe(fs.realpathSync(pasta), fs.realpathSync(abs))) return { ok: false, motivo: `"${rel}" é atalho para fora da pasta da composição` };
  return { ok: true, abs };
}

function luminancia(hex) {
  const m = /^#?([0-9a-f]{6})$/i.exec(hex || '');
  if (!m) return null;
  const v = [0, 2, 4].map((i) => parseInt(m[1].slice(i, i + 2), 16) / 255).map((c) => (c <= 0.03928 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4)));
  return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2];
}
export function contraste(a, b) {
  const la = luminancia(a), lb = luminancia(b);
  if (la === null || lb === null) return null;
  return (Math.max(la, lb) + 0.05) / (Math.min(la, lb) + 0.05);
}

// Conferência sem navegador (regras de número) + com navegador (medidas reais do texto).
export function conferirEstatico(c) {
  const bloqueia = [], avisos = [];
  if (!(c.largura > 0 && c.altura > 0)) bloqueia.push('sem tamanho (use "formato": "9:16" ou largura e altura)');
  if (c.largura % 2 || c.altura % 2) bloqueia.push(`largura e altura precisam ser pares para o H.264 (${c.largura}x${c.altura})`);
  if (!FPS_OK.includes(c.fps)) bloqueia.push(`fps ${c.fps} fora da lista (${FPS_OK.join(', ')})`);
  if (!(c.duracao > 0)) bloqueia.push('duração ausente ou zero');
  if (c.tipo === 'anuncio' && c.duracao > LIMITE_ANUNCIO) bloqueia.push(`anúncio com ${c.duracao} s: a regra do Matheus é até ${LIMITE_ANUNCIO} s (institucional pode passar: "tipo": "institucional")`);
  const fundo = typeof c.fundo === 'string' ? c.fundo : null;
  if (c.fundo && typeof c.fundo === 'object' && c.fundo.imagem) {
    const a = arquivoSeguro(c.pasta, c.fundo.imagem); if (!a.ok) bloqueia.push('fundo: ' + a.motivo);
  }
  for (const f of c.fontes || []) {
    const a = arquivoSeguro(c.pasta, f.arquivo); if (!a.ok) bloqueia.push(`fonte ${f.familia}: ${a.motivo}`);
  }
  if (c.audio && c.audio.arquivo) { const a = arquivoSeguro(c.pasta, c.audio.arquivo); if (!a.ok) bloqueia.push('áudio: ' + a.motivo); }
  (c.camadas || []).forEach((k, i) => {
    const nome = `camada ${i + 1} (${k.tipo}${k.texto ? ` "${String(k.texto).slice(0, 24)}"` : ''})`;
    const ini = k.inicio ?? 0, fim = k.fim ?? c.duracao;
    if (ini < 0 || fim > c.duracao + 1e-9 || fim <= ini) bloqueia.push(`${nome}: tempo ${ini} a ${fim} fora de 0 a ${c.duracao}`);
    if (k.piscar && k.piscar > PISCAR_MAX) bloqueia.push(`${nome}: pisca ${k.piscar} vezes por segundo (máximo ${PISCAR_MAX})`);
    if (['imagem', 'video'].includes(k.tipo)) { const a = arquivoSeguro(c.pasta, k.arquivo); if (!a.ok) bloqueia.push(`${nome}: ${a.motivo}`); }
    if (!['texto', 'imagem', 'video', 'forma'].includes(k.tipo)) bloqueia.push(`${nome}: tipo desconhecido (texto, imagem, video, forma)`);
    if (k.tipo === 'texto') {
      const chars = String(k.texto || '').replace(/\s+/g, ' ').trim().length;
      const visivel = fim - ini - (k.entrada?.duracao ?? 0.35) - (fim < c.duracao ? (k.saida?.duracao ?? 0.25) : 0);
      const cps = chars / Math.max(0.1, visivel);
      if (cps > CPS_MAX) avisos.push(`${nome}: ${chars} caracteres em ${visivel.toFixed(1)} s parados = ${cps.toFixed(1)} por segundo (confortável: até ${CPS_MAX}); dê mais tempo ou corte o texto`);
      const tam = k.tamanho || 0.05;
      if (c.altura > c.largura && tam < 0.035) avisos.push(`${nome}: letra de ${(tam * 100).toFixed(1)}% da altura fica pequena no celular (mínimo sugerido 3,5%)`);
      if (fundo && !k.caixa) {
        const r = contraste(k.cor || '#FFFFFF', fundo);
        if (r !== null && r < 3) bloqueia.push(`${nome}: contraste ${r.toFixed(1)}:1 com o fundo (mínimo 3:1 para letra grande, 4,5:1 para pequena)`);
        else if (r !== null && r < 4.5 && tam < 0.06) avisos.push(`${nome}: contraste ${r.toFixed(1)}:1 com o fundo, pouco para letra desse tamanho (4,5:1)`);
      }
    }
  });
  if (!(c.camadas || []).length && c.modo === 'json') avisos.push('composição sem camadas');
  return { bloqueia, avisos };
}

// ---------- servidor local: só a pasta da composição e o palco ----------
function servir(c, extras) {
  const tipos = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.json': 'application/json', '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp', '.svg': 'image/svg+xml', '.woff2': 'font/woff2', '.woff': 'font/woff', '.ttf': 'font/ttf', '.otf': 'font/otf', '.css': 'text/css' };
  const servidor = http.createServer((req, res) => {
    const url = decodeURIComponent(req.url.split('?')[0]);
    let abs = null;
    if (extras[url] !== undefined) {
      if (typeof extras[url] === 'string' && !fs.existsSync(extras[url])) { res.writeHead(200, { 'content-type': tipos[path.extname(url)] || 'text/html; charset=utf-8' }); res.end(extras[url]); return; }
      abs = extras[url];
    } else if (url.startsWith('/__quadros/')) {
      const [, , camada, nome] = url.split('/');
      const pastaQ = extras.__pastasQuadros?.[camada];
      if (pastaQ && /^\d{5}\.png$/.test(nome || '')) abs = path.join(pastaQ, nome);
    } else {
      const cand = path.resolve(c.pasta, '.' + url);
      if (cand.startsWith(c.pasta + path.sep) && fs.existsSync(cand) && dentroDe(fs.realpathSync(c.pasta), fs.realpathSync(cand))) abs = cand;
    }
    if (!abs || !fs.existsSync(abs) || fs.statSync(abs).isDirectory()) { res.writeHead(404); res.end('não achei'); return; }
    res.writeHead(200, { 'content-type': tipos[path.extname(abs).toLowerCase()] || 'application/octet-stream' });
    fs.createReadStream(abs).pipe(res);
  });
  return new Promise((ok) => servidor.listen(0, '127.0.0.1', () => ok(servidor)));
}

function paginaJson(c) {
  const fontes = (c.fontes || []).map((f) => `@font-face{font-family:"${String(f.familia).replace(/"/g, '')}";src:url("/${f.arquivo}");font-display:block;}`).join('\n');
  const dados = { ...c, caminho: undefined, pasta: undefined };
  return `<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><style>${fontes}
html,body{margin:0;padding:0;background:#000;}*{box-sizing:border-box;}</style></head>
<body><div id="palco"></div><script>window.__COMPOSICAO__=${JSON.stringify(dados).replace(/</g, '\\u003c')};</script>
<script src="/__palco.js"></script></body></html>`;
}

function extrairQuadrosDeVideo(c, k, i, tmp) {
  const a = arquivoSeguro(c.pasta, k.arquivo);
  if (!a.ok) throw new Error(a.motivo);
  const pasta = path.join(tmp, `video_${i}`);
  fs.mkdirSync(pasta, { recursive: true });
  const larg = Math.round((k.largura || 1) * c.largura / 2) * 2;
  const r = spawnSync('ffmpeg', ['-v', 'error', '-i', a.abs, '-vf', `fps=${c.fps},scale=${larg}:-2`, '-an', path.join(pasta, '%05d.png')], { encoding: 'utf8' });
  if (r.status !== 0) throw new Error('ffmpeg não leu o vídeo ' + k.arquivo + ': ' + (r.stderr || '').slice(0, 200));
  const n = fs.readdirSync(pasta).filter((f) => f.endsWith('.png')).length;
  return { pasta, n };
}

// Abre o palco: navegador sem rede (só o servidor local), relógio e sorte presos.
async function abrirPalco(c, opc = {}) {
  const { chromium } = carregarPlaywright();
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'melies-'));
  const extras = { '/__palco.js': path.join(AQUI, 'lib', 'palco.js'), __pastasQuadros: {} };
  if (c.modo === 'json') {
    c.camadas.forEach((k, i) => {
      if (k.tipo === 'video') {
        const q = extrairQuadrosDeVideo(c, k, i, tmp);
        extras.__pastasQuadros[String(i)] = q.pasta;
        k.__pasta = `/__quadros/${i}`; k.__quadros = q.n;
      }
    });
    extras['/__index.html'] = paginaJson(c);
  }
  const servidor = await servir(c, extras);
  const base = `http://127.0.0.1:${servidor.address().port}`;
  const bloqueados = [];
  const navegador = await chromium.launch();
  try {
    const contexto = await navegador.newContext({ viewport: { width: c.largura, height: c.altura }, deviceScaleFactor: 1, serviceWorkers: 'block', acceptDownloads: false, locale: 'pt-BR', timezoneId: 'America/Sao_Paulo' });
    await contexto.route('**/*', (rota) => {
      const u = rota.request().url();
      if (u.startsWith(base + '/') || u.startsWith('data:') || u.startsWith('blob:')) return rota.continue();
      bloqueados.push(u.slice(0, 200));
      return rota.abort('blockedbyclient');
    });
    await contexto.addInitScript(() => {
      let s = 20261123;
      Math.random = () => { s = (s * 1103515245 + 12345) % 2147483648; return s / 2147483648; };
      const t0 = Date.UTC(2026, 0, 1);
      Date.now = () => t0 + (window.__t || 0) * 1000;
      performance.now = () => (window.__t || 0) * 1000;
    });
    const pagina = await contexto.newPage();
    const erros = [];
    pagina.on('pageerror', (e) => erros.push(String(e.message).slice(0, 200)));
    const alvo = c.modo === 'json' ? base + '/__index.html' : base + '/' + path.basename(c.caminho);
    await pagina.goto(alvo, { waitUntil: 'load' });
    await pagina.evaluate(() => document.fonts.ready);
    const ir = async (t) => pagina.evaluate(async (tt) => {
      window.__t = tt;
      if (window.melies && window.melies.irPara) await window.melies.irPara(tt);
      for (const a of document.getAnimations()) { a.pause(); a.currentTime = tt * 1000; }
      await new Promise((ok) => requestAnimationFrame(() => ok()));
      return true;
    }, t);
    const fechar = async () => { await navegador.close(); servidor.close(); fs.rmSync(tmp, { recursive: true, force: true }); };
    return { pagina, ir, bloqueados, erros, fechar };
  } catch (e) {
    await navegador.close(); servidor.close(); fs.rmSync(tmp, { recursive: true, force: true });
    throw e;
  }
}

export async function conferir(arq) {
  const c = lerComposicao(arq);
  const r = conferirEstatico(c);
  if (r.bloqueia.some((b) => /tamanho|pares|fps|duração/.test(b))) return { c, ...r, medidas: [] };
  let medidas = [];
  const palco = await abrirPalco(c);
  try {
    if (c.modo === 'json') medidas = await palco.pagina.evaluate(() => window.melies.medir());
    else await palco.ir(0);
    const vertical = c.altura > c.largura;
    for (const m of medidas) {
      const k = c.camadas[m.i];
      if (m.tipo !== 'texto') continue;
      const nome = `camada ${m.i + 1} (texto "${String(k.texto || '').slice(0, 24)}")`;
      if (m.transborda) r.bloqueia.push(`${nome}: o texto não cabe na largura`);
      if (m.x0 < -0.001 || m.y0 < -0.001 || m.x1 > 1.001 || m.y1 > 1.001) r.bloqueia.push(`${nome}: sai do quadro`);
      if (vertical && Math.abs(c.largura / c.altura - 9 / 16) < 0.01) {
        const fora = [];
        if (m.y0 < ZONA_916.topo) fora.push('em cima (perfil e título)');
        if (m.y1 > 1 - ZONA_916.base) fora.push('embaixo (legenda e botões)');
        if (m.x0 < ZONA_916.lados || m.x1 > 1 - ZONA_916.lados - 0.08) fora.push('nos lados (coluna de botões à direita)');
        if (fora.length) (c.tipo === 'anuncio' ? r.bloqueia : r.avisos).push(`${nome}: fora da área segura do 9:16 ${fora.join(', ')}`);
      }
    }
    for (const u of palco.bloqueados) r.bloqueia.push(`a composição tentou buscar fora da pasta: ${u}`);
    for (const e of palco.erros) r.avisos.push(`erro na página: ${e}`);
  } finally { await palco.fechar(); }
  return { c, ...r, medidas };
}

function imprimirConferencia(r) {
  console.log(`# Conferência · ${r.c.nome} · ${r.c.largura}x${r.c.altura}, ${r.c.fps} fps, ${r.c.duracao} s, tipo ${r.c.tipo}`);
  console.log(r.bloqueia.length ? `BLOQUEIA (${r.bloqueia.length}):` : 'BLOQUEIA: nada');
  for (const b of r.bloqueia) console.log('  - ' + b);
  console.log(r.avisos.length ? `AVISOS (${r.avisos.length}):` : 'AVISOS: nada');
  for (const a of r.avisos) console.log('  - ' + a);
}

export async function quadro(arq, t, saida) {
  const c = lerComposicao(arq);
  const palco = await abrirPalco(c);
  try {
    await palco.ir(Number(t));
    await palco.pagina.screenshot({ path: saida, clip: { x: 0, y: 0, width: c.largura, height: c.altura } });
  } finally { await palco.fechar(); }
  return saida;
}

export async function folha(arq, n, saida) {
  const c = lerComposicao(arq);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'melies-folha-'));
  const palco = await abrirPalco(c);
  try {
    for (let i = 0; i < n; i++) {
      const t = (c.duracao * (i + 0.5)) / n;
      await palco.ir(t);
      await palco.pagina.screenshot({ path: path.join(tmp, `${String(i + 1).padStart(3, '0')}.png`), clip: { x: 0, y: 0, width: c.largura, height: c.altura } });
    }
  } finally { await palco.fechar(); }
  const cols = Math.min(n, 4), linhas = Math.ceil(n / cols);
  const larg = Math.round(1600 / cols / 2) * 2;
  const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '1', '-i', path.join(tmp, '%03d.png'), '-vf', `scale=${larg}:-2,tile=${cols}x${linhas}:padding=8:color=0x111827`, '-frames:v', '1', saida], { encoding: 'utf8' });
  fs.rmSync(tmp, { recursive: true, force: true });
  if (r.status !== 0) throw new Error('ffmpeg não montou a folha: ' + r.stderr);
  return saida;
}

export async function renderizar(arq, opc = {}) {
  if (!temFfmpeg()) throw new Error('ffmpeg não encontrado (na nuvem já vem; no computador, instale pelo site oficial do ffmpeg)');
  const conf = await conferir(arq);
  if (conf.bloqueia.length && !opc.forcar) {
    imprimirConferencia(conf);
    throw new Error(`a conferência BLOQUEIA (${conf.bloqueia.length}): corrija ou rode com --forcar (o relatório registra)`);
  }
  const c = lerComposicao(arq);
  const saida = path.resolve(opc.saida || path.join(c.pasta, `${c.nome}.mp4`));
  const total = Math.round(c.duracao * c.fps);
  const audioRel = opc.audio || c.audio?.arquivo;
  let audio = null;
  if (audioRel) {
    const a = opc.audio ? { ok: fs.existsSync(opc.audio), abs: path.resolve(opc.audio) } : arquivoSeguro(c.pasta, audioRel);
    if (!a.ok) throw new Error('áudio não encontrado: ' + audioRel);
    audio = a.abs;
  }
  const args = ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(c.fps), '-c:v', 'png', '-i', '-'];
  if (audio) args.push('-i', audio);
  args.push('-map', '0:v');
  if (audio) args.push('-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-af', `apad,volume=${c.audio?.volume ?? 1}`);
  args.push('-c:v', 'libx264', '-pix_fmt', 'yuv420p', '-crf', String(opc.crf || 18), '-preset', 'medium', '-r', String(c.fps), '-t', String(c.duracao), '-movflags', '+faststart', saida);
  const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', 'pipe'] });
  let errFf = '';
  ff.stderr.on('data', (d) => { errFf += d; });
  const fimFf = new Promise((ok) => ff.on('close', ok));
  const palco = await abrirPalco(c);
  const inicio = Date.now();
  const hashes = [];
  try {
    for (let i = 0; i < total; i++) {
      await palco.ir(i / c.fps);
      const png = await palco.pagina.screenshot({ type: 'png', clip: { x: 0, y: 0, width: c.largura, height: c.altura } });
      hashes.push(crypto.createHash('sha256').update(png).digest('hex').slice(0, 16));
      if (!ff.stdin.write(png)) await new Promise((ok) => ff.stdin.once('drain', ok));
      if (opc.progresso && i % c.fps === 0) process.stderr.write(`\r${i}/${total} quadros`);
    }
  } finally {
    ff.stdin.end();
    await palco.fechar();
  }
  const codigo = await fimFf;
  if (codigo !== 0) throw new Error('ffmpeg falhou: ' + errFf.slice(0, 400));
  const pr = spawnSync('ffprobe', ['-v', 'error', '-count_frames', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,nb_read_frames,r_frame_rate:format=duration', '-of', 'json', saida], { encoding: 'utf8' });
  const info = JSON.parse(pr.stdout || '{}');
  const v = info.streams?.[0] || {};
  const relatorio = {
    versao: VERSAO, composicao: path.basename(c.caminho), sha256_composicao: sha256(c.caminho),
    saida: path.basename(saida), sha256_video: sha256(saida),
    assinatura_quadros: crypto.createHash('sha256').update(hashes.join(',')).digest('hex'), // igual = mesmos quadros, antes do codificador // só o nome: o caminho pode ter o nome do usuário bytes: fs.statSync(saida).size,
    largura: v.width, altura: v.height, quadros: Number(v.nb_read_frames), quadros_esperados: total, fps: v.r_frame_rate,
    duracao: Number(info.format?.duration), audio: audio ? path.basename(audio) : null,
    segundos_de_render: Math.round((Date.now() - inicio) / 100) / 10,
    conferencia: { bloqueia: conf.bloqueia, avisos: conf.avisos, forcado: conf.bloqueia.length > 0 }
  };
  fs.writeFileSync(saida.replace(/\.mp4$/i, '') + '.relatorio.json', JSON.stringify(relatorio, null, 2));
  return { ...relatorio, caminho: saida, hashes };
}

// ---------- conferências do próprio script ----------
async function testar() {
  const falhas = [];
  let total = 0;
  const conferirT = (nome, cond) => { total += 1; if (!cond) falhas.push(nome); console.log(`${cond ? 'ok   ' : 'FALHA'} ${nome}`); };
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'melies-teste-'));
  try {
    // imagem de teste feita pelo ffmpeg (nada baixado)
    spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'color=c=0xF59E0B:s=200x200', '-frames:v', '1', path.join(tmp, 'caixa.png')]);
    spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'testsrc=s=320x180:r=15:d=1', '-pix_fmt', 'yuv420p', path.join(tmp, 'clipe.mp4')]);
    spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=1', path.join(tmp, 'bip.m4a')]);
    const boa = {
      nome: 'boa', tipo: 'anuncio', largura: 360, altura: 640, fps: 24, duracao: 2, fundo: '#111827',
      camadas: [
        { tipo: 'texto', texto: 'Puxador novo', inicio: 0, fim: 2, x: 0.45, y: 0.35, largura: 0.7, tamanho: 0.06, cor: '#FFFFFF', entrada: { efeito: 'subir', duracao: 0.4 } },
        { tipo: 'imagem', arquivo: 'caixa.png', inicio: 0.5, fim: 2, x: 0.45, y: 0.5, largura: 0.3, entrada: { efeito: 'escala' } },
        { tipo: 'video', arquivo: 'clipe.mp4', inicio: 0, fim: 1, x: 0.45, y: 0.2, largura: 0.4 }
      ],
      audio: { arquivo: 'bip.m4a' }
    };
    fs.writeFileSync(path.join(tmp, 'boa.json'), JSON.stringify(boa));
    const r1 = await conferir(path.join(tmp, 'boa.json'));
    conferirT('composição boa passa sem BLOQUEIA', r1.bloqueia.length === 0);
    if (r1.bloqueia.length) console.log('   ' + r1.bloqueia.join(' | '));

    const ruim = {
      nome: 'ruim', tipo: 'anuncio', largura: 361, altura: 640, fps: 15, duracao: 16, fundo: '#111827',
      fontes: [{ familia: 'Fora', arquivo: 'https://fontes.exemplo/fonte.woff2' }],
      camadas: [
        { tipo: 'texto', texto: 'Texto comprido demais para o tempo que fica na tela, ninguém consegue ler isto tudo', inicio: 0, fim: 1.2, tamanho: 0.04, cor: '#1F2937' },
        { tipo: 'forma', inicio: 0, fim: 3, piscar: 6 },
        { tipo: 'imagem', arquivo: '../segredo.png', inicio: 0, fim: 2 },
        { tipo: 'texto', texto: 'Sai', inicio: 15, fim: 17 }
      ]
    };
    fs.writeFileSync(path.join(tmp, 'ruim.json'), JSON.stringify(ruim));
    const fora = fs.mkdtempSync(path.join(os.tmpdir(), 'melies-fora-'));
    fs.writeFileSync(path.join(fora, 'segredo.txt'), 'chave=123');
    fs.symlinkSync(path.join(fora, 'segredo.txt'), path.join(tmp, 'atalho.png'));
    ruim.camadas.push({ tipo: 'imagem', arquivo: 'atalho.png', inicio: 0, fim: 2 });
    fs.writeFileSync(path.join(tmp, 'ruim.json'), JSON.stringify(ruim));
    const r2 = conferirEstatico(lerComposicao(path.join(tmp, 'ruim.json')));
    const tem = (re) => r2.bloqueia.some((b) => re.test(b));
    conferirT('anúncio com mais de 15 s é barrado', tem(/regra do Matheus/));
    conferirT('largura ímpar é barrada (H.264)', tem(/pares/));
    conferirT('fonte por endereço de fora é barrada', tem(/fonte Fora/));
    conferirT('piscar mais de 3 vezes por segundo é barrado', tem(/pisca 6/));
    conferirT('arquivo fora da pasta ("..") é barrado', tem(/sai da pasta/));
    conferirT('camada que passa do fim é barrada', tem(/fora de 0 a 16/));
    conferirT('atalho (link simbólico) para fora da pasta é barrado', tem(/atalho para fora/));
    fs.rmSync(fora, { recursive: true, force: true });
    conferirT('contraste baixo do texto é barrado', tem(/contraste/));
    conferirT('texto rápido demais vira aviso de leitura', r2.avisos.some((a) => /por segundo/.test(a)));

    // área segura do 9:16 e texto que não cabe (medidos no navegador)
    const zona = { nome: 'zona', tipo: 'anuncio', largura: 360, altura: 640, fps: 24, duracao: 2, fundo: '#111827', camadas: [
      { tipo: 'texto', texto: 'Compre já', inicio: 0, fim: 2, y: 0.9, tamanho: 0.05 },
      { tipo: 'texto', texto: 'Supercalifragilisticexpialidocioso', inicio: 0, fim: 2, y: 0.4, largura: 0.3, tamanho: 0.08 }
    ] };
    fs.writeFileSync(path.join(tmp, 'zona.json'), JSON.stringify(zona));
    const r3 = await conferir(path.join(tmp, 'zona.json'));
    conferirT('texto embaixo da área segura do 9:16 é barrado no anúncio', r3.bloqueia.some((b) => /área segura.*embaixo/.test(b)));
    conferirT('texto que não cabe na largura é barrado', r3.bloqueia.some((b) => /não cabe/.test(b)));

    // composição HTML que tenta buscar fora: cortado e registrado
    fs.writeFileSync(path.join(tmp, 'fora.html'), `<!doctype html><html><head><meta name="melies" content="largura=320;altura=180;fps=24;duracao=1">
      </head><body style="margin:0;background:#222"><img src="https://rastreador.exemplo/pixel.png?dado=1"><script>fetch('https://rastreador.exemplo/x').catch(()=>{});</script></body></html>`);
    const r4 = await conferir(path.join(tmp, 'fora.html'));
    conferirT('composição HTML que busca fora é barrada e registrada', r4.bloqueia.some((b) => /buscar fora/.test(b)));

    // quadro e folha
    const q = await quadro(path.join(tmp, 'boa.json'), 1, path.join(tmp, 'q.png'));
    const dim = spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', q], { encoding: 'utf8' }).stdout.trim();
    conferirT('quadro sai no tamanho da composição (360x640)', dim === '360,640');
    const f = await folha(path.join(tmp, 'boa.json'), 4, path.join(tmp, 'folha.png'));
    conferirT('folha de quadros gravada', fs.existsSync(f) && fs.statSync(f).size > 1000);

    // render: quadros certos, áudio junto, e o mesmo vídeo duas vezes
    const v1 = await renderizar(path.join(tmp, 'boa.json'), { saida: path.join(tmp, 'v1.mp4') });
    conferirT('render tem duração x fps quadros (48)', v1.quadros === 48 && v1.quadros_esperados === 48);
    conferirT('render no tamanho certo e com áudio', v1.largura === 360 && v1.altura === 640 && v1.audio === 'bip.m4a');
    conferirT('relatório do render gravado ao lado do vídeo', fs.existsSync(path.join(tmp, 'v1.relatorio.json')));
    const v2 = await renderizar(path.join(tmp, 'boa.json'), { saida: path.join(tmp, 'v2.mp4') });
    conferirT('mesma composição dá os mesmos quadros e o mesmo MP4 (determinístico)', v1.assinatura_quadros === v2.assinatura_quadros && v1.sha256_video === v2.sha256_video);
    let recusou = false;
    try { await renderizar(path.join(tmp, 'zona.json'), { saida: path.join(tmp, 'z.mp4') }); } catch (e) { recusou = /BLOQUEIA/.test(e.message); }
    conferirT('render recusa composição que a conferência bloqueia', recusou && !fs.existsSync(path.join(tmp, 'z.mp4')));
  } finally {
    fs.rmSync(tmp, { recursive: true, force: true });
  }
  console.log(`\n${VERSAO}: ${total} conferências, ${falhas.length} falha(s).`);
  if (falhas.length) { console.log('Falharam: ' + falhas.join(' | ')); process.exit(1); }
}

// ---------- linha de comando ----------
const args = process.argv.slice(2);
const opc = {};
const soltos = [];
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (!a.startsWith('--')) { soltos.push(a); continue; }
  const k = a.slice(2);
  if (['testar', 'forcar', 'progresso'].includes(k)) opc[k] = true; else opc[k] = args[++i];
}
const [comando, alvo, extra] = soltos;
const principal = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (principal) {
  try {
    if (opc.testar) await testar();
    else if (comando === 'conferir' && alvo) { const r = await conferir(alvo); imprimirConferencia(r); process.exit(r.bloqueia.length ? 1 : 0); }
    else if (comando === 'quadro' && alvo && extra !== undefined) console.log(await quadro(alvo, extra, opc.saida || `quadro_${extra}s.png`));
    else if (comando === 'folha' && alvo) console.log(await folha(alvo, Number(opc.n || 12), opc.saida || 'folha.png'));
    else if (comando === 'renderizar' && alvo) console.log(JSON.stringify(await renderizar(alvo, { saida: opc.saida, audio: opc.audio, crf: opc.crf, forcar: opc.forcar, progresso: true }), null, 2));
    else { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 8).map((l) => l.replace(/^\/\/ ?/, '')).join('\n')); process.exit(2); }
  } catch (e) {
    console.error('ERRO: ' + e.message);
    process.exit(1);
  }
}
