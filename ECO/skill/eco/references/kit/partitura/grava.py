"""grava.py: grava a lista do partitura.py no VoxCPM2, cada fala em continuação da gravação-guia, sem direção no texto (ECO, seção 9.3).

  python3 grava.py lista.json PASTA_DOS_WAV            pula o que já existe; pode parar e continuar

Pede o pacote voxcpm e o modelo (VOXCPM = pasta ou nome do modelo, padrão openbmb/VoxCPM2). Roda no Kaggle, no PC ou em processador (devagar).
Outro motor: a lista diz tudo (ref, ref_texto, semente, texto); só troque o gera()."""
import sys,os,json,random
def gera(m,t):
    return m.generate(text=t['texto'],reference_wav_path=t['ref'],prompt_wav_path=t['ref'],prompt_text=t['ref_texto'],cfg_value=2.0,inference_timesteps=10)
if __name__=='__main__':
    if len(sys.argv)<3: sys.exit(__doc__)
    L=json.load(open(sys.argv[1],encoding='utf-8')); D=sys.argv[2]; os.makedirs(D,exist_ok=True)
    falta=sorted({t['ref'] for t in L if not os.path.exists(t['ref'])})
    if falta: sys.exit('falta a gravação-guia: '+', '.join(falta))
    import numpy as np,torch,soundfile as sf; from voxcpm import VoxCPM
    m=VoxCPM.from_pretrained(os.environ.get('VOXCPM','openbmb/VoxCPM2'),load_denoiser=False)
    for t in L:
        o=os.path.join(D,t['nome']+'.wav')
        if os.path.exists(o): continue
        s=t['semente']; torch.manual_seed(s); np.random.seed(s); random.seed(s); w=np.asarray(gera(m,t),dtype='float32'); sf.write(o+'.parte.wav',w,m.tts_model.sample_rate); os.replace(o+'.parte.wav',o); print(t['nome'],f'{len(w)/m.tts_model.sample_rate:.1f}s',flush=True)
