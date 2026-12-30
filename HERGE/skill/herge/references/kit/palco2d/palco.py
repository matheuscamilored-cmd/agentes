"""Palco 2D em Skia: tinta, luz, câmera, legenda. Estilo aprovado em 29/12/2026 (contorno grosso, noite roxa, luz quente, recorte de luz)."""
import skia,math,os,json,random
import numpy as np
W,H=1080,1920; FPS=24
INK=0xff1a0e2b
BM=skia.BlendMode
def C(h,a=1.0):
    a=max(0.,min(1.,float(a)))
    if isinstance(h,int): return h if a==1 else (h&0xffffff)|(int(((h>>24)&255)*a)<<24)
    h=h.lstrip('#'); h=''.join(z*2 for z in h) if len(h)==3 else h; return (int(a*255)<<24)|int(h,16)
def mix(a,b,t):
    a=C(a);b=C(b);t=max(0,min(1,t)); r=0
    for s in(24,16,8,0): r|=int(((a>>s)&255)*(1-t)+((b>>s)&255)*t+.5)<<s
    return r
def lp(a,b,t): return a+(b-a)*t
def cl(x,a=0.,b=1.): return max(a,min(b,x))
def ss(t,a=0.,b=1.):
    t=cl((t-a)/(b-a) if b!=a else float(t>=a)); return t*t*(3-2*t)
def eo(t,a=0.,b=1.): t=cl((t-a)/(b-a)); return 1-(1-t)**3
def mola(t,a,d=.35,over=1.6):
    """entra com passada de ponto"""
    x=cl((t-a)/d)
    if x<=0: return 0.
    if x>=1: return 1.
    return 1+ (over+1)*(x-1)**3+over*(x-1)**2
def rnd(s): return random.Random(s)
def ruido(t,s=0,f=1.0):
    return (math.sin(t*2.1*f+s*1.7)+math.sin(t*3.7*f+s*4.1+1)*.6+math.sin(t*6.3*f+s*2.3)*.3)/1.9
def P(col=None,st=None,sh=None,blur=0,bm=None,a=1.0,cap=True,pe=None,cf=None):
    p=skia.Paint(AntiAlias=True)
    if col is not None: p.setColor(C(col,a))
    elif a<1: p.setAlphaf(a)
    if st: p.setStyle(skia.Paint.kStroke_Style); p.setStrokeWidth(st)
    if st and cap: p.setStrokeCap(skia.Paint.kRound_Cap); p.setStrokeJoin(skia.Paint.kRound_Join)
    if sh: p.setShader(sh)
    if blur: p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle,blur))
    if bm is not None: p.setBlendMode(bm)
    if pe: p.setPathEffect(pe)
    if cf: p.setColorFilter(cf)
    return p
def glin(x0,y0,x1,y1,cols,pos=None): return skia.GradientShader.MakeLinear([skia.Point(x0,y0),skia.Point(x1,y1)],[C(c) for c in cols],pos)
def grad(x,y,r,cols,pos=None): return skia.GradientShader.MakeRadial(skia.Point(x,y),max(r,1),[C(c) for c in cols],pos)
# ---------- formas
def curva(pts,fecha=True,t=.5):
    p=skia.Path(); n=len(pts); g=lambda i: pts[i%n] if fecha else pts[max(0,min(n-1,i))]
    p.moveTo(*pts[0])
    for i in range(n if fecha else n-1):
        a,b,c,d=g(i-1),g(i),g(i+1),g(i+2); k=t/3*2
        p.cubicTo(b[0]+(c[0]-a[0])*k/2,b[1]+(c[1]-a[1])*k/2,c[0]-(d[0]-b[0])*k/2,c[1]-(d[1]-b[1])*k/2,c[0],c[1])
    if fecha: p.close()
    return p
def poli(pts,fecha=True):
    p=skia.Path(); p.moveTo(*pts[0]); [p.lineTo(*q) for q in pts[1:]]
    if fecha: p.close()
    return p
def rr(x,y,w,h,r=0):
    p=skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x,y,w,h),r,r)); return p
def oval(cx,cy,rx,ry,rot=0):
    p=skia.Path(); p.addOval(skia.Rect.MakeXYWH(cx-rx,cy-ry,2*rx,2*ry))
    if rot: p=p.makeTransform(skia.Matrix.RotateDeg(rot,skia.Point(cx,cy))) if hasattr(p,'makeTransform') else tr(p,skia.Matrix.RotateDeg(rot,skia.Point(cx,cy)))
    return p
