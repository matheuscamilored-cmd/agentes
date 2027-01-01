"""acaba.py sussurro.wav sai.wav [quanto=.85] : acabamento do sussurro. Leva o equilibrio de grave e agudo para o de sussurro de gente (sussurro_gente.json), aperta o volume de leve e fecha em -20 dB"""
import sys,json,os,tempfile,numpy as np,soundfile as sf
from scipy.signal import firwin2,fftconvolve,butter,sosfiltfilt
import suss as S
def acaba(e,s,quanto=.85,lim=10,sobe=7):
    H=[h for h in json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sussurro_gente.json'))) if h['corda']<=.3]; alvo=np.mean([h['faixas'] for h in H],0)
    x,sr=sf.read(e); x=x if x.ndim==1 else x.mean(1); x=sosfiltfilt(butter(4,130,'high',fs=sr,output='sos'),x)
    with tempfile.TemporaryDirectory() as D:
      for v in range(3):
        w=D+'/a.wav'; sf.write(w,x/np.abs(x).max()*.7,sr); d=np.clip((alvo-np.array(S.mede(w)['faixas']))*quanto,-lim,lim); c=[np.sqrt(a*b) for a,b in S.F]
        fr=np.r_[0,60,c,min(11000,sr/2*.95),sr/2]; g=np.r_[-20,d[0]-6,d,d[-1]-2,d[-1]-8]; f=np.linspace(0,sr/2,513); G=np.interp(np.log(f+20),np.log(fr+20),g); k=firwin2(1025,f,10**(G/20),fs=sr); x=fftconvolve(x,k,'same')
    # s, f, ch: no sussurro de gente ficam mais fortes que a vogal; aqui sobem ate la
    n=int(.025*sr); lo=sosfiltfilt(butter(4,[150,2500],'band',fs=sr,output='sos'),x); hi=sosfiltfilt(butter(4,3500,'high',fs=sr,output='sos'),x); w=np.hanning(n); w/=w.sum(); a=10*np.log10((np.convolve(hi**2,w,'same')+1e-12)/(np.convolve(lo**2,w,'same')+1e-12)); e2=10*np.log10(np.convolve(x**2,w,'same')+1e-12); on=np.clip((e2-(np.percentile(e2,95)-32))/6,0,1); x=x*10**(np.convolve(sobe*np.clip((a+1)/5,0,1)*on,w,'same')/20)
    # aperta: 2:1 acima da media, ataque curto
    n=int(.02*sr); r=np.sqrt(np.convolve(x**2,np.ones(n)/n,'same')+1e-12); L=20*np.log10(r); th=np.percentile(L,75); a=np.clip(L-th,0,None)*-.5; x=x*10**(np.convolve(a,np.ones(n)/n,'same')/20)
    v=np.sqrt((x[np.abs(x)>np.abs(x).max()*.05]**2).mean()); x=x*(10**(-20/20)/v); m=np.abs(x).max(); x=np.tanh(x/.85)*.85 if m>.85 else x; sf.write(s,x.astype(np.float32),sr)
if __name__=='__main__': acaba(sys.argv[1],sys.argv[2],float(sys.argv[3]) if len(sys.argv)>3 else .85)
