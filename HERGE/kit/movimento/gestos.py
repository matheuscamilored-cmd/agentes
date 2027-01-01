"""gestos.py: personagem animado POSE A POSE, com desenhos inteiros (corpo e bracos juntos). Aprovado pelo Matheus em 31/12/2026: "Movimentacao perfeita".
Nenhum braco gira solto: cada momento do gesto e' um desenho. Cada folha = 3 desenhos lado a lado em fundo verde liso (pedidos em modelos/gesto_pose_a_pose.md).

  python gestos.py ver folha.png [folha_b.png] saida.jpg         os desenhos alinhados pelo quadril e a silhueta de cada um: olhar ANTES de montar
  python gestos.py gravar gesto.json saida.mp4                   o gesto sozinho, em fundo liso, sem som
  python gestos.py tira gesto.json saida.jpg [--de 14.2 --quadros 24]     quadros seguidos: olhar ANTES de entregar
  python gestos.py --testar                                      com bonecos de teste, sem desenho de fora
gesto.json: {"folhas":["manda.png","manda_b.png"], "roteiro":[[0,0],[0.4,3],[0.5,1],[0.7,4,0,1],[0.77,2,1.6,1],[1.1,5,0.8]], "dura":2.2}

roteiro = [(t0, i, forca, 1)]: a partir de t0 mostra o desenho i (0,1,2 = 1a folha; 3,4,5 = 2a); forca = graus que o corpo passa do ponto ao chegar (0 = nada);
o 4o item liga o rastro de 1 quadro, so' no golpe rapido.
Dentro de uma cena em Skia:  figura(c, folhas, roteiro, x, chao, alt, t)
Personagem que fala:  figura(..., sobre=(i, imagem, na_folha(folhas, i, x, y, k))) poe a boca por cima do desenho i, so' enquanto ele esta' na tela; x,y = canto do
retalho em pixels da folha, k = quantos pixels do retalho valem 1 da folha. Com a boca do kit/boca: sobre=boca_na_pose(folhas, i, B, B(**canais)).
Precisa de: numpy, opencv-python-headless, skia-python (o ambiente do kit/boca/instala.sh ja' tem os tres) e ffmpeg para gravar."""
import numpy as np, cv2, math, hashlib, os, sys, json, subprocess
from functools import lru_cache
import skia
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from recorte import recorta
FPS=30; IMG=os.environ.get('IMG','.'); CACHE=os.path.expanduser(os.environ.get('GESTOS_CACHE','~/.cache/gestos')); os.makedirs(CACHE,exist_ok=True)
SAMP=skia.SamplingOptions(skia.FilterMode.kLinear,skia.MipmapMode.kLinear)
def arq(n): return n if os.path.exists(n) else f'{IMG}/{n}.png'
def _rgba(n): return recorta(arq(n))
def _img(q):
    q=np.ascontiguousarray(q); i=skia.ImageInfo.Make(q.shape[1],q.shape[0],skia.kBGRA_8888_ColorType,skia.kPremul_AlphaType); return skia.Image.MakeRasterCopy(skia.Pixmap(i,q,q.strides[0])).withDefaultMipmaps()
def _corta(n, quantos=3):
    r=_rgba(n); a=(r[...,3]>40).astype(np.uint8); k,l,s,ce=cv2.connectedComponentsWithStats(cv2.dilate(a,np.ones((5,5),np.uint8)))
    g=sorted(range(1,k),key=lambda i:-s[i,4])[:quantos]; g=sorted(g,key=lambda i:ce[i][0]); o=[]
    for q in g:                                                             # fios de cabelo soltos vao com o vizinho mais perto
        m=np.isin(l,[i for i in range(1,k) if i==q or (i not in g and min(g,key=lambda z:abs(ce[z][0]-ce[i][0]))==q)]); f=r.copy(); f[...,3]=np.where(m,f[...,3],0); o.append(f)
    return o
def _liga(a,b,y0=.52):
    """leva o desenho b para o lugar do a, pela roupa da cintura para baixo (o quadril nao sai do lugar)"""
    S=cv2.SIFT_create(4000); h=a.shape[0]
    def kp(r):
        m=(cv2.erode((r[...,3]>200).astype(np.uint8),np.ones((9,9)))*255); m[:int(y0*h)]=0; g=cv2.cvtColor(r[...,:3],cv2.COLOR_BGR2GRAY); return S.detectAndCompute(g,m)
    (ka,da),(kb,db)=kp(a),kp(b); M=[m for m,n in cv2.BFMatcher().knnMatch(db,da,k=2) if m.distance<.78*n.distance]
    if len(M)<8: return None,len(M)
    p=np.float32([kb[m.queryIdx].pt for m in M]); q=np.float32([ka[m.trainIdx].pt for m in M]); A,i=cv2.estimateAffinePartial2D(p,q,method=cv2.RANSAC,ransacReprojThreshold=9); return A,int(i.sum())
