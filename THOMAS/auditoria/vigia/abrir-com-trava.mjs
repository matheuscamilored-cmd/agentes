// ABRIR COM TRAVA · v1.0 (31/12/2026) · Thomas, 13.1 e catálogo, item 12. Sem dependência: só o Node.
// Um arquivo de 42 KB pode virar 4,5 petabytes ao abrir (a "zip bomb"). .xlsx, .docx, .ods e .epub são zip por dentro.
// Aqui o limite vale para o que SAI, medido enquanto abre: o tamanho escrito no arquivo é só o que ele diz de si.
import { inflateRawSync, gunzipSync, inflateSync, brotliDecompressSync } from 'node:zlib';

export class ArquivoRecusado extends Error { constructor(motivo, texto) { super(texto); this.motivo = motivo; } }
const MB = 1024 * 1024;
export const LIMITES = { entrada: 8 * MB, arquivos: 400, cada: 48 * MB, soma: 96 * MB, vezes: 200, vezesAPartirDe: 10 * MB, zipDentro: false };
const nao = (motivo, texto) => { throw new ArquivoRecusado(motivo, texto); };

// Lê a lista do que tem dentro, sem abrir nada. Recusa o que já se vê que é armadilha.
export function listarZip(b, limites = {}) {
  const L = { ...LIMITES, ...limites };
  if (b.length > L.entrada) nao('grande', 'O arquivo é grande demais.');
  let fim = -1;
  for (let i = b.length - 22; i >= Math.max(0, b.length - 22 - 65_535); i--) if (b.readUInt32LE(i) === 0x06054b50) { fim = i; break; }
  if (fim < 0) nao('quebrado', 'O arquivo está danificado.');
  const total = b.readUInt16LE(fim + 10), tam = b.readUInt32LE(fim + 12), ini = b.readUInt32LE(fim + 16);
  if (total === 0xffff || ini === 0xffffffff) nao('zip64', 'Este tipo de arquivo não é aceito.');
  if (total > L.arquivos) nao('muitos', 'O arquivo tem itens demais dentro.');
  if (ini + tam > b.length) nao('quebrado', 'O arquivo está danificado.');
  const itens = []; let p = ini, soma = 0;
  for (let n = 0; n < total; n++) {
    if (p + 46 > b.length || b.readUInt32LE(p) !== 0x02014b50) nao('quebrado', 'O arquivo está danificado.');
    const marcas = b.readUInt16LE(p + 8), metodo = b.readUInt16LE(p + 10), comprimido = b.readUInt32LE(p + 20), aberto = b.readUInt32LE(p + 24);
    const ln = b.readUInt16LE(p + 28), le = b.readUInt16LE(p + 30), lc = b.readUInt16LE(p + 32), local = b.readUInt32LE(p + 42);
    const nome = b.toString('utf8', p + 46, p + 46 + ln);
    if (marcas & 1) nao('senha', 'Arquivo com senha não é aceito.');
    if (/(^|[\\/])\.\.([\\/]|$)|^[\\/]|^[a-z]:|\0/i.test(nome)) nao('caminho', 'O arquivo tenta gravar fora da pasta.');          // "zip slip"
    if (!L.zipDentro && /\.(zip|7z|rar|gz|tgz|bz2|xz|jar)$/i.test(nome)) nao('aninhado', 'Arquivo comprimido dentro de outro não é aceito.');
    if (aberto > L.cada) nao('bomba', 'O arquivo fica grande demais ao abrir.');
    soma += aberto; if (soma > L.soma) nao('bomba', 'O arquivo fica grande demais ao abrir.');
    itens.push({ nome, metodo, comprimido, aberto, local }); p += 46 + ln + le + lc;
  }
  // A bomba de 2019 faz dezenas de itens apontarem para o MESMO pedaço. Num zip honesto, eles nunca se sobrepõem.
  const ordem = [...itens].sort((x, y) => x.local - y.local);
  for (let i = 0; i < ordem.length; i++) {
    const proximo = ordem[i + 1]?.local ?? ini;
    if (ordem[i].local + 30 + ordem[i].comprimido > proximo) nao('sobreposto', 'O arquivo foi montado para travar o sistema.');
  }
  return itens;
}

