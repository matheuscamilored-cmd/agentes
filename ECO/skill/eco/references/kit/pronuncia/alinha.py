"""alinha.py a.wav "texto exato": o tempo de cada palavra, por alinhamento forcado (wav2vec2 pt). Usado pelo pron.py.
Modelo: jonatasgrosman/wav2vec2-large-xlsr-53-portuguese (Apache-2.0, 1,26 GB), em ~/models/w2v ou na pasta de W2V_PT. Nunca entra no repositorio.
 palavras(wav_path_ou_array, texto) -> [[palavra, ini, fim]], nota media, texto ouvido"""
import os,re,json,unicodedata,warnings,sys; warnings.filterwarnings('ignore')
import numpy as np,torch,soundfile as sf
from pathlib import Path
D=Path(os.environ.get('W2V_PT') or Path.home()/'models/w2v'); _M=[None]
def modelo():
    if _M[0] is None:
        if not (D/'vocab.json').exists(): raise SystemExit(f'falta o modelo em {D}: hf download jonatasgrosman/wav2vec2-large-xlsr-53-portuguese config.json preprocessor_config.json vocab.json pytorch_model.bin --local-dir {D}')
        from transformers import Wav2Vec2ForCTC
        m=Wav2Vec2ForCTC.from_pretrained(str(D)); m.eval(); _M[0]=(m,json.load(open(D/'vocab.json')))
    return _M[0]
def a16(x,sr):
    if sr==16000: return x
    from math import gcd; from scipy.signal import resample_poly; g=gcd(int(sr),16000); return resample_poly(np.asarray(x,'float32'),16000//g,int(sr)//g).astype('float32')
def logp(x,sr):
    m,V=modelo(); y=a16(x,sr); y=(y-y.mean())/(y.std()+1e-7)
    with torch.no_grad(): return torch.log_softmax(m(torch.tensor(y,dtype=torch.float32)[None]).logits[0],-1).numpy(),V
def palavras(x,sr,texto):
    L,V=logp(x,sr); inv={i:c for c,i in V.items()}; bl=V.get('<pad>',0); sep=V['|']; T=len(L); dt=len(x)/sr/T
    ws=texto.split(); tk=[]; dono=[]
    for k,w in enumerate(ws):
        s=[c for c in re.sub(r"[^\wáàâãéêíóôõúüç-]",'',w.lower()) if c in V]
        if k: tk.append(sep); dono.append(-1)
        for c in s: tk.append(V[c]); dono.append(k)
    # viterbi CTC
    S=[bl]; own=[-1]
    for t,d in zip(tk,dono): S+= [t,bl]; own+=[d,-1]
    n=len(S); A=np.full(n,-1e9); A[0]=L[0,bl]; A[1]=L[0,S[1]]; B=np.zeros((T,n),np.int8)
    for t in range(1,T):
        p1=np.r_[-1e9,A[:-1]]; p2=np.r_[-1e9,-1e9,A[:-2]]; ok=np.array([i>=2 and S[i]!=bl and S[i]!=S[i-2] for i in range(n)]); p2=np.where(ok,p2,-1e9)
        c=np.stack([A,p1,p2]); b=c.argmax(0); A=c.max(0)+L[t,S]; B[t]=b
    i=n-1 if A[n-1]>A[n-2] else n-2; path=[i]
    for t in range(T-1,0,-1): i-=int(B[t,i]); path.append(i)
    path=path[::-1]; R=[]; sc=[]
    for k,w in enumerate(ws):
        f=[t for t,i in enumerate(path) if own[i]==k]
        if f: R.append([w,round(f[0]*dt,3),round((f[-1]+1)*dt+.02,3)]); sc+=[L[t,S[path[t]]] for t in f]
        else: R.append([w,None,None])
    g=L.argmax(-1); out=''; pv=-1
    for q in g:
        if q!=pv and q!=bl: out+=inv[q]
        pv=q
    return R,float(np.exp(np.mean(sc))),out.replace('|',' ')
def lev(a,b):
    d=list(range(len(b)+1))
    for i,x in enumerate(a,1):
        p,d[0]=d[0],i
        for j,y in enumerate(b,1): p,d[j]=d[j],min(d[j]+1,d[j-1]+1,p+(x!=y))
    return d[-1]
def erro(ouvido,texto):
    n=lambda s:re.sub(r'[^a-z ]','',unicodedata.normalize('NFD',s.lower()).encode('ascii','ignore').decode()); a,b=n(ouvido),n(texto); return lev(a,b)/max(1,len(b))
if __name__=='__main__':
    x,sr=sf.read(sys.argv[1]); r,s,o=palavras(x.astype(np.float32),sr,sys.argv[2]); print(r,round(s,2),o,round(erro(o,sys.argv[2]),3))
