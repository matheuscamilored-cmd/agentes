// Motor leve do ULISSES: o Obscura (h4ckf0r0day/obscura, Apache-2.0) no lugar do Chromium, só para LER
// página pública. Nenhum código dele foi copiado: aqui ele só é aberto, conferido e fechado.
// Leitura do Thomas: THOMAS/auditorias/obscura/LEITURA_OBSCURA_2026_12_28.md
//
// Por que tão fechado: o Obscura roda o JavaScript da página no mesmo processo, sem a caixa de areia
// (sandbox) que o Chromium tem. Por isso ele nunca vê conta, escrita nem download.

import fs from 'node:fs';
import os from 'node:os';
import net from 'node:net';
import path from 'node:path';
import crypto from 'node:crypto';
import { spawn } from 'node:child_process';

export const OBSCURA = {
  versao: '0.3.0',
  // SHA-256 do executável de dentro do pacote oficial (obscura-x86_64-<sistema>), tirado depois de o
  // pacote bater com o SHA256SUMS da release. Versão nova só entra aqui depois de relida.
  sha256: {
    linux: 'c457242eb91f7c10fbadbc3808f1b21f4f16d35e4fd74a97afa8a60f038d7af6',
    win32: 'd439aac502654ccd8ed1632676f83e8ffd1815c0d5a676976c9059be138571fe'
  }
};

// O Obscura se apresenta como Chrome do Windows mesmo no Linux. A casa não finge ser pessoa (inegociável 4).
// Sem "HeadlessChrome" aqui: o Playwright, ao ver esse nome, pede um comando que o Obscura não tem.
export const IDENTIDADE = 'Mozilla/5.0 (compatible; ULISSES/1.4; navegador automatico) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/143.0.0.0 Safari/537.36';

const LOCAIS = ['127.0.0.1', 'localhost'];

export function caminhoDoObscura() {
  return process.env.ULISSES_OBSCURA || path.join(os.homedir(), '.ulisses', 'obscura', process.platform === 'win32' ? 'obscura.exe' : 'obscura');
}

// O que o motor leve recusa. Devolve o motivo, ou null quando o pedido cabe nele.
export function recusaDoMotorLeve(roteiro, opc = {}) {
  const seg = roteiro.seguranca || {};
  if (opc.estado) return 'conta logada (--estado)';
  if (opc.mostrar) return 'janela aberta (--mostrar)';
  if (seg.permite_escrita || (seg.palavras_liberadas || []).length || (seg.login_permitido || []).length) return 'escrita, login ou palavra liberada';
  if (seg.baixar_permitido) return 'baixar arquivo';
  if ((roteiro.passos || []).some((p) => 'print' in p)) return 'print (o desenho da página sai diferente do Chromium e não serve de prova)';
  return null;
}

function conferirArquivo(arq) {
  if (!fs.existsSync(arq)) throw new Error(`motor leve não instalado (procurei em ${arq}). Rode sem "--motor leve" ou veja a base do ULISSES, parte G`);
  const esperado = OBSCURA.sha256[process.platform];
  if (!esperado) throw new Error(`motor leve sem versão conferida para ${process.platform}`);
  const real = crypto.createHash('sha256').update(fs.readFileSync(arq)).digest('hex');
  if (real !== esperado) throw new Error(`o arquivo do motor leve não é o Obscura ${OBSCURA.versao} que a casa conferiu: não vou abrir`);
}

function portaLivre() {
  return new Promise((ok, erro) => {
    const s = net.createServer();
    s.once('error', erro);
    s.listen(0, '127.0.0.1', () => { const { port } = s.address(); s.close(() => ok(port)); });
  });
}

// Abre o Obscura só para este roteiro e devolve { navegador, fechar }.
export async function abrirMotorLeve(chromium, { dominios = [], proxy } = {}) {
  const arq = caminhoDoObscura();
  conferirArquivo(arq);
  const porta = await portaLivre();
  const senha = crypto.randomBytes(32).toString('hex'); // outro programa do PC não comanda este navegador
  // Rede interna fica fechada (é o padrão dele); só abre quando o pedido é um endereço deste computador.
  const local = dominios.length > 0 && dominios.every((d) => LOCAIS.includes(d));
  const args = ['serve', '--quiet', '--port', String(porta), '--user-agent', IDENTIDADE];
  if (local) args.push('--allow-private-network');
  else if (proxy) args.push('--proxy', proxy);
  // Só o necessário do ambiente: nenhuma chave ou token da sessão passa para o programa de fora.
  const env = { OBSCURA_CDP_TOKEN: senha };
  for (const k of ['PATH', 'SystemRoot', 'TEMP', 'TMP', 'TMPDIR', 'HOME', 'USERPROFILE', 'SSL_CERT_FILE', 'SSL_CERT_DIR']) if (process.env[k]) env[k] = process.env[k];
  const processo = spawn(arq, args, { env, stdio: 'ignore', windowsHide: true });
  let caiu = null;
  processo.once('error', (e) => { caiu = e.message; });
  processo.once('exit', (c) => { caiu ??= `saiu com código ${c}`; });
  const matar = () => { if (processo.exitCode === null) processo.kill(); };
  process.once('exit', matar);
  const encerrar = () => { process.removeListener('exit', matar); matar(); };
  const limite = Date.now() + 10000;
  let ultimo;
  while (!caiu && Date.now() < limite) {
    try {
      const navegador = await chromium.connectOverCDP(`http://127.0.0.1:${porta}`, { headers: { Authorization: `Bearer ${senha}` } });
      return { navegador, fechar: async () => { await navegador.close().catch(() => {}); encerrar(); } };
    } catch (e) { ultimo = e; await new Promise((r) => setTimeout(r, 100)); }
  }
  encerrar();
  throw new Error(`motor leve não abriu: ${caiu || String(ultimo?.message || ultimo).split('\n')[0]}`);
}
