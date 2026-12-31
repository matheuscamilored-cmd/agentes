import test from 'node:test'; import assert from 'node:assert/strict'; import { createServer } from 'node:http'; import { createHmac } from 'node:crypto';
import { deflateRawSync, gzipSync, brotliCompressSync } from 'node:zlib'; import { readFileSync } from 'node:fs';
import * as V from './vigia.mjs'; import * as Z from './abrir-com-trava.mjs'; import { conferir, olharPagina } from './olho-de-fora.mjs';
const cab = (o = {}) => new Headers(o);

// Zip montado à mão: dá para mentir o tamanho, sobrepor e pôr nome malvado.
function zip(itens, { mentir = {}, mesmoLugar = false } = {}) {
  const partes = [], dir = []; let pos = 0, primeiro = null;
  for (const [nome, dado] of itens) {
    const n = Buffer.from(nome), c = deflateRawSync(dado, { level: 9 }), l = Buffer.alloc(30); l.writeUInt32LE(0x04034b50, 0); l.writeUInt16LE(8, 8); l.writeUInt32LE(c.length, 18); l.writeUInt32LE(dado.length, 22); l.writeUInt16LE(n.length, 26);
    const d = Buffer.alloc(46); d.writeUInt32LE(0x02014b50, 0); d.writeUInt16LE(8, 10); d.writeUInt32LE(c.length, 20); d.writeUInt32LE(mentir[nome] ?? dado.length, 24); d.writeUInt16LE(n.length, 28); d.writeUInt32LE(mesmoLugar && primeiro !== null ? primeiro : pos, 42);
    dir.push(d, n); if (!mesmoLugar || primeiro === null) { primeiro ??= pos; partes.push(l, n, c); pos += 30 + n.length + c.length; }
  }
  const cd = Buffer.concat(dir), f = Buffer.alloc(22); f.writeUInt32LE(0x06054b50, 0); f.writeUInt16LE(itens.length, 8); f.writeUInt16LE(itens.length, 10); f.writeUInt32LE(cd.length, 12); f.writeUInt32LE(pos, 16);
  return Buffer.concat([...partes, cd, f]);
}
const motivo = (fn) => { try { fn(); return 'abriu'; } catch (e) { return e.motivo ?? 'erro ' + e.message; } };
const zeros = Buffer.alloc(120 * 1024 * 1024);

test('zip honesto abre e o texto confere', () => { const s = Z.abrirZip(zip([['xl/a.xml', Buffer.from('<row>1</row>')], ['b.txt', Buffer.from('oi')]])); assert.equal(s.get('b.txt').toString(), 'oi'); });
test('bomba que confessa o tamanho', () => assert.equal(motivo(() => Z.abrirZip(zip([['a.xml', zeros]]))), 'bomba'));
test('bomba que mente o tamanho é parada no meio, sem encher a memória', () => { const b = zip([['a.xml', zeros]], { mentir: { 'a.xml': 1000 } }), antes = process.memoryUsage().arrayBuffers; assert.equal(motivo(() => Z.abrirZip(b)), 'bomba'); assert.ok(process.memoryUsage().arrayBuffers - antes < 60 * 1024 * 1024); });
test('muitos arquivos que só somados estouram', () => { const p = Buffer.alloc(20 * 1024 * 1024, 'ab'); assert.equal(motivo(() => Z.abrirZip(zip([1, 2, 3, 4, 5, 6].map((i) => [i + '.xml', p]), { mentir: { '5.xml': 1, '6.xml': 1 } }))), 'bomba'); });
test('cresce demais para o tamanho que tem', () => assert.equal(motivo(() => Z.abrirZip(zip([['a.xml', zeros.subarray(0, 30 * 1024 * 1024)]]))), 'bomba'));
test('itens que apontam para o mesmo pedaço', () => assert.equal(motivo(() => Z.abrirZip(zip([['a', Buffer.from('x'.repeat(99))], ['b', Buffer.from('x'.repeat(99))]], { mesmoLugar: true }))), 'sobreposto'));
test('zip dentro de zip, nome que foge da pasta e itens demais', () => {
  assert.equal(motivo(() => Z.abrirZip(zip([['dentro.ZIP', Buffer.from('x')]]))), 'aninhado');
  assert.equal(motivo(() => Z.abrirZip(zip([['foto.png', zip([['a', Buffer.from('x')]])]]))), 'aninhado', 'zip disfarçado de foto');
  for (const n of ['../../etc/x', '/etc/x', 'C:\\x', 'a/..\\..\\b']) assert.equal(motivo(() => Z.abrirZip(zip([[n, Buffer.from('x')]]))), 'caminho', n);
  assert.equal(motivo(() => Z.abrirZip(zip(Array.from({ length: 401 }, (_, i) => ['f' + i, Buffer.from('x')])))), 'muitos');
  assert.equal(motivo(() => Z.abrirZip(Buffer.from('não sou zip, sou um texto qualquer'))), 'quebrado'); });
