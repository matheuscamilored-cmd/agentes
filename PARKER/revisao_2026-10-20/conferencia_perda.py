import sys
old=[l.rstrip('\n') for l in open(sys.argv[1],encoding='utf-8') if l.strip()]
new=open(sys.argv[2],encoding='utf-8').read()
faltam=[l for l in old if l not in new]
print(len(old), len(old)-len(faltam), 'faltam:', len(faltam)); [print('  >', l[:160]) for l in faltam]
