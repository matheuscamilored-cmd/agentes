/* camera.js · a camera anda dentro de uma foto parada (ZEUXIS v1.1)
   Cada foto vem com o mapa de profundidade dela (cinza: claro = perto). O que esta perto cresce e passa rapido,
   o que esta longe quase nao anda. Sem WebGL, ou com movimento reduzido, a pagina fica com as fotos paradas.
   Uso: const pinta = await Camera.abrir(canvas, [{ foto, prof, centro:[x,y] do alvo na foto, foto2, ordem, loja:[x,y,raio] }]);
        pinta([{ t:0, forca:1, perto:1.4, avanca:.3, onde:[.7,.6] }]); */
window.Camera = (() => {
  const V = 'attribute vec2 a;varying vec2 u;void main(){u=vec2(a.x*.5+.5,.5-a.y*.5);gl_Position=vec4(a,0.,1.);}';
  const F = `precision highp float;varying vec2 u;
uniform sampler2D foto,prof,foto2,ordem;uniform vec2 vis,origem,centro;uniform float avanca,luz,tem2,forca,acesa,razao,grao,borra;uniform vec3 loja;
float acha(vec2 v){float t=0.,a=0.,b=1.;for(int i=1;i<=26;i++){t=float(i)/26.;if(t>=1.-avanca*texture2D(prof,centro+v*t).r){b=t;break;}a=t;}
for(int i=0;i<6;i++){t=(a+b)*.5;if(t>=1.-avanca*texture2D(prof,centro+v*t).r)b=t;else a=t;}return b;}
void main(){vec2 o=origem+u*vis,v=o-centro,s=avanca>.001?centro+v*acha(v):o;s=clamp(s,vec2(.001),vec2(.999));
vec3 c=texture2D(foto,s).rgb;
if(borra>.001){float r=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453);for(int i=1;i<13;i++)c+=texture2D(foto,centro+(s-centro)*(1.-borra*(float(i)+r-.5)/12.)).rgb;c/=13.;}
if(tem2>.5){float k=texture2D(ordem,s).r;float m=smoothstep(k-.07,k+.015,luz*1.09);c=mix(c,texture2D(foto2,s).rgb,m);
float pisca=smoothstep(k-.02,k+.015,luz*1.09)*(1.-smoothstep(k+.015,k+.09,luz*1.09))*step(k,.9);c*=1.+pisca*.35;}
if(acesa<1.){float r=1.-smoothstep(0.,loja.z,length((s-loja.xy)*vec2(razao,1.)));c*=mix(vec3(1.),vec3(.05,.09,.2),clamp(r*1.7,0.,1.)*(1.-acesa));}
float g=fract(sin(dot(gl_FragCoord.xy,vec2(12.9898,78.233)))*43758.5453)-.5;c+=g*grao;
gl_FragColor=vec4(c,1.)*forca;}`;
  const carrega = (url) => new Promise((ok, erro) => { const i = new Image(); i.crossOrigin = 'anonymous'; i.onload = () => ok(i); i.onerror = erro; i.src = url; });

  async function abrir(tela, tomadas) {
    const g = tela.getContext('webgl', { alpha: false, antialias: false, powerPreference: 'high-performance' });
    if (!g || g.getShaderPrecisionFormat(g.FRAGMENT_SHADER, g.HIGH_FLOAT).precision < 16) throw new Error('sem webgl');
    const p = g.createProgram();
    [[g.VERTEX_SHADER, V], [g.FRAGMENT_SHADER, F]].forEach(([t, c]) => { const s = g.createShader(t); g.shaderSource(s, c); g.compileShader(s); if (!g.getShaderParameter(s, g.COMPILE_STATUS)) throw new Error(g.getShaderInfoLog(s)); g.attachShader(p, s); });
    g.linkProgram(p); g.useProgram(p);
    g.bindBuffer(g.ARRAY_BUFFER, g.createBuffer()); g.bufferData(g.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), g.STATIC_DRAW);
    g.enableVertexAttribArray(0); g.bindAttribLocation(p, 0, 'a'); g.vertexAttribPointer(g.getAttribLocation(p, 'a'), 2, g.FLOAT, false, 0, 0);
    const U = {}; ['foto', 'prof', 'foto2', 'ordem', 'vis', 'origem', 'centro', 'avanca', 'luz', 'tem2', 'forca', 'acesa', 'razao', 'grao', 'borra', 'loja'].forEach((n) => { U[n] = g.getUniformLocation(p, n); });
    ['foto', 'prof', 'foto2', 'ordem'].forEach((n, i) => g.uniform1i(U[n], i));
    g.enable(g.BLEND); g.blendFunc(g.ONE, g.ONE_MINUS_SRC_ALPHA);
    const textura = (im) => { const t = g.createTexture(); g.bindTexture(g.TEXTURE_2D, t); g.texImage2D(g.TEXTURE_2D, 0, g.RGB, g.RGB, g.UNSIGNED_BYTE, im); [[g.TEXTURE_WRAP_S, g.CLAMP_TO_EDGE], [g.TEXTURE_WRAP_T, g.CLAMP_TO_EDGE], [g.TEXTURE_MIN_FILTER, g.LINEAR], [g.TEXTURE_MAG_FILTER, g.LINEAR]].forEach(([a, b]) => g.texParameteri(g.TEXTURE_2D, a, b)); return t; };
    const prontas = await Promise.all(tomadas.map(async (t) => {
      const [f, d, f2, o] = await Promise.all([t.foto, t.prof, t.foto2, t.ordem].map((x) => (x ? carrega(x) : null)));
      const tf = textura(f), td = textura(d);
      return { ...t, razao: f.naturalWidth / f.naturalHeight, tex: [tf, td, f2 ? textura(f2) : tf, o ? textura(o) : td], tem2: f2 ? 1 : 0 };
    }));
    // aparelho lento: 10 quadros seguidos acima de 30 ms e a cena passa a ser desenhada menor (ate duas vezes)
    let escala = 1, antes = 0, lentos = 0;
    const cuidar = () => { const n = performance.now(), d = n - antes; antes = n; if (d > 1000) return; lentos = d > 30 ? lentos + 1 : 0; if (lentos > 9 && escala > .5) { escala *= .72; lentos = 0; } };
    const medir = () => { cuidar(); const e = escala * Math.min(devicePixelRatio || 1, innerWidth < 821 ? 1.75 : 1.5), w = Math.round(tela.clientWidth * e), h = Math.round(tela.clientHeight * e); if (tela.width !== w || tela.height !== h) { tela.width = w; tela.height = h; g.viewport(0, 0, w, h); } };
    const dentro = (x, m) => Math.min(Math.max(x, 0), m);
    // cada item: { t: numero da tomada, forca: 0 a 1, perto: zoom, avanca: quanto a camera entra (ate .5), onde: [x,y] da tela em que o alvo fica, luz, acesa, borra: rastro da velocidade nas trocas de foto, olha:[x,y] }
    return (itens) => {
      medir(); const rt = tela.width / tela.height;
      for (const it of itens) {
        if (it.forca <= 0) continue; const t = prontas[it.t], z = 1 / (it.perto || 1);
        const vx = (rt > t.razao ? 1 : rt / t.razao) * z, vy = (rt > t.razao ? t.razao / rt : 1) * z, w = it.onde || [.5, .5], ol = it.olha || [0, 0];
        t.tex.forEach((x, i) => { g.activeTexture(g.TEXTURE0 + i); g.bindTexture(g.TEXTURE_2D, x); });
        g.uniform2f(U.vis, vx, vy); g.uniform2f(U.origem, dentro(t.centro[0] - w[0] * vx + ol[0], 1 - vx), dentro(t.centro[1] - w[1] * vy + ol[1], 1 - vy));
        g.uniform2f(U.centro, t.centro[0] + ol[0] * 6, t.centro[1] + ol[1] * 6);
        g.uniform1f(U.avanca, it.avanca || 0); g.uniform1f(U.luz, it.luz || 0); g.uniform1f(U.tem2, t.tem2); g.uniform1f(U.forca, it.forca);
        g.uniform1f(U.acesa, it.acesa ?? 1); g.uniform1f(U.razao, t.razao); g.uniform1f(U.grao, .022); g.uniform1f(U.borra, it.borra || 0); g.uniform3f(U.loja, ...(t.loja || [0, 0, .1]));
        g.drawArrays(g.TRIANGLES, 0, 3);
      }
    };
  }
  return { abrir };
})();
