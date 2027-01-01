"""sopro2.py entra.wav sai.wav : fala normal -> sussurro, pelo que a ciencia mede em sussurro de gente (Cotescu 2019, Lin 2023, Morris 2002)
 1 tira a corda e o peso dela no grave   2 sobe o 1o formante ~100 Hz   3 alarga os formantes (janela de 400 Hz)
 4 vogal fica bem mais baixa que o s, f, ch   5 as consoantes sem voz ficam as ORIGINAIS, so a vogal e refeita"""
import sys,numpy as np,soundfile as sf,pyworld as pw
from scipy.signal import butter,sosfiltfilt
def sopro2(x,sr,f1=100,largo=400,vogal=-14,tilt=7,semente=1):
    x=np.asarray(x,float); f0,t=pw.harvest(x,sr,f0_floor=80,f0_ceil=600); f0=pw.stonemask(x,f0,t,sr); sp=pw.cheaptrick(x,f0,t,sr); ap=pw.d4c(x,f0,t,sr); n=sp.shape[1]; fr=np.arange(n)*sr/2/(n-1); L=10*np.log10(sp+1e-16)
    on=(f0>0).astype(float)
    # 1: peso da corda: -tilt dB por oitava acima de 150 Hz, devolvido
    g=tilt*np.log2(np.clip(fr,150,4000)/600); g-=0; L1=L+g[None]*1.0; L1-=14/(1+(fr/230)**4)
    # 2: sobe o F1 (ate ~1 kHz), some aos 2 kHz
    des=f1*np.clip((2000-fr)/1000,0,1); q=np.clip((fr-des)/(sr/2)*(n-1),0,n-1); L1=np.array([np.interp(q,np.arange(n),l) for l in L1])
    # 3: alarga
    k=max(3,int(largo/2/(sr/2)*(n-1))); w=np.r_[np.arange(1,k+1),np.arange(k-1,0,-1)].astype(float); w/=w.sum(); L1=np.array([np.convolve(np.pad(l,k-1,'edge'),w,'valid') for l in L1])
    # 4: volume da vogal: mantem o desenho do volume, mas achatado e abaixo
    e=10*np.log10((10**(L/10)).sum(1)); e1=10*np.log10((10**(L1/10)).sum(1)); tp=np.percentile(e[on>0],80); L1+=(tp+(e-tp)*.75+vogal-e1)[:,None]
    np.random.seed(semente); y=pw.synthesize(np.zeros_like(f0),np.ascontiguousarray(10**(L1/10)),np.ones_like(sp),sr); y=np.pad(y,(0,max(0,len(x)-len(y))))[:len(x)]
    # 5: cruza com o original onde nao ha corda
    m=np.interp(np.arange(len(x))/sr,t,np.convolve(on,np.ones(7)/7,'same')); m=np.clip(m*1.6,0,1); o=sosfiltfilt(butter(4,300,'high',fs=sr,output='sos'),x)
    return y*np.sqrt(m)+o*np.sqrt(1-m)*10**(-5/20)
if __name__=='__main__':
    x,sr=sf.read(sys.argv[1]); x=x if x.ndim==1 else x.mean(1); k=dict(a.split('=') for a in sys.argv[3:]); y=sopro2(x,sr,**{a:float(b) for a,b in k.items() if a!='semente'}); sf.write(sys.argv[2],y/np.abs(y).max()*.7,sr)