// Abre só os itens escolhidos. O saldo é um só para o arquivo inteiro: abrir a mesma aba 12 vezes gasta 12 vezes.
export function abrirZip(b, escolher = () => true, limites = {}) {
  const L = { ...LIMITES, ...limites }, saida = new Map(); let saldo = L.soma;
  for (const e of listarZip(b, L)) {
    if (e.nome.endsWith('/') || !escolher(e.nome)) continue;
    if (e.local + 30 > b.length || b.readUInt32LE(e.local) !== 0x04034b50) nao('quebrado', 'O arquivo está danificado.');
    const ini = e.local + 30 + b.readUInt16LE(e.local + 26) + b.readUInt16LE(e.local + 28), dados = b.subarray(ini, ini + e.comprimido);
    const teto = Math.min(L.cada, saldo); let aberto;
    if (e.metodo === 0) aberto = dados; else if (e.metodo === 8) aberto = comTeto(inflateRawSync, dados, teto); else nao('metodo', 'Este tipo de compressão não é aceito.');
    if (aberto.length > L.vezesAPartirDe && aberto.length > e.comprimido * L.vezes) nao('bomba', 'O arquivo cresce demais ao abrir.');
    if (!L.zipDentro && aberto.length > 4 && aberto.readUInt32LE(0) === 0x04034b50) nao('aninhado', 'Arquivo comprimido dentro de outro não é aceito.');   // pelo conteúdo, não pelo nome
    if ((saldo -= aberto.length) < 0) nao('bomba', 'O arquivo fica grande demais ao abrir.');
    saida.set(e.nome, aberto);
  }
  return saida;
}

function comTeto(fn, dados, teto) {
  try { return fn(dados, { maxOutputLength: Math.max(1, teto) }); }
  catch (e) { return e?.code === 'ERR_BUFFER_TOO_LARGE' ? nao('bomba', 'O arquivo fica grande demais ao abrir.') : nao('quebrado', 'O arquivo está danificado.'); }
}
// O mesmo cuidado para o que chega comprimido pela rede (corpo gzip ou br de webhook, planilha, backup).
export function descomprimir(dados, formato, teto = 10 * MB) {
  const fn = { gzip: gunzipSync, deflate: inflateSync, br: brotliDecompressSync }[formato] ?? nao('metodo', 'Este tipo de compressão não é aceito.');
  return comTeto(fn, dados, teto);
}

// Depois de abrir vem a segunda armadilha: procurar <row>...</row> com expressão regular "preguiçosa" num texto sem
// nenhum </row> faz o servidor reler tudo a cada <row> (dobrar o arquivo = quatro vezes o tempo). Este corta numa passada só.
export function* blocos(xml, nome, teto = 1_000_000) {
  const abre = '<' + nome, fecha = '</' + nome + '>'; let i = 0, n = 0;
  while ((i = xml.indexOf(abre, i)) >= 0) {
    const depois = xml.charCodeAt(i + abre.length);
    if (!(depois === 62 || depois === 47 || depois <= 32)) { i += abre.length; continue; }           // <rows não é <row
    const f = xml.indexOf('>', i); if (f < 0) return;
    if (++n > teto) nao('muitos', 'O arquivo tem linhas demais.');
    const atributos = xml.slice(i + abre.length, xml[f - 1] === '/' ? f - 1 : f);
    if (xml[f - 1] === '/') { yield { atributos, dentro: '' }; i = f + 1; continue; }
    const x = xml.indexOf(fecha, f + 1); if (x < 0) return;                                            // sem fechamento: acabou, não relê
    yield { atributos, dentro: xml.slice(f + 1, x) }; i = x + fecha.length;
  }
}
// XML de fora com <!DOCTYPE ou <!ENTITY é a "bomba do bilhão de risadas": recusar antes de ler.
export const xmlComArmadilha = (xml) => /<!(DOCTYPE|ENTITY)/i.test(xml);
