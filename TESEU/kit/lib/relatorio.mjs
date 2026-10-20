// Relatório do TESEU no formato que o Thomas usa: o que quebrou, como repetir, o esperado e o obtido,
// com o print. Achados iguais em aparelhos ou temas diferentes viram um só, com a lista de onde aparecem.

import fs from 'node:fs';
import path from 'node:path';

const NOME_SEV = { S1: 'S1 · bloqueia o uso', S2: 'S2 · grave', S3: 'S3 · médio', S4: 'S4 · leve' };
const ORDEM = { S1: 1, S2: 2, S3: 3, S4: 4 };

export function agrupar(achados) {
  const mapa = new Map();
  for (const a of achados) {
    // Acessibilidade, toque e emoji repetem em toda tela: viram um achado só, com a lista das telas.
    const porRegra = ['acessibilidade', 'toque', 'regra-da-casa', 'texto'].includes(a.tipo);
    const chave = porRegra ? [a.tipo, a.titulo.replace(/\d+/g, '#')].join('|') : [a.tipo, a.titulo, (a.obtido || '').replace(/\d+/g, '#').slice(0, 160), a.onde?.jornada || ''].join('|');
    const onde = `${a.onde?.aparelho || '?'} · ${a.onde?.tema || '?'}`;
    const tela = a.onde?.jornada ? `${a.onde.jornada} → ${a.onde.passo || ''}` : '';
    if (!mapa.has(chave)) mapa.set(chave, { ...a, ondes: [onde], telas: tela ? [tela] : [], vezes: 1, obtidos: [a.obtido || ''] });
    else {
      const g = mapa.get(chave);
      g.vezes++;
      if (!g.ondes.includes(onde)) g.ondes.push(onde);
      if (tela && !g.telas.includes(tela)) g.telas.push(tela);
      // Junta os elementos diferentes que a mesma regra pegou (sem repetir).
      for (const parte of (a.obtido || '').split('; ')) if (parte && !g.obtidos.some((o) => o.includes(parte)) && g.obtidos.join('; ').length < 900) g.obtidos.push(parte);
      g.obtido = g.obtidos.join('; ');
      if (ORDEM[a.sev] < ORDEM[g.sev]) g.sev = a.sev;
    }
  }
  return [...mapa.values()].sort((x, y) => ORDEM[x.sev] - ORDEM[y.sev]);
}

