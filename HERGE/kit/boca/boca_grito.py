"""boca_grito.py: a mesma boca que segue a voz, para rosto GRITANDO: boca escancarada, vista de frente, com as maos em volta.
Igual ao boca_desenho.py no uso:  B=BocaGrito(im,**GRITO04);  quadro=B(abre,largo,dente,fecha,cerra,fala)   (fala=0 = desenho original)
Camadas, de tras para a frente: pescoco -> rosto com o queixo que sobe -> boca (dentes de cima fixos; lingua e dentes de baixo vao com o queixo) -> maos, que nunca mexem."""
import numpy as np,cv2
from boca_desenho import BocaDesenho,lp,_liso
def _pg(sh,p,S=1,x0=0,y0=0):
    m=np.zeros(sh,np.uint8); cv2.fillPoly(m,[np.int32(np.round((np.asarray(p,float)-[x0,y0]+.5)*S*16-8))],255,cv2.LINE_AA,4); return m.astype(np.float32)/255
class BocaGrito(BocaDesenho):
    def __init__(s,im,cima,baixo,apaga,janela,queixo,esconde,area,topo,lab,meio,dedo,S=3,minimo=.36,solta=20,queda=.70,estreita=.60,ponta=()):
        s.im=im; s.S=S; s.k=1.; s.fechada=False; s.x0,s.y0,s.x1,s.y1=area; h,w=im.shape[:2]; X=np.arange(w); s.mi,s.solta,s.qd,s.est=minimo,solta,queda,estreita; s.topo,s.lab=topo,lab; s.meio=meio
        c,b=np.array(cima,float),np.array(baixo,float); s.xe,s.xd=c[0,0],c[-1,0]; s.cx=(s.xe+s.xd)/2; u=np.linspace(0,1,121)
        par=lambda p:(lambda L:np.stack([np.interp(u,L/L[-1],p[:,i]) for i in(0,1)],1))(np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T))]); k=np.hanning(11)[1:-1]; k/=k.sum()
        sua=lambda p:np.stack([np.r_[p[0,i],np.convolve(np.pad(p[:,i],4,'edge'),k,'valid')[1:-1],p[-1,i]] for i in(0,1)],1); s.C,s.B=sua(par(c)),sua(par(b)); s.H0=np.interp(s.cx,s.B[:,0],s.B[:,1])-topo
        # rosto sem boca e sem o polegar na frente do queixo
        m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32(np.array(apaga)*8)],255,shift=3); f=s._placa(im,m).astype(np.float32)
        for pol,cor,li in esconde:
            q=cv2.GaussianBlur(_pg((h,w),pol),(0,0),.7)[...,None]; f=f*(1-q)+np.float32(im[cor[1],cor[0]])*q; l=np.zeros((h,w),np.uint8); cv2.polylines(l,[np.int32(np.array(li)*16)],False,255,9,cv2.LINE_AA,4); l=(l/255.)[...,None]; f=f*(1-l)+np.float32([14,6,10])*l
        s.F=f.astype(np.float32); s.aF=_pg((h,w),[(s.x0-9,s.y0-9)]+list(queixo)+[(s.x1+9,s.y0-9)])
        # pescoco atras do queixo: continua para cima a cor que ja' aparece embaixo dele
        yb=int(max(p[1] for p in queixo)+7); fx=im[yb:yb+3].astype(np.float32).mean(0); ga=np.float32(im[dedo[1],dedo[0]]); xl,xr=esconde[0][2][-2][0],esconde[1][2][-2][0]; fx[:int(xl)+8]=fx[int(xl)+8]; fx[int(xr)-8:]=fx[int(xr)-8]; a=np.clip(np.minimum(X-xl+30,xr+30-X)/30,0,1)[:,None]; a=a*a*(3-2*a); col=fx*a+ga*(1-a); col=cv2.GaussianBlur(col[None],(0,0),6)[0]
        s.N=np.repeat(col[None],h,0).astype(np.float32); mix=np.clip((np.arange(h)-yb+4)/6,0,1)[:,None,None]; s.N=(s.N*(1-mix)+im*mix).astype(np.float32); s.jan=np.array(janela,float); s.HM=im.astype(np.float32).copy(); q=np.zeros((h,w),np.uint8)
        for li in ponta: cv2.polylines(q,[np.int32(np.array(li)*16)],False,255,5,cv2.LINE_AA,4)                # contorno da ponta do polegar, que o queixo escondia
        q=(q/255.)[...,None]; s.HM=(s.HM*(1-q)+np.float32([14,6,10])*q).astype(np.float32)
        # dentro da boca
        d=_pg((h,w),np.concatenate([s.C,s.B[::-1]])); d=cv2.erode(d,np.ones((5,5))); px=im[d>.9]; lu=px.sum(1); s.esc=np.median(px[lu<np.percentile(lu,35)],0); I=im.astype(np.float32); Y=np.arange(h)[:,None]
        claro=lambda q:cv2.GaussianBlur(cv2.morphologyEx(q.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5))).astype(np.float32),(0,0),.8); lum=im.astype(int).sum(2); viva=(d>.5)&(np.abs(im-s.esc).sum(2)>26)
        s.aC=claro(viva&(Y<meio[0])); s.aB=claro(viva&(Y>meio[1])); s.IM=I
        s.yT=meio[2]; s.co=dict(labio=np.median(im[int(s.B[60,1]+8):int(s.B[60,1]+13),int(s.cx)-15:int(s.cx)+15].reshape(-1,3),0),cima=np.float32(im[topo-9,int(s.cx)]),traco=np.array([14,6,10.]),brilho=np.float32(im[int(lab[1]),int(lab[0])])); s.cache={}
    def __call__(s,abre=0,largo=0,dente=0,fecha=0,cerra=0,fala=1.):
        k=tuple(round(float(v)*20)/20 for v in(abre,largo,dente,fecha,cerra,fala))
        if k in s.cache: return s.cache[k]
        ab,la,de,fe,ce,fa=k
        if fa<=.02: return s.im
        m=float(np.clip(-la,0,1)); m=m*m*(3-2*m); ab=lp(1,ab,fa); fe,ce,de,m=fe*fa,ce*fa,de*fa,m*fa
        h=lp(s.mi,1.04,ab**.85); h=lp(h,.30,max(ce,de)); h*=1-fe; rel=(1-min(1,h))*(1-.75*ce)*s.solta; rel=lp(rel,s.solta*1.15,fe); yt=s.topo+rel; Hn=max(0,s.H0*h-rel*(1-fe)*.5)
        wf=lp(1,s.est,m)*(1-.10*fe)*(1-.04*(1-min(1,h))); P=[]
        for c,sg in((s.C,-1),(s.B,1)):
            u=np.linspace(0,1,len(c)); x=s.cx+(c[:,0]-s.cx)*wf; y=yt+(c[:,1]-s.topo)*(Hn/s.H0); xo=s.cx-(s.xd-s.xe)/2*wf*np.cos(np.pi*u); yo=yt+Hn*(.5+sg*.5*np.sin(np.pi*u)**.85); P.append(np.stack([lp(x,xo,m),lp(y,yo,m)],1))
        up,lo=P; arc=fe*(9*(1-np.sin(np.pi*np.linspace(0,1,len(up)))**.8)-2*np.exp(-((np.linspace(0,1,len(up))-.5)/.07)**2)*-1); up[:,1]+=arc; lo[:,1]+=arc; lo[:,1]=np.maximum(lo[:,1],np.interp(lo[:,0],up[:,0],up[:,1])) if fe>.9 else lo[:,1]; mid=len(lo)//2; d=lo[mid,1]-s.B[mid,1]
        S=s.S; W,H=s.x1-s.x0,s.y1-s.y0; xx=(np.arange(W*S)+.5)/S-.5+s.x0; yy=(np.arange(H*S)+.5)/S-.5+s.y0; X,Y=np.meshgrid(xx.astype(np.float32),yy.astype(np.float32)); R=lambda im,y,x=X:cv2.remap(im,x,y.astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
        lb=s.B[:,1].max()+3; qx=lb+62; ys=np.array([s.y0-50,s.topo-6,lb,qx,s.y1+400.]); de_=np.array([0,0,d,d*s.qd,d*s.qd]); sy=np.interp(yy,ys+de_,ys); sY=np.repeat(sy[:,None],W*S,1)     # so' o queixo sobe; em cima nada mexe
        I=R(s.N,Y); a=np.clip(R(s.aF,sY),0,1)[...,None]; I=I*(1-a)+R(s.F,sY)*a
        # labios: faixa escura em cima e dos lados, brilho embaixo
        n=len(up); t=np.linspace(0,1,n); e=np.sin(np.pi*t); gl=12*lp(1,.9,fe); of=np.stack([np.gradient(up[:,1]),-np.gradient(up[:,0])],1); of/=np.hypot(*of.T)[:,None]+1e-6; fo=up+of*(3.5*np.clip(e,0,1)**.5+gl*np.clip(e,0,1)**1.7)[:,None]; s._poli(I,np.concatenate([up,fo[::-1]]),s.co['cima'],.95)
        lo_=np.stack([lo[:,0],lo[:,1]],1); g2=np.clip((np.arange(n)/n-.26)/.48,0,1); z=np.sin(np.pi*g2); s._poli(I,np.concatenate([lo_+np.c_[np.zeros(n),2+0*z],(lo_+np.c_[np.zeros(n),2+15*z])[::-1]]),s.co['labio'],.55)
        for a0,a1 in((.36,.49),(.53,.68)): i=slice(int(a0*n),int(a1*n)+1); q=np.sin(np.pi*np.linspace(0,1,len(t[i]))); s._fita(I,lo[i,0],lo[i,1]+8.5,5.5*q+.2,s.co['brilho'],.8)
        if Hn>1.5:
            D=np.zeros_like(I)+np.float32(s.esc); xw=(s.cx+(X-s.cx)/lp(1,.86,m)).astype(np.float32); ab_=np.clip(R(s.aB,Y-d,xw),0,1)[...,None]; D=D*(1-ab_)+R(s.IM,Y-d,xw)*ab_; ac=np.clip(R(s.aC,Y,xw),0,1)[...,None]; D=D*(1-ac)+R(s.IM,Y,xw)*ac
            M=_pg(I.shape[:2],np.concatenate([up,lo[::-1]]),S,s.x0,s.y0)[...,None]; sm=np.clip(1-(Y-np.interp(X[0],up[:,0],up[:,1])[None])/7,0,1)[...,None]*(1-min(1,h)); D*=1-.45*sm; I=I*(1-M)+D*M
        ink=s.co['traco']; s._traco(I,up,4.6*(e**(.3+.5*fe))+.6,ink); s._traco(I,lo,(4.4 if Hn>1.5 else 5.2)*(e**(.3+.5*fe))+.6,ink)
        # maos por cima, sempre as do desenho
        J=_pg(I.shape[:2],s.jan,S,s.x0,s.y0)[...,None]; o=s.im.copy(); O=R(s.HM,Y); I=O*(1-J)+I*J; r=cv2.resize(I,(W,H),interpolation=cv2.INTER_AREA); j=cv2.resize(J,(W,H),interpolation=cv2.INTER_AREA)[...,None]; mi=min(1,fa/.2); j=np.clip(j*1.0,0,1)*mi
        o[s.y0:s.y1,s.x0:s.x1]=np.where(j>0,np.clip(r*mi+s.im[s.y0:s.y1,s.x0:s.x1]*(1-mi),0,255),s.im[s.y0:s.y1,s.x0:s.x1]); s.cache[k]=o; return o
    def _traco(s,I,p,esp,cor):
        esp=np.broadcast_to(esp,len(p)); g=np.gradient(p,axis=0); g/=np.hypot(*g.T)[:,None]+1e-6; nn=np.c_[-g[:,1],g[:,0]]*esp[:,None]/2; s._poli(I,np.concatenate([p+nn,(p-nn)[::-1]]),cor)
# o grito do EP. 5 (desenho 04). janela = a parte do rosto que se ve entre as maos
GRITO04=dict(cima=[(441,525),(442,500),(446,475),(452,458),(462,446),(474,440.5),(490,439.5),(503,439),(516,438),(530,441),(541,450),(550,466),(556,488),(559,508),(560,525)],
 baixo=[(441,525),(441,545),(444,568),(449,585),(455,593),(462,591),(474,584),(488,580.5),(503,579.5),(518,581),(532,585),(543,589),(550,588),(555,578),(558,560),(560,545),(560,525)],
 apaga=[(436,525),(437,496),(441,470),(448,446),(456,432),(468,424.5),(485,425),(500,428),(516,424.5),(530,426),(541,434),(551,448),(558,470),(563,496),(565,525),(565,550),(561,578),(555,596),(545,597),(532,597),(503,597),(474,598),(462,599),(451,597),(443,582),(437,555)],
 janela=[(447,402),(447,420),(444.5,434),(439,445),(434,460),(423,480),(414,500),(405,520),(401,530),(398.5,540),(392,560),(387,580),(385,600),(384,612),(380,625),(378,645),(382,667),(388,671.5),(397,668),(405,660),(412,651),(421,644),(430,641.5),(438,643.5),(446,651),(451,659),(453,667),(451,675),(445,683),(440,692),(566,692),(560,684),(554,676),(552,668),(554,660),(560,649),(569,643.5),(578,645.5),(586,652),(593,662),(601,669),(609,672),(614,660),(615,640),(614,622),(608,611),(606,600),(607,580),(604.5,575),(599.5,560),(594.5,540),(591,520),(579.5,500),(570.5,480),(569,475),(561,460),(553,440),(548.5,430),(545.5,420),(542.5,402)],
 queixo=[(376,602),(388,615),(404,632),(421,648),(435,663),(448,673.5),(461,681.5),(476,685.5),(490,686.5),(503,687),(517,686),(531,683.5),(547,680.5),(558,672),(568,662.5),(578,650.5),(594,632),(609,614),(624,598)],
 esconde=[([(414,641),(422,637),(432,634),(445,644),(455,658),(470,680),(461,684),(448,676),(434,666),(418,650)],(424,632),[(410,638.5),(421,648),(435,663),(448,673.5),(461,681.5),(472,684.5)]),([(585,641),(578,638),(568,636),(558,643),(549,657),(535,679),(547,683),(559,675),(570,665),(581,652)],(556,648),[(588,639),(578,650.5),(568,662.5),(558,672),(547,680.5),(536,683)])],
 area=(372,400,622,700),topo=439,lab=(490,589),meio=(495,518,470),dedo=(393,640),ponta=[[(437,644),(445,651),(450,659),(452,667),(450,675),(444,683),(436,689)],[(568,644),(560,650.5),(555,660),(553,668),(555,676),(561,684),(568,689)]])
def boca_gritando(wav,texto,fps=30,exagero=1.35,folego=.34):
    """igual ao boca_de, mas na pausa entre as palavras a boca fica a meio caminho (puxando o ar), em vez de escancarada e muda. Antes e depois da fala: o desenho original"""
    from curva_boca import boca_de
    S,T,C=boca_de(wav,texto,fps,exagero=exagero); so=[x for x in S if x['som']!='_']; a,b=so[0]['a']-.05,so[-1]['b']-.05; T=np.asarray(T); d=(T>=a)&(T<=b); f=C['fala']
    C['abre']=np.where(d,C['abre']*f+folego*(1-f),C['abre']); C['largo']=np.where(d,C['largo']*f,C['largo']); C['fala']=np.where(d,1.,f); return S,T,C
