# Timbre do menino robozinho (Voz 4) no ritmo natural, com entonação ampliada.
# Estica por WSOLA e toca mais rápido na mesma medida, com a razão variando no tempo: o tom sobe e a melodia da fala abre, sem mudar o ritmo.
import numpy as np, librosa
def f0suave(y,sr,jan=15):
    import pyworld as pw
    x=librosa.resample(y.astype(np.float32),orig_sr=sr,target_sr=16000).astype(np.float64)
    f,t=pw.harvest(x,16000,f0_floor=70,f0_ceil=480,frame_period=10); f=pw.stonemask(x,f,t,16000)
    # o gerador deixa um zumbido de 86 Hz (e múltiplos) no silêncio: só conta tom onde há voz de verdade
    e=librosa.feature.rms(y=x,frame_length=512,hop_length=160)[0]; e=np.pad(e,(0,max(0,len(f)-len(e))))[:len(f)]; ok=(f>0)&(e>np.percentile(e,95)*.09)
    ok&=np.convolve(ok,np.ones(5),'same')>=4
    if ok.sum()<5: return t,np.full(len(f),np.log(150.)),ok
    l=np.log(f[ok]); m=np.median(l)
    for _ in range(2): l=np.where(l-m>.62,l-np.log(2),l); l=np.where(l-m<-.62,l+np.log(2),l)
    from scipy.signal import medfilt
    z=np.interp(t,t[ok],medfilt(l,5) if len(l)>5 else l); k=np.hanning(jan+2)[1:-1]; k/=k.sum(); z=np.convolve(np.pad(z,jan//2,mode='edge'),k,'valid')[:len(t)]; return t,z,ok
def melodia(y,sr):
    """desvio do tom em semitons, faixa 5-95% e subida/descida no fim"""
    t,l,ok=f0suave(y,sr,5); x=12*(l[ok]-np.median(l[ok]))/np.log(2); return dict(f0=round(float(np.exp(np.median(l[ok])))),dp=round(float(x.std()),2),faixa=round(float(np.percentile(x,95)-np.percentile(x,5)),1),fim=round(float(np.median(x[-10:])),1))
def wsola(y,tau,sr,jan=.030,busca=.009):
    # tau: posição de saída (em amostras) para cada amostra de entrada, crescente
    N=int(jan*sr)//2*2; H=N//2; S=int(busca*sr); w=np.hanning(N+1)[:N]; M=int(tau[-1])+N; p=np.pad(y,(N+S,2*N+2*S)); of=N+S
    out=np.zeros(M+2*N); nor=np.zeros(M+2*N); pos=np.interp(np.arange(0,M,H),tau,np.arange(len(tau))).astype(int); ant=None
    dec=4
    for i,a in enumerate(pos):
        c=a+of-H
        if ant is not None:
            alvo=p[ant+H:ant+H+N][::dec]; reg=p[c-S:c+S+N]
            if np.abs(alvo).max()>1e-3:
                r=np.lib.stride_tricks.sliding_window_view(reg,N)[::dec,::dec]; q=r@alvo/np.sqrt((r**2).sum(1)+1e-6); c=c-S+dec*int(q.argmax())
        c=max(0,min(c,len(p)-2*N-1)); ant=c; out[i*H:i*H+N]+=p[c:c+N]*w; nor[i*H:i*H+N]+=w
    out/=np.maximum(nor,1e-3); return out[H:]
def converte(y,sr,tom=1.36,exp=1.5,forma=None,med=None,ritmo=None):
    """forma(t): semitons a somar; ritmo(t): >1 mais devagar naquele ponto. Devolve (áudio, mapa tempo_entrada->tempo_saida)"""
    y=y.astype(np.float64); t,l,_=f0suave(y.astype(np.float32),sr); m=np.median(l) if med is None else med
    R=np.log(tom)+(exp-1)*(l-m)
    if forma is not None: R=R+forma(t)*np.log(2)/12
    R=np.exp(np.clip(R,np.log(.95),np.log(2.0))); D=np.ones_like(t) if ritmo is None else ritmo(t)
    ta=np.arange(len(y))/sr; Ra=np.interp(ta,t,R); Da=np.interp(ta,t,D)
    tau=np.concatenate([[0],np.cumsum(Ra*Da)[:-1]]); u=np.concatenate([[0],np.cumsum(Da)[:-1]])   # estica por R*D e toca a R: dura D
    s=wsola(y,tau,sr); so=librosa.resample(s,orig_sr=sr,target_sr=sr*2,res_type='soxr_hq')
    n=int(u[-1])+1; q=np.interp(np.interp(np.arange(n),u,np.arange(len(u))),np.arange(len(tau)),tau)*2
    # passa-baixa leve antes de tocar mais rápido (evita dobra de frequência)
    from scipy.signal import firwin,fftconvolve; so=fftconvolve(so,firwin(127,sr/2/1.36*.97,fs=sr*2),'same')
    i=np.clip(q.astype(int),1,len(so)-3); f=q-i; a,b,c,d=so[i-1],so[i],so[i+1],so[i+2]
    z=b+.5*f*(c-a+f*(2*a-5*b+4*c-d+f*(3*(b-c)+d-a)))
    return z.astype(np.float32),(lambda x: np.interp(np.asarray(x)*sr,np.arange(len(u)),u)/sr)