def tr(p,m): q=skia.Path(p); q.transform(m); return q
def uni(*ps):
    b=ps[0]
    for q in ps[1:]:
        try: b=skia.Op(b,q,skia.PathOp.kUnion_PathOp)
        except Exception: z=skia.Path(b); z.addPath(q); b=z
    return b
def tinta(c,p,fill=None,w=9,ink=INK,sh=None,som=None,somc=None,luzp=None,luzc=None):
    """preenche, sombreia por dentro e contorna"""
    if fill is not None or sh: c.drawPath(p,P(fill,sh=sh))
    if som is not None or luzp is not None:
        c.save(); c.clipPath(p,doAntiAlias=True)
        if som is not None:
            for q in (som if isinstance(som,(list,tuple)) else [som]): c.drawPath(q,P(somc if somc is not None else mix(fill,'#2a1450',.38)))
        if luzp is not None:
            for q in (luzp if isinstance(luzp,(list,tuple)) else [luzp]): c.drawPath(q,P(luzc if luzc is not None else mix(fill,'#ffffff',.3)))
        c.restore()
    if w: c.drawPath(p,P(ink,st=w))
def risco(c,pts,w=6,ink=INK,a=1.0,curv=True): c.drawPath(curva(pts,False) if curv else poli(pts,False),P(ink,st=w,a=a))
def fita(pts,ws):
    """traço de espessura variável: pontos + meia largura em cada um"""
    L=[];R=[]; n=len(pts)
    for i,(x,y) in enumerate(pts):
        a=pts[max(0,i-1)];b=pts[min(n-1,i+1)]; dx,dy=b[0]-a[0],b[1]-a[1]; d=math.hypot(dx,dy) or 1; nx,ny=-dy/d,dx/d
        L.append((x+nx*ws[i],y+ny*ws[i])); R.append((x-nx*ws[i],y-ny*ws[i]))
    return curva(L+R[::-1],True,.5)
# ---------- superfícies e figuras com luz
_S={}
def surf(k,w=W,h=H):
    s=_S.get((k,w,h))
    if s is None: s=_S[(k,w,h)]=skia.Surface(w,h)
    s.getCanvas().restoreToCount(1); s.getCanvas().resetMatrix(); s.getCanvas().clear(0); return s
