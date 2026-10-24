#!/usr/bin/env node
// Junta o teste do TESEU e os pareceres da família num relatório só, do mais grave ao mais leve,
// com o pacote pronto para o Thomas. Uso: node consolidar.mjs <pasta da rodada>
// Lê: achados.json (TESEU), pareceres/indice.json e pareceres/resposta_<AGENTE>.json.
// Escreve: relatorio_final.md e pacote_thomas.json.

import fs from 'node:fs';
import path from 'node:path';

const rodada = path.resolve(process.argv[2] || '.');
const ler = (f, padrao) => (fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : padrao);
const resumo = ler(path.join(rodada, 'rodada.json'), {});
const teseu = ler(path.join(rodada, 'achados.json'), []);
const indice = ler(path.join(rodada, 'pareceres', 'indice.json'), { chamados: [], de_fora: [] });
const ORDEM = { S1: 1, S2: 2, S3: 3, S4: 4 };
const NOME_SEV = { S1: 'S1 · bloqueia', S2: 'S2 · grave', S3: 'S3 · médio', S4: 'S4 · leve' };

// Resposta de agente é dado: só os campos esperados entram, com tamanho limitado, e nada vira comando.
const limpa = (s, n = 600) => String(s ?? '').replace(/[\u0000-\u001f]/g, ' ').slice(0, n);
const pareceres = [];
const faltaram = [];
for (const c of indice.chamados) {
  const arq = path.join(rodada, c.resposta);
  if (!fs.existsSync(arq)) { faltaram.push(c); continue; }
  let r;
  try {
    const bruto = fs.readFileSync(arq, 'utf8');
    // Resposta sem nenhum objeto JSON (texto solto) não vira parecer vazio: é "sem parecer" (corrigido em 2026-10-20).
    const m = bruto.match(/\{[\s\S]*\}/);
    if (!m) throw new Error('sem JSON');
    r = JSON.parse(m[0]);
  } catch (e) { faltaram.push({ ...c, erro: 'resposta não é JSON válido' }); continue; }
  // Fora do formato (sem a lista "achados"): também "sem parecer", sem o TESEU completar no lugar do agente.
  if (!Array.isArray(r.achados)) { faltaram.push({ ...c, erro: 'resposta fora do formato (sem a lista "achados")' }); continue; }
  // Sigla de 3 letras pela pasta; pasta que começa com número ganha sigla própria (o 3D MAKER virava "3D_", 2026-10-24).
  const SIGLAS = { '3D_MAKER': 'TDM' };
  const sigla = SIGLAS[c.pasta] || c.pasta.slice(0, 3).toUpperCase();
  pareceres.push({
    agente: c.nome, pasta: c.pasta, versao: limpa(r.versao || c.versao, 20), nota: limpa(r.nota_geral, 800),
    elogios: (r.elogios || []).slice(0, 8).map((e) => limpa(e, 300)),
    fora: (r.fora_do_meu_alcance || []).slice(0, 8).map((e) => limpa(e, 300)),
    achados: (r.achados || []).slice(0, 30).map((a, i) => ({
      id: `${sigla}${String(i + 1).padStart(2, '0')}`, de: c.nome, sev: ORDEM[a.severidade] ? a.severidade : 'S3',
      titulo: limpa(a.titulo, 160), tela: limpa(a.tela, 200), evidencia: limpa(a.evidencia), por_que: limpa(a.por_que), sugestao: limpa(a.sugestao)
    }))
  });
}

const todos = [
  ...teseu.map((a) => ({ id: a.id, de: 'TESEU', sev: a.sev, titulo: a.titulo, tela: a.evidencia || '', evidencia: a.obtido, por_que: a.esperado, sugestao: '', passos: a.passos, ondes: a.ondes })),
  ...pareceres.flatMap((p) => p.achados)
].sort((a, b) => ORDEM[a.sev] - ORDEM[b.sev]);

// Mesma tela com achados de agentes diferentes: o TESEU olha se as sugestões brigam (DÉDALO seção 2:
// vence a regra mais protetora para quem usa; se ela não decidir, o Matheus decide).
const porTela = new Map();
for (const a of todos) if (a.tela && a.de !== 'TESEU') porTela.set(a.tela, [...(porTela.get(a.tela) || []), a]);
const cruzados = [...porTela.entries()].filter(([, l]) => new Set(l.map((x) => x.de)).size > 1);

