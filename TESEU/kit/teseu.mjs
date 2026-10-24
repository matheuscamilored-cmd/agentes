#!/usr/bin/env node
// TESEU — testa as telas como um usuário: abre, clica, digita, rola, tira print de cada passo
// e escreve um relatório que o Thomas consegue usar. Uso:
//   node teseu.mjs roteiros/central-dos-agentes.json
//   node teseu.mjs roteiros/zelo.json --base https://agendazelo.com.br --aparelhos celular --temas claro
// Opções: --navegador chromium|edge|chrome · --base URL · --local (usa a pasta "servir" do roteiro em vez do site publicado) · --aparelhos celular,computador · --temas claro,escuro · --jornada "nome"
//         --saida pasta · --nova-base (aceita os prints como linha de base) · --sem-axe · --mostrar (abre a janela)

import { chromium } from 'playwright';
import fs from 'node:fs';
import path from 'node:path';
import http from 'node:http';
import crypto from 'node:crypto';
import { fileURLToPath, pathToFileURL } from 'node:url';
import { PNG } from 'pngjs';
import pixelmatch from 'pixelmatch';
import { ligarGuarda, palavraPerigosa } from './lib/guarda.mjs';
import { checarTela, medirTempo, textoVisivel } from './lib/checagens.mjs';
import { escreverRelatorio } from './lib/relatorio.mjs';

const AQUI = path.dirname(fileURLToPath(import.meta.url));
const APARELHOS = {
  celular: { viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true, deviceScaleFactor: 2, userAgent: 'Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/141.0.0.0 Mobile Safari/537.36' },
  computador: { viewport: { width: 1440, height: 900 }, isMobile: false, hasTouch: false, deviceScaleFactor: 1 }
};
const TEMAS = { claro: 'light', escuro: 'dark' };
const LIMITE_ESPERA = 10000;

// ---------- argumentos ----------
const args = process.argv.slice(2);
const opc = { roteiro: null };
for (let i = 0; i < args.length; i++) {
  const a = args[i];
  if (!a.startsWith('--')) { opc.roteiro = a; continue; }
  const k = a.slice(2);
  if (['nova-base', 'sem-axe', 'mostrar', 'local'].includes(k)) opc[k] = true;
  else opc[k] = args[++i];
}
if (!opc.roteiro) {
  console.log('Uso: node teseu.mjs roteiros/<software>.json [--base URL] [--aparelhos celular,computador] [--temas claro,escuro] [--jornada nome] [--nova-base] [--mostrar]');
  process.exit(2);
}
const caminhoRoteiro = path.resolve(opc.roteiro);
const roteiro = JSON.parse(fs.readFileSync(caminhoRoteiro, 'utf8'));
const slug = (s) => (s || 'x').normalize('NFD').replace(/[̀-ͯ]/g, '').toLowerCase().replace(/[^a-z0-9]+/g, '-').replace(/^-|-$/g, '');
const software = roteiro.software || path.basename(caminhoRoteiro, '.json');
const seg = roteiro.seguranca || {};
const regras = roteiro.regras_da_casa || {};
const aparelhos = (opc.aparelhos || (roteiro.aparelhos || ['celular', 'computador']).join(',')).split(',').map((s) => s.trim()).filter((s) => APARELHOS[s]);
const temas = (opc.temas || (roteiro.temas || ['claro']).join(',')).split(',').map((s) => s.trim()).filter((s) => TEMAS[s]);
const carimbo = new Date().toLocaleString('sv-SE', { timeZone: 'America/Sao_Paulo' }).replace(' ', '_').replace(/:/g, '-').slice(0, 16);
const saida = path.resolve(opc.saida || path.join(AQUI, 'relatorios', slug(software), carimbo));
const pastaPrints = path.join(saida, 'prints');
fs.mkdirSync(pastaPrints, { recursive: true });
const pastaBase = path.join(AQUI, '..', 'linhas-de-base', slug(software));

