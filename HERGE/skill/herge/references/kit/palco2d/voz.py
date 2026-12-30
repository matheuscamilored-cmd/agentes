"""roteiro.txt -> voz/*.wav + linha.json (linha do tempo com palavras). Uso: voz.py roteiro.txt saida/ [ids...]"""
import sys,asyncio,os,json,subprocess,re,numpy as np,soundfile as sf,edge_tts
AN='pt-BR-AntonioNeural';FR='pt-BR-FranciscaNeural';TH='pt-BR-ThalitaMultilingualNeural';BR='en-US-BrianMultilingualNeural';AW='en-US-AndrewMultilingualNeural'
V={'nar':(AN,'-12%','-6Hz'),'vó':(FR,'-20%','-22Hz'),'criança':(TH,'-24%','+48Hz'),'mãe':(FR,'-12%','-6Hz'),'tela':(FR,'-10%','+0Hz'),'cozinha':(FR,'-14%','-10Hz'),
'menina':(TH,'-10%','+36Hz'),'sobrinho':(TH,'-2%','+44Hz'),'você':(AN,'-6%','+14Hz'),'homem':(BR,'-12%','-10Hz'),'técnico':(AW,'-8%','+0Hz'),'louro':(BR,'-8%','+34Hz'),
'sussurro':(BR,'-22%','-16Hz'),'atendente':(FR,'-6%','+0Hz'),'loja':(AW,'-8%','+0Hz')}
def parse(p):
    it=[];pend=0.0
    for l in open(p):
        l=l.strip()
        if not l or l.startswith('#'): continue
        m=re.match(r'\[pausa ([\d.]+)\]',l)
        if m: pend+=float(m[1]); continue
        m=re.match(r'^([A-Za-zÀ-ú]+): (.*)',l)
        q='nar'
        if m and m[1].lower() in V: q=m[1].lower(); l=m[2]
        it.append(dict(id=f'{len(it):02d}',q=q,tx=l,pre=pend)); pend=0
    return it
def main():
    p,out=sys.argv[1:3]; so=sys.argv[3:]; os.makedirs(out+'/voz',exist_ok=True)
    it=parse(p); lj=out+'/linha.json'; old={}
    if os.path.exists(lj): old={(x['q'],x['tx']):x for x in json.load(open(lj))['itens']}
    async def one(x):
        v,r,pt=V[x['q']]; tx=x.get('fala',x['tx'])
        c=edge_tts.Communicate(tx,v,rate=r,pitch=pt,proxy=os.environ.get('HTTPS_PROXY'),boundary='WordBoundary')
        ws=[];a=bytearray()
        async for ch in c.stream():
            if ch['type']=='audio': a+=ch['data']
            elif ch['type']=='WordBoundary': ws.append([ch['text'],ch['offset']/1e7,(ch['offset']+ch['duration'])/1e7])
        m=f"{out}/voz/{x['id']}.mp3"; open(m,'wb').write(a); w=m[:-3]+'wav'
        subprocess.run(['ffmpeg','-y','-loglevel','error','-i',m,'-ar','48000','-ac','1',w],check=True); os.remove(m)
        s,sr=sf.read(w); toks=tx.split()
        if len(toks)!=len(ws): print('TOK',x['id'],tx,[q[0] for q in ws]); toks=[q[0] for q in ws]
        o=[];last=max(0,int((ws[0][1]-.05)*sr));off=last/sr;new=[]
        for k,q in enumerate(ws):
            new.append([toks[k],round(q[1]-off,3),round(q[2]-off,3)])
            if k<len(ws)-1:
                g=ws[k+1][1]-q[2]; tg=.5 if toks[k][-1] in '.?:!' else .28 if toks[k][-1]==',' else .1
                if g>tg+.06:
                    y=s[last:int((q[2]+tg/2)*sr)].copy(); y[-480:]*=np.linspace(1,0,480); o.append(y); last=int((ws[k+1][1]-tg/2)*sr); off+=g-tg
        y=s[last:min(len(s),int((ws[-1][2]+.2)*sr))].copy(); y[-2400:]*=np.linspace(1,0,2400); o.append(y); y=np.concatenate(o)
        sf.write(w,y,sr); x['dur']=round(len(y)/sr,3); x['w']=new
        # envelope 24 fps p/ boca
        n=sr//24; e=[float(np.sqrt(np.mean(y[i:i+n]**2))) for i in range(0,len(y),n)]; mx=max(e) or 1; x['env']=[round(min(1,v/mx*1.25),2) for v in e]
    async def tudo():
        sem=asyncio.Semaphore(4)
        async def um(x):
            async with sem:
                k0=old.get((x['q'],x['tx']))
                if k0 and x['id'] not in so and k0['id']==x['id'] and os.path.exists(f"{out}/voz/{x['id']}.wav"): x.update(dur=k0['dur'],w=k0['w'],env=k0['env']); return
                for k in range(6):
                    try: return await one(x)
                    except Exception as e: print(x['id'],type(e).__name__,str(e)[:80],flush=True); await asyncio.sleep(2+3*k)
                raise SystemExit('falhou '+x['id'])
        await asyncio.gather(*[um(x) for x in it])
    asyncio.run(tudo())
    t=0.15
    for i,x in enumerate(it):
        gap=.34 if i else 0
        if i and it[i-1]['q']!=x['q']: gap=.42
        t+=max(gap,x['pre']+.12 if x['pre'] else 0); x['t0']=round(t,3); t+=x['dur']; x['t1']=round(t,3)
    json.dump(dict(total=round(t,2),itens=it),open(lj,'w'),ensure_ascii=False,indent=0)
    print(os.path.basename(p),'total',round(t,1)); 
    if '-v' in sys.argv or 1:
        for x in it: print(x['id'],x['q'],x['t0'],x['dur'],x['tx'])
main()
