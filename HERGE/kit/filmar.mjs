#!/usr/bin/env node
// HERGÉ · filmar.mjs — filma um episódio flat (episodio.json) quadro a quadro e entrega MP4, quadros e folhas.
//
//   node HERGE/kit/filmar.mjs quadro   <episodio.json> <segundo> [--saida q.png]
//   node HERGE/kit/filmar.mjs folha    <episodio.json> [--n 12 | --tempos 0,1.5,3] [--saida folha.jpg]  (contato de quadros)
//   node HERGE/kit/filmar.mjs modelo   <episodio.json> <personagem> [--saida modelo.png]  (folha de modelo)
//   node HERGE/kit/filmar.mjs eventos  <episodio.json> [--saida eventos.json]             (para o som.py)
//   node HERGE/kit/filmar.mjs cores    <episodio.json>                                    (cores usadas x bíblia)
//   node HERGE/kit/filmar.mjs filmar   <episodio.json> [--saida video.mp4] [--audio mix.wav] [--de 0] [--ate 4] [--crf 18]
//   node HERGE/kit/filmar.mjs exportar <episodio.json> [--saida composicao.html]          (para o MÉLIÈS renderizar)
//   node HERGE/kit/filmar.mjs --testar
//
// Garantias do código: o quadro é desenhado pelo tempo t (mesmo episódio, mesmo vídeo); a página não
// acessa a rede (todo pedido é cortado); arquivo do episódio que sai da pasta dele é recusado.
// Precisa de Node, Playwright (Chromium) e ffmpeg. Nada é instalado por este script.

import fs from 'node:fs';
import path from 'node:path';
import os from 'node:os';
import { spawn, spawnSync } from 'node:child_process';
import { createRequire } from 'node:module';
import { fileURLToPath } from 'node:url';

const VERSAO = 'HERGÉ filmar.mjs 1.1 (17/12/2026)';
const AQUI = path.dirname(fileURLToPath(import.meta.url));
const FORMATOS = { '9:16': [1080, 1920], '1:1': [1080, 1080], '4:5': [1080, 1350], '16:9': [1920, 1080] };

function playwright() {
  for (const base of [path.join(AQUI, 'x.js'), path.join(process.cwd(), 'x.js')]) {
    try { return createRequire(base)('playwright'); } catch { /* próxima */ }
  }
  try { return createRequire(import.meta.url)('playwright'); } catch { /* segue */ }
  console.error('Playwright não encontrado (na nuvem do Claude Code ele já vem; no computador, use o kit do TESEU).');
  process.exit(2);
}

function dentro(pasta, rel) {
  if (typeof rel !== 'string' || /^[a-z]+:/i.test(rel) || path.isAbsolute(rel)) throw new Error(`"${rel}" não é um arquivo da pasta do episódio`);
  const abs = path.resolve(pasta, rel);
  if (!abs.startsWith(pasta + path.sep)) throw new Error(`"${rel}" sai da pasta do episódio`);
  if (!fs.existsSync(abs)) throw new Error(`"${rel}" não existe`);
  return abs;
}
const lerJson = (abs) => JSON.parse(fs.readFileSync(abs, 'utf8'));

export function carregar(arq) {
  const caminho = path.resolve(arq);
  const pasta = path.dirname(caminho);
  const ep = lerJson(caminho);
  const [w, h] = FORMATOS[ep.formato || '9:16'] || [ep.largura, ep.altura];
  const pegar = (v) => (typeof v === 'string' ? lerJson(dentro(pasta, v)) : v);
  ep.largura = w; ep.altura = h; ep.fps = ep.fps || 30;
  ep.biblia = pegar(ep.biblia);
  ep.personagens = Object.fromEntries(Object.entries(ep.personagens || {}).map(([k, v]) => [k, pegar(v)]));
  ep.cenas = pegar(ep.cenas || {});
  if (typeof ep.cenas === 'object') ep.cenas = Object.fromEntries(Object.entries(ep.cenas).map(([k, v]) => [k, pegar(v)]));
  if (ep.falas && typeof ep.falas === 'string') ep.falas = pegar(ep.falas).falas;
  if (ep.visemas && typeof ep.visemas === 'string') ep.visemas = pegar(ep.visemas);
  if (!ep.duracao) ep.duracao = Math.max(...ep.planos.map((p) => p.fim));
  return { ep, pasta, caminho, nome: path.basename(caminho, '.json') };
}