// ---------- endereço do que vai ser testado ----------
let servidor = null;
async function resolverBase() {
  let base = opc.base || roteiro.base || '';
  if (roteiro.servir && !opc.base && (opc.local || !roteiro.base)) {
    // Serve uma pasta local (app estático) em http://127.0.0.1, como um site de verdade.
    const raiz = path.resolve(path.dirname(caminhoRoteiro), roteiro.servir);
    servidor = http.createServer((req, res) => {
      let p = decodeURIComponent(new URL(req.url, 'http://x').pathname);
      let arq = path.join(raiz, p);
      if (!arq.startsWith(raiz)) { res.writeHead(403); return res.end(); }
      if (fs.existsSync(arq) && fs.statSync(arq).isDirectory()) arq = path.join(arq, 'index.html');
      if (!fs.existsSync(arq) && fs.existsSync(arq + '.html')) arq += '.html';
      if (!fs.existsSync(arq)) { res.writeHead(404); return res.end('nao achei'); }
      const tipos = { '.html': 'text/html; charset=utf-8', '.js': 'text/javascript', '.mjs': 'text/javascript', '.css': 'text/css', '.svg': 'image/svg+xml', '.png': 'image/png', '.jpg': 'image/jpeg', '.ico': 'image/x-icon', '.json': 'application/json', '.webmanifest': 'application/manifest+json', '.woff2': 'font/woff2', '.mp4': 'video/mp4', '.webp': 'image/webp' };
      res.writeHead(200, { 'content-type': tipos[path.extname(arq).toLowerCase()] || 'application/octet-stream' });
      fs.createReadStream(arq).pipe(res);
    });
    await new Promise((ok) => servidor.listen(0, '127.0.0.1', ok));
    base = `http://127.0.0.1:${servidor.address().port}`;
  } else if (base.startsWith('arquivo:')) {
    base = pathToFileURL(path.resolve(path.dirname(caminhoRoteiro), base.slice(8))).href;
  }
  return base.replace(/\/$/, '');
}
const urlDe = (base, alvo) => {
  if (/^(https?|file):/.test(alvo)) return alvo;
  if (!alvo) alvo = roteiro.inicio || '';
  if (!alvo) return base;
  return base + (alvo.startsWith('/') ? alvo : '/' + alvo);
};

// ---------- valores de conta de teste (vêm do ambiente, nunca do roteiro) ----------
const segredos = [];
function valor(texto) {
  return String(texto).replace(/\{\{env:([A-Z0-9_]+)\}\}/g, (_, nome) => {
    const v = process.env[nome];
    if (v === undefined) throw new Error(`Falta a variável de ambiente ${nome} (conta de teste). Peça ao Matheus para cadastrar; nunca escreva a senha no roteiro.`);
    segredos.push(v);
    return v;
  });
}
const mascarar = (s) => segredos.reduce((t, v) => (v ? t.split(v).join('•••') : t), String(s));

// ---------- localizar um elemento como o usuário o vê ----------
function localizar(page, alvo) {
  if (typeof alvo === 'string') {
    const nome = { name: alvo };
    return page.getByRole('button', nome).or(page.getByRole('link', nome)).or(page.getByRole('tab', nome)).or(page.getByText(alvo, { exact: false })).filter({ visible: true }).first();
  }
  if (alvo.papel) return page.getByRole(alvo.papel, alvo.nome ? { name: alvo.nome, exact: !!alvo.exato } : {}).filter({ visible: true }).nth(alvo.indice || 0);
  if (alvo.rotulo) return page.getByLabel(alvo.rotulo).first();
  if (alvo.placeholder) return page.getByPlaceholder(alvo.placeholder).first();
  if (alvo.testid) return page.getByTestId(alvo.testid).first();
  if (alvo.seletor) return page.locator(alvo.seletor).filter({ visible: true }).nth(alvo.indice || 0);
  if (alvo.texto) return page.getByText(alvo.texto, { exact: !!alvo.exato }).filter({ visible: true }).first();
  throw new Error('Alvo sem forma de achar: use texto, papel+nome, rotulo, placeholder, testid ou seletor.');
}
const nomeAlvo = (a) => (typeof a === 'string' ? `"${a}"` : a.nome ? `${a.papel || ''} "${a.nome}"` : a.rotulo ? `campo "${a.rotulo}"` : a.placeholder ? `campo "${a.placeholder}"` : a.texto ? `"${a.texto}"` : a.seletor || a.testid || '?');