export function escreverRelatorio({ saida, software, roteiro, base, aparelhos, temas, resultados, achados, barrados, ambiente, dossie, mascarar }) {
  const grupos = agrupar(achados).map((g, i) => ({ id: `T${String(i + 1).padStart(2, '0')}`, ...g }));
  const cont = { S1: 0, S2: 0, S3: 0, S4: 0 };
  for (const g of grupos) cont[g.sev]++;
  const falharam = resultados.filter((r) => r.estado === 'falhou').length;
  const naoRodaram = resultados.filter((r) => r.estado === 'não rodou').length;
  const rel = (p) => (p ? path.relative(saida, p).split(path.sep).join('/') : null);
  const veredito = cont.S1 || falharam ? 'NÃO LIBERAR: há jornada quebrada ou defeito que bloqueia o uso' : cont.S2 ? 'LIBERAR SÓ DEPOIS de corrigir os graves (S2)' : 'PODE LIBERAR do ponto de vista do teste (sobram itens médios ou leves)';
  const linha = `${software}: ${resultados.length - falharam - naoRodaram}/${resultados.length} jornadas passaram${naoRodaram ? ` (${naoRodaram} sem conta de teste)` : ''} · S1 ${cont.S1} · S2 ${cont.S2} · S3 ${cont.S3} · S4 ${cont.S4} · barrados pela guarda ${barrados.length}`;

  const L = [];
  L.push(`# Relatório do TESEU · ${software}`);
  L.push('');
  L.push(`- **Quando:** ${new Date(dossie.quando).toLocaleString('pt-BR', { timeZone: 'America/Sao_Paulo' })} (horário de São Paulo)`);
  L.push(`- **Onde:** ${base}${roteiro.versao_testada ? ` · versão ${roteiro.versao_testada}` : ''}`);
  L.push(`- **Como:** navegador Chromium automático (Playwright), como um usuário: toque no celular (390 px), mouse no computador (1440 px). Aparelhos: ${aparelhos.join(', ')}. Temas: ${temas.join(', ')}.`);
  L.push(`- **Veredito do teste:** ${veredito}.`);
  L.push(`- **Resumo:** ${linha}`);
  L.push('');
  const scriptsFora = ambiente.filter((a) => /\.js|supabase|jsdelivr|unpkg|cdnjs/.test(a));
  if (scriptsFora.length && grupos.some((g) => ['javascript', 'console'].includes(g.tipo))) {
    L.push(`> **Atenção:** ${scriptsFora.length} arquivo(s) de fora não carregaram neste ambiente de teste (lista em "O que este teste não cobre"). Os erros de JavaScript e de console abaixo podem ser efeito disso, não do app. Repita no site publicado antes de mandar ao Thomas.`);
    L.push('');
  }
  L.push('## Jornadas');
  L.push('');
  L.push('| Jornada | Aparelho | Tema | Resultado | Onde parou |');
  L.push('| :-- | :-- | :-- | :-- | :-- |');
  for (const r of resultados) {
    const parou = r.passos.find((p) => p.estado === 'falhou');
    L.push(`| ${r.jornada} | ${r.aparelho} | ${r.tema} | ${r.estado === 'passou' ? 'passou' : r.estado === 'não rodou' ? 'não rodou' : '**falhou**'} | ${parou ? `${parou.desc}: ${parou.erro}`.replace(/\|/g, '/') : '—'} |`);
  }
  L.push('');
  L.push('## Achados (do mais grave ao mais leve)');
  L.push('');
  if (!grupos.length) L.push('Nenhum defeito encontrado nas jornadas e checagens deste roteiro.');
  for (const g of grupos) {
    L.push(`### ${g.id} · ${NOME_SEV[g.sev]} · ${g.titulo}`);
    L.push('');
    L.push(`- **Tipo:** ${g.tipo} · **Onde:** ${g.onde?.jornada || '—'}, passo "${g.onde?.passo || '—'}" · ${g.ondes.join(', ')}${g.vezes > 1 ? ` (${g.vezes} vezes)` : ''}`);
    if (g.telas?.length > 1) L.push(`- **Telas:** ${g.telas.slice(0, 8).join(' · ')}${g.telas.length > 8 ? ` e mais ${g.telas.length - 8}` : ''}`);
    if (g.onde?.url) L.push(`- **Endereço:** ${g.onde.url}`);
    if (g.passos?.length) {
      L.push('- **Como repetir:**');
      g.passos.slice(-8).forEach((p, i) => L.push(`  ${i + 1}. ${mascarar(p)}`));
    }
    L.push(`- **Esperado:** ${g.esperado || '—'}`);
    L.push(`- **Obtido:** ${mascarar(g.obtido || '—').replace(/\n/g, ' ')}`);
    if (g.evidencia) L.push(`- **Print:** \`${rel(g.evidencia)}\``);
    L.push('');
  }
  L.push('## Barrado pela guarda (o teste não fez de propósito)');
  L.push('');
  if (!barrados.length) L.push('Nada foi barrado.');
  const vistos = new Set();
  for (const b of barrados) {
    const k = b.motivo + b.alvo;
    if (vistos.has(k)) continue;
    vistos.add(k);
    L.push(`- ${b.motivo}: ${mascarar(b.alvo)}`);
  }
  L.push('');
  L.push('## O que este teste não cobre');
  L.push('');
  L.push('- Pagamento, envio de mensagem, e-mail, publicação e exclusão de verdade (a guarda corta).');
  L.push('- Entrega real de notificação, e-mail e SMS; Safari e iPhone (o motor é o Chromium).');
  L.push('- Opinião de especialista (comunicação comercial, marca, motivação, lei): isso vem da rodada com a família (`familia.mjs`).');
  if (ambiente.length) {
    L.push(`- **Limite do ambiente** (a rede do teste bloqueou, não é defeito do app): ${ambiente.slice(0, 6).join('; ')}${ambiente.length > 6 ? ` e mais ${ambiente.length - 6}` : ''}.`);
  }
  L.push('');
  L.push('## Explorador (toques automáticos)');
  L.push('');
  const exp = dossie.explorados || [];
  if (!exp.length) L.push('O roteiro não pediu exploração.');
  else L.push(`${exp.length} elementos vistos; ${exp.filter((e) => e.resultado === 'ok').length} tocados sem erro; ${exp.filter((e) => /erro/.test(e.resultado)).length} com erro.`);
  L.push('');
  L.push('---');
  L.push('Arquivos desta rodada: `prints/` (todas as telas), `achados.json` (para o Thomas e para a consolidação), `dossie.json` (texto visível de cada tela, para a família de agentes).');
  fs.writeFileSync(path.join(saida, 'relatorio.md'), L.join('\n'));
  fs.writeFileSync(path.join(saida, 'achados.json'), JSON.stringify(grupos.map((g) => ({ ...g, evidencia: rel(g.evidencia), obtido: mascarar(g.obtido || ''), passos: (g.passos || []).map(mascarar) })), null, 2));
  return { resumo: { linha, s1: cont.S1, s2: cont.S2, s3: cont.S3, s4: cont.S4, jornadas: resultados.length, jornadas_falharam: falharam, barrados: barrados.length, veredito } };
}