function paginaHtml(ep) {
  const fontes = fs.readdirSync(path.join(AQUI, 'fontes')).filter((f) => f.endsWith('.woff2')).map((f) => {
    const [fam, peso] = f.replace('.woff2', '').split('-');
    const b64 = fs.readFileSync(path.join(AQUI, 'fontes', f)).toString('base64');
    return `@font-face{font-family:'${fam}';font-weight:${peso};src:url(data:font/woff2;base64,${b64}) format('woff2');}`;
  }).join('\n');
  const motor = fs.readFileSync(path.join(AQUI, 'flat.js'), 'utf8');
  const dados = JSON.stringify(ep).replace(/</g, '\\u003c');
  return `<!DOCTYPE html><html><head><meta charset="utf-8">
<meta name="melies" content="largura=${ep.largura};altura=${ep.altura};fps=${ep.fps};duracao=${ep.duracao};tipo=${ep.tipo || 'livre'}">
<style>${fontes}\nhtml,body{margin:0;background:#000}canvas{display:block}</style></head><body>
<canvas id="quadro"></canvas>
<div style="font-family:Fredoka;font-weight:700;position:absolute;opacity:0">aãçé</div>
<div style="font-family:Fredoka;font-weight:500;position:absolute;opacity:0">aãçé</div>
<div style="font-family:Nunito;font-weight:800;position:absolute;opacity:0">aãçé</div>
<script>window.HERGE_EPISODIO=${dados};</script>
<script>${motor}</script></body></html>`;
}

async function abrir(ep) {
  const pw = playwright();
  const nav = await pw.chromium.launch();
  const pagina = await nav.newPage({ viewport: { width: ep.largura, height: ep.altura }, deviceScaleFactor: 1 });
  const cortados = [];
  await pagina.route('**/*', (r) => { cortados.push(r.request().url()); r.abort(); });
  const erros = [];
  pagina.on('pageerror', (e) => erros.push(String(e)));
  await pagina.setContent(paginaHtml(ep), { waitUntil: 'load' });
  await pagina.evaluate(async () => { await document.fonts.ready; for (const f of ['700 40px Fredoka', '500 40px Fredoka', '800 40px Nunito']) await document.fonts.load(f); });
  if (erros.length) throw new Error('erro na página: ' + erros.join(' | '));
  return { nav, pagina, cortados, erros };
}
async function quadroJpeg(pagina, t, q = 0.92) {
  const url = await pagina.evaluate(async ([tt, qq]) => { await window.herge.irPara(tt); return document.getElementById('quadro').toDataURL('image/jpeg', qq); }, [t, q]);
  return Buffer.from(url.split(',')[1], 'base64');
}
async function quadroPng(pagina, t) {
  const url = await pagina.evaluate(async (tt) => { await window.herge.irPara(tt); return document.getElementById('quadro').toDataURL('image/png'); }, t);
  return Buffer.from(url.split(',')[1], 'base64');
}

export async function quadro(arq, t, saida) {
  const { ep, nome } = carregar(arq);
  const p = await abrir(ep);
  try { const b = await quadroPng(p.pagina, Number(t)); saida = saida || `${nome}_${t}s.png`; fs.writeFileSync(saida, b); return saida; } finally { await p.nav.close(); }
}

