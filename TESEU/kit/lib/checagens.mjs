// Checagens automáticas que o TESEU faz em toda tela, sem o roteiro pedir.
// Cada achado sai com severidade S1 (bloqueia o uso), S2 (grave), S3 (médio) ou S4 (leve).

import AxeBuilder from '@axe-core/playwright';

// Roda dentro da página: mede o que um usuário sente e o leitor de tela não mostra.
function medirNaPagina({ celular, alvoMin, semEmoji }) {
  const r = { overflow: null, imagensQuebradas: [], alvosPequenos: [], emojis: [], textoCortado: [], semNome: [] };
  const doc = document.documentElement;
  const larg = window.innerWidth;
  if (doc.scrollWidth > larg + 1) {
    // Acha quem empurra a página para o lado.
    const culpados = [];
    for (const el of document.querySelectorAll('body *')) {
      const b = el.getBoundingClientRect();
      if (b.width > 0 && b.right > larg + 1 && getComputedStyle(el).position !== 'fixed') {
        culpados.push(descrever(el) + ` (vai até ${Math.round(b.right)} px)`);
        if (culpados.length >= 4) break;
      }
    }
    r.overflow = { largura: larg, conteudo: doc.scrollWidth, culpados };
  }
  for (const img of document.images) {
    if (img.complete && img.naturalWidth === 0 && img.getAttribute('src')) r.imagensQuebradas.push(img.getAttribute('src').slice(0, 120));
  }
  const clicaveis = document.querySelectorAll('a[href], button, [role="button"], input:not([type="hidden"]), select, textarea, [onclick], summary, label[for]');
  for (const el of clicaveis) {
    const b = el.getBoundingClientRect();
    const st = getComputedStyle(el);
    if (b.width === 0 || b.height === 0 || st.visibility === 'hidden' || st.display === 'none') continue;
    if (celular && (b.width < alvoMin || b.height < alvoMin) && el.tagName !== 'LABEL') {
      // Link dentro de texto corrido é exceção do WCAG 2.5.8.
      const emTexto = el.tagName === 'A' && el.parentElement && /^(P|LI|SPAN|SMALL)$/.test(el.parentElement.tagName);
      if (!emTexto) r.alvosPequenos.push(`${descrever(el)} ${Math.round(b.width)}x${Math.round(b.height)} px`);
    }
    const nome = (el.getAttribute('aria-label') || el.getAttribute('title') || el.innerText || el.value || el.getAttribute('placeholder') || '').trim();
    if (!nome && (el.tagName === 'BUTTON' || el.tagName === 'A') && !el.querySelector('img[alt]:not([alt=""])')) r.semNome.push(descrever(el));
  }
  if (semEmoji) {
    const re = /\p{Extended_Pictographic}/u;
    const andar = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT);
    let n;
    while ((n = andar.nextNode())) {
      const p = n.parentElement;
      if (!p || ['SCRIPT', 'STYLE', 'NOSCRIPT'].includes(p.tagName)) continue;
      const t = n.textContent;
      // © ® ™ e setas simples não contam como emoji.
      const m = [...t].filter((c) => re.test(c) && !'©®™↑↓←→↔'.includes(c));
      if (m.length && p.getClientRects().length) r.emojis.push(`${m.join('')} em "${t.trim().slice(0, 50)}"`);
      if (r.emojis.length >= 8) break;
    }
  }
  for (const el of document.querySelectorAll('h1,h2,h3,button,a,label,p,td,th,span')) {
    const st = getComputedStyle(el);
    if ((st.overflow === 'hidden' || st.textOverflow === 'ellipsis') && el.scrollWidth > el.clientWidth + 2 && el.clientWidth > 0 && el.innerText.trim()) {
      r.textoCortado.push(`${descrever(el)}: "${el.innerText.trim().slice(0, 40)}"`);
      if (r.textoCortado.length >= 6) break;
    }
  }
  return r;

  function descrever(el) {
    let s = el.tagName.toLowerCase();
    if (el.id) s += '#' + el.id;
    else if (el.classList.length) s += '.' + [...el.classList].slice(0, 2).join('.');
    const t = (el.getAttribute('aria-label') || el.innerText || '').trim().replace(/\s+/g, ' ').slice(0, 30);
    return t ? `${s} "${t}"` : s;
  }
}