@lru_cache(None)
def desenhos(folhas):
    """folhas: tupla de nomes. Devolve [(imagem, x do quadril, y da base)] com tudo na escala e no lugar do 1o desenho"""
    k=hashlib.md5(('|'.join(folhas)+'|'.join(str(os.path.getmtime(arq(n))) for n in folhas)+open(__file__).read().split('def pose')[0]).encode()).hexdigest()[:12]; f=f'{CACHE}/gesto_{k}.npz'
    if not os.path.exists(f) or 'A' not in np.load(f).files:                # guardado de versao antiga: refaz
        F=[x for n in folhas for x in _corta(n)]; b=F[0]; H,W=b.shape[:2]; o=[]; MA=[]
        xs=np.where(b[int(H*.97)][...,3]>60)[0]; qx=xs.mean()
        for i,r in enumerate(F):
            A,n=(np.float32([[1,0,0],[0,1,0]]),0) if i==0 else _liga(b,r)
            g=0 if A is None else abs(math.degrees(math.atan2(A[1,0],A[0,0])))
            if i and (A is None or n<12 or g>2.5 or abs(math.hypot(A[0,0],A[1,0])-1)>.06): x2=np.where(r[int(H*.97)][...,3]>60)[0].mean(); A=np.float32([[1,0,qx-x2],[0,1,0]])
            A=np.float64(A); esc=math.hypot(A[0,0],A[1,0]); print(i,'pontos',n,'escala %.3f giro %.1f'%(esc,math.degrees(math.atan2(A[1,0],A[0,0]))),flush=True); A[:,2]+=(W*.5-qx,0); MA.append(A)
            p=np.dstack([(r[...,:3]*(r[...,3:4]/255.)).astype(np.float32),r[...,3].astype(np.float32)]); o.append(np.clip(cv2.warpAffine(p,A,(W,H),flags=cv2.INTER_LANCZOS4)+.5,0,255).astype(np.uint8))
        u=np.max([x[...,3] for x in o],0); xx=np.where(u.max(0)>30)[0]; x0,x1=max(0,xx.min()-4),min(W,xx.max()+5); np.savez(f,q=np.stack([x[:,x0:x1] for x in o]),x=W*.5-x0,A=np.stack(MA),x0=x0)
    z=np.load(f); MATS[tuple(folhas)]=(z['A'],float(z['x0'])); return [_img(q) for q in z['q']],float(z['x'])
MATS={}
def na_folha(folhas,i,x,y,k=1.):
    """matriz que leva um retalho (k pixels por pixel da folha, canto em x,y da folha) para o lugar certo do desenho i"""
    desenhos(tuple(folhas)); A,x0=MATS[tuple(folhas)]; A=A[i]; return skia.Matrix.MakeAll(A[0,0]/k,A[0,1]/k,A[0,0]*x+A[0,1]*y+A[0,2]-x0,A[1,0]/k,A[1,1]/k,A[1,0]*x+A[1,1]*y+A[1,2],0,0,1)