LIN=skia.SamplingOptions(skia.FilterMode.kLinear)
def figura(c,fn,rim=(),grad_=None,mult=None,escuro=0,escc='#0a0620',desf=0,alpha=1.0,silhueta=None,sombra=None,key='f',caixa=None):
    """desenha fn(canvas) numa folha à parte e aplica luz só nela.
    rim: [(cor,dx,dy,força,maciez)] luz de recorte vindo do lado (-dx,-dy). mult: shader multiplicado. grad_: shader por cima (srcatop).
    caixa: (x0,y0,x1,y1) no espaço de quem chama; só esse pedaço é calculado (bem mais rápido)."""
    M=c.getTotalMatrix(); X0,Y0,X1,Y1=0,0,W,H
    if caixa:
        r=M.mapRect(skia.Rect.MakeLTRB(*caixa)); m=30+3*desf; X0,Y0=max(0,int(r.left()-m)),max(0,int(r.top()-m)); X1,Y1=min(W,int(r.right()+m)),min(H,int(r.bottom()+m))
        if X1-X0<4 or Y1-Y0<4: return
    w,h=X1-X0,Y1-Y0; s=skia.Surface(w,h); k=s.getCanvas(); k.clear(0); base_m=skia.Matrix.Translate(-X0,-Y0); k.setMatrix(skia.Matrix.Concat(base_m,M)); fn(k); k.restoreToCount(1); k.setMatrix(base_m)
    base=s.makeImageSnapshot(); full=skia.Rect.MakeLTRB(X0,Y0,X1,Y1); SO=skia.SamplingOptions()
    if silhueta is not None: k.drawPaint(P(silhueta,bm=BM.kSrcATop))
    if mult is not None: k.drawRect(full,P(sh=mult,bm=BM.kMultiply)); k.drawImage(base,X0,Y0,SO,P(bm=BM.kDstIn))
    if escuro: k.drawRect(full,P(escc,a=escuro,bm=BM.kSrcATop))
    if grad_ is not None: k.drawRect(full,P(sh=grad_,bm=BM.kSrcATop))
    if rim:
        w2,h2=max(1,w//2),max(1,h//2); q0=skia.Surface(w2,h2); q0.getCanvas().clear(0); q0.getCanvas().drawImageRect(base,skia.Rect.MakeWH(w2,h2),LIN,None); peq=q0.makeImageSnapshot()
        for r in rim:
            col,dx,dy,f=r[:4]; mac=(r[4] if len(r)>4 else 5)/2
            if f<.03: continue
            s2=skia.Surface(w2,h2); q=s2.getCanvas(); q.clear(0); q.drawImage(peq,0,0,SO,P(cf=skia.ColorFilters.Blend(C(col),BM.kSrcIn)))
            q.drawImage(peq,dx/2,dy/2,SO,skia.Paint(BlendMode=BM.kDstOut,ImageFilter=skia.ImageFilters.Blur(mac,mac)) if mac else P(bm=BM.kDstOut))
            k.drawImageRect(s2.makeImageSnapshot(),full,LIN,P(bm=BM.kScreen,a=f))
        k.drawImage(base,X0,Y0,SO,P(bm=BM.kDstIn))
    im=s.makeImageSnapshot(); c.save(); c.resetMatrix()
    if sombra: col,dx,dy,b,a=sombra; c.drawImage(base,X0+dx,Y0+dy,SO,skia.Paint(ImageFilter=skia.ImageFilters.Blur(b,b),ColorFilter=skia.ColorFilters.Blend(C(col),BM.kSrcIn),Alphaf=a))
    if desf: c.drawImage(im,X0,Y0,SO,skia.Paint(ImageFilter=skia.ImageFilters.Blur(desf,desf),Alphaf=alpha))
    else: c.drawImage(im,X0,Y0,SO,P(a=alpha))
    c.restore()
_F={}
def fundo(c,key,fn,w=W,h=H,x=0,y=0,esc=1.15,desf=0):
    """cenário parado desenhado uma vez só (cache), em esc vezes a resolução"""
    im=_F.get(key)
    if im is None:
        s=skia.Surface(int(w*esc),int(h*esc)); k=s.getCanvas(); k.clear(0); k.scale(esc,esc); k.translate(-x,-y); fn(k); im=s.makeImageSnapshot()
        if desf:
            s2=skia.Surface(int(w*esc),int(h*esc)); s2.getCanvas().clear(0); s2.getCanvas().drawImage(im,0,0,skia.SamplingOptions(),skia.Paint(ImageFilter=skia.ImageFilters.Blur(desf*esc,desf*esc,skia.TileMode.kClamp))); im=s2.makeImageSnapshot()
        _F[key]=im
        if len(_F)>14: _F.pop(next(iter(_F)))
    c.drawImageRect(im,skia.Rect.MakeXYWH(x,y,w,h),skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear) if hasattr(skia,'MipmapMode') else skia.SamplingOptions(skia.CubicResampler.Mitchell()))
def cam(c,x=540,y=960,z=1.0,r=0): c.translate(540,960); c.scale(z,z); c.rotate(r); c.translate(-x,-y)
def mao_cam(t,k=1.0,s=0): return ruido(t,s,.55)*7*k,ruido(t,s+9,.5)*7*k,ruido(t,s+4,.4)*.35*k
# ---------- luzes de cena
def tela(c,col=None,a=1.0,bm=None,sh=None):
    c.save(); c.resetMatrix(); c.drawRect(skia.Rect.MakeWH(W,H),P(col,a=a,bm=bm,sh=sh)); c.restore()
def brilho(c,x,y,r,col,a=.8,bm=BM.kScreen,ry=None):
    c.save(); c.translate(x,y)
    if ry: c.scale(1,ry/r)
    c.drawCircle(0,0,r,P(sh=grad(0,0,r,[C(col,a),C(col,a*.42),C(col,0)],[0,.38,1]),bm=bm)); c.restore()