export async function checarTela(page, ctx) {
  const achados = [];
  const onde = ctx.onde;
  const m = await page.evaluate(medirNaPagina, { celular: ctx.celular, alvoMin: ctx.regras.alvo_toque_min ?? 44, semEmoji: ctx.regras.sem_emoji !== false });
  if (m.overflow) achados.push({ sev: 'S3', tipo: 'layout', titulo: `Página rola para o lado em ${m.overflow.largura} px`, onde, obtido: `Conteúdo com ${m.overflow.conteudo} px numa tela de ${m.overflow.largura} px. Quem empurra: ${m.overflow.culpados.join('; ') || 'não achei'}`, esperado: 'Nenhuma rolagem lateral na página (só dentro de carrossel ou tabela).' });
  for (const src of m.imagensQuebradas) achados.push({ sev: 'S3', tipo: 'imagem', titulo: 'Imagem não carregou', onde, obtido: src, esperado: 'Imagem aparece.' });
  if (m.alvosPequenos.length) achados.push({ sev: 'S4', tipo: 'toque', titulo: `${m.alvosPequenos.length} alvo(s) de toque menores que ${ctx.regras.alvo_toque_min ?? 44} px no celular`, onde, obtido: m.alvosPequenos.slice(0, 8).join('; '), esperado: 'Botões e links com pelo menos 44 x 44 px no celular (dedo de idoso).' });
  // Com o axe ligado, a regra button-name/link-name dele já cobre (sem achado em dobro).
  if (m.semNome.length && ctx.axe === false) achados.push({ sev: 'S3', tipo: 'acessibilidade', titulo: 'Botão ou link sem nome (leitor de tela diz só "botão")', onde, obtido: m.semNome.slice(0, 6).join('; '), esperado: 'Todo botão com texto ou aria-label.' });
  if (m.emojis.length) achados.push({ sev: 'S4', tipo: 'regra-da-casa', titulo: 'Emoji na tela (regra da casa: ícone só em SVG)', onde, obtido: m.emojis.join('; '), esperado: 'Ícones vetoriais, nunca emoji (Thomas).' });
  if (m.textoCortado.length) achados.push({ sev: 'S4', tipo: 'texto', titulo: 'Texto cortado', onde, obtido: m.textoCortado.join('; '), esperado: 'Texto inteiro visível ou com forma de ver o resto.' });
  if (ctx.axe !== false) {
    try {
      const res = await new AxeBuilder({ page }).withTags(['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']).analyze();
      for (const v of res.violations) {
        if (!['critical', 'serious'].includes(v.impact)) continue;
        achados.push({ sev: v.impact === 'critical' ? 'S2' : 'S3', tipo: 'acessibilidade', titulo: `Acessibilidade: ${v.help}`, onde, obtido: v.nodes.slice(0, 4).map((n) => n.target.join(' ') + (n.failureSummary ? ' — ' + n.failureSummary.split('\n').slice(1, 2).join('').trim() : '')).join('; '), esperado: `Regra ${v.id} do axe-core (${v.helpUrl})` });
      }
    } catch (e) {
      achados.push({ sev: 'S4', tipo: 'ferramenta', titulo: 'axe-core não rodou nesta tela', onde, obtido: String(e.message || e).slice(0, 200), esperado: '' });
    }
  }
  return achados;
}

// Tempo de carregamento como o usuário sente (LCP e carga completa).
export async function medirTempo(page) {
  return page.evaluate(() => new Promise((ok) => {
    const nav = performance.getEntriesByType('navigation')[0];
    let lcp = 0;
    try {
      new PerformanceObserver((l) => { for (const e of l.getEntries()) lcp = Math.max(lcp, e.startTime); }).observe({ type: 'largest-contentful-paint', buffered: true });
    } catch {}
    setTimeout(() => ok({ lcp: Math.round(lcp), carga: nav ? Math.round(nav.loadEventEnd || nav.domContentLoadedEventEnd) : null }), 300);
  }));
}

// Texto visível da tela, para o relatório e para os outros agentes lerem o que a pessoa lê.
export async function textoVisivel(page) {
  return page.evaluate(() => {
    const t = document.body ? document.body.innerText : '';
    return t.replace(/\n{3,}/g, '\n\n').trim().slice(0, 6000);
  });
}
