"""palavras.py saida.json fala.wav [...] : o tempo de cada palavra e o texto ouvido (faster-whisper, SEM dar o texto certo como dica). A saida serve ao corta.py e ao s_limpo.py.
Modelo: pasta em WHISPER ou o nome dele (padrao "small", que o faster-whisper baixa do Hugging Face)."""
import os,sys,json; os.environ['HF_HUB_DISABLE_XET']='1'
from faster_whisper import WhisperModel
m=WhisperModel(os.environ.get('WHISPER','small'),device='cpu',compute_type='int8',cpu_threads=2)
R={}
for f in sys.argv[2:]:
    S,_=m.transcribe(f,language='pt',word_timestamps=True,beam_size=5,condition_on_previous_text=False,vad_filter=False)
    R[f]=[[w.word.strip(),round(w.start,3),round(w.end,3)] for s in S for w in s.words]; print(f.split('/')[-1],' '.join(w[0] for w in R[f]),flush=True)
o=sys.argv[1]; A=json.load(open(o)) if os.path.exists(o) else {}; A.update(R); json.dump(A,open(o,'w'),ensure_ascii=False)