function descreverPasso(p) {
  const [k, v] = Object.entries(p).find(([k]) => !['nota', 'autorizado', 'opcional'].includes(k)) || ['?', ''];
  switch (k) {
    case 'abrir': return `Abrir ${v || roteiro.inicio || 'a tela inicial'}`;
    case 'clicar': return `Tocar em ${nomeAlvo(v)}`;
    case 'digitar': return `Escrever "${mascarar(v.texto).slice(0, 60)}" em ${nomeAlvo(v.campo)}`;
    case 'tecla': return `Apertar ${v}`;
    case 'rolar': return `Rolar até ${typeof v === 'object' ? nomeAlvo(v) : v}`;
    case 'esperar': return `Esperar ${v} ms`;
    case 'esperar_texto': return `Esperar aparecer "${v}"`;
    case 'conferir': return `Conferir ${JSON.stringify(v)}`;
    case 'print': return `Print "${v}"`;
    case 'explorar': return 'Explorar a tela tocando em tudo que é seguro';
    case 'voltar': return 'Voltar';
    case 'escolher': return `Escolher "${v.opcao}" em ${nomeAlvo(v.campo)}`;
    case 'marcar': return `Marcar ${nomeAlvo(v)}`;
    case 'passar_mouse': return `Passar o mouse em ${nomeAlvo(v)}`;
    default: return `${k} ${JSON.stringify(v)}`;
  }
}

// ---------- registro ----------
const achados = [];
const barrados = [];
const ambiente = [];
const dossie = { software, roteiro: path.basename(caminhoRoteiro), versao_testada: roteiro.versao_testada || null, quando: new Date().toISOString(), base: null, telas: [], jornadas: [], explorados: [] };
const resultados = [];

function comparar(arqAtual, nomeBase) {
  const arqBase = path.join(pastaBase, nomeBase);
  if (opc['nova-base']) {
    fs.mkdirSync(pastaBase, { recursive: true });
    fs.copyFileSync(arqAtual, arqBase);
    return { estado: 'nova base gravada' };
  }
  if (!fs.existsSync(arqBase)) return { estado: 'sem base' };
  const a = PNG.sync.read(fs.readFileSync(arqBase));
  const b = PNG.sync.read(fs.readFileSync(arqAtual));
  if (a.width !== b.width || a.height !== b.height) return { estado: 'tamanho mudou', antes: `${a.width}x${a.height}`, agora: `${b.width}x${b.height}` };
  const dif = new PNG({ width: a.width, height: a.height });
  const n = pixelmatch(a.data, b.data, dif.data, a.width, a.height, { threshold: 0.12 });
  const pct = (100 * n) / (a.width * a.height);
  if (pct > 0.5) {
    const arqDif = arqAtual.replace(/\.png$/, '.diferenca.png');
    fs.writeFileSync(arqDif, PNG.sync.write(dif));
    return { estado: 'mudou', pct: +pct.toFixed(2), dif: path.relative(saida, arqDif) };
  }
  return { estado: 'igual', pct: +pct.toFixed(2) };
}

