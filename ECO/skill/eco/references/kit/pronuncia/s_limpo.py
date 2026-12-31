"""s_limpo.py w.json a.wav ... : o S no comeco de frase saiu limpo (S) ou sonoro (Z)? media de agudo (>3 kHz) nos primeiros 100 ms do som. Limpo = 82 ou mais (o "Sentada" que o Matheus estranhou deu 61). w.json sai do palavras.py."""
import sys,json,re,numpy as np,soundfile as sf
W=json.load(open(sys.argv[1])); 
def onset(x,sr,t):
    h=int(sr*.01); i0=max(0,int((t-.25)*sr)); fr=[]
    for i in range(i0,min(len(x)-h,int((t+.35)*sr)),h):
        s=x[i:i+h]; S=np.abs(np.fft.rfft(s*np.hanning(h)))**2; f=np.fft.rfftfreq(h,1/sr); fr.append((i/sr,10*np.log10(S[f>3000].sum()+1e-12),100*S[f>3000].sum()/(S.sum()+1e-12)))
    return fr
for a in sys.argv[2:]:
    x,sr=sf.read(a); x=x if x.ndim==1 else x.mean(1); x=x/np.abs(x).max()*.7; w=W[a]
    for k,p in enumerate(w):
        z=re.sub(r'[^a-zà-ú]','',p[0].lower())
        if not re.match(r'(s[aeiouáéíóúâêôãõ]|c[eiéíê])',z): continue
        ini= k==0 or w[k-1][0][-1:] in '.,?!:' or p[1]-w[k-1][2]>.12
        if not ini: continue
        fr=onset(x,sr,p[1]); mx=max(range(len(fr)),key=lambda i:fr[i][1]); L=fr[mx][1]-18; i=j=mx
        while i>0 and fr[i-1][1]>L: i-=1
        while j<len(fr)-1 and fr[j+1][1]>L: j+=1
        q=fr[i:j+1]
        m=np.mean([f[2] for f in q[:10]]); print(f"{'  ' if m>=82 else '!!'} {m:3.0f} {a.split('/')[-1]:14s} {p[0]}  "+' '.join(f'{f[2]:.0f}' for f in q))
