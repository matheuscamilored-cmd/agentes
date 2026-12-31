// VIGIA · lado do servidor · v1.0 (31/12/2026) · Thomas, seção 22.1. Sem dependência: só o Node.
// Serve em Route Handler do Next.js, Server Action e função /api da Vercel. Nunca no navegador.
// Tudo aqui devolve o que registrar; quem grava é `anotar`, que chama public.vigia_registrar no banco.
import { createHmac, timingSafeEqual } from 'node:crypto';

// ---- 1. gravar sem atrapalhar -----------------------------------------------------------------------------
// `chamar(nome, argumentos)` é a função que fala com o banco com a chave do SERVIDOR.
// Ex.: (n, a) => supabaseServidor.rpc(n, a)     ou     (n, a) => sql`select public.vigia_registrar(...)`
export function criarVigia(chamar, { esperaMs = 1500 } = {}) {
  return async function anotar(tipo, { quem = null, onde = null, detalhe = {} } = {}) {
    let relogio;
    try {
      const r = await Promise.race([
        chamar('vigia_registrar', { p_tipo: tipo, p_quem: quem, p_onde: soCaminho(onde), p_detalhe: detalhe }),
        new Promise((_, nao) => { relogio = setTimeout(() => nao(new Error('demorou')), esperaMs); }),
      ]);
      if (r?.error) throw new Error(r.error.code ?? 'erro do banco');
      return true;
    } catch (e) {
      console.error('vigia: não gravou', tipo, String(e?.message).slice(0, 80)); // sem dado do pedido no log
      return false;                                                              // a vigia nunca derruba a rota
    } finally { clearTimeout(relogio); }
  };
}

export const soCaminho = (u) => {
  if (!u) return null;
  try { return new URL(u, 'http://x').pathname.slice(0, 120); } catch { return String(u).split('?')[0].slice(0, 120); }
};
// Na Vercel, x-forwarded-for é escrito por ela e quem visita não consegue trocar. Atrás de outro proxy, conferir.
export const enderecoDe = (cab) => 'ip:' + ((cab.get('x-real-ip') ?? cab.get('x-forwarded-for') ?? '').split(',')[0].trim().slice(0, 45) || '?');