test('nome com dois pontos seguidos no meio é normal', () => assert.equal(motivo(() => Z.abrirZip(zip([['vendas..2026.xml', Buffer.from('x')]]))), 'abriu'));
test('corpo comprimido da rede tem teto', () => { assert.equal(motivo(() => Z.descomprimir(gzipSync(zeros), 'gzip')), 'bomba'); assert.equal(motivo(() => Z.descomprimir(brotliCompressSync(zeros.subarray(0, 20 * 1024 * 1024), { params: { 1: 1 } }), 'br')), 'bomba'); assert.equal(Z.descomprimir(gzipSync('oi'), 'gzip').toString(), 'oi'); });
test('linhas sem fechamento: tempo não explode', () => { const t = Date.now(); assert.equal([...Z.blocos('<row>'.repeat(800_000), 'row')].length, 0); assert.ok(Date.now() - t < 1000); });
test('corta linhas certas, vazias e com atributo', () => { const r = [...Z.blocos('<rows><row r="1"><c>a</c></row><row r="2"/><row>b</row></rows>', 'row')]; assert.deepEqual(r.map((x) => x.dentro), ['<c>a</c>', '', 'b']); assert.equal(r[0].atributos, ' r="1"'); });
test('xml com armadilha', () => { assert.ok(Z.xmlComArmadilha('<?xml version="1.0"?><!DOCTYPE lolz [<!ENTITY lol "lol">]>')); assert.ok(!Z.xmlComArmadilha('<sheetData/>')); });

test('robô procurando porta', () => { for (const u of ['/.env', '/api/.git/config', '/wp-login.php', '/backup.sql', '/phpMyAdmin/', '/actuator/env', '/%2eenv']) assert.equal(V.olharPedido('https://x.test' + u, cab())?.tipo, 'busca_de_porta', u); assert.equal(V.olharPedido('https://x.test/', cab({ 'user-agent': 'sqlmap/1.8' })).tipo, 'busca_de_porta'); });
test('injeção no endereço, inclusive codificada duas vezes', () => { for (const q of ["?id=1' OR '1'='1", '?q=1 UNION ALL SELECT senha', '?a=%3Cscript%3Ealert(1)', '?p=..%2f..%2f..%2fetc', '?x=pg_sleep(5)', '?id=%2527%2520or%25201%253D1', '?t={{constructor.constructor(1)}}']) assert.equal(V.olharPedido('https://x.test/b' + q, cab())?.tipo, 'injecao_tentada', q); });
test('uso de verdade não é confundido', () => { for (const u of ['/', '/produtos?busca=select+de+cores', '/busca?q=union+jack', '/blog/como-usar-o-env', '/pedido/123?ordem=1', '/busca?q=Sant%27Ana+or%C3%A7amento', '/arquivo/environment', '/admin', '/busca?q=100%25+algod%C3%A3o', '/entrar?voltar=/painel']) assert.equal(V.olharPedido('https://x.test' + u, cab({ 'user-agent': 'Mozilla/5.0' })), null, u); });
test('o texto do ataque não volta no registro', () => { const r = V.olharPedido("https://x.test/a?cpf=12345678901' or '1'='1", cab()); assert.ok(!JSON.stringify(r).includes('123456')); });
test('campo que a tela nunca manda', () => { assert.deepEqual(V.camposProibidos({ nome: 'a', dados: { Role: 'admin' } }), ['Role']); assert.deepEqual(V.camposProibidos(JSON.parse('{"__proto__":{"x":1}}')), ['__proto__']); assert.deepEqual(V.camposProibidos({ nome: 'a', idade: 3 }), []); assert.deepEqual(V.camposProibidos(null), []); });
test('isca na resposta e resposta grande demais', () => { assert.ok(V.saiuIsca(JSON.stringify([{ e: 'helena.prado@exemplo.test' }]), ['helena.prado@exemplo.test'])); assert.ok(!V.saiuIsca('{}', ['', 'helena.prado@exemplo.test'])); assert.ok(V.saiuDemais(Array(201), 200)); assert.ok(!V.saiuDemais(Array(200), 200)); });
test('a porta de mentira: abrir é robô, mandar senha é gente, e a senha não é guardada', async () => {
  const v = [], a = async (t, d) => { v.push([t, d]); };
  assert.equal((await V.portaDeMentira(new Request('https://x.test/painel-antigo?x=1', { headers: { 'x-forwarded-for': '203.0.113.9' } }), a)).status, 200);
  const r = await V.portaDeMentira(new Request('https://x.test/painel-antigo', { method: 'POST', body: 'u=a&s=segredo123' }), a);
  assert.equal(r.status, 401); assert.deepEqual(v.map((x) => x[0]), ['busca_de_porta', 'isca_tocada']); assert.ok(!JSON.stringify(v).includes('segredo123')); assert.equal(v[0][1].quem, 'ip:203.0.113.9'); });
