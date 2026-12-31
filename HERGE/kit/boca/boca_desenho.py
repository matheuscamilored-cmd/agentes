"""boca_desenho.py: boca que fala em desenho parado (GPT, FLUX...), sem esticar a imagem.
Como funciona, igual ao recorte de papel dos estudios:
 1) apaga a boca do desenho e completa a pele (placa limpa);  2) o dente de cima fica preso no rosto e so' aparece pela abertura;
 3) o dente de baixo e o queixo descem com a mandibula;       4) o labio e' redesenhado por cima, com as cores e o traco do proprio desenho.
A forma vem dos canais de curva_boca.py (abre, largo, dente, fecha, cerra, fala). fala=0 devolve o desenho original.
Marcar uma vez por desenho (ver MULHER14): cima, baixo, labio (borda de baixo do labio), queixo, em pixels da imagem."""
import numpy as np,cv2
def _pol(p,xs): p=np.array(sorted(p),float); return np.interp(xs,p[:,0],p[:,1])
def _liso(y,n=9): k=np.hanning(n+2)[1:-1]; k/=k.sum(); return np.convolve(np.pad(y,n//2,'edge'),k,'valid')
def lp(a,b,t): return a+(b-a)*t
class BocaDesenho:
    def __init__(s,im,cima,baixo,labio,queixo,pesc=80,S=3,folga=(11,9),alt=(28,112),sobe=.36,estreita=.27,cx=None,marg=26,cores=None,traco=1.,vao=None,dente=None,esp=(15.5,4.5)):
        s.im=im; s.S=S; s.k=traco; s.gb,s.gc=esp; s.fechada=vao is not None; h,w=im.shape[:2]; xs=np.arange(w); c=np.array(cima,float); s.xe,s.xd=c[:,0].min(),c[:,0].max(); s.cx=cx or (s.xe+s.xd)/2
        s.U=_liso(_pol(cima,xs)); s.L=np.maximum(_liso(_pol(baixo,xs)),s.U); s.G=s.L-s.U; s.G[:int(s.xe)]=0; s.G[int(s.xd)+1:]=0; s.g0=s.G[int(s.cx)]; s.ref=s.g0
        if s.fechada:                                                    # desenho de boca fechada: a linha e' uma so'; vao = altura de um 'e' comum
            j=np.arange(int(s.xe),int(s.xd)+1); s.G[:]=0; s.G[j]=vao*np.sin(np.pi*(j-s.xe)/(s.xd-s.xe)).clip(0)**.6; s.g0=vao; s.ref=0; s.L=s.U+s.G
        s.Q=_liso(_pol(queixo,xs)); s.asa=(s.xd-s.xe)*.8; s.pesc=pesc; s.alt=alt; s.sobe=sobe; s.est=estreita
        # recorte de trabalho
        mg=marg if not s.fechada else int(s.asa)+6; s.x0,s.x1=int(s.xe-mg),int(s.xd+mg); s.y0=int(s.U[int(s.xe):int(s.xd)].min()-max(marg,folga[0]+8)); s.y1=int(min(h,s.Q[int(s.xe):int(s.xd)].max()+pesc+alt[1]))
        # 1) placa limpa: pele no lugar da boca (membrana: a cor da borda entra devagar)
        f1,f2=folga; lab=np.array(labio,float); a=[(s.xe-7,cima[0][1])]+[(x,y-f1) for x,y in cima]+[(s.xd+(7 if s.fechada else 0),cima[-1][1])]; a=a if s.fechada else a[1:-1]; m=np.zeros((h,w),np.uint8); cv2.fillPoly(m,[np.int32(np.round(np.array(a+[tuple(p) for p in lab[::-1]])*8))],255,shift=3)
        s.masc=m; s.placa=s._placa(im,m)
        # 2) dentro da boca: escuro + dentes de cima do proprio desenho
        if s.fechada: s._dentes_novos(im,dente or vao*.42)
        else:
            d=np.zeros((h,w),np.uint8); pc=np.array(list(cima)+list(baixo[::-1]),float); cv2.fillPoly(d,[np.int32(pc*8)],255,shift=3); d=cv2.erode(d,np.ones((3,3)))
            px=im[d>0]; lum=px.sum(1); s.esc=np.median(px[lum<np.percentile(lum,30)],0); den=im.astype(np.float32).copy(); A=(d>0)
            den[~A]=s.esc; s.dentro=den; hsv=im.astype(int).sum(2); s.mt=(A&(hsv>np.percentile(lum,30)+90)&(im[...,1]>im[...,2]*.80)).astype(np.uint8)   # dente: claro e amarelado (labio e' arroxeado); s.mt=cv2.morphologyEx(s.mt,cv2.MORPH_OPEN,np.ones((3,3),np.uint8))
            yb=np.full(w,np.nan)                                             # linha de baixo dos dentes de cima
            for x in range(int(s.xe),int(s.xd)):
                j=np.where(s.mt[:,x])[0]
                if len(j)>4: yb[x]=j.max()
            ok=~np.isnan(yb); co=np.polyfit(xs[ok],yb[ok],4); s.T=np.polyval(co,np.clip(xs,xs[ok].min(),xs[ok].max())); s.ht=s.T[int(s.cx)]-s.U[int(s.cx)]
            s.dentro[(np.arange(h)[:,None]>s.T[None]+4)|(np.arange(h)[:,None]>s.L[None]-4)]=s.esc
        s.co=cores or s._cores(lab); s.cache={}
    def _placa(s,im,m):
        """completa a pele: so' pixel de pele empresta cor (traco preto e contorno do rosto nao vazam para dentro)"""
        hh,ww=im.shape[:2]; r=slice(max(0,s.y0-20),min(hh,s.y1)),slice(max(0,s.x0-20),min(ww,s.x1+20)); I=im[r].astype(np.float32); M=cv2.dilate(m[r],np.ones((3,3)))>0
        anel=(cv2.dilate(M.astype(np.uint8),np.ones((25,25)))>0)&~M; lu=I.sum(2); pele=np.median(I[anel&(lu>np.percentile(lu[anel],55))],0); fonte=~M&(np.abs(I-pele).sum(2)<pele.sum()*.42); fonte&=cv2.erode(fonte.astype(np.uint8),np.ones((3,3)))>0
        f=np.where(M[...,None],pele,I).astype(np.float32)
        for esc in(16,8,4,2,1):
            sz=(max(8,I.shape[1]//esc),max(8,I.shape[0]//esc)); red=lambda z:cv2.resize(z.astype(np.float32),sz,interpolation=cv2.INTER_AREA)
            wf=red(fonte); wm=red(M); a_=red(f*fonte[...,None])/np.maximum(wf,1e-4)[...,None]; b_=red(f); mm=wm>.02; livre=(mm|(wf>.3)).astype(np.float32); b_=np.where((wf>.3)[...,None]&~mm[...,None],a_,b_)
            for _ in range(500 if esc>1 else 60):
                n=cv2.blur(b_*livre[...,None],(3,3)); d=cv2.blur(livre,(3,3)); b_=np.where(mm[...,None],n/np.maximum(d,1e-3)[...,None],b_)
            f=np.where(M[...,None],cv2.resize(b_,(I.shape[1],I.shape[0]),interpolation=cv2.INTER_CUBIC),I)
        g=I-cv2.GaussianBlur(I,(0,0),2); y,x=np.where(M); am=np.where(fonte&(np.abs(g).sum(2)<14)); rg=np.random.default_rng(3); j=rg.integers(0,len(am[0]),len(y)); f[y,x]+=g[am[0][j],am[1][j]]*.9
        o=im.copy(); o[r]=np.clip(f,0,255); return o
    def _dentes_novos(s,im,ht):
        """boca fechada nao tem dente para copiar: faz uma fileira clara e discreta, um pouco escurecida, no tom da luz do rosto"""
        h,w=im.shape[:2]; X=np.arange(w); s.esc=np.array([24,12,22.]); s.dentro=np.zeros((h,w,3),np.float32)+s.esc.astype(np.float32); s.ht=ht; s.T=s.U+ht; pele=im[int(s.U[int(s.cx)]-6*s.k-8):int(s.U[int(s.cx)]-6*s.k-2),int(s.cx)-6:int(s.cx)+6].reshape(-1,3).mean(0); luz=pele.max()/255
        Y=np.arange(h)[:,None]; m=(Y<s.T[None]-np.abs(((X-s.cx)/(ht*.75)+.5)%1-.5)[None]*ht*.16)&(X[None]>s.xe)&(X[None]<s.xd); s.mt=m.astype(np.uint8); c=np.float32([186,194,208])*min(1,luz*1.25+.12); borda=np.clip(1-np.abs(X-s.cx)/((s.xd-s.xe)*.62),.45,1)[None,:,None]
        s.dentro=np.where(m[...,None],c*borda,s.dentro).astype(np.float32); div=(np.abs(((X-s.cx)/(ht*.75)+.5)%1)<.10)[None]&m; s.dentro[div]*=.80
    def _cores(s,lab):
        x=int(s.cx); yl=s.U[x] if s.fechada else s.L[x]; yb=np.interp(x,*np.array(sorted(map(tuple,lab))).T); zona=s.im[int(yl+3):int(max(yl+6,yl+(yb-yl)*.6)),x-int(25*s.k):x+int(25*s.k)].reshape(-1,3); pele=s.placa[int(s.U[x]-20):int(s.U[x]-12),x-30:x+30].reshape(-1,3)
        c=np.median(zona,0); p=np.median(pele,0); return dict(labio=c,pele=p,traco=np.array([14,5,10.]),sombra=p*.66,brilho=np.clip(c*1.28+10,0,255),cima=c*.72)
    def forma(s,ab,la,de,fe,ce,fala=1.):
        """-> xs, borda de cima, borda de baixo (fora do recorte), queda da mandibula"""
        m=float(np.clip(-la,0,1)); e=float(np.clip(la,0,1)); ms=m*m*(3-2*m); wf=lp(1,s.est,ms)*(1-.10*fe*(1-m))*(1-.05*(1-e)*(1-m)*fala)*(1-.27*de*(1-m)); xc=s.cx
        a,b=xc+(s.xe-xc)*wf,xc+(s.xd-xc)*wf; u=np.linspace(0,1,81); x=lp(a,b,u); X=np.arange(len(s.U)); U0=np.interp(x,X,s.U); P0=np.interp(lp(s.xe,s.xd,u),X,s.G)/s.g0; el=np.sqrt(np.clip(1-(2*u-1)**2,0,1)); uc=s.U[int(xc)]
        H=lp(s.alt[0],s.alt[1],ab); H=lp(H,s.ht*1.5,ce*(1-m*.4)); H=lp(H,s.ht*.66,de)*(1-fe)
        # larga: a borda de cima e' a do desenho; o labio de cima desce um pouco so' para fechar
        desce=lp(0,s.g0*s.sobe,fe)*(not s.fechada); up=U0+desce*np.sin(np.pi*u)**.7; lo=up+H*P0
        # redonda: oval de verdade, um pouco abaixo da linha do sorriso, mostrando so' a ponta dos dentes
        hr=H*lp(1.,.86,ab)*(1+.10*ab); yc=uc+s.ht*.66+hr*.46 if not s.fechada else uc-s.g0*.10+hr*.40; inc=(s.U[int(s.xd)]-s.U[int(s.xe)])/(s.xd-s.xe)*.45*(x-xc); upr=yc+inc-hr*.46*el-hr*.05*np.exp(-((np.abs(2*u-1)-.28)/.18)**2)*(el>.3); lor=yc+inc+hr*.54*el
        up,lo=lp(up,upr,ms),lp(lo,lor,ms); lo=np.maximum(lo,up); k=len(u)//2; return x,up,lo,lo[k]-(uc+s.ref)
    def _fita(s,I,x,y,esp,cor,a=1.):
        S=s.S; y=np.asarray(y); esp=np.broadcast_to(esp,x.shape); dx=np.gradient(x); dy=np.gradient(y); n=np.hypot(dx,dy)+1e-6; nx,ny=-dy/n,dx/n
        p=np.concatenate([np.stack([x-nx*esp/2,y-ny*esp/2],1),np.stack([x+nx*esp/2,y+ny*esp/2],1)[::-1]]); s._poli(I,p,cor,a)
    def _poli(s,I,p,cor,a=1.):
        S=s.S; m=np.zeros(I.shape[:2],np.uint8); q=np.int32(np.round((np.asarray(p)-[s.x0,s.y0]+.5)*S*16-8)); cv2.fillPoly(m,[q],255,cv2.LINE_AA,4); m=(m.astype(np.float32)/255*a)[...,None]; I*=1-m; I+=np.asarray(cor,np.float32)*m
    def __call__(s,abre=0,largo=0,dente=0,fecha=0,cerra=0,fala=1.):
        k=tuple(round(float(v)*20)/20 for v in(abre,largo,dente,fecha,cerra,fala))
        if k in s.cache: return s.cache[k]
        ab,la,de,fe,ce,fa=k
        if fa<=.02: return s.im
        # repouso = a forma do desenho; a fala entra por cima
        abR=(s.g0-s.alt[0])/(s.alt[1]-s.alt[0]); ab,la,de,fe,ce=(lp(abR,ab,fa),la*fa,de*fa,fe*fa,ce*fa) if not s.fechada else (ab*fa,la*fa,de*fa,lp(1.,fe,fa),ce*fa)
        x,up,lo,queda=s.forma(ab,la,de,fe,ce,fa); S=s.S; W,H=(s.x1-s.x0),(s.y1-s.y0); X,Y=np.meshgrid((np.arange(W*S)+.5)/S-.5+s.x0,(np.arange(H*S)+.5)/S-.5+s.y0); X=X.astype(np.float32); Y=Y.astype(np.float32); ax=np.arange(len(s.Q))
        # queixo desce/sobe inteiro; entre a boca e o queixo a pele e' lisa; o pescoco recebe o resto
        q=np.interp(X[0],ax,s.Q)[None]; yb=np.interp(X[0],ax,s.L)[None]; lado=np.interp(X[0],[s.xe-10,s.xe+45,s.xd-45,s.xd+10] if not s.fechada else [s.xe-s.asa,s.xe,s.xd,s.xd+s.asa],[0,1,1,0]); lado=(lado*lado*(3-2*lado))[None]; d=queda*.8*lado; t=np.clip((q+s.pesc-Y)/s.pesc,0,1); t=t*t*(3-2*t); r=np.clip((Y-(yb-s.g0*.6))/(s.g0*1.0),0,1); r=r*r*(3-2*r)
        I=cv2.remap(s.placa,X,(Y-d*t*r).astype(np.float32),cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); C=s.co; ab_=(lo-up); hc=ab_.max(); sen=np.sin(np.pi*np.linspace(0,1,len(x))); m=float(np.clip(-la,0,1))
        # abertura
        if hc>1.2:
            D=cv2.remap(s.dentro,X,Y,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32); D[:]=np.clip(D,0,255)
            # dentes de baixo: espelho dos de cima, presos na mandibula
            T=np.interp(X[0],ax,s.T)[None]; fol=2.5+(1-min(1,ce*1.5))*(hc*.55+20); sy=2*T+fol-Y; sx=(s.cx+(X-s.cx)*1.07).astype(np.float32); B=cv2.remap(s.im if not s.fechada else s.dentro,sx,sy.astype(np.float32),cv2.INTER_CUBIC).astype(np.float32); mB=cv2.remap(cv2.GaussianBlur(s.mt.astype(np.float32),(0,0),.8),sx,sy.astype(np.float32),cv2.INTER_LINEAR)[...,None]*(Y>T+fol*.5)[...,None]; mB=np.clip((mB-.3)/.4,0,1)
            D=D*(1-mB)+B*.80*mB
            if ab>.45 and hc>s.g0*.8:                                    # lingua
                lx=x[len(x)//2]; ly=lo.max()-2; el=((X-lx)/(np.ptp(x)*.24))**2+((Y-ly)/(hc*.26))**2; ml=(np.clip((1-el)*4,0,1)*min(1,(ab-.45)*4)*.75)[...,None]*(1-mB); D=D*(1-ml)+np.float32(C['labio']*.62)*ml
            M=np.zeros(I.shape[:2],np.uint8); p=np.concatenate([np.stack([x,up],1),np.stack([x,lo],1)[::-1]]); cv2.fillPoly(M,[np.int32(np.round((p-[s.x0,s.y0]+.5)*S*16-8))],255,cv2.LINE_AA,4); M=(M.astype(np.float32)/255)[...,None]
            so=np.clip(1-(Y-np.interp(X[0],x,up)[None])/9,0,1)[...,None]; D*=1-.55*so; I=I*(1-M)+D*M
        # labios
        K=s.k; gl=s.gb*lp(.92,1.1,m)*(1+.12*fe)*K; gc=s.gc*K; gcm=max(gc,lp(gc,8.*K,m)); e_=sen**(.5 if s.fechada else .75); ink=C['traco']; lp_in=lo+gl*.5*e_
        s._fita(I,x,lo+gl*e_+3.2*K,6.5*e_*K,C['sombra'],.55); s._fita(I,x,lp_in,gl*e_,C['labio']); s._fita(I,x,lo+gl*e_,(1.7*e_+.3)*K,ink*.5+C['sombra']*.5,.75)
        n=len(x)
        for a,b in((.40,.50),(.55,.66),(.69,.72)): i=slice(int(a*n),int(b*n)+1); z=np.sin(np.pi*np.linspace(0,1,len(x[i]))); s._fita(I,x[i],lp_in[i]-gl*.05,min(3.*K,gl*.22)*z,C['brilho'],.7)
        s._fita(I,x,up-(gcm*.5+1.9*K)*e_,gcm*e_,C['cima'],.95); s._fita(I,x,up-(gcm+2.1*K)*e_,1.4*e_*K,ink*.4+C['sombra']*.6,.5)
        s._fita(I,x,up,(lp(4.6,4.2,m)*sen**.45+.8)*K,ink); s._fita(I,x,lo,(2.6*sen**.5+.5)*K,ink) if hc>1.2 else s._fita(I,x,lo,(3.4*sen**.5+.5)*K,ink)
        cy=np.interp(s.cx,x,lo)+gl+12*K; xx=np.linspace(s.cx-26*K,s.cx+34*K,17); s._fita(I,xx,cy-5*K*np.sin(np.pi*np.linspace(0,1,17))+2,1.8*K*np.sin(np.pi*np.linspace(0,1,17)),ink*.4+C['sombra']*.6,.7)   # ruga do queixo
        o=s.im.copy(); r_=cv2.resize(I,(W,H),interpolation=cv2.INTER_AREA); mi=min(1,fa/.25); r_=r_*mi+o[s.y0:s.y1,s.x0:s.x1]*(1-mi); o[s.y0:s.y1,s.x0:s.x1]=np.clip(r_,0,255); s.cache[k]=o; return o
def _p(L,x0=280,y0=880,e=2.4): return [(x0+a/e,y0+b/e) for a,b in L]
MULHER14=dict(cima=_p([(82,168),(180,225),(270,262),(380,290),(480,302),(560,302),(650,290),(750,254),(850,192),(920,117),(966,38)]),
 baixo=_p([(82,170),(120,230),(170,305),(230,365),(300,410),(380,440),(460,458),(540,462),(620,455),(700,432),(780,385),(850,320),(905,240),(945,140),(966,50)]),
 labio=_p([(76,172),(108,240),(158,318),(222,384),(292,438),(372,486),(440,520),(540,538),(640,536),(724,500),(790,420),(856,336),(910,246),(949,143),(968,46)]),
 queixo=_p([(20,150),(130,310),(230,440),(400,610),(500,680),(580,697),(660,670),(740,560),(850,400),(930,270),(985,80)]),cx=498)
