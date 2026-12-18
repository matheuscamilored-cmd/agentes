// HERGÉ · flat.js — motor de vídeo flat no navegador (canvas 2D), desenhado pelo tempo t.
//
// Lê um episódio (episodio.json) com a bíblia visual, os personagens, as cenas e os planos, e desenha o
// instante t. A mesma composição dá sempre o mesmo vídeo: nada usa relógio nem sorteio sem semente.
// Expõe window.melies.irPara(t) (o MÉLIÈS renderiza esta página como composição HTML) e window.herge
// (eventos para a sonoplastia, folha de modelo do personagem, conferência das cores usadas).
//
// Linguagem visual que o motor garante (a bíblia escolhe os valores; o motor não deixa fugir deles):
// - cor só da paleta da bíblia, pelo nome (ou derivada pela regra fixa de sombra);
// - traço com a mesma largura na tela em todo plano (linha clara), ou nenhum traço;
// - sombra chapada (borda dura), nunca esfumada; sem degradê.
(function () {
  'use strict';
  const H = window.HERGE_EPISODIO; // posto pela página antes deste script
  const W = H.largura || 1080, A = H.altura || 1920;
  const B = H.biblia;
  const canvas = document.getElementById('quadro');
  canvas.width = W; canvas.height = A;
  let ctx = canvas.getContext('2d');
  const usadas = new Set();
  const avisos = [];

  // ---------------- cores ----------------
  function hexParaRgb(h) {
    const s = h.replace('#', '');
    const n = parseInt(s.length === 3 ? s.split('').map((c) => c + c).join('') : s.slice(0, 6), 16);
    return [(n >> 16) & 255, (n >> 8) & 255, n & 255];
  }
  function rgbParaHex(r, g, b) { return '#' + [r, g, b].map((v) => Math.round(Math.max(0, Math.min(255, v))).toString(16).padStart(2, '0')).join(''); }
  function misturar(a, b, k) { const x = hexParaRgb(a), y = hexParaRgb(b); return rgbParaHex(x[0] + (y[0] - x[0]) * k, x[1] + (y[1] - x[1]) * k, x[2] + (y[2] - x[2]) * k); }
  const SOMBRA_K = (B.sombra && B.sombra.mistura) || 0.22;
  function cor(nome) {
    // nome da paleta, com variações encadeáveis: "rosa.sombra", "interior.luz", "interior.luz.sombra"
    if (!nome) return null;
    if (nome === 'nenhuma') return null;
    const partes = String(nome).split('.');
    const base = partes.shift();
    const hex = B.paleta[base];
    if (!hex || partes.some((p) => p !== 'sombra' && p !== 'luz')) { if (!avisos.includes('cor fora da paleta: ' + nome)) avisos.push('cor fora da paleta: ' + nome); return '#FF00FF'; }
    usadas.add(base);
    let c = hex;
    partes.forEach((p) => { c = p === 'sombra' ? misturar(c, B.paleta.tinta || '#000000', SOMBRA_K) : misturar(c, '#FFFFFF', 0.35); });
    return c;
  }

  // ---------------- curvas e interpolação ----------------
  const CURVAS = {
    linear: (p) => p,
    suave: (p) => p * p * (3 - 2 * p),
    entra: (p) => p * p * p,
    sai: (p) => 1 - Math.pow(1 - p, 3),
    mola: (p) => { if (p >= 1) return 1; return 1 - Math.cos(p * Math.PI * 2.5) * Math.exp(-p * 6); },
    'vai-e-volta': (p) => { const s = 1.70158 * 1.4; return 1 + (s + 1) * Math.pow(p - 1, 3) + s * Math.pow(p - 1, 2); },
    degrau: (p) => (p < 1 ? 0 : 1),
  };
  const clamp = (v, a, b) => Math.max(a, Math.min(b, v));
  function chaves(lista, t, campo, padrao) {
    // lista de {t, campo:valor, curva}; segura o primeiro antes e o último depois
    const ks = (lista || []).filter((k) => k[campo] !== undefined);
    if (!ks.length) return padrao;
    if (t <= ks[0].t) return ks[0][campo];
    for (let i = 1; i < ks.length; i++) {
      if (t <= ks[i].t) {
        const a = ks[i - 1], b = ks[i];
        const p = (t - a.t) / Math.max(1e-6, b.t - a.t);
        const c = CURVAS[b.curva || 'suave'] || CURVAS.suave;
        const va = a[campo], vb = b[campo];
        if (typeof va === 'number' && typeof vb === 'number') return va + (vb - va) * c(p);
        return p < 0.5 ? va : vb;
      }
    }
    return ks[ks.length - 1][campo];
  }
  // sorteio com semente (para piscar, tremor): mesma entrada, mesmo número
  function ruido(n) { const x = Math.sin(n * 127.1 + 311.7) * 43758.5453; return x - Math.floor(x); }

  // ---------------- escala atual (para o traço fixo na tela) ----------------
  function escalaAtual() { const m = ctx.getTransform(); return Math.sqrt(Math.abs(m.a * m.d - m.b * m.c)) || 1; }
  function traco(cornome, larg) {
    const T = B.traco || {};
    if (!T.largura && !larg) return false;
    const l = larg || T.largura;
    ctx.lineWidth = T.fixo === false ? l : l / escalaAtual();
    ctx.strokeStyle = cor(cornome || T.cor || 'tinta');
    ctx.lineJoin = 'round'; ctx.lineCap = 'round';
    return true;
  }

  // ---------------- formas ----------------
  function caminhoRet(x, y, l, a, r) {
    const rr = Math.min(r || 0, l / 2, a / 2);
    ctx.beginPath();
    ctx.moveTo(x - l / 2 + rr, y - a / 2);
    ctx.arcTo(x + l / 2, y - a / 2, x + l / 2, y + a / 2, rr);
    ctx.arcTo(x + l / 2, y + a / 2, x - l / 2, y + a / 2, rr);
    ctx.arcTo(x - l / 2, y + a / 2, x - l / 2, y - a / 2, rr);
    ctx.arcTo(x - l / 2, y - a / 2, x + l / 2, y - a / 2, rr);
    ctx.closePath();
  }
  function tracarForma(f) {
    switch (f.tipo) {
      case 'ret': caminhoRet(f.x || 0, f.y || 0, f.l, f.a, f.raio != null ? f.raio : (B.cantos || 0) * Math.min(f.l, f.a)); return true;
      case 'circ': ctx.beginPath(); ctx.arc(f.x || 0, f.y || 0, f.r, 0, Math.PI * 2); return true;
      case 'elipse': ctx.beginPath(); ctx.ellipse(f.x || 0, f.y || 0, f.rx, f.ry, f.giroForma || 0, 0, Math.PI * 2); return true;
      case 'poli': ctx.beginPath(); f.pontos.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); ctx.closePath(); return true;
      case 'arco': ctx.beginPath(); ctx.arc(f.x || 0, f.y || 0, f.r, f.de || 0, f.ate || Math.PI); return true;
      default: return false;
    }
  }
  // preenchimento flat com sombreado chapado (crescente escuro do lado oposto à luz)
  function preencher(f, nomeCor, opc = {}) {
    const c = cor(nomeCor);
    if (!c) return;
    const sh = opc.sombreado != null ? opc.sombreado : (B.sombreado && B.sombreado.ligado && f.sombreado !== false);
    if (f.tipo === 'caminho') {
      const p = new Path2D(f.d);
      ctx.save(); ctx.translate(f.x || 0, f.y || 0); if (f.escala) ctx.scale(f.escala, f.escala);
      if (sh) {
        ctx.fillStyle = cor(nomeCor + '.sombra'); ctx.fill(p);
        ctx.save(); ctx.clip(p); const d = (B.sombreado.deslocamento || 0.12) * (f.tam || 100);
        ctx.translate(-d * (B.luz ? B.luz[0] : -1) * -1, -d * (B.luz ? B.luz[1] : -1) * -1);
        ctx.fillStyle = c; ctx.fill(p); ctx.restore();
      } else { ctx.fillStyle = c; ctx.fill(p); }
      if (f.traco !== false && traco()) ctx.stroke(p);
      ctx.restore();
      return;
    }
    if (f.tipo === 'linha') {
      ctx.beginPath(); f.pontos.forEach((p, i) => (i ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1])));
      if (f.traco !== false && (B.traco || {}).largura) { traco(); ctx.lineWidth = ctx.lineWidth + f.largura; ctx.stroke(); }
      ctx.lineWidth = f.largura; ctx.strokeStyle = c; ctx.lineCap = 'round'; ctx.lineJoin = 'round'; ctx.stroke();
      return;
    }
    if (!tracarForma(f)) return;
    if (sh) {
      ctx.fillStyle = cor(nomeCor + '.sombra'); ctx.fill();
      ctx.save(); ctx.clip();
      const tam = f.r ? f.r * 2 : Math.max(f.l || f.rx * 2 || 100, f.a || f.ry * 2 || 100);
      const d = (B.sombreado.deslocamento || 0.12) * tam;
      const L = B.luz || [-1, -1];
      ctx.translate(L[0] * d, L[1] * d);
      tracarForma(f); ctx.fillStyle = c; ctx.fill(); ctx.restore();
      tracarForma(f);
    } else { ctx.fillStyle = c; ctx.fill(); }
    if (f.traco !== false && traco()) ctx.stroke();
  }

  // ---------------- objetos prontos (prefabs) ----------------
  // Cada prefab desenha em torno de (0,0), num tamanho de ~200 unidades; a escala vem do objeto.
  const PREFABS = {
    nuvem(o) { const c = o.cor || 'papel'; [[-60, 10, 50], [0, -20, 65], [60, 10, 50], [0, 25, 55]].forEach(([x, y, r]) => { ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fillStyle = cor(c); ctx.fill(); }); },
    sol(o) { preencher({ tipo: 'circ', r: 70 }, o.cor || 'destaque', { sombreado: false }); },
    estrela(o) { const pts = []; for (let i = 0; i < 10; i++) { const r = i % 2 ? 40 : 95; const a = -Math.PI / 2 + i * Math.PI / 5; pts.push([Math.cos(a) * r, Math.sin(a) * r]); } preencher({ tipo: 'poli', pontos: pts }, o.cor || 'destaque', { sombreado: false }); },
    brilho(o) { const pts = []; for (let i = 0; i < 8; i++) { const r = i % 2 ? 18 : 90; const a = -Math.PI / 2 + i * Math.PI / 4; pts.push([Math.cos(a) * r, Math.sin(a) * r]); } preencher({ tipo: 'poli', pontos: pts, traco: false }, o.cor || 'papel', { sombreado: false }); },
    coracao(o) { preencher({ tipo: 'caminho', d: 'M0 70 C -90 10 -80 -70 -30 -70 C -5 -70 0 -45 0 -40 C 0 -45 5 -70 30 -70 C 80 -70 90 10 0 70 Z', tam: 160 }, o.cor || 'destaque'); },
    seta(o) { preencher({ tipo: 'poli', pontos: [[-90, -22], [30, -22], [30, -60], [100, 0], [30, 60], [30, 22], [-90, 22]] }, o.cor || 'destaque'); },
    interrogacao(o) { ctx.save(); ctx.font = `700 220px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; if (traco(null, 16)) ctx.strokeText('?', 0, 0); ctx.fillStyle = cor(o.cor || 'destaque'); ctx.fillText('?', 0, 0); ctx.restore(); },
    exclamacao(o) { ctx.save(); ctx.font = `700 220px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; if (traco(null, 16)) ctx.strokeText('!', 0, 0); ctx.fillStyle = cor(o.cor || 'destaque'); ctx.fillText('!', 0, 0); ctx.restore(); },
    gota(o) { preencher({ tipo: 'caminho', d: 'M0 -60 C 25 -20 45 5 45 25 C 45 50 25 65 0 65 C -25 65 -45 50 -45 25 C -45 5 -25 -20 0 -60 Z', tam: 120 }, o.cor || 'apoio1'); },
    balao(o) { // balão de fala com rabinho; texto opcional
      const l = o.l || 360, a = o.a || 180;
      preencher({ tipo: 'caminho', d: `M ${-l / 2 + 40} ${-a / 2} H ${l / 2 - 40} Q ${l / 2} ${-a / 2} ${l / 2} ${-a / 2 + 40} V ${a / 2 - 40} Q ${l / 2} ${a / 2} ${l / 2 - 40} ${a / 2} H ${-l / 6} L ${-l / 3} ${a / 2 + 60} L ${-l / 4} ${a / 2} H ${-l / 2 + 40} Q ${-l / 2} ${a / 2} ${-l / 2} ${a / 2 - 40} V ${-a / 2 + 40} Q ${-l / 2} ${-a / 2} ${-l / 2 + 40} ${-a / 2} Z`, tam: l }, o.cor || 'papel', { sombreado: false });
      if (o.texto) { ctx.fillStyle = cor(o.corTexto || 'tinta'); ctx.font = `700 ${o.tamanho || 70}px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(o.texto, 0, 4); }
    },
    relogio(o) {
      preencher({ tipo: 'circ', r: 90 }, o.cor || 'papel', { sombreado: false });
      const ang = (o.horas || 0) * Math.PI / 6 - Math.PI / 2, angm = (o.minutos || 0) * Math.PI / 30 - Math.PI / 2;
      ctx.strokeStyle = cor('tinta'); ctx.lineCap = 'round'; ctx.lineWidth = 12; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(ang) * 45, Math.sin(ang) * 45); ctx.stroke();
      ctx.lineWidth = 8; ctx.beginPath(); ctx.moveTo(0, 0); ctx.lineTo(Math.cos(angm) * 70, Math.sin(angm) * 70); ctx.stroke();
    },
    calendario(o) {
      preencher({ tipo: 'ret', l: 200, a: 200, raio: 24 }, o.cor || 'papel', { sombreado: false });
      ctx.save(); caminhoRet(0, -70, 200, 60, 24); ctx.clip(); ctx.fillStyle = cor(o.corTopo || 'destaque'); ctx.fillRect(-100, -100, 200, 60); ctx.restore();
      caminhoRet(0, 0, 200, 200, 24); if (traco()) ctx.stroke();
      if (o.texto) { ctx.fillStyle = cor('tinta'); ctx.font = `700 ${o.tamanho || 80}px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctx.textAlign = 'center'; ctx.textBaseline = 'middle'; ctx.fillText(o.texto, 0, 25); }
    },
    planta(o) {
      preencher({ tipo: 'poli', pontos: [[-50, 40], [50, 40], [38, 120], [-38, 120]] }, o.corVaso || 'apoio2');
      [[-35, -40, -0.5], [35, -40, 0.5], [0, -70, 0]].forEach(([x, y, g]) => { ctx.save(); ctx.translate(x * 0.6, y * 0.4 + 20); ctx.rotate(g); preencher({ tipo: 'elipse', rx: 28, ry: 62, y: -40 }, o.cor || 'folha'); ctx.restore(); });
    },
    janela(o) {
      preencher({ tipo: 'ret', l: o.l || 240, a: o.a || 300, raio: 18 }, o.cor || 'ceu', { sombreado: false });
      ctx.strokeStyle = cor(o.corMoldura || 'papel'); ctx.lineWidth = 16; ctx.beginPath(); ctx.moveTo(0, -(o.a || 300) / 2); ctx.lineTo(0, (o.a || 300) / 2); ctx.moveTo(-(o.l || 240) / 2, 0); ctx.lineTo((o.l || 240) / 2, 0); ctx.stroke();
      caminhoRet(0, 0, o.l || 240, o.a || 300, 18); if (traco()) ctx.stroke();
    },
    mesa(o) {
      preencher({ tipo: 'ret', l: o.l || 520, a: 34, y: 0, raio: 12 }, o.cor || 'madeira');
      preencher({ tipo: 'ret', l: 28, a: 210, x: -(o.l || 520) / 2 + 60, y: 120, raio: 8 }, (o.cor || 'madeira') + '.sombra', { sombreado: false });
      preencher({ tipo: 'ret', l: 28, a: 210, x: (o.l || 520) / 2 - 60, y: 120, raio: 8 }, (o.cor || 'madeira') + '.sombra', { sombreado: false });
    },
    celular(o) {
      preencher({ tipo: 'ret', l: 130, a: 240, raio: 26 }, o.cor || 'tinta', { sombreado: false });
      preencher({ tipo: 'ret', l: 106, a: 196, raio: 14, traco: false }, o.corTela || 'ceu', { sombreado: false });
    },
    chiclete(o) { // a bolinha de chiclete com um brilho
      preencher({ tipo: 'caminho', d: 'M -55 -10 C -60 -45 -20 -60 5 -52 C 40 -62 70 -30 60 0 C 70 35 30 58 0 50 C -35 60 -65 30 -55 -10 Z', tam: 120 }, o.cor || 'destaque');
      ctx.fillStyle = cor((o.cor || 'destaque') + '.luz'); ctx.beginPath(); ctx.ellipse(-20, -25, 16, 9, -0.5, 0, 7); ctx.fill();
    },
    pizza(o) { // fatia de pizza
      preencher({ tipo: 'poli', pontos: [[-70, -60], [70, -60], [0, 90]] }, o.cor || 'queijo');
      preencher({ tipo: 'ret', l: 160, a: 34, y: -70, raio: 17 }, o.corBorda || 'madeira');
      [[-25, -25], [22, -15], [0, 25]].forEach(([x, y]) => preencher({ tipo: 'circ', x, y, r: 14, traco: false }, o.corRecheio || 'destaque', { sombreado: false }));
    },
    carretel(o) { // carretel de filamento (impressão 3D)
      preencher({ tipo: 'elipse', rx: 85, ry: 85 }, o.corLado || 'tinta.luz', { sombreado: false });
      preencher({ tipo: 'circ', r: 66 }, o.cor || 'destaque');
      preencher({ tipo: 'circ', r: 24 }, o.corLado || 'papel', { sombreado: false });
    },
    impressora(o) { // impressora 3D de caixa aberta, com o bico e a mesa
      const k = o.cor || 'apoio2';
      preencher({ tipo: 'ret', l: 300, a: 30, y: -170, raio: 10 }, k);
      preencher({ tipo: 'ret', l: 30, a: 360, x: -135, y: 0, raio: 10 }, k);
      preencher({ tipo: 'ret', l: 30, a: 360, x: 135, y: 0, raio: 10 }, k);
      preencher({ tipo: 'ret', l: 300, a: 40, y: 170, raio: 10 }, k);
      preencher({ tipo: 'ret', l: 220, a: 16, y: 130, raio: 6 }, o.corMesa || 'tinta.luz', { sombreado: false });
      const bx = o.bicoX || 0, by = o.bicoY != null ? o.bicoY : -60;
      preencher({ tipo: 'ret', l: 240, a: 14, y: by - 30, raio: 6 }, 'tinta.luz', { sombreado: false });
      preencher({ tipo: 'ret', l: 50, a: 50, x: bx, y: by, raio: 8 }, o.corBico || 'destaque');
      preencher({ tipo: 'poli', pontos: [[bx - 10, by + 25], [bx + 10, by + 25], [bx, by + 42]] }, 'tinta', { sombreado: false });
    },
    camadas(o) { // a peça em camadas: o.altura (0 a 1) diz quanto já foi impresso; o.abrir afasta as fatias
      // o.perfil: larguras (0 a 1) de baixo para cima, para a peça ter forma (foguete, vaso...); sem perfil, afina 35%
      const n = o.n || 10, alt = clamp(o.altura == null ? 1 : o.altura, 0, 1);
      const feitas = Math.floor(n * alt + 1e-6), passo = o.passo || 12, abrir = o.abrir || 0;
      const perfil = o.perfil;
      const larg = (i) => {
        if (!perfil || !perfil.length) return (o.largura || 140) * (1 - 0.35 * (i / n));
        const u = (i / Math.max(1, n - 1)) * (perfil.length - 1), k = Math.floor(u), f = u - k;
        const a = perfil[Math.min(k, perfil.length - 1)], b = perfil[Math.min(k + 1, perfil.length - 1)];
        return (o.largura || 140) * (a + (b - a) * f);
      };
      for (let i = 0; i < feitas; i++) {
        const w = larg(i); if (w <= 0.5) continue;
        const y = -i * (passo + abrir);
        const c = o.cores ? o.cores[i % o.cores.length] : (i % 2 ? (o.cor || 'destaque') : (o.cor || 'destaque') + '.luz');
        preencher({ tipo: 'ret', l: w, a: passo - (abrir > 0 ? 0 : 2), y, raio: Math.min(4, passo / 3), traco: abrir > 2 }, c, { sombreado: false });
      }
      // peça inteira (sem afastar): contorno da silhueta, para ler como um objeto só
      if (abrir <= 2 && feitas > 1 && o.contorno !== false && (B.traco || {}).largura) {
        const esq = [], dir = [];
        for (let i = 0; i < feitas; i++) { const w = larg(i), y = -i * (passo + abrir); esq.push([-w / 2, y + passo / 2], [-w / 2, y - passo / 2]); dir.push([w / 2, y + passo / 2], [w / 2, y - passo / 2]); }
        ctx.beginPath(); esq.forEach((p, k) => (k ? ctx.lineTo(p[0], p[1]) : ctx.moveTo(p[0], p[1]))); dir.reverse().forEach((p) => ctx.lineTo(p[0], p[1])); ctx.closePath();
        traco(); ctx.lineJoin = 'round'; ctx.stroke();
      }
    },
    mao(o) { // mão chapada vista de frente; o.fechada = segurando (dedos dobrados)
      const c = o.cor || 'pele';
      if (o.fechada) {
        preencher({ tipo: 'ret', l: 150, a: 120, raio: 40 }, c);
        [-45, -15, 15, 45].forEach((x) => preencher({ tipo: 'ret', x, y: -58, l: 34, a: 48, raio: 17 }, c));
        ctx.save(); ctx.translate(-88, 0); ctx.rotate(0.35); preencher({ tipo: 'ret', l: 40, a: 90, raio: 20 }, c); ctx.restore();
      } else {
        [-48, -16, 16, 48].forEach((x, i) => preencher({ tipo: 'ret', x, y: -95 + (i === 0 || i === 3 ? 18 : 0), l: 32, a: 120, raio: 16 }, c));
        preencher({ tipo: 'ret', l: 150, a: 130, raio: 40 }, c);
        ctx.save(); ctx.translate(-80, 10); ctx.rotate(-0.6); preencher({ tipo: 'ret', x: 0, y: -30, l: 36, a: 100, raio: 18 }, c); ctx.restore();
      }
      if (o.manga) preencher({ tipo: 'ret', y: 110, l: 170, a: 110, raio: 20 }, o.manga);
    },
    raios(o) { // linhas de impacto em volta de um ponto (desenho, não pisca)
      const n = o.n || 10, r0 = o.r0 || 120, r1 = o.r1 || 200;
      ctx.strokeStyle = cor(o.cor || 'tinta'); ctx.lineCap = 'round'; ctx.lineWidth = o.largura || 12;
      for (let i = 0; i < n; i++) { const a = i * Math.PI * 2 / n + (o.fase || 0); ctx.beginPath(); ctx.moveTo(Math.cos(a) * r0, Math.sin(a) * r0); ctx.lineTo(Math.cos(a) * r1, Math.sin(a) * r1); ctx.stroke(); }
    },
    estomago(o) { // estômago estilizado (bolsa em J) para explicadores do corpo
      preencher({ tipo: 'caminho', d: 'M -40 -170 C -40 -120 -30 -100 -60 -60 C -120 10 -90 140 20 150 C 120 158 170 80 140 10 C 120 -40 60 -40 40 -10 C 20 20 10 0 15 -40 C 20 -90 20 -130 20 -170 Z', tam: 300 }, o.cor || 'rosa');
    },
    tubo(o) { // tubo do intestino em zigue-zague (caminho grosso)
      ctx.save(); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
      const d = new Path2D(o.d || 'M -200 -150 H 200 V -50 H -200 V 50 H 200 V 150 H -120');
      if ((B.traco || {}).largura) { traco(); ctx.lineWidth = (o.largura || 70) + ctx.lineWidth * 2; ctx.stroke(d); }
      ctx.strokeStyle = cor(o.cor || 'rosa'); ctx.lineWidth = o.largura || 70; ctx.stroke(d);
      if (o.progresso != null) { // trecho já percorrido, em outra cor
        ctx.setLineDash([o.comprimento * o.progresso, 1e5]); ctx.strokeStyle = cor(o.corPercorrido || 'rosa.sombra'); ctx.lineWidth = (o.largura || 70) * 0.45; ctx.stroke(d); ctx.setLineDash([]);
      }
      ctx.restore();
    },
  };

  // ---------------- objetos com animação ----------------
  function valorEntradaSaida(o, t) {
    // devolve {vis, escala, dx, dy, alfa, desenho} da entrada e saída do objeto
    let escala = 1, dy = 0, dx = 0, alfa = 1, vis = true, desenho = 1;
    const ent = o.entrada, sai = o.saida;
    if (o.de != null && t < o.de) vis = false;
    if (o.ate != null && t > o.ate) vis = false;
    if (ent && vis) {
      const t0 = ent.t != null ? ent.t : (o.de || 0), d = ent.dur || 0.35;
      const p = clamp((t - t0) / d, 0, 1);
      if (t < t0) vis = false;
      const e = ent.efeito || 'pop';
      if (e === 'pop') escala = p >= 1 ? 1 : CURVAS['vai-e-volta'](p);
      else if (e === 'escala') escala = CURVAS.sai(p);
      else if (e === 'subir') { dy = (1 - CURVAS.sai(p)) * 120; alfa = Math.min(1, p * 3); }
      else if (e === 'cair') { dy = -(1 - CURVAS.mola(p)) * 500; }
      else if (e === 'deslizar-esquerda') dx = (1 - CURVAS.sai(p)) * 900;
      else if (e === 'deslizar-direita') dx = -(1 - CURVAS.sai(p)) * 900;
      else if (e === 'desenhar') desenho = p;
      else if (e === 'carimbo') { escala = p >= 1 ? 1 : 1.8 - 0.8 * CURVAS.sai(p); alfa = Math.min(1, p * 4); }
    }
    if (sai && vis) {
      const t1 = sai.t != null ? sai.t : (o.ate || 1e9) - (sai.dur || 0.25), d = sai.dur || 0.25;
      const p = clamp((t - t1) / d, 0, 1);
      if (p >= 1) vis = false;
      const e = sai.efeito || 'encolher';
      if (e === 'encolher') escala *= 1 - CURVAS.entra(p);
      else if (e === 'sumir') alfa *= 1 - p;
      else if (e === 'subir') { dy -= CURVAS.entra(p) * 300; alfa *= 1 - p; }
    }
    return { vis, escala, dx, dy, alfa, desenho };
  }

  function desenharObjeto(o, t) {
    const ev = valorEntradaSaida(o, t);
    if (!ev.vis || ev.escala <= 0.001) return;
    const x = chaves(o.mov, t, 'x', o.x || 0) + ev.dx;
    let y = chaves(o.mov, t, 'y', o.y || 0) + ev.dy;
    let esc = chaves(o.mov, t, 'escala', o.escala || 1) * ev.escala;
    let giro = chaves(o.mov, t, 'giro', o.giro || 0);
    if (o.flutuar) y += Math.sin(t * Math.PI * 2 * (o.flutuarVel || 0.5) + (o.fase || 0)) * o.flutuar;
    if (o.girar) giro += t * o.girar;
    if (o.pulsar) esc *= 1 + Math.sin(t * Math.PI * 2 * (o.pulsarVel || 1.5)) * o.pulsar;
    ctx.save();
    if (o.tremer) { const k = Math.floor(t * 24); ctx.translate((ruido(k) - 0.5) * o.tremer, (ruido(k + 99) - 0.5) * o.tremer); }
    ctx.globalAlpha *= ev.alfa * Math.max(0, Math.min(1, chaves(o.opacidadeMov, t, 'v', o.opacidade != null ? o.opacidade : 1)));
    ctx.translate(x, y); ctx.rotate(giro * Math.PI / 180); ctx.scale(esc * (o.espelhar ? -1 : 1), esc);
    const props = Object.assign({}, o, { abrir: o.abrirMov ? chaves(o.abrirMov, t, 'v', 0) : o.abrir, altura: o.alturaMov ? chaves(o.alturaMov, t, 'v', 0) : o.altura, progresso: o.progressoMov ? chaves(o.progressoMov, t, 'v', 0) : o.progresso, bicoX: o.bicoMov ? chaves(o.bicoMov, t, 'x', 0) : o.bicoX, bicoY: o.bicoMov ? chaves(o.bicoMov, t, 'y', o.bicoY != null ? o.bicoY : -60) : o.bicoY });
    if (o.tipo === 'prefab') {
      const f = PREFABS[o.nome];
      if (!f) { if (!avisos.includes('prefab desconhecido: ' + o.nome)) avisos.push('prefab desconhecido: ' + o.nome); }
      else f(props);
    } else if (o.tipo === 'texto') {
      desenharTexto(o, ev);
    } else if (o.tipo === 'grupo') {
      if (o.recorte) { const r = o.recorte; if (r.tipo === 'caminho') { ctx.clip(new Path2D(r.d)); } else if (tracarForma(Object.assign({ raio: 0 }, r))) ctx.clip(); }
      (o.itens || []).forEach((it) => desenharObjeto(it, t));
    } else if (o.tipo === 'personagem') {
      desenharAtor(o, t);
    } else {
      if (ev.desenho < 1 && o.tipo === 'linha') { ctx.setLineDash([(o.comprimento || 2000) * ev.desenho, 1e5]); }
      preencher(Object.assign({}, o, { x: 0, y: 0 }), o.cor || 'destaque');
      ctx.setLineDash([]);
    }
    ctx.restore();
  }

  function desenharTexto(o) {
    const L = B.legenda || {};
    const fonte = o.fonte || L.fonte || 'Fredoka';
    ctx.font = `${o.peso || 700} ${o.tamanho || 140}px ${fonte}`;
    ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    const linhas = String(o.texto).split('\n');
    const alt = (o.tamanho || 140) * 1.05;
    linhas.forEach((ln, i) => {
      const yy = (i - (linhas.length - 1) / 2) * alt;
      if (o.sombra !== false && B.sombra && B.sombra.texto) { ctx.fillStyle = cor(B.sombra.cor || 'tinta'); ctx.fillText(ln, B.sombra.dx || 8, yy + (B.sombra.dy || 10)); }
      if (o.contorno !== false) { ctx.lineWidth = (o.contornoLargura || L.contornoLargura || 18); ctx.strokeStyle = cor(o.corContorno || L.contorno || 'tinta'); ctx.lineJoin = 'round'; ctx.strokeText(ln, 0, yy); }
      ctx.fillStyle = cor(o.cor || 'papel'); ctx.fillText(ln, 0, yy);
    });
  }

  // ---------------- personagens (molde por parâmetros) ----------------
  const POSES = { // ângulos em graus (0 = braço caído; braço esquerdo abre para o negativo, o direito para o positivo):
    // [ombro, cotovelo] de cada braço (o cotovelo soma ao ombro), quadril de cada perna, inclinação do corpo
    de_pe: { be: [-10, 4], bd: [10, -4], pe: -4, pd: 4, inc: 0 },
    acenar: { be: [-10, 4], bd: [150, 30], pe: -4, pd: 4, inc: -3 },
    apontar: { be: [-10, 4], bd: [95, -5], pe: -4, pd: 4, inc: -2 },
    apontar_cima: { be: [-10, 4], bd: [165, 0], pe: -4, pd: 4, inc: 0 },
    maos_na_cintura: { be: [-50, 110], bd: [50, -110], pe: -8, pd: 8, inc: 0 },
    maos_na_cabeca: { be: [-150, -110], bd: [150, 110], pe: -6, pd: 6, inc: 0 },
    comemorar: { be: [-155, -15], bd: [155, 15], pe: -10, pd: 10, inc: 0 },
    pensar: { be: [-10, 4], bd: [22, -178], pe: -3, pd: 3, inc: 3 },
    segurar: { be: [-25, 105], bd: [25, -105], pe: -4, pd: 4, inc: 0 },
    encolher: { be: [-60, -80], bd: [60, 80], pe: -4, pd: 4, inc: 0 },
    susto: { be: [-135, -25], bd: [135, 25], pe: -14, pd: 14, inc: 0 },
    mao_na_barriga: { be: [-10, 4], bd: [15, -110], pe: -4, pd: 4, inc: 4 },
    comer: { be: [-10, 4], bd: [30, -190], pe: -4, pd: 4, inc: 0 },
    triste: { be: [-5, 0], bd: [5, 0], pe: -2, pd: 2, inc: 8 },
    correr: { be: [-40, 80], bd: [40, -80], pe: -20, pd: 20, inc: -8 },
  };
  const EXPRESSOES = { // olhos: aberto | feliz | fechado | arregalado | semicerrado ; boca quando calado
    neutro: { olhos: 'aberto', sob: [0, 0], boca: 'linha' },
    feliz: { olhos: 'aberto', sob: [-6, 4], boca: 'sorriso' },
    muito_feliz: { olhos: 'feliz', sob: [-10, 6], boca: 'risada' },
    surpreso: { olhos: 'arregalado', sob: [-18, 0], boca: 'o' },
    triste: { olhos: 'aberto', sob: [-4, -16], boca: 'triste' },
    bravo: { olhos: 'semicerrado', sob: [6, 22], boca: 'reta_tensa' },
    nojo: { olhos: 'semicerrado', sob: [4, -10], boca: 'nojo' },
    medo: { olhos: 'arregalado', sob: [-14, -14], boca: 'dentes', suor: true },
    pensativo: { olhos: 'olhar_cima', sob: [-4, 10], boca: 'canto' },
    convencido: { olhos: 'semicerrado', sob: [-2, 8], boca: 'canto' },
    envergonhado: { olhos: 'feliz', sob: [-4, -8], boca: 'sorriso', corado: true },
    enjoado: { olhos: 'semicerrado', sob: [0, -12], boca: 'ondulada', suor: true },
  };
  function desenharAtor(o, t) {
    const P = H.personagens[o.quem];
    if (!P) { avisos.push('personagem desconhecido: ' + o.quem); return; }
    const s = P.molde;
    // estado no instante t
    const vista = chaves(o.vistaMov, t, 'v', o.vista || 0); // -1 perfil esquerdo, 0 frente, 1 perfil direito
    const pose = estadoPose(o, t);
    const expr = estadoLista(o.expr, t, 'e', 'neutro');
    const E = EXPRESSOES[expr] || EXPRESSOES.neutro;
    const andando = (o.andar || []).some(([a, b]) => t >= a && t <= b);
    const fase = andando ? t * Math.PI * 2 * (o.passos || 2) : 0;
    let pulo = 0; (o.pulos || []).forEach((tp) => { const p = (t - tp) / 0.45; if (p > 0 && p < 1) pulo = Math.max(pulo, Math.sin(p * Math.PI) * 140); });
    const resp = 1 + Math.sin(t * 2.2 + (o.fase || 0)) * 0.012;
    let squash = 1; (o.pulos || []).forEach((tp) => { const p = (t - tp + 0.08) / 0.12; if (p > 0 && p < 1) squash = 1 - Math.sin(p * Math.PI) * 0.12; });
    (o.sustos || []).forEach((tp) => { const p = (t - tp) / 0.3; if (p > 0 && p < 1) squash = 1 + Math.sin(p * Math.PI) * 0.1; });
    const tremor = (o.tremer || []).some(([a, b]) => t >= a && t <= b) ? 6 : 0;
    const L = s.cabeca.largura, Hc = s.cabeca.altura, corpoA = s.corpo.altura, corpoL = s.corpo.largura;
    const perna = s.pernas.comprimento, braco = s.bracos.comprimento;
    const perfil = Math.abs(vista) > 0.85;
    const sx = vista >= 0 ? 1 : -1; // para onde olha
    const k = Math.floor(t * 24);
    ctx.save();
    if (tremor) ctx.translate((ruido(k) - 0.5) * tremor * 2, (ruido(k + 7) - 0.5) * tremor);
    // sombra no chão
    if (o.chao !== false) {
      ctx.save(); ctx.globalAlpha *= 0.25 * (1 - pulo / 300); ctx.fillStyle = cor('tinta'); ctx.beginPath(); ctx.ellipse(0, 0, corpoL * 0.75 * (1 - pulo / 400), 16, 0, 0, 7); ctx.fill(); ctx.restore();
    }
    ctx.translate(0, -pulo - Math.abs(Math.sin(fase)) * 10);
    ctx.scale(1 / Math.sqrt(squash), squash);
    const quadril = -perna;
    // pernas
    const angPe = (pose.pe + (andando ? Math.sin(fase) * 28 : 0)) * Math.PI / 180, angPd = (pose.pd - (andando ? Math.sin(fase) * 28 : 0)) * Math.PI / 180;
    const dxPerna = corpoL * 0.22 * (1 - Math.abs(vista) * 0.8);
    const pernaFn = (dx, ang, atras) => {
      const x1 = dx + Math.sin(ang) * perna, y1 = quadril + Math.cos(ang) * perna;
      preencher({ tipo: 'linha', pontos: [[dx, quadril], [x1, y1]], largura: s.pernas.largura }, atras ? s.pernas.cor + '.sombra' : s.pernas.cor);
      preencher({ tipo: 'elipse', x: x1 + sx * s.pernas.largura * 0.35 * (perfil ? 1 : 0.4), y: y1 + 2, rx: s.pernas.largura * 0.85, ry: s.pernas.largura * 0.5 }, s.sapato || 'tinta', { sombreado: false });
    };
    pernaFn(-dxPerna, angPe, perfil && sx > 0);
    pernaFn(dxPerna, angPd, perfil && sx < 0);
    // braço de trás (perfil) antes do corpo
    const ombroY = quadril - corpoA * 0.74;
    const bracoFn = (lado, angs, atras) => {
      const ox = lado * corpoL * 0.47 * (1 - Math.abs(vista) * 0.7);
      const a1 = angs[0] * Math.PI / 180, a2 = (angs[0] + angs[1]) * Math.PI / 180;
      const x1 = ox + Math.sin(a1) * braco * 0.55, y1 = ombroY + Math.cos(a1) * braco * 0.55;
      const x2 = x1 + Math.sin(a2) * braco * 0.5, y2 = y1 + Math.cos(a2) * braco * 0.5;
      const corB = atras ? s.bracos.cor + '.sombra' : s.bracos.cor;
      preencher({ tipo: 'linha', pontos: [[ox, ombroY], [x1, y1], [x2, y2]], largura: s.bracos.largura }, corB);
      preencher({ tipo: 'circ', x: x2, y: y2, r: s.bracos.largura * 0.62 }, atras ? s.pele + '.sombra' : s.pele, { sombreado: false });
    };
    const swing = andando ? Math.sin(fase) * 22 : 0;
    const angBe = [pose.be[0] - swing, pose.be[1]], angBd = [pose.bd[0] - swing, pose.bd[1]];
    if (perfil) bracoFn(-sx, sx > 0 ? angBe : angBd, true);
    // corpo
    ctx.save(); ctx.rotate(pose.inc * Math.PI / 180 * 0.5); ctx.scale(resp, 1 / resp);
    const formaCorpo = s.corpo.forma || 'feijao';
    const cl = corpoL * (1 - Math.abs(vista) * 0.15);
    if (formaCorpo === 'trapezio') preencher({ tipo: 'poli', pontos: [[-cl * 0.38, quadril - corpoA], [cl * 0.38, quadril - corpoA], [cl * 0.5, quadril + 10], [-cl * 0.5, quadril + 10]] }, s.corpo.cor);
    else if (formaCorpo === 'cintura') { // blusa com cintura (molde feminina): ombro redondo, cintura fina, quadril mais largo
      const y0 = quadril - corpoA, y1 = quadril + 10, A = corpoA + 10, c = cl;
      const d = `M ${-0.3 * c} ${y0} L ${0.3 * c} ${y0} Q ${0.47 * c} ${y0} ${0.45 * c} ${y0 + 0.2 * A} C ${0.42 * c} ${y0 + 0.42 * A} ${0.33 * c} ${y0 + 0.52 * A} ${0.35 * c} ${y0 + 0.64 * A} `
        + `C ${0.38 * c} ${y0 + 0.8 * A} ${0.5 * c} ${y1 - 0.1 * A} ${0.53 * c} ${y1} L ${-0.53 * c} ${y1} C ${-0.5 * c} ${y1 - 0.1 * A} ${-0.38 * c} ${y0 + 0.8 * A} ${-0.35 * c} ${y0 + 0.64 * A} `
        + `C ${-0.33 * c} ${y0 + 0.52 * A} ${-0.42 * c} ${y0 + 0.42 * A} ${-0.45 * c} ${y0 + 0.2 * A} Q ${-0.47 * c} ${y0} ${-0.3 * c} ${y0} Z`;
      preencher({ tipo: 'caminho', d, tam: c }, s.corpo.cor);
    }
    else if (formaCorpo === 'retangulo') preencher({ tipo: 'ret', x: 0, y: quadril - corpoA / 2 + 5, l: cl, a: corpoA + 10, raio: cl * 0.3 }, s.corpo.cor);
    else preencher({ tipo: 'ret', x: 0, y: quadril - corpoA / 2 + 5, l: cl, a: corpoA + 10, raio: cl * 0.48 }, s.corpo.cor);
    if (s.corpo.detalhe === 'listra') { ctx.save(); caminhoRet(0, quadril - corpoA / 2 + 5, cl, corpoA + 10, cl * 0.48); ctx.clip(); ctx.fillStyle = cor(s.corpo.corDetalhe || 'papel'); ctx.fillRect(-cl, quadril - corpoA * 0.55, cl * 2, corpoA * 0.14); ctx.restore(); }
    if (s.corpo.detalhe === 'gola') { preencher({ tipo: 'poli', pontos: [[-cl * 0.2, quadril - corpoA - 2], [cl * 0.2, quadril - corpoA - 2], [0, quadril - corpoA * 0.78]], traco: false }, s.corpo.corDetalhe || 'papel', { sombreado: false }); }
    // barriga de grávida (molde: corpo.barriga, 0 a 1.3): redonda na frente, para o lado em que ela olha no perfil
    if (s.corpo.barriga) {
      const b = s.corpo.barriga, av = Math.abs(vista);
      const bxB = perfil ? sx * cl * 0.3 : vista * cl * 0.22, byB = quadril - corpoA * 0.3;
      preencher({ tipo: 'elipse', x: bxB, y: byB, rx: cl * (perfil ? 0.36 : 0.43 + 0.05 * av) * b, ry: corpoA * 0.42 * b }, s.corpo.cor);
      ctx.save(); ctx.strokeStyle = cor(s.corpo.cor + '.luz'); ctx.lineWidth = Math.max(4, cl * 0.03); ctx.lineCap = 'round'; ctx.beginPath();
      ctx.arc(bxB, byB, cl * 0.3 * b, Math.PI * 1.15, Math.PI * 1.45); ctx.stroke(); ctx.restore();
    }
    // cabeça
    const cy = quadril - corpoA - Hc * 0.42 + (s.cabeca.pescoco || 0);
    ctx.save(); ctx.translate(0, cy); ctx.rotate((pose.inc * 0.6 + chaves(o.cabecaMov, t, 'giro', 0)) * Math.PI / 180);
    desenharCabeca(s, o, t, vista, E, expr);
    ctx.restore();
    ctx.restore();
    // braços da frente
    if (perfil) bracoFn(sx, sx > 0 ? angBd : angBe, false);
    else { bracoFn(-1, angBe, false); bracoFn(1, angBd, false); }
    // segurando um objeto na mão direita
    if (o.segura) {
      const a1 = angBd[0] * Math.PI / 180, a2 = (angBd[0] + angBd[1]) * Math.PI / 180;
      const ox = corpoL * 0.47 * (1 - Math.abs(vista) * 0.7);
      const x2 = ox + Math.sin(a1) * braco * 0.55 + Math.sin(a2) * braco * 0.5, y2 = ombroY + Math.cos(a1) * braco * 0.55 + Math.cos(a2) * braco * 0.5;
      const so = o.segura; if (so.ate == null || t <= so.ate) { ctx.save(); ctx.translate(x2, y2); ctx.scale(so.escala || 0.4, so.escala || 0.4); if (PREFABS[so.nome]) PREFABS[so.nome](so); ctx.restore(); }
    }
    ctx.restore();
  }
  function estadoLista(lista, t, campo, padrao) {
    let v = padrao; (lista || []).forEach((k) => { if (t >= k.t) v = k[campo]; }); return v;
  }
  function estadoPose(o, t) {
    const ls = o.poses || [];
    let atual = POSES.de_pe, ant = POSES.de_pe, t0 = -1, dur = 0.22;
    for (const k of ls) { if (t >= k.t) { ant = atual; atual = POSES[k.pose] || POSES.de_pe; t0 = k.t; dur = k.dur || 0.22; } }
    const p = t0 < 0 ? 1 : clamp((t - t0) / dur, 0, 1);
    const c = CURVAS['vai-e-volta'](p);
    const mix = (a, b) => a + (b - a) * c;
    // aceno: o antebraço balança
    const ac = (atual === POSES.acenar) ? Math.sin(t * 14) * 25 : 0;
    return { be: [mix(ant.be[0], atual.be[0]), mix(ant.be[1], atual.be[1])], bd: [mix(ant.bd[0], atual.bd[0]), mix(ant.bd[1], atual.bd[1]) + ac], pe: mix(ant.pe, atual.pe), pd: mix(ant.pd, atual.pd), inc: mix(ant.inc, atual.inc) };
  }
  function visemaEm(o, t) {
    // mastigar: [[de, ate]] alterna boca fechada e aberta (~4 vezes por segundo), sem precisar de voz
    if ((o.mastigar || []).some(([a, b]) => t >= a && t <= b)) return ['A', 'B', 'C', 'B'][Math.floor(t * 8) % 4];
    const V = H.visemas; if (!V || !o.fala) return null;
    const falando = o.fala.some(([a, b]) => t >= a && t <= b); if (!falando) return null;
    const i = Math.floor(t * V.fps); return V.v[i] || 'X';
  }
  function desenharCabeca(s, o, t, vista, E, expr) {
    const C = s.cabeca, L = C.largura, Hc = C.altura;
    const perfil = Math.abs(vista) > 0.85, sx = vista >= 0 ? 1 : -1;
    const costas = !!o.costas;
    // cabelo de trás
    const cab = s.cabelo || {};
    const chanel = cab.estilo === 'franja' && (s.feminina || cab.comprimento); // franja de mulher ganha cabelo até o queixo
    if (cab.estilo === 'longo' || cab.estilo === 'coque' || chanel) {
      if (cab.estilo === 'longo' || chanel) { // mechas dos lados até o ombro; no meio, nada embaixo do queixo (antes virava barba)
        const dx = -vista * L * 0.1, cmp = cab.comprimento || (chanel ? 0.4 : 0.66);
        const d = `M ${-0.57 * L} ${0.12 * Hc} C ${-0.64 * L} ${-0.45 * Hc} ${-0.32 * L} ${-0.64 * Hc} 0 ${-0.64 * Hc} C ${0.32 * L} ${-0.64 * Hc} ${0.64 * L} ${-0.45 * Hc} ${0.57 * L} ${0.12 * Hc} `
          + `C ${0.6 * L} ${0.4 * Hc} ${0.64 * L} ${cmp * Hc} ${0.58 * L} ${(cmp + 0.06) * Hc} Q ${0.45 * L} ${(cmp + 0.12) * Hc} ${0.33 * L} ${cmp * Hc} L ${0.3 * L} ${0.2 * Hc} `
          + `L ${-0.3 * L} ${0.2 * Hc} L ${-0.33 * L} ${cmp * Hc} Q ${-0.45 * L} ${(cmp + 0.12) * Hc} ${-0.58 * L} ${(cmp + 0.06) * Hc} C ${-0.64 * L} ${cmp * Hc} ${-0.6 * L} ${0.4 * Hc} ${-0.57 * L} ${0.12 * Hc} Z`;
        preencher({ tipo: 'caminho', d, x: dx, tam: L }, cab.cor, { sombreado: false });
      }
      if (cab.estilo === 'coque') preencher({ tipo: 'circ', x: -vista * L * 0.25, y: -Hc * 0.58, r: L * 0.24 }, cab.cor);
    }
    // orelhas
    if (!costas && s.orelhas !== false) {
      if (!perfil) { [-1, 1].forEach((lado) => { if (Math.abs(vista) > 0.4 && lado === sx) return; preencher({ tipo: 'circ', x: lado * L * 0.5 - vista * L * 0.12, y: Hc * 0.05, r: L * 0.1 }, s.pele, { sombreado: false }); }); }
      else preencher({ tipo: 'circ', x: -sx * L * 0.05, y: Hc * 0.05, r: L * 0.1 }, s.pele, { sombreado: false });
    }
    const brinco = s.brincos && !costas ? (lado) => preencher({ tipo: 'circ', x: lado * L * 0.5 - vista * L * 0.12, y: Hc * 0.17, r: L * 0.045 }, s.brincos, { sombreado: false }) : null;
    // crânio
    if (C.forma === 'quadrado') preencher({ tipo: 'ret', x: 0, y: 0, l: L, a: Hc, raio: L * 0.3 }, s.pele);
    else preencher({ tipo: 'elipse', x: 0, y: 0, rx: L / 2, ry: Hc / 2 }, s.pele);
    // cabelo da frente
    if (cab.estilo && cab.estilo !== 'careca') {
      ctx.save();
      if (C.forma === 'quadrado') caminhoRet(0, 0, L, Hc, L * 0.3); else { ctx.beginPath(); ctx.ellipse(0, 0, L / 2, Hc / 2, 0, 0, 7); }
      ctx.clip();
      const cc = cor(cab.cor);
      ctx.fillStyle = cc;
      if (costas) { ctx.fillRect(-L, -Hc, L * 2, Hc * 1.6); }
      else if (cab.estilo === 'franja' || cab.estilo === 'longo') { ctx.beginPath(); ctx.moveTo(-L, -Hc); ctx.lineTo(L, -Hc); ctx.lineTo(L, -Hc * 0.12); ctx.quadraticCurveTo(-vista * L * 0.3 + L * 0.2, -Hc * 0.3, -vista * L * 0.3 - L * 0.1, -Hc * 0.08); ctx.quadraticCurveTo(-L * 0.4, -Hc * 0.25, -L, -Hc * 0.05); ctx.closePath(); ctx.fill(); }
      else if (cab.estilo === 'topete') { ctx.beginPath(); ctx.ellipse(-vista * L * 0.15, -Hc * 0.5, L * 0.62, Hc * 0.32, 0, 0, 7); ctx.fill(); }
      else { ctx.beginPath(); ctx.ellipse(-vista * L * 0.12, -Hc * 0.45, L * 0.62, Hc * 0.28, 0, 0, 7); ctx.fill(); }
      ctx.restore();
      if (cab.estilo === 'topete' && !costas) { preencher({ tipo: 'caminho', d: 'M -22 4 C -18 -30 18 -40 36 -20 C 20 -22 8 -14 2 4 Z', x: -vista * L * 0.12 + L * 0.06, y: -Hc * 0.47, escala: L / 150, tam: 80 }, cab.cor, { sombreado: false }); }
      if (C.forma === 'quadrado') caminhoRet(0, 0, L, Hc, L * 0.3); else { ctx.beginPath(); ctx.ellipse(0, 0, L / 2, Hc / 2, 0, 0, 7); }
      if (traco()) ctx.stroke();
    }
    if (costas) return;
    // rosto: os traços andam com a vista (frente → perfil)
    const fx = vista * L * 0.3;
    const olhoY = (s.olhos.altura != null ? s.olhos.altura : 0.02) * Hc;
    const dist = s.olhos.distancia * L * (1 - Math.abs(vista) * 0.45);
    const r = s.olhos.tamanho;
    const piscar = (() => { const per = 3.6; const k = Math.floor((t + (o.fase || 0)) / per); const inicio = k * per + ruido(k + (o.fase || 0) * 10) * 2.4; return (t + (o.fase || 0)) >= inicio && (t + (o.fase || 0)) < inicio + 0.12; })();
    const olhar = { x: chaves(o.olhar, t, 'x', 0), y: chaves(o.olhar, t, 'y', 0) };
    const olhosX = perfil ? [sx * L * 0.26] : [fx - dist / 2, fx + dist / 2];
    const estado = piscar ? 'fechado' : E.olhos;
    ctx.fillStyle = cor(s.olhos.cor || 'tinta'); ctx.strokeStyle = cor(s.olhos.cor || 'tinta'); ctx.lineCap = 'round';
    olhosX.forEach((ox) => {
      const ex = ox + olhar.x * r * 0.6, ey = olhoY + olhar.y * r * 0.6;
      ctx.lineWidth = Math.max(5, r * 0.55);
      if (estado === 'fechado') { ctx.beginPath(); ctx.moveTo(ox - r * 1.1, olhoY); ctx.lineTo(ox + r * 1.1, olhoY); ctx.stroke(); }
      else if (estado === 'feliz') { ctx.beginPath(); ctx.arc(ox, olhoY + r * 0.5, r * 1.1, Math.PI * 1.15, Math.PI * 1.85); ctx.stroke(); }
      else if (estado === 'semicerrado') { ctx.beginPath(); ctx.ellipse(ex, ey + r * 0.3, r * 1.0, r * 0.55, 0, 0, 7); ctx.fill(); }
      else if (estado === 'arregalado') { ctx.fillStyle = cor('papel'); ctx.beginPath(); ctx.arc(ox, olhoY, r * 1.9, 0, 7); ctx.fill(); ctx.lineWidth = 4; ctx.stroke(); ctx.fillStyle = cor(s.olhos.cor || 'tinta'); ctx.beginPath(); ctx.arc(ex, ey, r * 0.9, 0, 7); ctx.fill(); }
      else if (estado === 'olhar_cima') { ctx.beginPath(); ctx.ellipse(ox + r * 0.4, olhoY - r * 0.6, r, r * 1.25, 0, 0, 7); ctx.fill(); }
      else { ctx.beginPath(); ctx.ellipse(ex, ey, r, r * 1.25, 0, 0, 7); ctx.fill(); }
      // cílios (molde feminina): dois risquinhos no canto de fora, de cima
      if (s.feminina && estado !== 'fechado') {
        const lado = perfil ? sx : (ox < fx ? -1 : 1);
        const topo = estado === 'feliz' ? olhoY - r * 0.45 : (estado === 'arregalado' ? olhoY - r * 1.7 : (estado === 'semicerrado' ? ey - r * 0.1 : ey - r * 1.05));
        const borda = estado === 'arregalado' ? r * 1.5 : r * 0.85;
        ctx.save(); ctx.lineWidth = Math.max(4, r * 0.38); ctx.strokeStyle = cor(s.olhos.cor || 'tinta');
        [[0.0, 0.55], [0.5, 0.25]].forEach(([dy, ang]) => { const x0 = ox + lado * borda, y0 = topo + dy * r; ctx.beginPath(); ctx.moveTo(x0, y0); ctx.lineTo(x0 + lado * r * 0.75, y0 - r * ang * 1.2); ctx.stroke(); });
        ctx.restore(); ctx.fillStyle = cor(s.olhos.cor || 'tinta');
      }
      // brilho no olho (flat): um ponto claro
      if ((estado === 'aberto' || estado === 'arregalado') && s.olhos.brilho !== false) { ctx.fillStyle = cor('papel'); ctx.beginPath(); ctx.arc(ex - r * 0.35, ey - r * 0.45, r * 0.32, 0, 7); ctx.fill(); ctx.fillStyle = cor(s.olhos.cor || 'tinta'); }
    });
    // sobrancelhas
    if (s.sobrancelhas !== false) {
      ctx.lineWidth = Math.max(6, r * 0.6); ctx.strokeStyle = cor(cab.cor || 'tinta');
      olhosX.forEach((ox, i) => {
        const lado = perfil ? 1 : (i === 0 ? -1 : 1);
        const sobe = E.sob[0], ang = -E.sob[1] * Math.PI / 180 * lado; // positivo = ponta de dentro desce (bravo); negativo = sobe (triste)
        const by = olhoY - r * (s.feminina ? 2.75 : 2.4) + sobe * 0.6; // na feminina fica mais alta: olhar mais aberto e doce
        ctx.save(); ctx.translate(ox, by); ctx.rotate(ang); ctx.beginPath();
        if (s.feminina) { ctx.lineWidth = Math.max(4, r * 0.34); ctx.moveTo(-lado * r * 1.0, r * 0.12); ctx.quadraticCurveTo(lado * r * 0.35, -r * 0.6, lado * r * 1.15, r * 0.22); } // fina e arqueada
        else { ctx.moveTo(-r * 1.2, 0); ctx.lineTo(r * 1.2, 0); }
        ctx.stroke(); ctx.restore();
      });
    }
    // óculos (molde): {cor, lente, opacidade, raio (x tamanho do olho), largura, forma: redondo|quadrado}
    if (s.oculos && !costas) {
      const OC = s.oculos, R = (OC.raio || 2.8) * r, lw = OC.largura || Math.max(5, r * 0.5);
      const lente = (lx) => { if ((OC.forma || 'redondo') === 'quadrado') caminhoRet(lx, olhoY, R * 2.2, R * 1.8, R * 0.5); else { ctx.beginPath(); ctx.ellipse(lx, olhoY, R * 1.08, R, 0, 0, 7); } };
      const a0 = ctx.globalAlpha;
      ctx.save(); olhosX.forEach((ox) => {
        lente(ox); ctx.globalAlpha = a0 * (OC.opacidade != null ? OC.opacidade : 0.22); ctx.fillStyle = cor(OC.lente || 'papel'); ctx.fill(); ctx.globalAlpha = a0;
        // reflexo nas lentes (personagem.reflexoOculos: itens comuns, recortados pela lente; a lente mede 200 de largura)
        if (o.reflexoOculos && o.reflexoOculos.length) { ctx.save(); ctx.clip(); ctx.translate(ox, olhoY); const k = R * 1.08 / 100; ctx.scale(k, k); o.reflexoOculos.forEach((it) => desenharObjeto(it, t)); ctx.restore(); lente(ox); }
        ctx.lineWidth = lw; ctx.strokeStyle = cor(OC.cor || 'tinta'); ctx.stroke();
      });
      if (olhosX.length === 2) { ctx.beginPath(); ctx.moveTo(olhosX[0] + R * 1.05, olhoY - R * 0.2); ctx.quadraticCurveTo((olhosX[0] + olhosX[1]) / 2, olhoY - R * 0.55, olhosX[1] - R * 1.05, olhoY - R * 0.2); ctx.lineWidth = lw * 0.8; ctx.stroke(); }
      ctx.restore();
    }
    // nariz
    if (s.nariz === 'ponto' && !perfil) { ctx.fillStyle = cor(s.pele + '.sombra'); ctx.beginPath(); ctx.ellipse(fx + sx * L * 0.02, olhoY + Hc * 0.16, L * 0.05, L * 0.04, 0, 0, 7); ctx.fill(); }
    if (s.nariz === 'curva' || perfil) { ctx.strokeStyle = cor(s.pele + '.sombra'); ctx.lineWidth = 6; ctx.beginPath(); const nx = perfil ? sx * L * 0.47 : fx + sx * L * 0.03; ctx.moveTo(nx - sx * 4, olhoY + Hc * 0.08); ctx.quadraticCurveTo(nx + sx * L * 0.07, olhoY + Hc * 0.16, nx - sx * 6, olhoY + Hc * 0.2); ctx.stroke(); }
    // bochecha corada
    if (E.corado || s.bochechas) { ctx.fillStyle = cor(s.bochechas || 'destaque.luz'); [-1, 1].forEach((l) => { if (perfil && l !== sx) return; ctx.beginPath(); ctx.ellipse(fx + l * dist * 0.85, olhoY + Hc * 0.18, L * 0.08, L * 0.045, 0, 0, 7); ctx.fill(); }); }
    if (brinco) { if (perfil) brinco(-sx * 0.1); else [-1, 1].forEach((l) => { if (!(Math.abs(vista) > 0.4 && l === sx)) brinco(l); }); }
    // boca
    const bx = perfil ? sx * L * 0.3 : fx, by = olhoY + Hc * 0.28;
    const vis = visemaEm(o, t);
    desenharBoca(vis ? 'v:' + vis : E.boca, bx, by, L * 0.2 * (perfil ? 0.7 : 1), s);
    if (E.suor) { ctx.save(); ctx.translate(fx + L * 0.42, -Hc * 0.18); ctx.scale(0.22, 0.22); PREFABS.gota({ cor: B.paleta.ceu ? 'ceu' : 'papel' }); ctx.restore(); }
  }
  function desenharBoca(tipo, x, y, w, s) {
    const tinta = cor('tinta'), lingua = cor('destaque.luz'), dentes = cor('papel');
    ctx.save(); ctx.translate(x, y); ctx.lineCap = 'round'; ctx.lineJoin = 'round';
    const lw = Math.max(5, w * 0.16); ctx.lineWidth = lw; ctx.strokeStyle = s && s.labios ? cor(s.labios) : tinta; ctx.fillStyle = tinta;
    const boca = (rx, ry, comLingua) => { ctx.beginPath(); ctx.ellipse(0, 0, rx, ry, 0, 0, 7); ctx.fill(); if (comLingua && ry > w * 0.25) { ctx.save(); ctx.clip(); ctx.fillStyle = lingua; ctx.beginPath(); ctx.ellipse(0, ry * 0.75, rx * 0.7, ry * 0.5, 0, 0, 7); ctx.fill(); ctx.restore(); } };
    switch (tipo) {
      case 'linha': case 'v:X': ctx.beginPath(); ctx.moveTo(-w * 0.6, 0); ctx.quadraticCurveTo(0, w * 0.15, w * 0.6, 0); ctx.stroke(); break;
      case 'v:A': ctx.beginPath(); ctx.moveTo(-w * 0.55, 0); ctx.lineTo(w * 0.55, 0); ctx.stroke(); break; // m b p
      case 'sorriso': ctx.beginPath(); ctx.arc(0, -w * 0.35, w * 0.75, Math.PI * 0.2, Math.PI * 0.8); ctx.stroke(); break;
      case 'risada': ctx.beginPath(); ctx.moveTo(-w * 0.8, -w * 0.1); ctx.quadraticCurveTo(0, w * 1.3, w * 0.8, -w * 0.1); ctx.closePath(); ctx.fill(); ctx.save(); ctx.clip(); ctx.fillStyle = lingua; ctx.beginPath(); ctx.ellipse(0, w * 0.75, w * 0.45, w * 0.3, 0, 0, 7); ctx.fill(); ctx.restore(); break;
      case 'triste': ctx.beginPath(); ctx.arc(0, w * 0.55, w * 0.6, Math.PI * 1.2, Math.PI * 1.8); ctx.stroke(); break;
      case 'o': case 'v:E': boca(w * 0.38, w * 0.48, true); break;
      case 'v:F': boca(w * 0.24, w * 0.3, false); break;
      case 'v:D': boca(w * 0.62, w * 0.58, true); break; // a
      case 'v:C': boca(w * 0.55, w * 0.36, true); break; // e
      case 'v:B': case 'dentes': ctx.beginPath(); caminhoRet(0, 0, w * 1.25, w * 0.5, w * 0.2); ctx.fill(); ctx.fillStyle = dentes; caminhoRet(0, -w * 0.06, w * 1.05, w * 0.22, w * 0.08); ctx.fill(); break; // s i
      case 'v:G': ctx.beginPath(); ctx.ellipse(0, 0, w * 0.5, w * 0.22, 0, 0, 7); ctx.fill(); ctx.fillStyle = dentes; ctx.fillRect(-w * 0.35, -w * 0.2, w * 0.7, w * 0.14); break; // f v
      case 'reta_tensa': ctx.beginPath(); ctx.moveTo(-w * 0.5, w * 0.05); ctx.lineTo(w * 0.5, -w * 0.05); ctx.stroke(); break;
      case 'nojo': ctx.beginPath(); ctx.moveTo(-w * 0.6, w * 0.1); ctx.quadraticCurveTo(-w * 0.2, -w * 0.25, 0, w * 0.05); ctx.quadraticCurveTo(w * 0.3, w * 0.3, w * 0.6, -w * 0.15); ctx.stroke(); break;
      case 'canto': ctx.beginPath(); ctx.moveTo(-w * 0.45, w * 0.05); ctx.quadraticCurveTo(w * 0.1, w * 0.15, w * 0.55, -w * 0.2); ctx.stroke(); break;
      case 'ondulada': ctx.beginPath(); ctx.moveTo(-w * 0.6, 0); ctx.quadraticCurveTo(-w * 0.3, -w * 0.2, 0, 0); ctx.quadraticCurveTo(w * 0.3, w * 0.2, w * 0.6, 0); ctx.stroke(); break;
      default: ctx.beginPath(); ctx.moveTo(-w * 0.6, 0); ctx.lineTo(w * 0.6, 0); ctx.stroke();
    }
    ctx.restore();
  }

  // ---------------- cenas, câmera e planos ----------------
  function planoEm(t) {
    const ps = H.planos;
    for (let i = 0; i < ps.length; i++) if (t >= ps[i].inicio && t < ps[i].fim) return [ps[i], i];
    return [ps[ps.length - 1], ps.length - 1];
  }
  function camera(pl, t) {
    const c = pl.camera || [];
    const cam = { x: chaves(c, t, 'x', 0), y: chaves(c, t, 'y', 0), zoom: chaves(c, t, 'zoom', 1), giro: chaves(c, t, 'giro', 0) };
    // movimento lento contínuo (a câmera nunca fica morta), se o plano pedir
    if (pl.respirar !== false && (B.camera || {}).respirar) { const d = (t - pl.inicio); cam.zoom *= 1 + d * (B.camera.respirar || 0.01); }
    (pl.tremores || []).forEach(([t0, dur, forca]) => { const p = (t - t0) / dur; if (p >= 0 && p < 1) { const k = Math.floor(t * 30); const f = (forca || 18) * (1 - p); cam.x += (ruido(k) - 0.5) * f * 2; cam.y += (ruido(k + 50) - 0.5) * f * 2; } });
    return cam;
  }
  function desenharPlano(pl, t) {
    const cena = H.cenas[pl.cena] || { camadas: [] };
    const cam = camera(pl, t);
    ctx.save();
    ctx.fillStyle = cor(cena.fundo || 'fundo'); ctx.fillRect(0, 0, W, A);
    const camadas = (cena.camadas || []).concat(pl.camadas || []);
    // hud: camada por cima de tudo e presa na tela (rótulos que a câmera não leva embora)
    const pr = (c) => (c.hud ? 1e3 : (c.prof == null ? 1 : c.prof));
    const ordem = camadas.map((c, i) => [c, i]).sort((a, b) => pr(a[0]) - pr(b[0]) || a[1] - b[1]);
    for (const [cam1] of ordem) {
      const d = cam1.hud ? 0 : (cam1.prof == null ? 1 : cam1.prof); // 0 = fixo no fundo, 1 = plano do personagem, >1 = frente
      ctx.save();
      ctx.translate(W / 2, A / 2);
      const z = 1 + (cam.zoom - 1) * d;
      ctx.scale(z, z); ctx.rotate(cam.giro * Math.PI / 180 * d);
      ctx.translate(-cam.x * d, -cam.y * d);
      (cam1.itens || []).forEach((o) => desenharObjeto(o, t));
      ctx.restore();
    }
    ctx.restore();
  }
  function transicao(t) {
    // devolve {pl, i, efeito} considerando a transição de entrada do próximo plano
    const [pl, i] = planoEm(t);
    return { pl, i };
  }

  // ---------------- legendas (palavra por palavra) ----------------
  function desenharLegenda(t) {
    const L = B.legenda || {}; const F = H.falas || [];
    if (L.ligada === false) return;
    const pal = [];
    F.forEach((f) => (f.palavras || []).forEach((p) => pal.push(p)));
    if (!pal.length) return;
    // blocos de até N palavras que não cruzam pausa longa nem fim de frase
    const N = L.palavrasPorVez || 3;
    const blocos = []; let atual = [];
    pal.forEach((p, i) => {
      atual.push(p);
      const prox = pal[i + 1];
      const fimFrase = /[.!?…]$/.test(p.texto);
      if (atual.length >= N || !prox || fimFrase || (prox.t - p.fim) > 0.35) { blocos.push(atual); atual = []; }
    });
    const b = blocos.find((bl) => t >= bl[0].t - 0.02 && t < (bl[bl.length - 1].fim + 0.25));
    if (!b) return;
    const tam = L.tamanho || 92, y = (L.y || 0.6) * A;
    ctx.save();
    ctx.font = `${L.peso || 700} ${tam}px ${L.fonte || 'Fredoka'}`; ctx.textBaseline = 'middle'; ctx.textAlign = 'left';
    const textos = b.map((p) => (L.caixaAlta ? p.texto.toUpperCase() : p.texto).replace(/[,;]$/, ''));
    const esp = tam * 0.28;
    const larg = textos.map((s) => ctx.measureText(s).width);
    const total = larg.reduce((a, c) => a + c, 0) + esp * (textos.length - 1);
    let linhas = [[0, textos.length]];
    const maxL = W * 0.84;
    if (total > maxL && textos.length > 1) { const m = Math.ceil(textos.length / 2); linhas = [[0, m], [m, textos.length]]; }
    linhas.forEach(([a, z], li) => {
      const lt = larg.slice(a, z).reduce((s, c) => s + c, 0) + esp * (z - a - 1);
      let x = W / 2 - lt / 2;
      const yy = y + (li - (linhas.length - 1) / 2) * tam * 1.12;
      for (let j = a; j < z; j++) {
        const p = b[j]; const ativo = t >= p.t && t < p.fim + 0.05;
        const pp = clamp((t - p.t) / 0.12, 0, 1);
        const esc = t < p.t ? 0.92 : (pp < 1 ? 0.92 + 0.13 * CURVAS['vai-e-volta'](pp) : 1);
        ctx.save(); ctx.translate(x + larg[j] / 2, yy); ctx.scale(esc, esc);
        ctx.lineWidth = L.contornoLargura || 16; ctx.strokeStyle = cor(L.contorno || 'tinta'); ctx.lineJoin = 'round';
        ctx.strokeText(textos[j], -larg[j] / 2, 0);
        // o bloco inteiro aparece de uma vez (contorno e letra juntos); a palavra da vez ganha a cor de destaque
        ctx.fillStyle = cor(ativo ? (L.destaque || 'destaque') : (L.cor || 'papel'));
        ctx.fillText(textos[j], -larg[j] / 2, 0);
        ctx.restore();
        x += larg[j] + esp;
      }
    });
    ctx.restore();
  }

  // ---------------- transições entre planos ----------------
  function desenharComTransicao(t) {
    const [pl, i] = planoEm(t);
    const tr = pl.entrada || {};
    const d = tr.dur || 0.3;
    const p = (t - pl.inicio) / d;
    const anterior = H.planos[i - 1];
    if (!anterior || !tr.tipo || tr.tipo === 'corte' || p >= 1) { desenharPlano(pl, t); return; }
    if (tr.tipo === 'chicote') {
      // panorâmica rápida: metade final do plano anterior saindo, metade inicial do novo entrando, com rastro
      const dir = tr.direcao || 1;
      const off = buffer(); const o2 = off.getContext('2d');
      const salvo = ctxTroca(o2);
      if (p < 0.5) { desenharPlano(anterior, Math.min(anterior.fim - 1e-3, t)); }
      else desenharPlano(pl, t);
      ctxTroca(salvo);
      const desloc = (p < 0.5 ? -CURVAS.entra(p * 2) : (1 - CURVAS.sai((p - 0.5) * 2))) * W * 0.9 * dir * (p < 0.5 ? 1 : -1);
      const n = 7; ctx.save();
      ctx.fillStyle = cor(((H.cenas[(p < 0.5 ? anterior : pl).cena] || {}).fundo) || 'fundo'); ctx.fillRect(0, 0, W, A);
      for (let k = 0; k < n; k++) { ctx.globalAlpha = 1 / n * 1.6; ctx.drawImage(off, desloc + (k - n / 2) * 26 * dir, 0); }
      ctx.restore();
      return;
    }
    if (tr.tipo === 'iris' || tr.tipo === 'mergulho') {
      // círculo que fecha no plano anterior e abre no novo; no mergulho, o círculo é da cor da passagem
      const cx = (tr.x != null ? tr.x : 0.5) * W, cy = (tr.y != null ? tr.y : 0.45) * A;
      const R = Math.hypot(W, A);
      if (p < 0.5) {
        desenharPlano(anterior, Math.min(anterior.fim - 1e-3, t));
        const r = R * (1 - CURVAS.entra(p * 2));
        ctx.save(); ctx.fillStyle = cor(tr.cor || 'tinta'); ctx.beginPath(); ctx.rect(0, 0, W, A); ctx.arc(cx, cy, Math.max(0, r), 0, Math.PI * 2); ctx.fill('evenodd'); ctx.restore();
      } else {
        desenharPlano(pl, t);
        const r = R * CURVAS.sai((p - 0.5) * 2);
        ctx.save(); ctx.fillStyle = cor(tr.cor || 'tinta'); ctx.beginPath(); ctx.rect(0, 0, W, A); ctx.arc(W / 2, A / 2, Math.max(0, r), 0, Math.PI * 2); ctx.fill('evenodd'); ctx.restore();
      }
      return;
    }
    if (tr.tipo === 'empurrar') {
      const dir = tr.direcao || 1;
      const off = buffer(); const o2 = off.getContext('2d'); const salvo = ctxTroca(o2);
      desenharPlano(anterior, Math.min(anterior.fim - 1e-3, t));
      ctxTroca(salvo);
      const c = CURVAS.suave(clamp(p, 0, 1));
      ctx.save(); ctx.translate(-c * W * dir, 0); ctx.drawImage(off, 0, 0); ctx.restore();
      ctx.save(); ctx.translate((1 - c) * W * dir, 0); desenharPlano(pl, t); ctx.restore();
      return;
    }
    desenharPlano(pl, t);
  }
  let _buf = null;
  function buffer() { if (!_buf) { _buf = document.createElement('canvas'); _buf.width = W; _buf.height = A; } _buf.getContext('2d').setTransform(1, 0, 0, 1, 0, 0); return _buf; }
  // todo desenho usa "ctx": para desenhar num quadro de rascunho (chicote, empurrar), troca-se o ctx
  function ctxTroca(novo) { const v = ctx; ctx = novo; return v; }
  const ctxReal = ctx;

  // ---------------- quadro ----------------
  async function irPara(t) {
    ctxReal.setTransform(1, 0, 0, 1, 0, 0);
    ctxReal.globalAlpha = 1;
    desenharComTransicao(t);
    desenharLegenda(t);
    if (H.marcaDagua) { ctxReal.save(); ctxReal.globalAlpha = 0.5; ctxReal.font = `700 34px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctxReal.fillStyle = cor('papel'); ctxReal.textAlign = 'right'; ctxReal.fillText(H.marcaDagua, W - 60, 160); ctxReal.restore(); }
  }

  // ---------------- eventos para a sonoplastia ----------------
  function eventos() {
    const ev = [];
    const visitar = (o, plano) => {
      if (!o || typeof o !== 'object') return;
      if (o.entrada) {
        const t0 = o.entrada.t != null ? o.entrada.t : (o.de || plano.inicio);
        const e = o.entrada.efeito || 'pop';
        const som = o.som || ({ pop: 'pop', escala: 'pop', subir: 'deslizar', cair: 'queda', 'deslizar-esquerda': 'deslizar', 'deslizar-direita': 'deslizar', desenhar: 'risco', carimbo: 'carimbo' })[e] || 'pop';
        if (o.som !== 'nenhum') ev.push({ t: t0, som, origem: o.nome || o.tipo });
      }
      if (o.saida && o.saida.som) ev.push({ t: o.saida.t != null ? o.saida.t : (o.ate || 0) - (o.saida.dur || 0.25), som: o.saida.som });
      if (o.tipo === 'personagem') {
        (o.pulos || []).forEach((tp) => ev.push({ t: tp, som: 'pulo' }));
        (o.sustos || []).forEach((tp) => ev.push({ t: tp, som: 'susto' }));
        (o.andar || []).forEach(([a, b]) => { for (let x = a; x < b; x += 1 / (o.passos || 2) / 2) ev.push({ t: x, som: 'passo', vol: 0.5 }); });
        (o.mastigar || []).forEach(([a, b]) => { for (let x = a; x < b; x += 0.5) ev.push({ t: x, som: 'mastigar', vol: 0.6 }); });
        (o.poses || []).forEach((k) => { if (k.som) ev.push({ t: k.t, som: k.som }); });
      }
      (o.itens || []).forEach((it) => visitar(it, plano));
    };
    H.planos.forEach((pl, i) => {
      if (i > 0 && pl.entrada && pl.entrada.tipo && pl.entrada.tipo !== 'corte') ev.push({ t: pl.inicio - (pl.entrada.dur || 0.3) * 0.15, som: pl.entrada.som || ({ chicote: 'chicote', iris: 'iris', mergulho: 'mergulho', empurrar: 'deslizar' })[pl.entrada.tipo] || 'chicote' });
      if (i > 0 && (!pl.entrada || pl.entrada.tipo === 'corte') && pl.somCorte !== 'nenhum') ev.push({ t: pl.inicio, som: pl.somCorte || 'corte', vol: 0.5 });
      (pl.tremores || []).forEach(([t0]) => ev.push({ t: t0, som: 'impacto' }));
      const cena = H.cenas[pl.cena] || {};
      (pl.camadas || []).forEach((c) => (c.itens || []).forEach((o) => visitar(o, pl)));
      if (pl.inicio === firstUse(pl.cena)) (cena.camadas || []).forEach((c) => (c.itens || []).forEach((o) => { if (o.entrada) visitar(o, pl); }));
    });
    (H.sons || []).forEach((s) => ev.push(Object.assign({}, s)));
    return ev.sort((a, b) => a.t - b.t);
  }
  function firstUse(nome) { const p = H.planos.find((x) => x.cena === nome); return p ? p.inicio : -1; }

  // ---------------- folha de modelo do personagem ----------------
  // Desenha o personagem em vistas, expressões e bocas, para a "bíblia" (model sheet).
  function folhaModelo(quem) {
    ctxReal.setTransform(1, 0, 0, 1, 0, 0);
    // folha de modelo em fundo claro (papel), como no papel do estúdio: o traço e as cores leem sem a cena
    ctxReal.fillStyle = cor(B.paleta.papel ? 'papel' : 'fundo'); ctxReal.fillRect(0, 0, W, A);
    const P = H.personagens[quem]; const alt = P.molde.pernas.comprimento + P.molde.corpo.altura + P.molde.cabeca.altura;
    const e1 = 560 / alt;
    const titulo = (txt, y) => { ctxReal.save(); ctxReal.font = `700 54px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctxReal.fillStyle = cor('tinta'); ctxReal.textAlign = 'center'; ctxReal.fillText(txt, W / 2, y); ctxReal.restore(); };
    titulo((P.nome || quem) + ' · modelo', 90);
    [[-1, 'perfil'], [-0.5, '3/4'], [0, 'frente'], [0.5, '3/4'], [1, 'perfil']].forEach(([v, n], i) => {
      ctxReal.save(); ctxReal.translate(120 + i * 210, 760); ctxReal.scale(e1 * 0.62, e1 * 0.62);
      desenharAtor({ quem, vista: v, expr: [{ t: 0, e: 'neutro' }], chao: true }, 0.5); ctxReal.restore();
      ctxReal.save(); ctxReal.font = `500 34px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctxReal.fillStyle = cor('tinta'); ctxReal.textAlign = 'center'; ctxReal.fillText(n, 120 + i * 210, 820); ctxReal.restore();
    });
    titulo('expressões', 900);
    const ex = Object.keys(EXPRESSOES);
    ex.forEach((e, i) => {
      const cx = 135 + (i % 6) * 162, cy = 1010 + Math.floor(i / 6) * 230;
      ctxReal.save(); ctxReal.translate(cx, cy); const esc = 150 / P.molde.cabeca.largura; ctxReal.scale(esc, esc);
      desenharCabeca(P.molde, { quem, fase: 0.7 }, 0.5, 0, EXPRESSOES[e], e); ctxReal.restore();
      ctxReal.save(); ctxReal.font = `500 26px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctxReal.fillStyle = cor('tinta'); ctxReal.textAlign = 'center'; ctxReal.fillText(e.replace('_', ' '), cx, cy + 110); ctxReal.restore();
    });
    titulo('bocas da fala', 1500);
    ['X', 'A', 'B', 'C', 'D', 'E', 'F', 'G'].forEach((v, i) => {
      const cx = 100 + i * 126, cy = 1600;
      ctxReal.save(); ctxReal.translate(cx, cy); desenharBoca('v:' + v, 0, 0, 70, P.molde); ctxReal.restore();
      ctxReal.save(); ctxReal.font = `700 30px ${(B.legenda || {}).fonte || 'Fredoka'}`; ctxReal.fillStyle = cor('tinta'); ctxReal.textAlign = 'center'; ctxReal.fillText(v, cx, cy + 80); ctxReal.restore();
    });
    titulo('poses', 1760);
    const ps = ['de_pe', 'acenar', 'apontar', 'pensar', 'susto', 'comemorar'];
    ps.forEach((p, i) => { ctxReal.save(); ctxReal.translate(110 + i * 172, 1900); ctxReal.scale(e1 * 0.22, e1 * 0.22); desenharAtor({ quem, vista: 0.3, poses: [{ t: 0, pose: p }], expr: [{ t: 0, e: 'feliz' }], chao: false }, 1); ctxReal.restore(); });
  }

  // paleta usada no episódio (o conferir compara com a bíblia)
  function coresUsadas() { return Array.from(usadas); }

  window.melies = { duracao: H.duracao, fps: H.fps || 30, largura: W, altura: A, irPara, pronto: document.fonts.ready };
  window.herge = { irPara, eventos, folhaModelo, coresUsadas, avisos: () => avisos.slice(), poses: Object.keys(POSES), expressoes: Object.keys(EXPRESSOES), prefabs: Object.keys(PREFABS) };
})();