export async function folha(arq, n = 12, saida, tempos) {
  const { ep, nome } = carregar(arq);
  const p = await abrir(ep);
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'herge-folha-'));
  try {
    const ts = tempos && tempos.length ? tempos : Array.from({ length: n }, (_, i) => (ep.duracao * (i + 0.5)) / n);
    n = ts.length;
    for (let i = 0; i < n; i++) {
      const t = ts[i];
      fs.writeFileSync(path.join(tmp, `${String(i).padStart(3, '0')}.jpg`), await quadroJpeg(p.pagina, t, 0.85));
    }
    saida = saida || `${nome}_folha.jpg`;
    const cols = Math.min(6, n), lin = Math.ceil(n / cols);
    const r = spawnSync('ffmpeg', ['-v', 'error', '-y', '-framerate', '1', '-i', path.join(tmp, '%03d.jpg'), '-vf', `scale=270:-2,tile=${cols}x${lin}:padding=6:color=0x111827`, '-frames:v', '1', '-q:v', '3', saida], { encoding: 'utf8' });
    if (r.status !== 0) throw new Error(r.stderr);
    return saida;
  } finally { await p.nav.close(); fs.rmSync(tmp, { recursive: true, force: true }); }
}

export async function modelo(arq, quem, saida) {
  const { ep, nome } = carregar(arq);
  if (!ep.personagens[quem]) throw new Error(`personagem "${quem}" não está no episódio`);
  const ep2 = Object.assign({}, ep, { largura: 1080, altura: 1980 });
  const p = await abrir(ep2);
  try {
    const url = await p.pagina.evaluate((q) => { window.herge.folhaModelo(q); return document.getElementById('quadro').toDataURL('image/png'); }, quem);
    saida = saida || `${nome}_${quem}_modelo.png`; fs.writeFileSync(saida, Buffer.from(url.split(',')[1], 'base64'));
    const avisos = await p.pagina.evaluate(() => window.herge.avisos());
    return { saida, avisos };
  } finally { await p.nav.close(); }
}

export async function eventos(arq, saida) {
  const { ep, nome } = carregar(arq);
  const p = await abrir(ep);
  try { const ev = await p.pagina.evaluate(() => window.herge.eventos()); saida = saida || `${nome}_eventos.json`; fs.writeFileSync(saida, JSON.stringify({ duracao: ep.duracao, eventos: ev }, null, 1)); return { saida, n: ev.length }; } finally { await p.nav.close(); }
}

export async function cores(arq, amostras = 24) {
  const { ep } = carregar(arq);
  const p = await abrir(ep);
  try {
    for (let i = 0; i < amostras; i++) await p.pagina.evaluate((t) => window.herge.irPara(t), (ep.duracao * (i + 0.5)) / amostras);
    const usadas = await p.pagina.evaluate(() => window.herge.coresUsadas());
    const avisos = await p.pagina.evaluate(() => window.herge.avisos());
    const paleta = Object.keys(ep.biblia.paleta);
    return { usadas, paleta, foraDaPaleta: usadas.filter((c) => !paleta.includes(c)), naoUsadas: paleta.filter((c) => !usadas.includes(c)), avisos };
  } finally { await p.nav.close(); }
}

