#!/usr/bin/env node
// OLHO DE FORA · v1.0 (31/12/2026) · Thomas, seção 22.1. Vê o sistema como um estranho vê e compara com a última vez.
// Uso:  node olho-de-fora.mjs sites.json            confere; sai com 1 se algo mudou
//       node olho-de-fora.mjs sites.json --aceitar  guarda o que está no ar como o normal
// Só LÊ endereços seus que estão no sites.json. Nunca mostra dado: diz o nome da tabela e quantas linhas vieram.
// sites.json: [{ "nome":"Loja Exemplo", "url":"https://...", "scripts":["js.stripe.com"], "isca":"/painel-antigo", "privadas":["/api/admin"],
//                "supabase":{ "url":"https://x.supabase.co", "chaveEm":"LOJA_CHAVE_PUBLICA", "tabelas":["perfis"] } }]
import { readFileSync, writeFileSync, existsSync } from 'node:fs';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
import tls from 'node:tls';

const resumo = (t) => createHash('sha256').update(t).digest('hex').slice(0, 16);
const pedir = (u, o = {}) => fetch(u, { redirect: 'manual', signal: AbortSignal.timeout(15_000), ...o, headers: { 'user-agent': 'olho-de-fora/1.0', ...o.headers } });

export function olharPagina(html, cab, dono) {
  const fora = new Set(), miolo = [];
  for (const m of html.matchAll(/<(script|iframe|link|form)\b([^>]{0,2000})>/gi)) {
    const alvo = m[2].match(/\b(?:src|href|action)\s*=\s*["']?([^"'\s>]+)/i)?.[1];
    if (m[1].toLowerCase() === 'link' && !/rel\s*=\s*["']?(stylesheet|preload|modulepreload)/i.test(m[2])) continue;
    if (alvo) { try { const u = new URL(alvo, dono); if (u.host !== new URL(dono).host) fora.add(m[1].toLowerCase() + ':' + u.host); } catch { fora.add('endereço quebrado'); } }
  }
  for (const m of html.matchAll(/<script\b([^>]{0,2000})>/gi)) {
    if (/\bsrc\s*=/i.test(m[1]) || /type\s*=\s*["']?application\/(ld\+)?json/i.test(m[1])) continue;
    const ini = m.index + m[0].length, f = html.indexOf('</script', ini); miolo.push(html.slice(ini, f < 0 ? undefined : f).replace(/\b[0-9a-f]{8,}\b/gi, '#').trim());
  }
  return { fora: [...fora].sort(), miolo: resumo(miolo.join('\n')), titulo: (html.match(/<title[^>]*>([^<]{0,200})/i)?.[1] ?? '').trim(),
    csp: cab.has('content-security-policy'), hsts: cab.has('strict-transport-security') };
}

const certificado = (host) => new Promise((ok) => {
  const s = tls.connect({ host, port: 443, servername: host, timeout: 10_000 }, () => { const c = s.getPeerCertificate(); s.end(); ok({ quem: c.issuer?.O ?? '?', dias: Math.floor((Date.parse(c.valid_to) - Date.now()) / 864e5) }); });
  s.on('error', () => ok(null)); s.on('timeout', () => { s.destroy(); ok(null); });
});

export async function conferir(site, antes, env = process.env) {
  const avisos = [], diz = (tipo, texto) => avisos.push({ tipo, texto: `${site.nome}: ${texto}` });
  const u = new URL(site.url), local = /^(localhost|127\.0\.0\.1)$/.test(u.hostname);
  if (u.protocol !== 'https:' && !local) throw new Error('Só endereço https: ' + site.nome);
  let agora = null;
  try {
    const r = await pedir(site.url);
    if (r.status >= 300 && r.status < 400) { const para = new URL(r.headers.get('location') ?? '/', site.url).host; if (para !== u.host) diz('pagina_mudou', 'a página manda o visitante para ' + para); }
    else if (r.status >= 500) diz('bloco_perdido', 'a página respondeu ' + r.status);
    agora = olharPagina((await r.text()).slice(0, 5_000_000), r.headers, site.url);
    if (!local) agora.cert = await certificado(u.hostname);
  } catch (e) { diz('bloco_perdido', 'não abriu (' + (e.cause?.code ?? e.name) + ')'); }
  if (agora) {
    const conhecidos = new Set([...(antes?.fora ?? []).map((x) => x), ...(site.scripts ?? []).flatMap((h) => ['script:' + h, 'iframe:' + h, 'form:' + h, 'link:' + h])]);
    for (const f of agora.fora) if (!conhecidos.has(f)) diz('pagina_mudou', 'apareceu ligação com um endereço novo: ' + f);
    if (antes) {
      if (antes.titulo !== agora.titulo) diz('pagina_mudou', 'o título mudou');
      if (antes.miolo !== agora.miolo) diz('bloco_perdido', 'mudou programa escrito dentro da página (normal depois de publicar)');
      for (const k of ['csp', 'hsts']) if (antes[k] && !agora[k]) diz('bloco_perdido', 'sumiu a proteção ' + k.toUpperCase());
      if (antes.cert && agora.cert && antes.cert.quem !== agora.cert.quem) diz('certificado_novo', 'o certificado agora é de ' + agora.cert.quem);
    }
    if (agora.cert && agora.cert.dias < 10) diz('bloco_perdido', `o certificado vence em ${agora.cert.dias} dias`);
  }
  for (const rota of site.privadas ?? []) { try { const r = await pedir(new URL(rota, site.url)); await r.body?.cancel(); if (r.status >= 200 && r.status < 300) diz('porta_abriu', `${rota} abriu sem entrar`); } catch { /* fora do ar já foi dito */ } }
  if (site.isca) { try { const r = await pedir(new URL(site.isca, site.url)); await r.body?.cancel(); if (r.status !== 200) diz('bloco_perdido', 'a porta de mentira sumiu'); } catch { /* idem */ } }
  const sb = site.supabase, chave = sb && env[sb.chaveEm];
  if (sb && !chave) diz('bloco_perdido', 'falta a variável ' + sb.chaveEm + ', o banco não foi conferido');
  if (chave) for (const t of sb.tabelas) {
    if (!/^[a-z_][a-z0-9_]*$/i.test(t)) throw new Error('Nome de tabela estranho');
    try {
      const r = await pedir(`${sb.url}/rest/v1/${t}?select=*&limit=1`, { headers: { apikey: chave, ...(chave.startsWith('ey') ? { authorization: 'Bearer ' + chave } : {}) } });
      const c = r.ok ? await r.json() : []; if (!r.ok) await r.body?.cancel().catch(() => {});
      if (Array.isArray(c) && c.length) diz('porta_abriu', `a tabela ${t} abriu sem entrar`);
    } catch { diz('bloco_perdido', `não consegui conferir a tabela ${t}`); }
  }
  return { agora, avisos };
}

if (import.meta.url === pathToFileURL(process.argv[1] ?? '').href) {
  const arq = process.argv[2]; if (!arq) { console.log('Uso: node olho-de-fora.mjs sites.json [--aceitar]'); process.exit(2); }
  const sites = JSON.parse(readFileSync(arq, 'utf8')), memoria = arq.replace(/\.json$/, '') + '.visto.json', visto = existsSync(memoria) ? JSON.parse(readFileSync(memoria, 'utf8')) : {};
  const aceitar = process.argv.includes('--aceitar'); let ruim = 0;
  for (const s of sites) {
    const { agora, avisos } = await conferir(s, visto[s.nome]);
    if (agora && (aceitar || !visto[s.nome])) visto[s.nome] = agora;
    for (const a of avisos) { console.log(`${a.tipo}\t${a.texto}`); ruim++; }
    if (!avisos.length) console.log(`ok\t${s.nome}: nada fora do lugar`);
  }
  writeFileSync(memoria, JSON.stringify(visto, null, 1)); process.exit(ruim && !aceitar ? 1 : 0);
}
