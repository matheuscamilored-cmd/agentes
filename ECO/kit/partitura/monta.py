"""monta.py: junta as gravações escolhidas com as pausas escritas no roteiro (ECO, seção 9.3).

  python3 monta.py plano.json escolha.json fala.wav [pausa_entre_linhas]
  python3 monta.py --testar

Corta cada frase no silêncio, põe a pausa pedida (entre as frases e dentro delas), aplica (devagar) e (rápido), 12% sem mudar o tom, e iguala o
volume das tomadas. Grava também fala.json, com o tempo de cada frase e palavra (legenda, boca e cena). Pede numpy, scipy, soundfile e o ffmpeg."""
import sys,json,os,subprocess,tempfile
import numpy as np,soundfile as sf,scipy.signal as S
SR=48000; PP=.42
def le(w): x,sr=sf.read(w); x=x if x.ndim==1 else x.mean(1); return x if sr==SR else S.resample_poly(x,SR,sr)
def db(v): return 10*np.log10(np.mean(v**2)+1e-12)
def borda(x,t,lado,lim):
    """anda do fim (ou comeco) da palavra ate o som acabar de verdade, sem passar de lim"""
    n=int(.01*SR); i=int(t*SR); pico=db(x[max(0,i-int(.3*SR)):i+int(.3*SR)])
    while 0<i<len(x) and ((lado>0 and i<lim*SR) or (lado<0 and i>lim*SR)):
        q=x[i:i+n] if lado>0 else x[max(0,i-n):i]
        if len(q)==0 or db(q)<pico-32: break
        i+=lado*n
    return max(0,min(len(x),i))
def estica(x,r):
    if abs(r-1)<.02: return x
    with tempfile.TemporaryDirectory() as d:
        sf.write(d+'/a.wav',x,SR)
        for f in(f'rubberband=tempo={r}:pitchq=quality:formant=preserved',f'atempo={r}'):       # ffmpeg sem rubberband: atempo
            if subprocess.run(['ffmpeg','-y','-v','error','-i',d+'/a.wav','-af',f,d+'/b.wav'],capture_output=True).returncode==0: return sf.read(d+'/b.wav')[0]
    raise SystemExit('o ffmpeg não conseguiu mudar a velocidade')
def fade(x):
    k=int(.008*SR); x=x.copy(); x[:k]*=np.linspace(0,1,k); x[-k:]*=np.linspace(1,0,k); return x
def monta(T,E,EL=.55):
    out=[]; M=[]; pos=0
    for it,t in enumerate(T):
        c=E[t['id']]; o=c['todas'][c['melhor']]; x=le(o['wav']); fr=o['frases']; vo=[]
        for i,(f,r) in enumerate(zip(t['frases'],fr)):
            a0=fr[i-1]['b'] if i else 0; b0=fr[i+1]['a'] if i+1<len(fr) else len(x)/SR
            a=borda(x,r['a'],-1,a0+(r['a']-a0)/2 if i else 0); b=borda(x,r['b'],1,r['b']+(b0-r['b'])*.5 if i+1<len(fr) else b0)
            P=r['palavras']; cortes=[]                                  # pausas de dentro: troca o silencio que saiu pelo que foi pedido
            for k,seg in f['dentro']:
                if 0<=k<len(P)-1:
                    u=borda(x,P[k][2],1,(P[k][2]+P[k+1][1])/2+.02); v=borda(x,P[k+1][1],-1,(P[k][2]+P[k+1][1])/2-.02)
                    if v-u>.04*SR: cortes.append((u,v,seg))
            peds=[]; ini=a; w=[]; off=0
            for u,v,seg in cortes+[(b,None,None)]:
                p=fade(estica(x[ini:u],f['ritmo'])); esc=len(p)/max(1,u-ini)
                w+=[[q,round((off+(z*SR-ini)*esc)/SR,3),round((off+(y*SR-ini)*esc)/SR,3)] for q,z,y in P if ini-.05*SR<=z*SR<u]
                peds.append(p); off+=len(p)
                if seg: peds.append(np.zeros(int(seg*SR))); off+=int(seg*SR); ini=v
            y=np.concatenate(peds); ult=i+1==len(fr); prox=T[it+1] if it+1<len(T) else None
            pausa=f['pausa'] if f['pausa'] is not None else (EL if ult and prox and prox['n']!=t['n'] else PP)
            vo.append((y,f,w,pausa if not(ult and not prox) else .3))
        tudo=np.concatenate([v[0] for v in vo]); g=10**((-20-db(tudo[np.abs(tudo)>np.abs(tudo).max()*.05]))/20); g=min(g,.89/np.abs(tudo).max())
        for y,f,w,pausa in vo:
            M.append(dict(n=t['n'],quem=t['quem'],texto=f['texto'],a=round(pos/SR,3),b=round((pos+len(y))/SR,3),pausa=pausa,palavras=[[q,round(pos/SR+z,3),round(pos/SR+e,3)] for q,z,e in w]))
            out+=[y*g,np.zeros(int(pausa*SR))]; pos+=len(y)+int(pausa*SR)
    return np.concatenate(out).astype('float32'),M
def testar():
    n=0
    def ok(c,m):
        nonlocal n; n+=not c; print('ok   ' if c else 'FALHA',m)
    tom=lambda s:.3*np.sin(2*np.pi*150*np.arange(int(s*SR))/SR); q=lambda s:np.zeros(int(s*SR))
    with tempfile.TemporaryDirectory() as d:
        sf.write(d+'/a.wav',np.concatenate([q(.2),tom(.5),q(.1),tom(.5),q(.1),tom(.6),q(.3)]),SR)      # "um dois. tres": pausas de 0,1 s no lugar de 0,25 e 1,2
        T=[dict(id='00',n=1,quem='narrador',frases=[dict(texto='um, dois.',pausa=1.2,dentro=[[0,.25]],ritmo=1.),dict(texto='três.',pausa=None,dentro=[],ritmo=.88)])]
        E={'00':dict(melhor='5',todas={'5':dict(wav=d+'/a.wav',frases=[dict(a=.2,b=1.3,palavras=[['um,',.2,.7],['dois.',.8,1.3]]),dict(a=1.4,b=2.,palavras=[['três.',1.4,2.]])])})}
        z,M=monta(T,E)
    L=np.abs(z)>.01; i=np.where(L)[0]; g=np.diff(i); v=[round(float(x)/SR,2) for x in g[g>.05*SR]]
    ok(len(v)==2 and abs(v[0]-.25)<.05 and abs(v[1]-1.2)<.05,f'pausas escritas: {v}'); ok(abs(M[1]['b']-M[1]['a']-.6/.88)<.06,'devagar: 12% mais longa'); ok(abs(M[0]['palavras'][1][1]-.75)<.06,'tempo da palavra depois da pausa')
    print(n,'falha(s)'); return n
if __name__=='__main__':
    if '--testar' in sys.argv: sys.exit(1 if testar() else 0)
    if len(sys.argv)<4: sys.exit(__doc__)
    z,M=monta(json.load(open(sys.argv[1],encoding='utf-8'))['tomadas'],json.load(open(sys.argv[2],encoding='utf-8')),float(sys.argv[4]) if len(sys.argv)>4 else .55)
    sf.write(sys.argv[3],z,SR,subtype='PCM_16'); json.dump(M,open(os.path.splitext(sys.argv[3])[0]+'.json','w',encoding='utf-8'),ensure_ascii=False,indent=1); print(round(len(z)/SR,1),'s',len(M),'frases')