// ---- 2. o pedido tem cara de ataque? ------------------------------------------------------------------------
const PORTAS = /(^|\/)(\.env|\.git\/|\.aws\/|\.ssh\/|\.vscode\/|wp-(login|admin|content|includes)|xmlrpc\.php|phpmyadmin|phpinfo|adminer|actuator\/|server-status|cgi-bin\/|vendor\/phpunit|_ignition\/|console\/|manager\/html|graphiql|swagger|api-docs|id_rsa|docker-compose|web\.config)|\.(sql|bak|old|swp|dump|env|pem|key)$|\.(php|asp|aspx|jsp|cgi)$/i;
const ROBOS = /sqlmap|nikto|nuclei|feroxbuster|gobuster|dirbuster|ffuf|wpscan|masscan|zgrab|acunetix|nessus|dirsearch|wfuzz|commix|xsstrike|trufflehog/i;
const INJECAO = /\bunion\b[\s\S]{0,40}\bselect\b|\b(pg_)?sleep\s*\(|\binformation_schema\b|\bpg_catalog\b|;\s*(drop|alter|truncate)\s+table|'\s*(or|and)\s*'?\d+'?\s*=\s*'?\d+|<script\b|\bon(error|load)\s*=|javascript:|\$\{jndi:|\{\{.{0,40}(constructor|__proto__|7\*7).{0,40}\}\}|(\.\.[\/\\]){2,}/i;

// Devolve { tipo, sinal } ou null. O texto que a pessoa mandou NÃO volta: só o nome do sinal.
export function olharPedido(url, cabecalhos) {
  const agente = cabecalhos?.get?.('user-agent') ?? '';
  if (ROBOS.test(agente)) return { tipo: 'busca_de_porta', sinal: 'programa de ataque' };
  let u; try { u = new URL(url, 'http://x'); } catch { return { tipo: 'busca_de_porta', sinal: 'endereço quebrado' }; }
  let caminho = u.pathname, busca = u.search;
  for (let i = 0; i < 2; i++) { try { caminho = decodeURIComponent(caminho); busca = decodeURIComponent(busca.replace(/\+/g, ' ')); } catch { break; } }
  if (PORTAS.test(caminho)) return { tipo: 'busca_de_porta', sinal: 'arquivo ou painel que não existe aqui' };
  if (INJECAO.test(caminho) || INJECAO.test(busca)) return { tipo: 'injecao_tentada', sinal: 'comando no endereço' };
  return null;
}
// É SINAL, não defesa: o texto passa por filtro fácil. Quem segura a injeção é o parâmetro na consulta.
export const temInjecao = (texto) => typeof texto === 'string' && INJECAO.test(texto.slice(0, 20_000));

// Campo que a tela nunca manda. Se veio, alguém montou o pedido à mão.
export function camposProibidos(corpo, proibidos = ['papel', 'role', 'is_admin', 'admin', 'permissions', 'permissoes', 'plan', 'plano', 'tenant_id', 'owner_id', 'dono_id', 'user_id', '__proto__', 'constructor']) {
  if (!corpo || typeof corpo !== 'object') return [];
  const nomes = new Set(proibidos.map((p) => p.toLowerCase())), achados = [], fila = [[corpo, 0]];
  while (fila.length && achados.length < 10) {
    const [o, fundo] = fila.pop();
    for (const k of Object.keys(o).slice(0, 500)) {
      if (nomes.has(k.toLowerCase())) achados.push(k);
      if (o[k] && typeof o[k] === 'object' && fundo < 5 && fila.length < 1000) fila.push([o[k], fundo + 1]);
    }
  }
  return achados;
}

// ---- 3. o que está saindo -------------------------------------------------------------------------------------
// A isca é uma linha de mentira na tabela de clientes. Nenhuma tela certa mostra essa linha: se ela aparece
// na resposta, a rota está entregando a tabela. Chamar com o texto já pronto, antes de responder.
export const saiuIsca = (texto, iscas) => iscas.some((i) => i && i.length >= 8 && texto.includes(i));
export const saiuDemais = (linhas, teto) => Array.isArray(linhas) && linhas.length > teto;

// ---- 4. a porta de mentira ---------------------------------------------------------------------------------------
// Rota que não existe no menu nem no código da tela (ex.: /painel-antigo), escrita no robots.txt como Disallow:
// quem respeita o robots não entra, quem procura brecha vai direto. Abrir uma vez é robô; mandar senha é gente.
export async function portaDeMentira(req, anotar) {
  const quem = enderecoDe(req.headers), onde = req.url;
  if (req.method === 'POST') await anotar('isca_tocada', { quem, onde, detalhe: { acao: 'mandou senha' } }); // a senha digitada não é lida nem guardada
  else await anotar('busca_de_porta', { quem, onde, detalhe: { sinal: 'porta de mentira' } });
  const pagina = `<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="robots" content="noindex"><title>Acesso restrito</title><form method="post"><label>Usuário <input name="u" autocomplete="off"></label><label>Senha <input name="s" type="password" autocomplete="off"></label><button>Entrar</button>${req.method === 'POST' ? '<p>Usuário ou senha não conferem.</p>' : ''}</form></html>`;
  return new Response(pagina, { status: req.method === 'POST' ? 401 : 200, headers: { 'content-type': 'text/html; charset=utf-8', 'cache-control': 'no-store', 'content-security-policy': "default-src 'none'; form-action 'self'; frame-ancestors 'none'" } });
}

// ---- 5. o aviso da Vercel (webhook de conta, planos Pro e Enterprise) ------------------------------------------------
export function assinaturaDaVercel(corpoCru, assinatura, segredo) {
  if (!segredo || segredo.length < 16) throw new Error('Falta o segredo do webhook da Vercel'); // sem segredo, recusa tudo
  const certa = createHmac('sha1', segredo).update(corpoCru).digest(), veio = Buffer.from(String(assinatura ?? ''), 'hex');
  return veio.length === certa.length && timingSafeEqual(veio, certa);
}
// `meus` = ids de usuário da Vercel que podem publicar.
export function lerAvisoDaVercel(ev, { meus = [] } = {}) {
  const p = ev?.payload ?? {}, projeto = p.project?.name ?? p.deployment?.name ?? p.project?.id ?? p.projectId ?? 'projeto', de = p.user?.id ?? null;
  const conhecido = meus.includes(de), onde = 'vercel/' + projeto;
  switch (ev?.type) {
    case 'project.env-variable.created': case 'project.env-variable.updated': case 'project.env-variable.deleted':
      return { tipo: 'variavel_mudou', onde, detalhe: { acao: ev.type.split('.').pop(), conhecido } };   // sempre avisa, mesmo sendo a conta dele
    case 'deployment.promoted': case 'deployment.rollback':
      return { tipo: conhecido ? 'publicacao' : 'publicacao_estranha', onde, detalhe: { acao: ev.type } };
    case 'deployment.created':
      return p.target === 'production' ? { tipo: conhecido ? 'publicacao' : 'publicacao_estranha', onde, detalhe: { acao: ev.type } } : null;
    case 'project.removed': case 'project.created': case 'domain.created':
      return { tipo: conhecido ? 'publicacao' : 'publicacao_estranha', onde, detalhe: { acao: ev.type } };
    case 'attack.detected':
      return { tipo: 'ataque_de_volume', onde, detalhe: { acao: ev.type } };
    default: return null;
  }
}
