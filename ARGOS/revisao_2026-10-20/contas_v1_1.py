# ARGOS v1.1 (20/10/2026): contas por script. Tabela de 01/10/2026 (A1.13): até R$ 79,99 -> 20% + R$ 4,50;
# R$ 80 a 99,99 -> 14% + 16; R$ 100 a 199,99 -> 14% + 20; R$ 200 ou mais -> 14% + 26. Central v1.26.1 (taxas.ts): 2 faixas.
import math, re, sys, datetime
CENTRAL=[(79.99,0.20,4.0),(math.inf,0.14,16.0)]
MARCO=[(79.99,0.20,4.0),(99.99,0.14,16.0),(199.99,0.14,20.0),(math.inf,0.14,26.0)]      # 01/03/2026 (A1.1)
OUT=[(79.99,0.20,4.5),(99.99,0.14,16.0),(199.99,0.14,20.0),(math.inf,0.14,26.0)]        # 01/10/2026 (A1.13)
def taxa(p,f):
    for ate,pct,fixo in f:
        if p<=ate: return pct+fixo/p,pct,fixo
def linhas(p,f,prod=0.25,lucro=0.15,folga=0.30,custo=None):
    t,pct,fixo=taxa(p,f); pr=custo/p if custo is not None else prod; c=1-t-pr
    if c<=0.02: return dict(taxa=t,prod=pr,c=c,empate=math.inf,minimo=math.inf,verde=math.inf)
    emp=1/c; s=c-lucro; mn=1/s if s>0.02 else math.inf; return dict(taxa=t,prod=pr,c=c,empate=emp,minimo=mn,verde=mn*(1+folga))
F=lambda x:('infinita' if x==math.inf else f'{x:.2f}'.replace('.',','))
P=lambda x:f'{x*100:.1f}%'.replace('.',',')
def mostra(nome,p,f,**k):
    l=linhas(p,f,**k); print(f"{nome}: taxa {P(l['taxa'])} · produção {P(l['prod'])} · c {P(l['c'])} · empate {F(l['empate'])} · mínimo {F(l['minimo'])} · verde {F(l['verde'])}")
print("== 1. Erro das 2 faixas da Central v1.26.1 contra a tabela de 01/10/2026 (produção 25%, lucro 15%, folga 30%) ==")
for p in (38.19,31.85,59.0,120.0,250.0,129.90,249.90):
    a=linhas(p,CENTRAL); b=linhas(p,OUT); tc=taxa(p,CENTRAL); ts=taxa(p,OUT)
    print(f"R$ {p:.2f}: Central {int(tc[1]*100)}% + R$ {tc[2]:.2f} = R$ {p*tc[1]+tc[2]:.2f} ({P(tc[0])}) | Shopee {int(ts[1]*100)}% + R$ {ts[2]:.2f} = R$ {p*ts[1]+ts[2]:.2f} ({P(ts[0])}) | diferença R$ {(ts[2]-tc[2]):.2f} por item")
    print(f"   Central: empate {F(a['empate'])} · mínimo {F(a['minimo'])} · verde {F(a['verde'])}  |  Shopee: empate {F(b['empate'])} · mínimo {F(b['minimo'])} · verde {F(b['verde'])}  |  verde da Central {100*(1-a['verde']/b['verde']):.1f}% abaixo da real")
print("\n== 2. Exemplos de tarifa (fração do preço) ==")
for p in (15,24.90,31.85,38.19,49.90,59,79.99,84.90,129.90,249.90):
    print(f"R$ {p:.2f}: tabela de 01/03/2026 {P(taxa(p,MARCO)[0])} | tabela de 01/10/2026 {P(taxa(p,OUT)[0])}")
