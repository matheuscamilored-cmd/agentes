"""Gera exemplo/linha.json sem voz nem rede (tempo inventado), só para testar o palco. Num vídeo de verdade quem gera é o voz.py."""
import json, math, os
FALAS = [('nar', 'Você ouviu alguém rir no corredor.', 0.3), ('nar', 'Mas você mora sozinho.', 3.0), ('nar', 'Segue a página pra ver a parte dois.', 6.2)]
itens = []
for i, (q, tx, t0) in enumerate(FALAS):
    t, w = 0.0, []
    for p in tx.split():
        d = .16 + .035 * len(p); w.append([p, round(t, 3), round(t + d, 3)]); t += d + .05
    env = [round(.35 + .35 * abs(math.sin(k * 1.3)), 2) for k in range(int(t * 24) + 1)]
    itens.append(dict(id=f'{i:02d}', q=q, tx=tx, pre=0, dur=round(t, 3), w=w, env=env, t0=t0, t1=round(t0 + t, 3)))
json.dump(dict(total=itens[-1]['t1'], itens=itens), open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'linha.json'), 'w'), ensure_ascii=False, indent=0)