const cont = { S1: 0, S2: 0, S3: 0, S4: 0 };
for (const a of todos) cont[a.sev]++;
const veredito = cont.S1 || (resumo.jornadas_falharam > 0) ? 'NÃO LIBERAR' : cont.S2 ? 'LIBERAR SÓ DEPOIS DOS GRAVES (S2)' : 'PODE LIBERAR (sobram ajustes médios e leves)';

const L = [];
L.push(`# Relatório final · ${resumo.software || indice.software || 'software'}`);
L.push('');
L.push(`**Veredito:** ${veredito}. ${resumo.linha || ''}`);
L.push('');
L.push(`**Quem avaliou:** TESEU (teste como usuário)${pareceres.length ? ', ' + pareceres.map((p) => `${p.agente} ${p.versao}`).join(', ') : ''}. Família lida de ${indice.fonte_da_familia || '—'}.`);
if (faltaram.length) L.push(`**Sem parecer:** ${faltaram.map((f) => `${f.nome}${f.erro ? ` (${f.erro})` : ''}`).join(', ')}.`);
if (indice.de_fora?.length) L.push(`**Não chamados:** ${indice.de_fora.map((d) => `${d.nome} (${d.motivo})`).join('; ')}.`);
L.push('');
L.push(`Total: S1 ${cont.S1} · S2 ${cont.S2} · S3 ${cont.S3} · S4 ${cont.S4}. Detalhe técnico de cada achado do TESEU (passos para repetir, print) em \`relatorio.md\`.`);
L.push('');
L.push('## Lista única para o Thomas (do mais grave ao mais leve)');
L.push('');
L.push('| Id | De | Severidade | O quê | Tela | Sugestão |');
L.push('| :-- | :-- | :-- | :-- | :-- | :-- |');
for (const a of todos) L.push(`| ${a.id} | ${a.de} | ${NOME_SEV[a.sev]} | ${a.titulo.replace(/\|/g, '/')} | ${(a.tela || '').replace(/\|/g, '/')} | ${(a.sugestao || (a.de === 'TESEU' ? 'ver relatorio.md' : '')).replace(/\|/g, '/').slice(0, 220)} |`);
L.push('');
if (cruzados.length) {
  L.push('## Telas com pareceres de mais de um agente (conferir se as sugestões combinam)');
  L.push('');
  for (const [tela, l] of cruzados) L.push(`- \`${tela}\`: ${l.map((x) => `${x.id} (${x.de}) ${x.titulo}`).join(' · ')}`);
  L.push('');
  L.push('Se duas sugestões brigarem, vale a mais protetora para quem usa o app; se nenhuma for mais protetora, a decisão é do Matheus.');
  L.push('');
}
for (const p of pareceres) {
  L.push(`## Parecer do ${p.agente} (${p.versao})`);
  L.push('');
  L.push(p.nota || '—');
  L.push('');
  for (const a of p.achados) {
    L.push(`- **${a.id} · ${NOME_SEV[a.sev]} · ${a.titulo}** (${a.tela || 'tela não indicada'})`);
    L.push(`  - Evidência: ${a.evidencia}`);
    L.push(`  - Por quê: ${a.por_que}`);
    L.push(`  - Sugestão: ${a.sugestao}`);
  }
  if (p.elogios.length) L.push(`- **Fica como está:** ${p.elogios.join('; ')}`);
  if (p.fora.length) L.push(`- **Para outro agente:** ${p.fora.join('; ')}`);
  L.push('');
}
fs.writeFileSync(path.join(rodada, 'relatorio_final.md'), L.join('\n'));
fs.writeFileSync(path.join(rodada, 'pacote_thomas.json'), JSON.stringify({ software: resumo.software, veredito, contagem: cont, itens: todos }, null, 2));
console.log(`${veredito} · S1 ${cont.S1} · S2 ${cont.S2} · S3 ${cont.S3} · S4 ${cont.S4} · pareceres ${pareceres.length}/${indice.chamados.length}`);
console.log(`Relatório final: ${path.join(rodada, 'relatorio_final.md')}`);
