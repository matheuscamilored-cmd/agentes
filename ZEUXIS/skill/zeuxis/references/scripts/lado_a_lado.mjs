#!/usr/bin/env node
// ZÊUXIS · lado_a_lado.mjs — a folha de comparação: as referências em cima, o nosso embaixo, na mesma largura.
//
// Uso:
//   node ZEUXIS/scripts/lado_a_lado.mjs --ref morrow.jpg --ref moonlet.jpg --nosso tela-1440.png --nosso tela2.png --saida folha.jpg
//   node ZEUXIS/scripts/lado_a_lado.mjs --testar
//
// Por que existe (v1.1): a landing e o carrossel da Digital Owl tiraram 100 nos scripts e o Matheus reprovou os dois.
// Script mede regra; quem mede beleza é o olho, e o olho precisa do outro lado para comparar. Pelo menos 2 referências.
// Cada imagem entra cortada na primeira tela (16:10), sem mexer na cor. Print de site de terceiros é só para esta
// conferência: a folha fica fora do repositório (que é público) e fora de qualquer entrega a cliente. O script recusa
// gravar a folha dentro de uma pasta com .git.
import { createRequire } from 'node:module';
import fs from 'node:fs';
import os from 'node:os';
import path from 'node:path';

const require = createRequire(import.meta.url);
const TIPO = { '.png': 'image/png', '.jpg': 'image/jpeg', '.jpeg': 'image/jpeg', '.webp': 'image/webp' };
const PERGUNTAS = [
  'Tem uma imagem que segura o olho, com luz e profundidade, do tamanho da delas?',
  'Dá para dizer o que a empresa faz só pela imagem, sem ler?',
  'A letra e o espaço têm a mesma segurança, ou o nosso está apertado e tímido?',
  'Se estas telas estivessem na mesma galeria, a nossa sairia?',
];
const esc = (s) => s.replace(/[&<>"]/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const dentroDeGit = (p) => { for (let d = path.dirname(path.resolve(p)); ; d = path.dirname(d)) { if (fs.existsSync(path.join(d, '.git'))) return true; if (d === path.dirname(d)) return false; } };

export async function folha({ refs, nossas, saida }) {
  if (refs.length < 2) throw new Error('passe pelo menos 2 --ref (com uma só, a peça vira imitação dela)');
  if (!nossas.length) throw new Error('passe pelo menos 1 --nosso');
  if (dentroDeGit(saida)) throw new Error('a folha tem print de terceiros: grave fora do repositório');
  const img = (p) => {
    const t = TIPO[path.extname(p).toLowerCase()];
    if (!t) throw new Error(`${p}: use PNG, JPG ou WebP`);
    return `<figure><img alt="" src="data:${t};base64,${fs.readFileSync(p).toString('base64')}"><figcaption>${esc(path.basename(p))}</figcaption></figure>`;
  };
  const html = `<!DOCTYPE html><html lang="pt-BR"><meta charset="utf-8"><style>*{box-sizing:border-box;margin:0}body{width:1600px;padding:32px;background:#e9e9e7;color:#1a1a19;font:20px/1.45 system-ui,sans-serif}
h2{font-size:26px;margin:0 0 12px}.l{display:grid;grid-template-columns:repeat(auto-fit,minmax(480px,1fr));gap:16px;margin-bottom:28px}img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:50% 0}figcaption{padding-top:6px;font-size:16px}li{margin-bottom:4px}</style>
<h2>Referências</h2><div class="l">${refs.map(img).join('')}</div><h2>Nosso</h2><div class="l">${nossas.map(img).join('')}</div>
<h2>Um "não" aqui volta para o desenho</h2><ol>${PERGUNTAS.map((q) => `<li>${q}</li>`).join('')}</ol></html>`;
  const { chromium } = require('playwright');
  const b = await chromium.launch();
  try {
    const p = await b.newPage({ viewport: { width: 1600, height: 900 } });
    await p.setContent(html, { waitUntil: 'load' });
    if (await p.evaluate(() => [...document.images].some((i) => !i.naturalWidth))) throw new Error('uma das imagens não abriu');
    fs.mkdirSync(path.dirname(path.resolve(saida)), { recursive: true });
    await p.screenshot({ path: saida, fullPage: true, type: 'jpeg', quality: 86 });
  } finally { await b.close(); }
  return saida;
}

async function testar() {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'zeuxis-lado-'));
  const f = path.join(dir, 'a.png');
  fs.writeFileSync(f, Buffer.from('iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg==', 'base64'));
  const recusa = async (o, trecho) => { try { await folha(o); return false; } catch (e) { return e.message.includes(trecho); } };
  fs.mkdirSync(path.join(dir, 'repo', '.git'), { recursive: true });
  fs.writeFileSync(path.join(dir, 'ruim.png'), 'nada');
  const casos = [
    ['duas referências e a nossa viram a folha', async () => fs.statSync(await folha({ refs: [f, f], nossas: [f], saida: path.join(dir, 'o.jpg') })).size > 5000],
    ['uma referência só é recusada', () => recusa({ refs: [f], nossas: [f], saida: path.join(dir, 'x.jpg') }, '2 --ref')],
    ['sem a nossa é recusada', () => recusa({ refs: [f, f], nossas: [], saida: path.join(dir, 'x.jpg') }, '--nosso')],
    ['dentro de repositório é recusada', () => recusa({ refs: [f, f], nossas: [f], saida: path.join(dir, 'repo', 'x.jpg') }, 'fora do repositório')],
    ['imagem que não abre é recusada', () => recusa({ refs: [f, path.join(dir, 'ruim.png')], nossas: [f], saida: path.join(dir, 'x.jpg') }, 'não abriu')],
  ];
  let ok = 0;
  for (const [n, c] of casos) { const p = await c(); ok += p; console.log((p ? 'ok    ' : 'FALHA ') + n); }
  fs.rmSync(dir, { recursive: true, force: true });
  console.log(`${ok} de ${casos.length} testes passaram`);
  return ok === casos.length ? 0 : 1;
}

const o = { refs: [], nossas: [], saida: null };
const v = process.argv.slice(2);
if (v.includes('--testar')) process.exit(await testar());
for (let i = 0; i < v.length; i++) {
  if (v[i] === '--ref') o.refs.push(v[++i]);
  else if (v[i] === '--nosso') o.nossas.push(v[++i]);
  else if (v[i] === '--saida') o.saida = v[++i];
}
if (!o.saida) { console.error('Uso: node lado_a_lado.mjs --ref a.jpg --ref b.jpg --nosso tela.png --saida folha.jpg'); process.exit(2); }
try { console.log('folha: ' + await folha(o)); PERGUNTAS.forEach((q, i) => console.log(`${i + 1}. ${q}`)); } catch (e) { console.error('FALHA: ' + e.message); process.exit(1); }
