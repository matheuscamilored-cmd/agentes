// Palco do MÉLIÈS: monta a composição JSON na página e desenha qualquer instante t (segundos) sem depender do relógio.
// Roda dentro do Chromium aberto pelo renderizar.mjs. Nada aqui busca rede: os arquivos vêm do servidor local da composição.
// Regra de ouro (DÉDALO/MÉLIÈS): o quadro do segundo t é sempre o mesmo, em qualquer máquina e em qualquer ordem.
(function () {
  const C = window.__COMPOSICAO__;
  const W = C.largura, H = C.altura;
  const raiz = document.getElementById('palco');
  raiz.style.cssText = `position:relative;width:${W}px;height:${H}px;overflow:hidden;`;

  const CURVAS = {
    linear: (x) => x,
    suave: (x) => 1 - Math.pow(1 - x, 3),            // sai rápido e pousa
    entra: (x) => x * x * x,                          // começa devagar
    'vai-e-volta': (x) => (x < 0.5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2),
    mola: (x) => (x === 0 || x === 1 ? x : Math.pow(2, -10 * x) * Math.sin((x * 10 - 0.75) * (2 * Math.PI) / 3) + 1)
  };
  const lim = (x) => Math.max(0, Math.min(1, x));

  function fundoCss(f) {
    if (!f) return '#111827';
    if (typeof f === 'string') return f;
    if (f.gradiente) return `linear-gradient(${f.angulo ?? 180}deg, ${f.gradiente.join(', ')})`;
    if (f.imagem) return `center / cover no-repeat url("${f.imagem}")`;
    return '#111827';
  }
  raiz.style.background = fundoCss(C.fundo);

  // Cada camada vira um elemento posicionado pelo centro (x, y em fração do quadro).
  const camadas = (C.camadas || []).map((c, i) => {
    let el;
    if (c.tipo === 'texto') {
      el = document.createElement('div');
      el.textContent = c.texto || '';
      el.style.cssText = [
        `font-family:${c.fonte ? `"${c.fonte}", ` : ''}Inter, "DejaVu Sans", sans-serif`,
        `font-size:${Math.round((c.tamanho || 0.05) * H)}px`, `font-weight:${c.peso || 700}`,
        `color:${c.cor || '#FFFFFF'}`, `text-align:${{ centro: 'center', esquerda: 'left', direita: 'right' }[c.alinhar || 'centro']}`,
        `line-height:${c.entrelinha || 1.15}`, `width:${(c.largura || 0.84) * W}px`, 'white-space:pre-wrap', 'overflow-wrap:normal', // palavra que não cabe não é partida: o conferir barra
        c.sombra === false ? '' : 'text-shadow:0 2px 12px rgba(0,0,0,.35)',
        c.caixa ? `background:${c.caixa};padding:${0.012 * H}px ${0.02 * H}px;border-radius:${0.012 * H}px` : ''
      ].join(';');
    } else if (c.tipo === 'imagem' || c.tipo === 'video') {
      el = document.createElement('img');
      el.alt = '';
      if (c.tipo === 'imagem') el.src = c.arquivo;
      el.style.cssText = `width:${(c.largura || 0.6) * W}px;${c.altura ? `height:${c.altura * H}px;` : ''}object-fit:${c.ajuste === 'conter' ? 'contain' : 'cover'};${c.raio ? `border-radius:${c.raio * H}px;` : ''}`;
    } else if (c.tipo === 'forma') {
      el = document.createElement('div');
      const lado = c.forma === 'circulo';
      el.style.cssText = `width:${(c.largura || 0.2) * W}px;height:${(c.altura || c.largura || 0.2) * (lado ? W : H)}px;background:${c.cor || '#FFFFFF'};border-radius:${lado ? '50%' : ((c.raio || 0) * H) + 'px'};`;
    } else {
      el = document.createElement('div');
    }
    el.dataset.camada = String(i);
    el.style.position = 'absolute';
    el.style.left = '0'; el.style.top = '0';
    // Sem will-change: com ele, o Chromium guarda a camada rasterizada numa escala e reaproveita conforme o tempo
    // da máquina, e dois renders da mesma peça saíam com quadros diferentes (achado no --testar de 23/11/2026).
    raiz.appendChild(el);
    return { c, el, quadroAtual: -1 };
  });

  function efeito(nome, p, forca) {
    // p vai de 0 (escondido) a 1 (no lugar)
    const d = (forca ?? 0.06);
    switch (nome) {
      case 'subir': return { dy: (1 - p) * d * H, op: p };
      case 'descer': return { dy: -(1 - p) * d * H, op: p };
      case 'deslizar-esquerda': return { dx: (1 - p) * d * W * 2, op: p };
      case 'deslizar-direita': return { dx: -(1 - p) * d * W * 2, op: p };
      case 'escala': return { esc: 0.85 + 0.15 * p, op: p };
      case 'nenhum': return { op: 1 };
      default: return { op: p }; // aparecer / sumir
    }
  }

  function interpolar(mov, tl, curva) {
    // mov: [{t, x, y, escala, opacidade, giro}] com t relativo ao início da camada
    if (!mov || !mov.length) return {};
    if (tl <= mov[0].t) return mov[0];
    for (let k = 0; k < mov.length - 1; k++) {
      const a = mov[k], b = mov[k + 1];
      if (tl >= a.t && tl <= b.t) {
        const f = (CURVAS[b.curva || curva] || CURVAS.suave)(lim((tl - a.t) / Math.max(1e-6, b.t - a.t)));
        const o = {};
        for (const chave of ['x', 'y', 'escala', 'opacidade', 'giro']) {
          if (a[chave] !== undefined || b[chave] !== undefined) {
            const va = a[chave] ?? b[chave], vb = b[chave] ?? a[chave];
            o[chave] = va + (vb - va) * f;
          }
        }
        return o;
      }
    }
    return mov[mov.length - 1];
  }

  async function irPara(t) {
    const esperar = [];
    for (const k of camadas) {
      const c = k.c, el = k.el;
      const ini = c.inicio ?? 0, fim = c.fim ?? C.duracao;
      if (t < ini || t >= fim) { el.style.opacity = '0'; el.style.visibility = 'hidden'; continue; }
      el.style.visibility = 'visible';
      const tl = t - ini;
      const m = interpolar(c.movimento, tl, c.curva);
      let x = (m.x ?? c.x ?? 0.5) * W, y = (m.y ?? c.y ?? 0.5) * H;
      let esc = m.escala ?? c.escala ?? 1, op = m.opacidade ?? c.opacidade ?? 1, giro = m.giro ?? c.giro ?? 0;
      const ent = c.entrada || { efeito: 'aparecer', duracao: 0.35 };
      const sai = c.saida || { efeito: 'sumir', duracao: 0.25 };
      const durE = ent.duracao ?? 0.35, durS = sai.duracao ?? 0.25;
      let dx = 0, dy = 0, escE = 1, opE = 1;
      if (durE > 0 && tl < durE) {
        const p = (CURVAS[ent.curva || 'suave'] || CURVAS.suave)(lim(tl / durE));
        const e = efeito(ent.efeito, p, ent.forca);
        dx += e.dx || 0; dy += e.dy || 0; escE *= e.esc || 1; opE *= e.op ?? 1;
      }
      const falta = fim - t;
      if (durS > 0 && falta < durS && fim < C.duracao) {
        const p = (CURVAS[sai.curva || 'entra'] || CURVAS.entra)(lim(falta / durS));
        const e = efeito(sai.efeito === 'sumir' ? 'aparecer' : sai.efeito, p, sai.forca);
        dx += e.dx || 0; dy += e.dy || 0; escE *= e.esc || 1; opE *= e.op ?? 1;
      }
      if (c.piscar) { // piscar: liga e desliga N vezes por segundo (o conferir barra acima de 3)
        const fase = Math.floor(tl * c.piscar * 2) % 2;
        opE *= fase === 0 ? 1 : 0.15;
      }
      el.style.opacity = String(op * opE);
      el.style.transform = `translate(${x + dx}px, ${y + dy}px) translate(-50%, -50%) rotate(${giro}deg) scale(${esc * escE})`;
      if (c.tipo === 'video') {
        const n = Math.min(c.__quadros - 1, Math.max(0, Math.floor((tl + (c.corte || 0)) * C.fps + 1e-6)));
        if (n !== k.quadroAtual) {
          k.quadroAtual = n;
          el.src = `${c.__pasta}/${String(n + 1).padStart(5, '0')}.png`;
          esperar.push(el.decode().catch(() => {}));
        }
      }
    }
    await Promise.all(esperar);
    // Animação de CSS escrita à mão (se houver) também fica presa no tempo t.
    for (const a of document.getAnimations()) { a.pause(); a.currentTime = t * 1000; }
    return true;
  }

  // Medidas para o conferir: caixa de cada camada no meio do tempo dela, em fração do quadro.
  async function medir() {
    const out = [];
    for (const k of camadas) {
      const c = k.c;
      const ini = c.inicio ?? 0, fim = c.fim ?? C.duracao;
      const ent = (c.entrada && c.entrada.duracao) ?? 0.35;
      await irPara(Math.min(fim - 0.001, ini + Math.max(ent, (fim - ini) / 2)));
      let r = k.el.getBoundingClientRect();
      if (c.tipo === 'texto' && !c.caixa) { // a área do texto de verdade, não a da caixa declarada
        const rg = document.createRange(); rg.selectNodeContents(k.el);
        const rt = rg.getBoundingClientRect();
        if (rt.width > 0) r = rt;
      }
      const base = raiz.getBoundingClientRect();
      out.push({
        i: Number(k.el.dataset.camada), tipo: c.tipo,
        x0: (r.left - base.left) / W, y0: (r.top - base.top) / H, x1: (r.right - base.left) / W, y1: (r.bottom - base.top) / H,
        transborda: k.el.scrollWidth > k.el.clientWidth + 1,
        linhas: c.tipo === 'texto' ? Math.round(k.el.clientHeight / (parseFloat(getComputedStyle(k.el).lineHeight) || 1)) : 0,
        fonte: c.tipo === 'texto' ? getComputedStyle(k.el).fontFamily : ''
      });
    }
    return out;
  }

  window.melies = { duracao: C.duracao, fps: C.fps, largura: W, altura: H, irPara, medir, pronto: document.fonts.ready };
})();