def feixe(c,pts,col,a=.35,blur=14,bm=BM.kScreen): c.drawPath(poli(pts),P(col,a=a,blur=blur,bm=bm))
_g=None
def grao(c,fi,a=.10):
    global _g
    if _g is None:
        R=np.random.default_rng(3); _g=[]
        for i in range(3):
            n=R.normal(128,34,(H//2,W//2)); m=np.array(n); m=(m+np.roll(m,1,0)+np.roll(m,1,1))/3; m=128+(m-128)*1.6
            b=np.zeros((H//2,W//2,4),np.uint8); b[...,:3]=np.clip(m,0,255)[...,None]; b[...,3]=255; _g.append(skia.Image.fromarray(b))
    c.save(); c.resetMatrix(); c.drawImageRect(_g[(fi//3)%3],skia.Rect.MakeWH(W,H),skia.SamplingOptions(skia.FilterMode.kLinear),P(bm=BM.kSoftLight,a=a*3)); c.restore()
def vinheta(c,a=.62,col='#07031a',r=1250,cy=900): tela(c,sh=skia.GradientShader.MakeRadial(skia.Point(540,cy),r,[C(col,0),C(col,0),C(col,a)],[0,.5,1]))
# ---------- texto
_T={}
def fonte(n='BarlowCondensed-Black',tam=96):
    f=_T.get(n)
    if f is None:
        ft=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','fontes'); f=next((g for g in (skia.Typeface.MakeFromFile(q) for q in (os.path.expanduser(f'~/.fonts/{n}.ttf'),os.path.join(ft,n+'.ttf'),os.path.join(ft,'BarlowCondensed-800.ttf')) if os.path.exists(q)) if g),None)
        if f is None: raise SystemExit('fonte não encontrada: '+n)
        _T[n]=f
    q=skia.Font(f,tam); q.setSubpixel(True); q.setEdging(skia.Font.Edging.kAntiAlias); return q
def texto(c,s,x,y,tam=96,col='#ffffff',f='BarlowCondensed-Black',al=0,ink=None,wi=0,a=1.0,rot=0,blur=0):
    q=fonte(f,tam); w=q.measureText(s); x0=x-w*(.5 if al==0 else 0 if al<0 else 1)
    if rot: c.save(); c.rotate(rot,x,y)
    if ink is not None: c.drawString(s,x0,y,q,P(ink,st=wi,a=a))
    c.drawString(s,x0,y,q,P(col,a=a,blur=blur))
    if rot: c.restore()
    return w
def blocos(itens,mx=4,ml=24):
    """quebra cada fala em blocos curtos de legenda, com tempo por palavra"""
    B=[]
    for it in itens:
        cur=[]
        def fl():
            if cur: B.append(dict(q=it['q'],id=it['id'],t0=cur[0][1],t1=cur[-1][2],w=list(cur))); cur.clear()
        ws=[[a,it['t0']+b,it['t0']+d] for a,b,d in it['w']]
        for k,w in enumerate(ws):
            cur.append(w); n=sum(len(z[0])+1 for z in cur); fim=w[0][-1] in '.?!:' or (w[0][-1]==',' and len(cur)>=2); resto=len(ws)-k-1
            if fim or len(cur)>=mx or (n>=ml-5 and resto>1): fl()
        fl()
    for i,b in enumerate(B): b['fim']=min(b['t1']+.55,B[i+1]['t0']-.02) if i+1<len(B) else b['t1']+.6
    return B
COR={'nar':'#ffb347'}
GRANDE=('criança',)
def legenda(c,B,t,y=1500,tam=98,cores=COR,padrao='#ffb347',f='BarlowCondensed-Black'):
    for b in B:
        if b['t0']-.04<=t<b['fim']:
            if b['q'] in GRANDE: tam=138
            q=fonte(f,tam); esp=tam*.23; ws=[q.measureText(w[0]) for w in b['w']]; tot=sum(ws)+esp*(len(ws)-1); k=min(1,960/tot); e=lp(.9,1,mola(t,b['t0']-.04,.16))*k
            c.save(); c.resetMatrix(); c.translate(540,y); c.scale(e,e); x=-tot/2; cor=cores.get(b['q'],padrao)
            for (w,a0,a1),lw in zip(b['w'],ws): c.drawString(w,x,5,q,P('#0d0620',st=34)); x+=lw+esp
            x=-tot/2
            for (w,a0,a1),lw in zip(b['w'],ws):
                on=a0-.03<=t; ag=on and t<a1+.09
                c.drawString(w,x,0,q,P(cor if ag or (on and b['q'] in GRANDE) else '#fff3e2' if on else '#b9b2cf')); x+=lw+esp
            c.restore(); return