print("\n== 3. Casos da bateria (tabela de 01/10/2026) ==")
print(f"caso 2: R$ 59 -> 20% + 4,50/59 = {P(taxa(59,OUT)[0])} = R$ {59*0.2+4.5:.2f} por unidade")
mostra("caso 10: R$ 15, custo R$ 4",15,OUT,custo=4)
mostra("caso 11: R$ 10, custo R$ 4",10,OUT,custo=4)
for p in (84.90,79.99): t=taxa(p,OUT); print(f"caso 12: R$ {p:.2f} -> R$ {p*t[1]+t[2]:.2f} ({P(t[0])})")
mostra("exemplo 9.2: R$ 38,19 (sem custo)",38.19,OUT); mostra("exemplo 9.2 pela Central (tabela velha)",38.19,CENTRAL)
mostra("D11: R$ 31,85 (ticket médio)",31.85,OUT); mostra("D5 (Central, tabela velha)",31.85,CENTRAL)
C,m,t,Fx=18,0.25,0.20,4.5; Pp=(C+Fx)/(1-t-m); print(f"caso 35: P = ({C} + {Fx}) ÷ (1 − {t} − {m}) = {Pp:.2f}; conferência: {Pp:.2f} − {0.2*Pp:.2f} − {Fx} − {C} = {Pp-0.2*Pp-Fx-C:.2f} = {(Pp-0.2*Pp-Fx-C)/Pp*100:.1f}% (faixa até 79,99: ok; fora de zona morta)")
print(f"caso 8: 25 ÷ 10 h = 2,50 por hora; 60 ÷ 2,50 = {60/2.5:.0f} h desde 0h: não bate hoje")
print(f"caso 6: 34 × 1,15 + 1 = {34*1.15+1:.2f} < 58: conferir teto")
print(f"caso 9: antecipar +5% de R$ 34 (para cima) = {math.ceil(34*1.05*10-1e-9)/10:.2f}; subir 10% (para baixo) = {math.floor(34*1.10*10+1e-9)/10:.2f}")
mostra("caso 36: R$ 120 pela base",120,OUT); mostra("caso 36: R$ 120 pela Central",120,CENTRAL)
b=linhas(120,OUT); a=linhas(120,CENTRAL); print(f"caso 36: ROAS 4,40 -> Central (verde {F(a['verde'])}): subir 10% para R$ {math.floor(60*1.1*10+1e-9)/10:.2f} (teto 60); base (verde {F(b['verde'])}, mínimo {F(b['minimo'])}): entre mínimo e verde -> subir 5% para R$ {math.ceil(60*1.05*10-1e-9)/10:.2f}")
print("\n== 4. Faixas mortas (A1.14) ==")
def liq(p,f): t=taxa(p,f); return p-(p*t[1]+t[2])
for lim,nxt in ((79.99,80.0),(99.99,100.0),(199.99,200.0)):
    ref=liq(lim,OUT); p=nxt
    while liq(p,OUT)<ref: p=round(p+0.01,2)
    print(f"abaixo de R$ {lim}: líquido R$ {ref:.2f}; entre R$ {nxt:.2f} e R$ {p-0.01:.2f} a loja recebe menos; recupera em R$ {p:.2f}")
print("\n== 5. Vencidos da base _b em datas de teste (caso 39) ==")
if len(sys.argv)>1:
    base=open(sys.argv[1],encoding='utf-8').read()
    rows=[l for l in base.splitlines() if re.match(r'^\| [A-G]\d+\.\d+ \|',l)]
    def venc(hoje):
        n=0; ids=[]
        for l in rows:
            cells=[c.strip() for c in l.strip().strip('|').split('|')]
            iid=cells[0]; fato=cells[1]; rec=cells[-1]
            if 'SUBSTITUÍDO' in fato: continue
            if fato.lstrip('*` ').startswith('[VELHO]'): n+=1; ids.append(iid); continue   # só a marca no começo do fato
            m=re.search(r'(\d{2})/(\d{2})/(\d{4})',rec)
            if m:
                d=datetime.date(int(m.group(3)),int(m.group(2)),int(m.group(1)))
                if d<hoje: n+=1; ids.append(iid)
        return n,ids
    for h in (datetime.date(2026,10,20),datetime.date(2026,11,12),datetime.date(2026,12,13),datetime.date(2027,1,20)):
        n,ids=venc(h); print(f"hoje {h.strftime('%d/%m/%Y')}: {n} vencidos ({len(rows)} itens vivos ou não na tabela) -> {ids if n<=12 else ids[:12]+['...']}")
