# Contas da v1.3 do ARGOS (22/10/2026). Tabela da base A1.13: até R$ 79,99 = 20% + R$ 4,50.
def taxa(p):
    if p <= 79.99: return 0.20 + 4.50/p
    if p <= 99.99: return 0.14 + 16/p
    if p <= 199.99: return 0.14 + 20/p
    return 0.14 + 26/p
def linhas(p, custo=None, lucro=0.15, folga=1.30):
    prod = (custo/p) if custo else 0.25
    c = 1 - taxa(p) - prod
    emp = 1/c
    minimo = 1/(c-lucro)
    return emp, minimo, minimo*folga
e,m,v = linhas(38.19)
print("R$ 38,19: empate %.2f minimo %.2f verde %.2f" % (e,m,v))
# 10.9 Proteção de ROAS
gasto, gmv, meta = 700, 3000, 6
print("ROAS real %.2f" % (gmv/gasto))
print("Proteção 80%%: %.2f -> reembolso %.2f" % (meta*0.8, max(0, gasto - gmv/(meta*0.8))))
print("Proteção 70%% (Impulsão): %.2f -> reembolso %.2f" % (meta*0.7, max(0, gasto - gmv/(meta*0.7))))
# 10.11 piso da meta em dia de campanha
print("meta mínima com otimização (x0,7 >= mínima): %.2f" % (m/0.7))
print("meta mínima com otimização + impulsão (x0,49 >= empate): %.2f" % (e/0.49))
meta=4.5
print("meta 4,5: x0,7 = %.3f (mínima %.2f); x0,49 = %.4f (empate %.2f)" % (meta*0.7, m, meta*0.49, e))
print("orçamento máximo no dia com +20%% x5: %.4f x teto" % (1.2**5))
# 10.1a ROAS realizado x pago (cancelamento proporcional, Agelux 01-17/10/2026)
canc = 91/791
print("cancelados %.1f%%; ROAS realizado 4,6 -> pago ~ %.2f" % (canc*100, 4.6*(1-canc)))
# 10.10 meta do painel (amplo) a partir da linha (direto)
print("verde 4,61 com direto/amplo 0,85 -> meta no painel %.2f" % (v/0.85))
# 10.14 Google pela Shopee: taxa de 4,5% sobre a recarga
print("empate x1,045: %.2f ; verde x1,045: %.2f ; mínimo mensal 50x30 = %d" % (e*1.045, v*1.045, 50*30))
# 10.3a: anúncio de R$ 120 (caso de A1.15) 
e2,m2,v2=linhas(120); print("R$ 120: %.2f %.2f %.2f" % (e2,m2,v2))