export async function filmar(arq, opc = {}) {
  const { ep, pasta, nome } = carregar(arq);
  const de = Number(opc.de || 0), ate = Math.min(Number(opc.ate || ep.duracao), ep.duracao);
  const saida = opc.saida || path.join(pasta, `${nome}.mp4`);
  const p = await abrir(ep);
  const args = ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(ep.fps), '-c:v', 'mjpeg', '-i', '-'];
  let audio = opc.audio ? path.resolve(opc.audio) : null;
  if (audio && !fs.existsSync(audio)) throw new Error('áudio não encontrado: ' + audio);
  if (audio) args.push('-ss', String(de), '-i', audio);
  args.push('-map', '0:v');
  if (audio) args.push('-map', '1:a', '-c:a', 'aac', '-b:a', '192k', '-shortest');
  args.push('-c:v', 'libx264', '-preset', opc.preset || 'medium', '-crf', String(opc.crf || 18), '-pix_fmt', 'yuv420p', '-movflags', '+faststart', saida);
  const ff = spawn('ffmpeg', args, { stdio: ['pipe', 'ignore', 'pipe'] });
  let errFf = ''; ff.stderr.on('data', (d) => { errFf += d; });
  const n = Math.round((ate - de) * ep.fps);
  const t0 = Date.now();
  try {
    for (let i = 0; i < n; i++) {
      const t = de + i / ep.fps;
      const b = await quadroJpeg(p.pagina, t, 0.93);
      if (!ff.stdin.write(b)) await new Promise((r) => ff.stdin.once('drain', r));
      if (opc.progresso && i % 60 === 0) process.stderr.write(`\r${i}/${n} quadros (${((Date.now() - t0) / 1000).toFixed(0)} s)`);
    }
  } finally { ff.stdin.end(); await p.nav.close(); }
  const cod = await new Promise((r) => ff.on('close', r));
  if (cod !== 0) throw new Error('ffmpeg falhou: ' + errFf);
  if (opc.progresso) process.stderr.write(`\r${n}/${n} quadros em ${((Date.now() - t0) / 1000).toFixed(0)} s\n`);
  const info = JSON.parse(spawnSync('ffprobe', ['-v', 'error', '-show_entries', 'format=duration:stream=width,height,codec_type', '-of', 'json', saida], { encoding: 'utf8' }).stdout);
  return { saida, quadros: n, segundos: Number(info.format.duration), largura: info.streams.find((s) => s.codec_type === 'video').width, altura: info.streams.find((s) => s.codec_type === 'video').height, audio: !!info.streams.find((s) => s.codec_type === 'audio'), cortados: p.cortados.length };
}

export function exportar(arq, saida) {
  const { ep, pasta, nome } = carregar(arq);
  saida = saida || path.join(pasta, `${nome}_composicao.html`);
  fs.writeFileSync(saida, paginaHtml(ep));
  return saida;
}