async function rodarCombinacao(navegador, base, aparelho, tema) {
  const contexto = await navegador.newContext({ ...APARELHOS[aparelho], colorScheme: TEMAS[tema], locale: 'pt-BR', timezoneId: 'America/Sao_Paulo', reducedMotion: roteiro.movimento_reduzido ? 'reduce' : 'no-preference' });
  const bloqueios = [];
  await ligarGuarda(contexto, seg, bloqueios);
  const page = await contexto.newPage();
  page.setDefaultTimeout(LIMITE_ESPERA);
  let pendentes = [];
  const ignorar = (url) => (roteiro.ignorar_erros_de || []).some((h) => url.includes(h));
  // Passo com "status_esperado": a resposta e o aviso do console desse erro esperado não viram achado (2026-10-24).
  let esperado = null;
  const semHash = (u) => String(u || '').split('#')[0];
  const ehEsperado = (s, url) => !!esperado && s === esperado.status && semHash(url) === esperado.url;
  page.on('console', (m) => {
    if (m.type() !== 'error' || ignorar(m.text())) return;
    const st = /status of (\d{3})/.exec(m.text());
    if (st && ehEsperado(Number(st[1]), m.location()?.url)) return;
    // CSP: o próprio site bloqueou algo que ele mesmo pede (fonte, ícone, script). É defeito do site, não do ambiente.
    const csp = /Content Security Policy/i.test(m.text());
    pendentes.push({ sev: 'S3', tipo: 'console', titulo: csp ? 'O próprio site bloqueia um recurso que usa (CSP)' : 'Erro no console', obtido: mascarar(m.text()).slice(0, 400), esperado: csp ? 'A política de segurança (CSP) libera os endereços que a página usa, ou a página para de pedir o recurso.' : undefined });
  });
  page.on('pageerror', (e) => pendentes.push({ sev: 'S2', tipo: 'javascript', titulo: 'Erro de JavaScript não tratado', obtido: mascarar(String(e.message || e)).slice(0, 400) }));
  page.on('response', (r) => {
    const s = r.status();
    if (s >= 400 && !ignorar(r.url()) && !ehEsperado(s, r.url())) pendentes.push({ sev: s >= 500 ? 'S2' : 'S3', tipo: 'rede', titulo: `Resposta ${s} do servidor`, obtido: `${r.request().method()} ${r.url().slice(0, 200)}` });
  });
  page.on('requestfailed', (r) => {
    const f = r.failure()?.errorText || '';
    // ERR_ABORTED é a própria navegação cortando o que carregava (troca de tela), não falha do site.
    if (f.includes('BLOCKED_BY_CLIENT') || f.includes('ERR_ABORTED') || ignorar(r.url())) return;
    if (/TUNNEL|PROXY|NAME_NOT_RESOLVED|INTERNET_DISCONNECTED/.test(f)) { ambiente.push(`${f}: ${r.url().slice(0, 120)}`); return; }
    pendentes.push({ sev: 'S3', tipo: 'rede', titulo: 'Pedido de rede falhou', obtido: `${f} ${r.url().slice(0, 200)}` });
  });
  page.on('dialog', async (d) => {
    if (regras.sem_janela_nativa !== false) pendentes.push({ sev: 'S3', tipo: 'regra-da-casa', titulo: `Janela nativa do navegador (${d.type()})`, obtido: `"${d.message().slice(0, 160)}"`, esperado: 'Nada de alert/confirm/prompt: painel próprio do app (regra da casa).' });
    await d.dismiss().catch(() => {});
  });

  const jornadas = (roteiro.jornadas || []).filter((j) => !opc.jornada || j.nome === opc.jornada);
  for (const j of jornadas) {
    const res = { jornada: j.nome, aparelho, tema, estado: 'passou', passos: [] };
    // Jornada com conta de teste só roda se a conta estiver cadastrada no ambiente (segredo, nunca no roteiro).
    const faltam = (j.requer_env || []).filter((v) => !process.env[v]);
    if (faltam.length) { res.estado = 'não rodou'; res.passos.push({ desc: 'Conta de teste', estado: 'falhou', erro: `falta ${faltam.join(', ')} (conta de teste não cadastrada)` }); resultados.push(res); continue; }
    const feitos = [];
    let nPrint = 0;
    const onde = (passo) => ({ jornada: j.nome, passo, aparelho, tema, url: page.url() });
    const despejar = (passo, evid) => {
      for (const p of pendentes) achados.push({ ...p, onde: onde(passo), passos: [...feitos], evidencia: evid, esperado: p.esperado || 'Nenhum erro.' });
      pendentes = [];
    };
    const tirarPrint = async (nome, cheia = true) => {
      nPrint++;
      const arq = path.join(pastaPrints, `${slug(j.nome)}-${String(nPrint).padStart(2, '0')}-${slug(nome)}-${aparelho}-${tema}.png`);
      await page.screenshot({ path: arq, fullPage: cheia, animations: 'disabled' }).catch(async () => page.screenshot({ path: arq }));
      return arq;
    };
    for (let i = 0; i < (j.passos || []).length; i++) {
      const p = j.passos[i];
      const desc = descreverPasso(p);
      const t0 = Date.now();
      let evid = null;
      try {
        if (p.abrir !== undefined) {
          const destino = urlDe(base, p.abrir);
          esperado = p.status_esperado !== undefined ? { status: Number(p.status_esperado), url: semHash(new URL(destino).href) } : null;
          let resp;
          try {
            resp = await page.goto(destino, { waitUntil: 'domcontentloaded', timeout: 30000 });
          } catch (e) {
            // ERR_ABORTED: a tela ainda estava indo para outro lugar (clique anterior). Espera e tenta de novo uma vez.
            if (!String(e.message).includes('ERR_ABORTED')) throw e;
            await page.waitForLoadState('load', { timeout: 10000 }).catch(() => {});
            resp = await page.goto(destino, { waitUntil: 'domcontentloaded', timeout: 30000 });
          }
          // Página que responde 404 ou 500 não "abriu": o usuário vê uma tela de erro.
          const st = resp?.status() ?? 200;
          // Página que DEVE dar erro (ex.: orçamento com token inválido): o roteiro diz "status_esperado": 404 no passo (2026-10-24).
          if (p.status_esperado !== undefined) {
            if (st !== Number(p.status_esperado)) { const err = new Error(`Esperava a resposta ${p.status_esperado} e veio ${st} em ${destino}`); err.sev = 'S2'; throw err; }
          } else if (st >= 400) { const err = new Error(`A página respondeu ${st} (${st === 404 ? 'não existe' : 'erro do servidor'}) em ${destino}`); err.sev = 'S1'; throw err; }
          // Recurso de fora que não responde (fonte, rastreador) não pode travar o teste: espera a carga até 10 s.
          await page.waitForLoadState('load', { timeout: 10000 }).catch(() => ambiente.push(`a carga completa de ${page.url()} passou de 10 s`));
          await page.waitForLoadState('networkidle', { timeout: 5000 }).catch(() => {});
          const tempo = await medirTempo(page);
          res.tempo = tempo;
          if (tempo.lcp > (roteiro.lcp_max_ms || 2500)) achados.push({ sev: 'S3', tipo: 'desempenho', titulo: `Tela demora para aparecer (LCP ${tempo.lcp} ms)`, onde: onde(desc), passos: [...feitos, desc], esperado: `LCP até ${roteiro.lcp_max_ms || 2500} ms`, obtido: `LCP ${tempo.lcp} ms; carga completa ${tempo.carga} ms` });
        } else if (p.clicar !== undefined) {
          const el = localizar(page, p.clicar);
          await el.waitFor({ state: 'visible' });
          const rotulo = (await el.getAttribute('aria-label').catch(() => null)) || (await el.innerText().catch(() => '')) || nomeAlvo(p.clicar);
          const perigo = palavraPerigosa(rotulo, seg.palavras_liberadas || []);
          // Com "autorizado": true o roteiro toca mesmo assim (ex.: conferir a validação de um formulário);
          // gravar de verdade continua barrado pela guarda de rede, a não ser que o roteiro permita escrita.
          if (perigo && !p.autorizado) {
            barrados.push({ onde: onde(desc), motivo: `botão com "${perigo}" (ação real)`, alvo: rotulo.slice(0, 60) });
            res.passos.push({ desc, estado: 'barrado pela guarda' });
            feitos.push(desc + ' [barrado pela guarda]');
            continue;
          }
          await el.scrollIntoViewIfNeeded().catch(() => {});
          if (await el.isDisabled().catch(() => false)) throw new Error(`O botão ${nomeAlvo(p.clicar)} está desativado (não responde ao toque)`);
          if (aparelho === 'celular') await el.tap(); else await el.click();
          await page.waitForLoadState('networkidle', { timeout: 5000 }).catch(() => {});
          await page.waitForTimeout(p.pausa ?? 400);
        } else if (p.digitar !== undefined) {
          const el = localizar(page, p.digitar.campo);
          await el.waitFor({ state: 'visible' });
          if (p.digitar.limpar !== false) await el.fill('');
          await el.pressSequentially(valor(p.digitar.texto), { delay: p.digitar.lento ? 60 : 15 });
        } else if (p.tecla !== undefined) {
          await page.keyboard.press(p.tecla);
          await page.waitForTimeout(300);
        } else if (p.escolher !== undefined) {
          await localizar(page, p.escolher.campo).selectOption({ label: p.escolher.opcao });
        } else if (p.marcar !== undefined) {
          await localizar(page, p.marcar).check();
        } else if (p.passar_mouse !== undefined) {
          await localizar(page, p.passar_mouse).hover();
        } else if (p.rolar !== undefined) {
          if (p.rolar === 'fim') await page.evaluate(() => window.scrollTo(0, document.documentElement.scrollHeight));
          else if (p.rolar === 'topo') await page.evaluate(() => window.scrollTo(0, 0));
          else if (typeof p.rolar === 'number') await page.mouse.wheel(0, p.rolar);
          else await localizar(page, p.rolar).scrollIntoViewIfNeeded();
          await page.waitForTimeout(300);
        } else if (p.esperar !== undefined) {
          await page.waitForTimeout(Math.min(+p.esperar, LIMITE_ESPERA));
        } else if (p.esperar_texto !== undefined) {
          await page.getByText(p.esperar_texto, { exact: false }).filter({ visible: true }).first().waitFor({ state: 'visible' });
        } else if (p.voltar) {
          await page.goBack({ waitUntil: 'domcontentloaded' }).catch(() => {});
        } else if (p.conferir !== undefined) {
          const c = p.conferir;
          if (c.visivel) await localizar(page, c.visivel).waitFor({ state: 'visible', timeout: c.ate_ms || 5000 });
          if (c.nao_visivel) await localizar(page, c.nao_visivel).waitFor({ state: 'hidden', timeout: c.ate_ms || 5000 });
          if (c.texto) await page.getByText(c.texto, { exact: false }).filter({ visible: true }).first().waitFor({ state: 'visible', timeout: c.ate_ms || 5000 });
          if (c.url_contem && !page.url().includes(c.url_contem)) throw new Error(`O endereço é ${page.url()}, sem "${c.url_contem}"`);
          if (c.titulo_contem && !(await page.title()).includes(c.titulo_contem)) throw new Error(`O título da aba é "${await page.title()}"`);
          if (c.desativado && !(await localizar(page, c.desativado).isDisabled())) throw new Error(`${nomeAlvo(c.desativado)} está ativo`);
          if (c.ativo && (await localizar(page, c.ativo).isDisabled())) throw new Error(`${nomeAlvo(c.ativo)} está desativado`);
          if (c.campo_valor) { const v = await localizar(page, c.campo_valor.campo).inputValue(); if (v !== c.campo_valor.valor) throw new Error(`O campo tem "${mascarar(v)}"`); }
        } else if (p.print !== undefined) {
          evid = await tirarPrint(p.print, p.tela_cheia !== false);
          // Página longa: o print inteiro fica ilegível para quem avalia (a imagem é reduzida). Corta em partes
          // da altura da tela, até 4, para os agentes da família lerem (aprendido na primeira rodada com o MIDAS).
          const partes = [];
          const vp = page.viewportSize();
          const alt = await page.evaluate(() => document.documentElement.scrollHeight).catch(() => 0);
          if (p.tela_cheia !== false && vp && alt > vp.height * 1.6) {
            for (let k = 0; k < Math.min(4, Math.ceil(alt / vp.height)); k++) {
              const arq = evid.replace(/\.png$/, `-parte${k + 1}.png`);
              const ok = await page.screenshot({ path: arq, fullPage: true, animations: 'disabled', clip: { x: 0, y: k * vp.height, width: vp.width, height: Math.min(vp.height, alt - k * vp.height) } }).then(() => true).catch(() => false);
              if (ok) partes.push(path.relative(saida, arq));
            }
          }
          const nomeBase = path.basename(evid).replace(/^.*?-\d\d-/, '');
          const comp = comparar(evid, nomeBase);
          const txt = await textoVisivel(page);
          dossie.telas.push({ print: path.relative(saida, evid), partes, nome: p.print, jornada: j.nome, aparelho, tema, url: page.url(), titulo: await page.title(), texto_visivel: mascarar(txt), comparacao: comp });
          if (comp.estado === 'mudou' || comp.estado === 'tamanho mudou') achados.push({ sev: 'S4', tipo: 'visual', titulo: `Tela "${p.print}" mudou desde a linha de base`, onde: onde(desc), passos: [...feitos], esperado: 'Igual à linha de base, ou mudança de propósito nesta versão.', obtido: comp.estado === 'mudou' ? `${comp.pct}% dos pontos mudaram; diferença em ${comp.dif}` : `Tamanho era ${comp.antes}, agora ${comp.agora}`, evidencia: evid });
          if (p.checar !== false) for (const a of await checarTela(page, { onde: onde(desc), celular: aparelho === 'celular', regras, axe: !opc['sem-axe'] })) achados.push({ ...a, passos: [...feitos], evidencia: evid });
        } else if (p.explorar !== undefined) {
          await explorar(page, base, p.explorar || {}, onde(desc), aparelho, () => { const lista = pendentes; pendentes = []; return lista; }, tirarPrint);
        } else {
          throw new Error(`Passo que o kit não conhece: ${JSON.stringify(p)}`);
        }
        res.passos.push({ desc, estado: 'ok', ms: Date.now() - t0 });
      } catch (e) {
        if (p.opcional) { res.passos.push({ desc, estado: 'pulado (opcional)' }); feitos.push(desc); continue; }
        evid = await tirarPrint('falhou', false).catch(() => null);
        res.estado = 'falhou';
        res.passos.push({ desc, estado: 'falhou', erro: mascarar(String(e.message || e)).split('\n')[0].slice(0, 300) });
        achados.push({ sev: e.sev || 'S2', tipo: p.conferir ? 'resultado' : 'fluxo', titulo: p.conferir ? `O esperado não aconteceu: ${descreverPasso(p).replace(/^Conferir /, '')}` : `Não consegui: ${desc}`, onde: onde(desc), passos: [...feitos, desc], esperado: p.nota || (p.conferir ? 'Ver o que o passo confere.' : 'O passo funciona como um usuário faria.'), obtido: mascarar(String(e.message || e)).split('\n').slice(0, 2).join(' ').slice(0, 400), evidencia: evid });
        feitos.push(desc);
        despejar(desc, evid);
        break;
      }
      if (p.print === undefined) feitos.push(desc);
      despejar(desc, evid);
    }
    // Print final da jornada, sempre, para o relatório ter a última tela.
    if (res.estado === 'passou' && !(j.passos || []).slice(-1)[0]?.print) {
      const evid = await tirarPrint('fim').catch(() => null);
      if (evid) dossie.telas.push({ print: path.relative(saida, evid), nome: 'fim', jornada: j.nome, aparelho, tema, url: page.url(), titulo: await page.title(), texto_visivel: mascarar(await textoVisivel(page)) });
    }
    resultados.push(res);
  }
  for (const b of bloqueios) barrados.push({ onde: { aparelho, tema }, motivo: b.tipo === 'pagamento' ? 'endereço de pagamento' : `pedido ${b.metodo} (gravaria dados)`, alvo: b.url.slice(0, 160) });
  await contexto.close();
}