@lru_cache(None)
def _alfa(n): return _rgba(n)[...,3:]
def boca_na_pose(folhas,i,B,quadro):
    """o sobre= da boca que fala: B = BocaDesenho marcado na FOLHA (nao num recorte dela), quadro = B(abre=..., largo=...)"""
    r=slice(B.y0,B.y1),slice(B.x0,B.x1); a=_alfa(folhas[i//3])[r]; return i,_img(np.dstack([(quadro[r]*(a/255.)).astype(np.uint8),a])),na_folha(folhas,i,B.x0,B.y0)
def pose(t,R):
    k=max([j for j,r in enumerate(R) if t>=r[0]-1e-6] or [0]); return R[k][1],t-R[k][0],(R[k-1][1] if k else None),(R[k][2] if len(R[k])>2 else 0.),len(R[k])>3,(R[k+1][0]-R[k][0] if k+1<len(R) else 9.)
def figura(c,folhas,R,x,chao,alt,t,s=0,cf=None,esp=1,rastro=True,treme=0.,resp=1.,sobre=None):
    """(x,chao) = meio do quadril na base do desenho; alt = altura do desenho inteiro na tela"""
    I,qx=desenhos(tuple(folhas)); i,dt,ant,forca,rapido,dura=pose(t,R); im=I[i]; e=alt/im.height()
    g=forca*math.exp(-9*dt)*math.cos(dt*21); r=math.sin(t*2.2+s)                 # chega, passa um pouco e assenta
    c.save(); c.translate(x+treme*math.sin(t*61)*2.4,chao+treme*math.cos(t*53)*1.2); c.rotate(g+.22*resp*math.sin(t*1.3+s)); c.scale(e*esp,e*(1+.0035*resp*r)); p=skia.Paint(AntiAlias=True)
    if cf: p.setColorFilter(cf)
    if rastro and rapido and ant is not None and dt<1/FPS-1e-3:                 # 1 quadro so: o desenho de antes fica por tras, borrado e claro
        q=skia.Paint(AntiAlias=True); q.setAlphaf(.26); q.setImageFilter(skia.ImageFilters.Blur(5,5)); c.drawImage(I[ant],-qx,-im.height(),SAMP,q)
    c.drawImage(im,-qx,-im.height(),SAMP,p)
    if sobre is not None and sobre[0]==i: c.save(); c.translate(-qx,-im.height()); c.concat(sobre[2]); c.drawImage(sobre[1],0,0,SAMP,p); c.restore()
    c.restore()
# ---------- linha de comando
def _quadro(g,t,W=720,H=900,fundo=0xff3a3450):
    S=skia.Surface(W,H); c=S.getCanvas(); c.clear(fundo); alt=g.get('alt',H*.9); figura(c,g['folhas'],[tuple(r) for r in g['roteiro']],g.get('x',W/2),g.get('chao',H+10),alt,t); return S.makeImageSnapshot().toarray(colorType=skia.kBGRA_8888_ColorType)[...,:3].copy()
def _le(f):
    g=json.load(open(f)); d=os.path.dirname(os.path.abspath(f)); g['folhas']=[n if os.path.isabs(n) else os.path.join(d,n) for n in g['folhas']]; g.setdefault('dura',g['roteiro'][-1][0]+1.); return g
def ver(folhas,sai):
    I,_=desenhos(tuple(folhas)); L=[]
    for n,im in enumerate(I):
        a=im.toarray(colorType=skia.kBGRA_8888_ColorType); h=460; w=int(h*a.shape[1]/a.shape[0]); a=cv2.resize(a,(w,h),interpolation=cv2.INTER_AREA); m=a[...,3:]/255.
        x=(a[...,:3]*m+np.array([150,140,140])*(1-m)); z=np.array([30,20,20])*m+255*(1-m); q=np.vstack([x,z]).astype(np.uint8).copy(); cv2.putText(q,str(n),(8,30),0,.9,(255,255,255),2,cv2.LINE_AA); L.append(q)
    cv2.imwrite(sai,np.hstack(L)); print(len(L),'desenhos em',sai)
def tira(g,sai,de=0.,n=24):
    L=[]
    for i in range(n):
        q=cv2.resize(_quadro(g,de+i/FPS),(240,300),interpolation=cv2.INTER_AREA); cv2.putText(q,'%.2f'%(de+i/FPS),(6,20),0,.55,(255,255,255),1,cv2.LINE_AA); L.append(q)
    L+=[np.zeros_like(L[0])]*(-n%8); cv2.imwrite(sai,np.vstack([np.hstack(L[i:i+8]) for i in range(0,len(L),8)])); print(n,'quadros seguidos em',sai)
def gravar(g,sai):
    f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','720x900','-r',str(FPS),'-i','-','-c:v','libx264','-crf','18','-pix_fmt','yuv420p',sai],stdin=subprocess.PIPE); n=int(g['dura']*FPS)
    for i in range(n): f.stdin.write(_quadro(g,i/FPS).tobytes())
    f.stdin.close(); f.wait(); print(n,'quadros em',sai)
def avisos(R):
    """o que da' para conferir no tempo do gesto sem olhar o desenho (tabela do GUIA_CORPO_E_BRACOS.md)"""
    a=[]; R=[tuple(r) for r in R]
    if len(R)<4: a.append('menos de 4 desenhos: faltam a antecipacao e os do meio')
    if len(R)>1 and R[1][0]-R[0][0]<.4-1e-6: a.append('pose de saida dura menos de 0,4 s: ninguem ve de onde ele sai')
    for p,q in zip(R,R[1:]):
        if q[0]-p[0]<2/FPS-1e-3: a.append(f'desenho {p[1]} em {p[0]:.2f} s fica menos de 2 quadros')
    if sum(1 for r in R if len(r)>3)>2: a.append('rastro em mais de 2 desenhos')
    if R and max((abs(r[2]) for r in R if len(r)>2),default=0)>5: a.append('chegada de mais de 5 graus: o corpo balanca')
    return a
def testar():
    n=0
    def ok(c,m):
        nonlocal n; n+=not c; print('ok   ' if c else 'FALHA',m)
    def folha(p,angs,des):
        b=np.zeros((900,1500,3),np.uint8); b[:]=(0,255,0); r=np.random.RandomState(3)
        for k,(g,d) in enumerate(zip(angs,des)):
            x=250+500*k+d; cv2.rectangle(b,(x-90,330),(x+90,899),(60,70,120),-1); cv2.circle(b,(x,240),80,(150,180,220),-1); q=np.random.RandomState(7)
            for _ in range(160): u=q.randint(-80,80); v=q.randint(480,890); cv2.circle(b,(x+u,v),q.randint(3,9),tuple(int(z) for z in q.randint(20,200,3)*np.array([1,.3,1])),-1)
            e=(x+80,370); co=(int(e[0]+75*math.cos(g)),int(e[1]+75*math.sin(g))); cv2.line(b,e,co,(150,180,220),34); cv2.line(b,co,(co[0]+10,co[1]-90),(150,180,220),28)
        cv2.imwrite(p,b)
    import tempfile
    with tempfile.TemporaryDirectory() as T:
        A,B=T+'/a.png',T+'/b.png'; folha(A,(1.2,.6,0.),(0,14,-10)); folha(B,(.9,.3,.1),(8,-12,5)); I,qx=desenhos((A,B)); ok(len(I)==6,'duas folhas dao 6 desenhos')
        q=[]
        for im in I: a=im.toarray(colorType=skia.kBGRA_8888_ColorType); q.append(np.where(a[-40,:,3]>200)[0].mean())
        ok(max(q)-min(q)<2.5,'o quadril nao pula de um desenho para o outro (%.1f px)'%(max(q)-min(q)))
        g=dict(folhas=[A,B],roteiro=[(0,0),(.4,3),(.5,1),(.7,4,0,1),(.77,2,1.6,1),(1.1,5,.8)]); ok(pose(.45,g['roteiro'])[0]==3 and pose(.8,g['roteiro'])[0]==2,'o desenho certo na hora certa')
        ok(np.abs(_quadro(g,.7).astype(int)-_quadro(dict(g,roteiro=[r[:3] for r in g['roteiro']]),.7)).sum()>0 and not np.abs(_quadro(g,.735).astype(int)-_quadro(dict(g,roteiro=[r[:3] for r in g['roteiro']]),.735)).sum(),'rastro dura 1 quadro so')
        ok(not avisos(g['roteiro']),'roteiro aprovado passa'); ok(len(avisos([(0,0),(.1,1),(.13,2,9)]))==4,'roteiro ruim avisa')
        def dif(i,q,t):                                                         # um pedaco da propria folha, posto de volta: nao pode mudar o desenho
            S=[skia.Surface(720,900) for _ in 'ab']; b=_rgba(B)[500:700,690:800].copy(); b[...,:3]=(b[...,:3]*(b[...,3:4]/255.)).astype(np.uint8); im=_img(cv2.resize(b,None,fx=2,fy=2))
            for s,z in zip(S,(None,(i,im,na_folha((A,B),i,690+q,500,2)))): figura(s.getCanvas(),(A,B),g['roteiro'],360,910,810,t,sobre=z)
            a,b=[s.toarray(colorType=skia.kBGRA_8888_ColorType).astype(int) for s in S]; return np.abs(a-b).mean()
        ok(dif(4,0,.72)<.3 and dif(4,40,.72)>2*dif(4,0,.72),'retalho (boca) cai no lugar certo do desenho (%.2f; fora do lugar %.2f)'%(dif(4,0,.72),dif(4,40,.72))); ok(dif(4,0,.8)==0,'retalho so aparece no desenho dele')
        class Boca: y0,y1,x0,x1=500,700,690,800
        S=[skia.Surface(720,900) for _ in 'ab']; [figura(s.getCanvas(),(A,B),g['roteiro'],360,910,810,.72,sobre=z) for s,z in zip(S,(None,boca_na_pose((A,B),4,Boca,cv2.imread(B))))]
        a,b=[s.toarray(colorType=skia.kBGRA_8888_ColorType).astype(int) for s in S]; ok(np.abs(a-b).mean()<.3,'boca_na_pose sem fala devolve o desenho igual')
    print(f'{n} falha(s)'); return n
if __name__=='__main__':
    A=sys.argv[1:]
    if A==['--testar']: sys.exit(1 if testar() else 0)
    if len(A)<3 or A[0] not in('ver','gravar','tira'): sys.exit(__doc__)
    if A[0]=='ver': ver(A[1:-1],A[-1])
    else:
        g=_le(A[1]); [print('AVISO',a) for a in avisos(g['roteiro'])]; op=dict(zip(A[3::2],A[4::2]))
        gravar(g,A[2]) if A[0]=='gravar' else tira(g,A[2],float(op.get('--de',0)),int(op.get('--quadros',24)))