// ---------------- testes do próprio script ----------------
async function testar() {
  const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'herge-teste-'));
  let falhas = 0; const ok = (nome, cond) => { console.log(`${cond ? 'ok  ' : 'FALHA'} ${nome}`); if (!cond) falhas++; };
  const biblia = { paleta: { fundo: '#FFE8C2', papel: '#FFFFFF', tinta: '#1F2A44', pele: '#F2B48C', roupa: '#3A86FF', destaque: '#FF6B4A', cabelo: '#4A2C2A' }, traco: { largura: 6, cor: 'tinta' }, legenda: { fonte: 'Fredoka', y: 0.6 } };
  const pers = { nome: 'Teste', molde: { pele: 'pele', cabeca: { forma: 'circulo', largura: 150, altura: 140 }, cabelo: { estilo: 'curto', cor: 'cabelo' }, olhos: { distancia: 0.36, tamanho: 9 }, corpo: { forma: 'feijao', largura: 120, altura: 130, cor: 'roupa' }, pernas: { comprimento: 90, largura: 26, cor: 'tinta' }, bracos: { comprimento: 120, largura: 22, cor: 'roupa' } } };
  const ep = { formato: '9:16', fps: 10, duracao: 2, biblia, personagens: { p: pers }, cenas: { a: { fundo: 'fundo', camadas: [{ prof: 1, itens: [{ tipo: 'personagem', quem: 'p', x: 0, y: 300, entrada: { efeito: 'pop', t: 0.2 } }, { tipo: 'prefab', nome: 'estrela', x: 200, y: -300, entrada: { efeito: 'pop', t: 1 } }] }] } },
    planos: [{ inicio: 0, fim: 1, cena: 'a', camera: [{ t: 0, zoom: 1 }, { t: 1, zoom: 1.2 }] }, { inicio: 1, fim: 2, cena: 'a', entrada: { tipo: 'chicote', dur: 0.3 } }],
    falas: [{ t: 0.1, fim: 1.8, palavras: [{ texto: 'Olá', t: 0.1, fim: 0.5 }, { texto: 'você', t: 0.6, fim: 1.0 }] }], sons: [{ t: 1.5, som: 'ding' }] };
  const arq = path.join(tmp, 'ep.json'); fs.writeFileSync(arq, JSON.stringify(ep));
  const q = await quadro(arq, 0.7, path.join(tmp, 'q.png')); ok('quadro PNG gravado', fs.statSync(q).size > 10000);
  const q2 = path.join(tmp, 'q2.png'); await quadro(arq, 0.7, q2);
  ok('mesmo t, mesmo quadro', fs.readFileSync(q).equals(fs.readFileSync(q2)));
  const ev = await eventos(arq, path.join(tmp, 'ev.json')); const evj = lerJson(ev.saida).eventos;
  ok('eventos: pop da entrada, chicote e som manual', evj.some((e) => e.som === 'pop') && evj.some((e) => e.som === 'chicote') && evj.some((e) => e.som === 'ding'));
  const c = await cores(arq, 6); ok('cores só da paleta', c.foraDaPaleta.length === 0 && c.avisos.length === 0);
  const ep2 = JSON.parse(JSON.stringify(ep)); ep2.cenas.a.camadas[0].itens.push({ tipo: 'circ', r: 50, cor: 'roxo_inventado' }); fs.writeFileSync(path.join(tmp, 'ep2.json'), JSON.stringify(ep2));
  const c2 = await cores(path.join(tmp, 'ep2.json'), 4); ok('cor fora da paleta vira aviso', c2.avisos.some((a) => a.includes('roxo_inventado')));
  const m = await modelo(arq, 'p', path.join(tmp, 'm.png')); ok('folha de modelo', fs.statSync(m.saida).size > 20000);
  const f = await folha(arq, 4, path.join(tmp, 'f.jpg')); ok('folha de quadros', fs.statSync(f).size > 5000);
  spawnSync('ffmpeg', ['-v', 'error', '-y', '-f', 'lavfi', '-i', 'sine=frequency=440:duration=2', path.join(tmp, 'a.wav')]);
  const v = await filmar(arq, { saida: path.join(tmp, 'v.mp4'), audio: path.join(tmp, 'a.wav'), crf: 30, preset: 'ultrafast' });
  ok('vídeo 1080x1920 com áudio e 20 quadros', v.largura === 1080 && v.altura === 1920 && v.audio && v.quadros === 20);
  ok('página sem rede', v.cortados === 0);
  let recusou = false; const ep3 = Object.assign({}, ep, { biblia: '../fora.json' }); fs.writeFileSync(path.join(tmp, 'ep3.json'), JSON.stringify(ep3));
  try { carregar(path.join(tmp, 'ep3.json')); } catch { recusou = true; } ok('arquivo fora da pasta é recusado', recusou);
  const h = exportar(arq, path.join(tmp, 'c.html')); ok('composição para o MÉLIÈS tem o meta', fs.readFileSync(h, 'utf8').includes('name="melies"'));
  // reflexo (1.1): grupo recortado, transparência e o reflexo dentro das lentes dos óculos
  const persO = JSON.parse(JSON.stringify(pers)); persO.molde.oculos = { cor: 'tinta', lente: 'papel', opacidade: 0.2, raio: 2.4, largura: 5 };
  const ep4 = { formato: '9:16', fps: 10, duracao: 1, biblia, personagens: { p: persO }, cenas: { a: { fundo: 'fundo', camadas: [] } },
    planos: [{ inicio: 0, fim: 1, cena: 'a', respirar: false, camadas: [{ prof: 1, itens: [
      { tipo: 'grupo', x: 0, y: 0, recorte: { tipo: 'circ', x: 0, y: 0, r: 100 }, itens: [{ tipo: 'ret', x: 0, y: 0, l: 600, a: 600, cor: 'destaque', traco: false }] },
      { tipo: 'ret', x: 0, y: -460, l: 200, a: 200, cor: 'tinta', traco: false, opacidade: 0 },
      { tipo: 'ret', x: 0, y: 460, l: 200, a: 200, cor: 'tinta', traco: false, opacidadeMov: [{ t: 0, v: 0 }, { t: 1, v: 1 }] },
      { tipo: 'personagem', quem: 'p', x: -300, y: 700, escala: 2, reflexoOculos: [{ tipo: 'ret', x: 0, y: 0, l: 300, a: 300, cor: 'roupa', traco: false }] }] }] }] };
  const arq4 = path.join(tmp, 'ep4.json'); fs.writeFileSync(arq4, JSON.stringify(ep4));
  const p4 = await abrir(carregar(arq4).ep);
  try {
    const px = await p4.pagina.evaluate(async () => {
      await window.herge.irPara(0.9);
      const c = document.getElementById('quadro').getContext('2d'); const ler = (x, y) => Array.from(c.getImageData(x, y, 1, 1).data.slice(0, 3));
      const olhoX = 540 - 300 - 0.36 * 150 / 2 * 2, olhoY = 960 + 700 - (90 + 130 + 0.42 * 140 - 0.02 * 140) * 2; // lente esquerda (escala 2)
      return { dentro: ler(540, 960), fora: ler(540 + 150, 960), invisivel: ler(540, 960 - 460), quase: ler(540, 960 + 460), lente: ler(Math.round(olhoX - 14), Math.round(olhoY - 14)) };
    });
    const perto = (a, b, d = 12) => a.every((v, i) => Math.abs(v - b[i]) <= d);
    ok('grupo recortado: dentro do círculo', perto(px.dentro, [255, 107, 74]));
    ok('grupo recortado: fora do círculo fica o fundo', perto(px.fora, [255, 232, 194]));
    ok('opacidade 0 não desenha', perto(px.invisivel, [255, 232, 194]));
    ok('opacidadeMov acende com o tempo (em 0,9 já aparece)', !perto(px.quase, [255, 232, 194], 60));
    ok('reflexo dentro da lente', perto(px.lente, [58, 134, 255], 40));
  } finally { await p4.nav.close(); }
  const f2 = await folha(arq, 4, path.join(tmp, 'f2.jpg'), [0.1, 1.5]); ok('folha com tempos escolhidos', fs.statSync(f2).size > 3000);
  fs.rmSync(tmp, { recursive: true, force: true });
  console.log(`${VERSAO}: ${falhas} falha(s)`);
  process.exit(falhas ? 1 : 0);
}