// Explorador: toca em tudo o que é seguro na tela e volta, procurando erro. É o "usuário curioso".
// A lista de candidatos é lida de novo a cada toque, porque voltar à página recria os elementos.
async function explorar(page, base, cfg, onde, aparelho, pegarErros, tirarPrint) {
  const inicio = page.url();
  const origem = new URL(inicio).origin;
  const max = Math.min(cfg.max_cliques || 20, 60);
  const vistos = new Set();
  let feitos = 0;
  for (let giro = 0; giro < max * 4 && feitos < max; giro++) {
    const candidatos = await page.evaluate(() => {
      document.querySelectorAll('[data-teseu]').forEach((e) => e.removeAttribute('data-teseu'));
      const els = [...document.querySelectorAll('a[href], button, [role="button"], [role="tab"], summary')];
      return els.map((el, i) => {
        el.setAttribute('data-teseu', String(i));
        const b = el.getBoundingClientRect();
        const st = getComputedStyle(el);
        return { i, texto: (el.getAttribute('aria-label') || el.innerText || el.getAttribute('title') || '').trim().replace(/\s+/g, ' ').slice(0, 60), href: el.getAttribute('href'), visivel: b.width > 0 && b.height > 0 && st.visibility !== 'hidden' && !el.disabled };
      }).filter((c) => c.visivel);
    });
    const c = candidatos.find((x) => !vistos.has(x.texto || x.href || `#${x.i}`));
    if (!c) break;
    vistos.add(c.texto || c.href || `#${c.i}`);
    const perigo = palavraPerigosa(c.texto, seg.palavras_liberadas || []);
    if (perigo) { barrados.push({ onde, motivo: `explorador não toca em "${perigo}"`, alvo: c.texto }); continue; }
    if (c.href && /^(mailto:|tel:|whatsapp:|sms:|intent:)/i.test(c.href)) { dossie.explorados.push({ texto: c.texto, resultado: `não toquei (abre ${c.href.split(':')[0]})` }); continue; }
    if (c.href && /^https?:/i.test(c.href) && !c.href.startsWith(origem)) { dossie.explorados.push({ texto: c.texto, resultado: `link externo, não segui: ${c.href.slice(0, 100)}` }); continue; }
    const el = page.locator(`[data-teseu="${c.i}"]`);
    try {
      if (aparelho === 'celular') await el.tap({ timeout: 3000 }); else await el.click({ timeout: 3000 });
      await page.waitForTimeout(500);
      feitos++;
      const erros = pegarErros();
      let res = 'ok';
      if (erros.length) {
        const evid = await tirarPrint(`explorar-${c.texto || 'item'}`, false);
        for (const e of erros) achados.push({ ...e, onde: { ...onde, passo: `Explorar: tocar em "${c.texto}"`, url: page.url() }, passos: [`Abrir ${inicio}`, `Tocar em "${c.texto}"`], esperado: 'Nenhum erro.', evidencia: evid });
        res = `${erros.length} erro(s)`;
      }
      dossie.explorados.push({ texto: c.texto, resultado: res, url: page.url() });
    } catch (e) {
      dossie.explorados.push({ texto: c.texto, resultado: 'não deu para tocar (coberto, fora da tela ou sumiu)' });
    }
    // Volta ao ponto de partida: fecha painel aberto e retorna se mudou de página.
    await page.keyboard.press('Escape').catch(() => {});
    if (page.url().split('#')[0] !== inicio.split('#')[0]) await page.goto(inicio, { waitUntil: 'domcontentloaded' }).catch(() => {});
  }
}