test('banco fora do ar ou lento: a rota segue', async () => { const e = console.error; console.error = () => {}; assert.equal(await V.criarVigia(async () => { throw new Error('x'); })('entrou'), false); assert.equal(await V.criarVigia(async () => ({ error: { code: '42501' } }))('entrou'), false); const t = Date.now(); assert.equal(await V.criarVigia(() => new Promise(() => {}), { esperaMs: 50 })('entrou'), false); assert.ok(Date.now() - t < 1000); console.error = e; });
test('o que vai para o banco perde o que vem depois do ?', async () => { let p; await V.criarVigia(async (_, a) => { p = a; return {}; })('sem_permissao', { onde: 'https://x.test/a/b?token=1' }); assert.equal(p.p_onde, '/a/b'); });
test('assinatura da Vercel', () => { const s = 'segredo-bem-comprido', c = '{"type":"x"}', ok = createHmac('sha1', s).update(c).digest('hex'); assert.ok(V.assinaturaDaVercel(c, ok, s)); assert.ok(!V.assinaturaDaVercel(c + ' ', ok, s)); assert.ok(!V.assinaturaDaVercel(c, undefined, s)); assert.ok(!V.assinaturaDaVercel(c, 'zz', s)); assert.throws(() => V.assinaturaDaVercel(c, ok, '')); });
test('avisos da Vercel', () => { const m = { meus: ['eu'] }, l = (type, p) => V.lerAvisoDaVercel({ type, payload: p }, m)?.tipo;
  assert.equal(l('project.env-variable.updated', { user: { id: 'eu' }, projectId: 'p' }), 'variavel_mudou'); assert.equal(l('deployment.created', { user: { id: 'eu' }, target: 'production', deployment: { name: 'z' } }), 'publicacao'); assert.equal(l('deployment.created', { user: { id: 'outro' }, target: 'production' }), 'publicacao_estranha'); assert.equal(l('deployment.created', { target: null }), undefined); assert.equal(l('deployment.promoted', {}), 'publicacao_estranha'); assert.equal(l('attack.detected', {}), 'ataque_de_volume'); assert.equal(V.lerAvisoDaVercel(null), null); });
test('todo tipo usado no código existe no SQL, com o que fazer', () => { const sql = readFileSync(new URL('./1-vigia.sql', import.meta.url), 'utf8'), js = readFileSync(new URL('./vigia.mjs', import.meta.url), 'utf8') + readFileSync(new URL('./olho-de-fora.mjs', import.meta.url), 'utf8');
  const usados = new Set([...js.matchAll(/(?:tipo: |anotar\(|diz\()(?:conhecido \? )?'([a-z_]+)'(?: : '([a-z_]+)')?/g)].flatMap((m) => [m[1], m[2]]).filter(Boolean)); assert.ok(usados.size >= 10); for (const t of usados) assert.match(sql, new RegExp(`\\('${t}',`), t); });

test('olho de fora: site normal, script novo, porta aberta e tabela aberta', async () => {
  let html = '<title>Loja</title><script src="/app.js"></script><script nonce="abcdef0123456789">var a=1</script>', cabec = { 'content-security-policy': "default-src 'self'" }, tabela = '[]', privada = 401;
  const srv = createServer((q, r) => { if (q.url.startsWith('/rest/v1/')) return r.end(tabela); if (q.url === '/api/admin') { r.statusCode = privada; return r.end('[]'); } if (q.url === '/painel-antigo') return r.end('x'); for (const k in cabec) r.setHeader(k, cabec[k]); r.end(html); }).listen(0, '127.0.0.1'); await new Promise((k) => srv.once('listening', k));
  const base = 'http://127.0.0.1:' + srv.address().port, site = { nome: 'T', url: base, isca: '/painel-antigo', privadas: ['/api/admin'], supabase: { url: base, chaveEm: 'K', tabelas: ['perfis'] } }, env = { K: 'sb_publishable_x' };
  const um = await conferir(site, undefined, env); assert.deepEqual(um.avisos, []);
  html = html.replace('abcdef0123456789', '0123456789abcdef'); assert.deepEqual((await conferir(site, um.agora, env)).avisos, [], 'nonce novo a cada visita não é mudança');
  html += '<script src="https://roubo.test/c.js"></script>'; cabec = {}; tabela = '[{"email":"a@b.c"}]'; privada = 200;
  const dois = (await conferir(site, um.agora, env)).avisos; assert.deepEqual(dois.map((a) => a.tipo).sort(), ['bloco_perdido', 'pagina_mudou', 'porta_abriu', 'porta_abriu']); assert.ok(!JSON.stringify(dois).includes('a@b.c'), 'nunca mostra o dado');
  srv.close(); assert.equal((await conferir(site, um.agora, env)).avisos[0].tipo, 'bloco_perdido'); });
test('olho de fora só aceita https', async () => { await assert.rejects(conferir({ nome: 'x', url: 'http://exemplo.test' })); });
test('formulário que manda para fora aparece', () => assert.deepEqual(olharPagina('<form action="https://roubo.test/p">', new Headers(), 'https://a.test/').fora, ['form:roubo.test']));
