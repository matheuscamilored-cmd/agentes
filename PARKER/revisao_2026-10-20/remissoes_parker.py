import re, sys
# Uso: remissoes_parker.py PARKER_v1_1.md [outros arquivos para remissões externas...]
path = sys.argv[1]
t = open(path, encoding='utf-8').read()
lines = t.split('\n')
heads = {}
for m in re.finditer(r'^#{2,4}\s+(\d+(?:\.\d+)*)\.?\s+(.+)$', t, re.M):
    heads.setdefault(m.group(1), m.group(2).strip())
# também subseções em negrito no começo da linha: **10.1 Título**
for m in re.finditer(r'^\*\*(\d+\.\d+)\.?\s+([^*]+)\*\*', t, re.M):
    heads.setdefault(m.group(1), m.group(2).strip())
print("TÍTULOS NUMERADOS:", len(heads))
for k in sorted(heads, key=lambda x: [int(p) for p in x.split('.')]):
    print(f"  {k}: {heads[k][:80]}")
# remissões: "seção N", "seções N e M", "seções N, M e P", "seção N.M"
pat = re.compile(r'se[çc](?:ão|ões)\s+((?:\d{1,2}(?:\.\d{1,2})?)(?:\s*(?:,|e|ou|a)\s*\d{1,2}(?:\.\d{1,2})?)*)', re.I)
ext = re.compile(r'\b(do|da|de|no|na)\s+(MIDAS|HERMES|ARGOS|MURDOCK|TESEU|DÉDALO|DEDALO|Thomas|THOMAS|LUDO|DEMÉTER|DEMETER|3D MAKER|TÊMIS)\b', re.I)
print("\nREMISSÕES (linha: refs -> título):")
problemas = []
total = 0
for ln, line in enumerate(lines, 1):
    for m in pat.finditer(line):
        grupo = m.group(1)
        nums = re.findall(r'\d{1,2}(?:\.\d{1,2})?', grupo)
        tail = line[m.end():m.end()+40]
        alvo = ext.match(' ' + tail.lstrip()[:60]) if False else re.match(r'\s*(?:do|da|de|no|na)\s+(MIDAS|HERMES|ARGOS|MURDOCK|TESEU|DÉDALO|DEDALO|Thomas|THOMAS|LUDO|DEMÉTER|DEMETER|3D MAKER|TÊMIS)\b', tail, re.I)
        for n in nums:
            total += 1
            ctx = line[max(0, m.start()-70):m.end()+45].replace('\n', ' ')
            if alvo:
                print(f"  {ln}: seção {n} [{alvo.group(1)}] ...{ctx}...")
                continue
            if n in heads:
                print(f"  {ln}: seção {n} -> '{heads[n][:60]}' ...{ctx}...")
            else:
                problemas.append((ln, n, ctx))
                print(f"  {ln}: seção {n} -> SEM TÍTULO ...{ctx}...")
print("\nTOTAL DE REMISSÕES:", total)
print("SEM TÍTULO CORRESPONDENTE:", len(problemas))
for p in problemas:
    print("  ", p)