// ---------------- linha de comando ----------------
const args = process.argv.slice(2);
const opc = {}; const pos = [];
for (let i = 0; i < args.length; i++) { if (args[i].startsWith('--')) { const k = args[i].slice(2); const v = args[i + 1] && !args[i + 1].startsWith('--') ? args[++i] : true; opc[k] = v; } else pos.push(args[i]); }
const [cmd, alvo, extra] = pos;
const principal = process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url);
if (principal) {
  (async () => {
    if (opc.testar) return testar();
    if (cmd === 'quadro') console.log(await quadro(alvo, extra, opc.saida));
    else if (cmd === 'folha') console.log(await folha(alvo, Number(opc.n || 12), opc.saida, opc.tempos ? String(opc.tempos).split(',').map(Number) : null));
    else if (cmd === 'modelo') console.log(JSON.stringify(await modelo(alvo, extra, opc.saida)));
    else if (cmd === 'eventos') console.log(JSON.stringify(await eventos(alvo, opc.saida)));
    else if (cmd === 'cores') console.log(JSON.stringify(await cores(alvo), null, 1));
    else if (cmd === 'filmar') console.log(JSON.stringify(await filmar(alvo, Object.assign({ progresso: true }, opc)), null, 1));
    else if (cmd === 'exportar') console.log(exportar(alvo, opc.saida));
    else { console.log(fs.readFileSync(fileURLToPath(import.meta.url), 'utf8').split('\n').slice(1, 13).join('\n')); process.exit(1); }
  })().catch((e) => { console.error('erro:', e.message); process.exit(1); });
}
