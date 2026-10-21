# Conferência das contas do exemplo 19.1 do PARKER (modelo da seção 10.2 e contas da 10.4 e 14.5).
# Premissas do exemplo: 1.200 seguidores; mediana 900 visualizações por Reels, 25% de não seguidores;
# 4 Reels + 2 carrosséis por semana; TS 0,8% / 1,2% / 1,8%; R$ 600/mês turbinando a R$ 1,40 / 0,90 / 0,60
# por seguidor; perda 1,5%/mês. O alcance de não seguidores fica constante ("com o alcance de hoje").
def simula(meses, f0=1200, posts=26, alc_nao_seg=225, ts=0.012, verba=600, custo=0.90, perda=0.015, imposto=0.0, alvo=10000):
    f = f0; alvo_mes = None
    for m in range(1, meses+1):
        org = posts * alc_nao_seg * ts
        turb = (verba / (1+imposto)) / custo if custo else 0
        f = f + org + turb - f*perda
        if alvo_mes is None and f >= alvo: alvo_mes = m
    return f, alvo_mes, org, turb
for nome, ts, custo in (("pessimista",0.008,1.40),("provável",0.012,0.90),("otimista",0.018,0.60)):
    for imp in (0.0, 0.1215):
        f6, mes_alvo, org, turb = simula(6, ts=ts, custo=custo, imposto=imp)
        f24, mes_alvo24, _, _ = simula(24, ts=ts, custo=custo, imposto=imp)
        print(f"{nome:10s} imposto={imp:.4f}: orgânico/mês={org:5.0f} turbinado/mês={turb:5.0f} | 6 meses={f6:6.0f} | chega a 10 mil no mês {mes_alvo24}")
# Só orgânico, alcance de hoje, 6 meses (provável):
f, _, org, _ = simula(6, verba=0)
print(f"só orgânico (provável): {f:.0f} ({org:.0f} por mês)")
# Posts por mês: 6 por semana x 52/12
print("posts/mês =", round(6*52/12, 1))
# Seção 6 do exemplo: 30 mensagens/mês, 1 em 4 vira venda => 7,5 vendas; margem R$ 35; 1.200 seguidores
valor_seg = 7.5*35/1200
print(f"valor do seguidor/mês = {valor_seg:.4f} (7,5 x 35 / 1.200)")
print(f"custo máximo 12 meses = {valor_seg*12:.2f}; 3 meses = {valor_seg*3:.2f}")
# Seção 11 do exemplo: TS 2,1% contra 0,9%; R$ 20/dia x 5 dias = total
print("turbinar: 20 x 5 =", 20*5, "; com imposto 12,15% =", round(100*1.1215, 2))
# 14.5: R$ 50 x 14 dias
print("14.5: 50 x 14 =", 50*14)
# 10.3 exemplo de taxa: (10000-1200)/6
print("crescimento líquido necessário/mês para 10 mil em 6 meses =", round((10000-1200)/6), "=", round((10000-1200)/6/1200*100,1), "% do tamanho de hoje por mês")
