"""limpa.py: deixa a voz com som de estúdio (ECO, seção 15; regra do som limpo do Matheus, 01/01/2027).
Tira (1) o chiado que o gerador deixa ATRÁS da vogal e no fim das palavras, (2) os estalinhos, (3) o S que espirra mais alto que a vogal.
Não muda melodia, ritmo nem duração. USO CERTO (aprovado pelo Matheus em 01/01/2027): limpar a AMOSTRA uma vez e gravar a partir dela; a fala nasce
limpa e sai sem filtro. Filtrar a fala pronta é reserva. Em sussurro o ar é a voz: sem --sussurro a ferramenta para.

  python3 limpa.py medir fala.wav [outra.wav ...]     só mede
  python3 limpa.py fala.wav fala_limpa.wav            mede, limpa e mede de novo (a original fica)
  python3 limpa.py sussurro.wav saida.wav --sussurro  tira só estalo, grave e agudo extremos
  python3 limpa.py --testar

Precisa de numpy, scipy e soundfile. Uma fala por vez, antes de mixar.
Régua (vozes limpas da casa): agudo atrás da vogal -27 dB ou menos; S de 5 a 15 dB abaixo da vogal; estalos 0."""
import os,sys,numpy as np,soundfile as sf,scipy.signal as S
FX=[(3200,4500),(4500,6200),(6200,8500),(8500,12000),(12000,24000)]
ALVO=[-25,-35,-39,-45,-55]                                  # teto de cada faixa aguda na vogal, em dB abaixo de 100-3000 Hz
ESSE=-5.                                                    # teto do S em relacao a vogal
def _sig(x): return 1/(1+np.exp(-np.clip(x,-40,40)))
def _liso(x,k): w=np.hanning(k+2)[1:-1]; return np.convolve(np.pad(x,k//2,'edge'),w/w.sum(),'valid')
def estalos(y,sr,conserta=True):
    """acha pulsos curtinhos no agudo e refaz o pedaco (2 ms) por uma ponte entre os dois lados"""
    b,a=S.butter(4,min(15000,.42*sr)/(sr/2),'high'); h=S.filtfilt(b,a,y); e=np.abs(h); m=np.sqrt(np.convolve(h*h,np.ones(960)/960,'same'))+1e-5; i=np.where((e/m>5.5)&(e>2e-4))[0]
    if len(i)==0: return y,0
    g=np.split(i,np.where(np.diff(i)>150)[0]+1); o=y.copy()
    if conserta:
        bb,aa=S.butter(3,5500/(sr/2)); lo=S.filtfilt(bb,aa,y); hi=y-lo; r=np.sqrt(np.convolve(hi*hi,np.ones(1440)/1440,'same'))
        for k in g:
            p,q=max(k[0]-40,0),min(k[-1]+40,len(y)); d=np.clip(r[max(p-480,0)]/(np.abs(hi[p:q]).max()+1e-9)*2.2,0,1); w=1-(1-d)*np.hanning(q-p+2)[1:-1]**.5; o[p:q]=lo[p:q]+hi[p:q]*w
    return o,len(g)
def limpa(y,sr=48000,alvo=ALVO,esse=ESSE,ar=False):
    if ar: alvo=[99]*5; esse=99                             # sussurro: o ar é a voz
    for _ in range(3):
        y,n=estalos(y,sr)
        if n==0: break
    f,t,Z=S.stft(y,sr,nperseg=2048,noverlap=1536); p=np.abs(Z)**2+1e-16; dt=t[1]-t[0]; F=lambda a,b:10*np.log10(p[(f>=a)&(f<b)].sum(0)+1e-16)
    lo=F(100,3000); ag=F(4000,11000); topo=np.percentile(lo,92); vog=np.percentile(lo[lo>topo-16],50); pk=max(np.percentile(ag,97),topo-12)
    voz=_sig((lo-(topo-20))/1.8)*_sig((1.-(ag-lo))/1.); voz=S.medfilt(voz,3)
    resto=(1-voz)*_sig((pk-26-ag)/1.8)                       # cauda de chiado: nem vogal nem S
    s=np.clip(1-voz-resto,0,1); k=int(.018/dt)|1; gs=[]
    for (a,b),T in zip(FX,alvo):
        x=F(a,b); g=voz*np.minimum(0,T-(x-lo))+resto*(0 if ar else np.clip(T+lo-x,-28,-14))+s*np.clip(vog+esse-ag,-18,0); gs.append(_liso(g,k))
    lf=np.log(np.maximum(f,1)); cen=[np.log(2600)]+[np.log((a*b)**.5) for a,b in FX]; gs=np.array(gs); G=np.stack([np.interp(lf,cen,np.r_[0,gs[:,j]]) for j in range(len(t))],1)
    tot=10*np.log10(p.sum(0)); q=np.clip((np.percentile(tot,92)-40-tot)/12,0,1)*-24; G+=_liso(q,int(.05/dt)|1)
    _,o=S.istft(Z*10**(G/20),sr,nperseg=2048,noverlap=1536); o=np.pad(o[:len(y)],(0,max(0,len(y)-len(o))))
    # 25 Hz, nunca 65: o narrador do terror fala entre 57 e 86 Hz, e cortar ali deixava uma sombra em volta da fala (ECO 9.2.8, 02/01/2027)
    o=S.sosfiltfilt(S.butter(2,25,'high',fs=sr,output='sos'),o); o=S.sosfiltfilt(S.butter(4,min(15500,.46*sr),'low',fs=sr,output='sos'),o)
    n=int(.012*sr); m=int(.06*sr); o[:n]*=np.linspace(0,1,n); o[-m:]*=np.cos(np.linspace(0,np.pi/2,m))**2; return o
def medida(y,sr):
    """(agudo atras da vogal: mediana, pior quarto; S contra vogal; chiado na cauda das palavras; estalos)"""
    f,t,Z=S.stft(y,sr,nperseg=int(sr*.0427),noverlap=int(sr*.032)); p=np.abs(Z)**2+1e-14; lo=p[(f>100)&(f<3000)].sum(0); h=p[(f>4500)&(f<9500)].sum(0)
    v=(lo>np.percentile(lo,90)*.05)&(h<lo*.25); r=10*np.log10(h[v]/lo[v]); s=(h>lo)&(h>np.percentile(h,97)*.05); q=(lo<np.percentile(lo,90)*.01)&(h<np.percentile(h,97)*.02)&(h>1e-11)
    V=np.median(lo[v]); return dict(vogal=round(float(np.median(r)),1),pior=round(float(np.percentile(r,75)),1),esse=round(float(10*np.log10(np.median(h[s])/V)),1) if s.any() else None,cauda=round(float(10*np.log10(np.percentile(h[q],75)/V)),1) if q.any() else None,estalos=estalos(y,sr,False)[1])
def sussurro(y,sr):
    """parte da fala com a corda vocal vibrando (atuacao.py do ECO): 0,25 ou menos é sussurro"""
    sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')); import atuacao
    return atuacao.medir(S.resample_poly(y,16000,sr) if sr!=16000 else y)['corda']<=.25
def testar():
    sr=48000; t=np.arange(3*sr)/sr; r=np.random.default_rng(3); on=(np.sin(2*np.pi*1.2*t)>-.3).astype(float); on=np.convolve(on,np.ones(960)/960,'same')
    v=sum(np.sin(2*np.pi*120*k*t)/k**1.5 for k in range(1,20))*.15*on; ch=S.sosfilt(S.butter(4,[4500,9500],'band',fs=sr,output='sos'),r.normal(0,1,len(t)))*.02*on
    y=v+ch; y[[30000,71000,110000]]+=.3; a=medida(y,sr); o=limpa(y,sr); b=medida(o,sr); g=lambda x:S.sosfilt(S.butter(4,[100,3000],'band',fs=sr,output='sos'),x); f=0
    lo=20*np.log10(np.std(g(o))/np.std(g(v)))
    y2=S.resample_poly(y,1,2); o2=limpa(y2,sr//2)
    gr=sum(np.sin(2*np.pi*65*k*t)/k for k in range(1,30))*.1*on; q=lambda x:20*np.log10(np.std(S.sosfiltfilt(S.butter(3,[50,80],'band',fs=sr,output='sos'),x))); perda=q(gr)-q(limpa(gr,sr))
    for nome,ok in (('o chiado atrás da vogal cai 8 dB ou mais',a['vogal']-b['vogal']>=8),('os estalos somem',a['estalos']>=3 and b['estalos']==0),('a duração não muda',len(o)==len(y)),('o corpo da voz fica (até 1 dB)',abs(lo)<1),('voz grave de 65 Hz não perde o corpo (até 1 dB)',abs(perda)<1),('arquivo de 24 kHz também roda',len(o2)==len(y2) and np.isfinite(o2).all())):
        print('ok   ' if ok else 'FALHA',nome); f+=not ok
    print(f,'falha(s)',a,b); return f
def _le(p): y,sr=sf.read(p); return (y.mean(1) if y.ndim>1 else y),sr
if __name__=='__main__':
    A=[x for x in sys.argv[1:] if x not in('--forcar','--sussurro')]
    if A==['--testar']: sys.exit(1 if testar() else 0)
    if len(A)>1 and A[0]=='medir':
        for p in A[1:]: print(os.path.basename(p),medida(*_le(p)))
    elif len(A)==2:
        if os.path.abspath(A[0])==os.path.abspath(A[1]): sys.exit('a original fica: escolha outro nome para a saída')
        y,sr=_le(A[0])
        ar='--sussurro' in sys.argv
        if not ar and '--forcar' not in sys.argv and sussurro(y,sr): sys.exit('isto é sussurro: o ar é a voz, e a limpeza normal tiraria a maior parte dele. Não limpei; use --sussurro.')
        o=limpa(y,sr,ar=ar); sf.write(A[1],o,sr); print(medida(y,sr),'\n->',medida(o,sr))
    else: sys.exit(__doc__)
