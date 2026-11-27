// PoC local: o "u" (id da pessoa) do cookie não é conferido com o token; o limite de 40 textos por hora usa esse "u".
const { sessaoDoPedido } = await import('/home/user/videomaker/api/_lib/sessao.js');
const futuro = Math.floor(Date.now() / 1000) + 3000;
for (const u of ['id-inventado-1', 'id-inventado-2']) {
  const valor = Buffer.from(JSON.stringify({ a: 'token-de-verdade-da-pessoa', r: 'refresh', e: futuro, u })).toString('base64url');
  const s = await sessaoDoPedido(new Request('https://estudio.example/api/dados?acao=escrever', { headers: { cookie: `__Host-estudio=${valor}` } }));
  console.log('cookie com u =', u, '-> sessao.u =', s.u, '(mesmo token: sessao.a =', s.a + ')');
}