// ---------- principal ----------
const base = await resolverBase();
dossie.base = base;
dossie.aparelhos = aparelhos;
dossie.temas = temas;
dossie.familia = roteiro.familia || null;
console.log(`TESEU testando ${software} em ${base}`);
// No computador do Matheus não precisa baixar navegador: usa o Edge (todo Windows tem) ou o Chrome.
const qual = opc.navegador || process.env.TESEU_NAVEGADOR || 'chromium';
const canal = { edge: 'msedge', chrome: 'chrome' }[qual];
const navegador = await chromium.launch({ headless: !opc.mostrar, slowMo: opc.mostrar ? 150 : 0, channel: canal, executablePath: canal ? undefined : process.env.TESEU_CHROMIUM || undefined });
dossie.navegador = canal || 'chromium';
try {
  for (const ap of aparelhos) for (const te of temas) {
    console.log(`  ${ap} · ${te}`);
    await rodarCombinacao(navegador, base, ap, te);
  }
} finally {
  await navegador.close();
  if (servidor) servidor.close();
}
const final = escreverRelatorio({ saida, software, roteiro, base, aparelhos, temas, resultados, achados, barrados, ambiente: [...new Set(ambiente)], dossie, mascarar });
fs.writeFileSync(path.join(saida, 'dossie.json'), JSON.stringify(dossie, null, 2));
const hash = crypto.createHash('sha256').update(fs.readFileSync(caminhoRoteiro)).digest('hex').slice(0, 12);
fs.writeFileSync(path.join(saida, 'rodada.json'), JSON.stringify({ software, roteiro: path.basename(caminhoRoteiro), roteiro_sha256: hash, base, quando: dossie.quando, ...final.resumo }, null, 2));
console.log(`\n${final.resumo.linha}\nRelatório: ${path.join(saida, 'relatorio.md')}`);
process.exitCode = final.resumo.s1 + final.resumo.jornadas_falharam > 0 ? 1 : 0;
