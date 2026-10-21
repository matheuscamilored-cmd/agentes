# Conferência de perda da casa (brief da revisão geral de 20/10/2026): cada linha não vazia da versão anterior precisa estar inteira na nova.
import sys
old=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
new=open(sys.argv[2],encoding='utf-8').read()
faltam=[l for l in old if l not in new]
print(len(old), len(old)-len(faltam), 'faltam:', len(faltam)); [print('  >', l[:160]) for l in faltam]
