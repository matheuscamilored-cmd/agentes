"""Conta da venda no TikTok Shop do ORFEU (seção 16 do prompt): quanto sobra, o preço de empate e o ROI de empate.

uso:  python3 calcular_venda_tiktok.py venda.json            (a conta, os alertas, o preço e o ROI de empate)
      python3 calcular_venda_tiktok.py venda.json --ficha    (a ficha do canal no formato da seção 2.5, para o MIDAS)
      python3 calcular_venda_tiktok.py --exemplo             (mostra uma venda de exemplo em JSON)
      opção --hoje AAAA-MM-DD  (data de hoje para conferir a idade das tarifas; sem ela, a data do computador)
Python 3, sem instalar nada. ERRO trava a recomendação; AVISO é para olhar e decidir; [CONFERIR] é dado que falta.

Convenções (iguais às da base viva, parte E):
- Base da faixa = preço da vitrine - desconto bancado pelo vendedor (cupom da plataforma não entra; base A2.1, A2.3).
- Comissão da plataforma = base x % da faixa + tarifa fixa por item da faixa (A2.1). Vendedor novo na isenção:
  a parte em % vira zero (A2.5; se a tarifa fixa também fica isenta é [CONFERIR], então ela continua na conta).
- Programa de Taxas de Envio = mínimo(% x base; teto por produto) (A2.4; a base exata é [CONFERIR]).
- Afiliado = base x % oferecido (A2.6). Anúncio = base / ROI, com ROI = GMV / gasto (B1.3).
- Imposto = % do MIDAS sobre a base. Devolução esperada = taxa de devolução x perda por devolução (R$).
- Sobra = base - comissão - tarifa fixa - frete - imposto - custo do produto - embalagem - devolução esperada
  (e - afiliado, - anúncio, nas linhas que têm).
- ROI de empate = base / sobra antes do anúncio. ROI-alvo com folga = base / (sobra antes do anúncio - margem mínima).
As tarifas vêm do próprio JSON (bloco "tarifas"), com a data e os ids da base viva: quando a base mudar, o JSON muda.
"""
import datetime
import json
import sys

EXEMPLO = {
    "produto": "Vela Caju Daqui 180 g (MACAJU, coleção Quintal)",
    "loja": "MACAJU [CONFERIR: loja no TikTok Shop ainda não existe]",
    "preco_vitrine": 59.90,
    "desconto_vendedor": 0.0,
    "custo_produto": 18.33,
    "embalagem_envio": 2.50,
    "imposto_pct": 6.0,
    "vendedor_novo_isento": False,
    "afiliado_pct": 12.0,
    "roi_anuncio": 6.0,
    "margem_minima_pct": 10.0,
    "devolucao": {"taxa_pct": 3.0, "perda_por_devolucao": 12.0},
    "pendencias": [
        "Produto do regime artesanal da Anvisa: TikTok Shop vale como 'marketplace próprio'? OK do MURDOCK antes de anunciar (base A6.2)",
        "Qualificação da categoria Beleza no TikTok Shop Brasil (base A6.2)",
        "Custo do produto da HÉSTIA (exemplo de 01/11/2026) e imposto de 6% são de exemplo: confirmar com o MIDAS",
    ],
    "tarifas": {
        "base_viva": "ORFEU_base_2026_11_03.md",
        "conferida_em": "2026-11-03",
        "reconferir_ate": "2027-02-03",
        "itens": "A2.1, A2.3, A2.4, A2.5",
        "forca": "[SECUNDÁRIA] (duas fontes que citam a TikTok Shop Academy)",
        "comissao": [
            {"abaixo_de": 50.0, "pct": 10.0, "fixa_por_item": 4.0},
            {"a_partir_de": 50.0, "pct": 6.0, "fixa_por_item": 6.0},
        ],
        "frete_programa": {"pct": 6.0, "teto_por_produto": 50.0},
    },
}

OBRIGATORIOS = ["produto", "preco_vitrine", "custo_produto", "imposto_pct", "tarifas"]


def brl(v):
    s = f"{abs(v):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")
    return ("-R$ " if v < 0 else "R$ ") + s


def num(v, casas=2):
    return f"{v:.{casas}f}".replace(".", ",")


def pct(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s.replace(".", ",") + "%"


def rotulo(texto, valor, largura=40):
    return (texto + " ").ljust(largura, ".") + " " + valor


def faixa_de(base, tarifas):
    for f in tarifas["comissao"]:
        if "abaixo_de" in f and base < f["abaixo_de"]:
            return f
        if "a_partir_de" in f and base >= f["a_partir_de"]:
            return f
    raise ValueError("nenhuma faixa de comissão cobre a base R$ %.2f" % base)


def nome_faixa(f):
    if "abaixo_de" in f:
        return "abaixo de " + brl(f["abaixo_de"])
    return "a partir de " + brl(f["a_partir_de"])


def custos(base, v):
    """Tudo o que sai de uma venda direta (sem afiliado e sem anúncio), para a base dada."""
    t = v["tarifas"]
    f = faixa_de(base, t)
    pct_com = 0.0 if v.get("vendedor_novo_isento") else f["pct"]
    comissao = base * pct_com / 100.0
    fixa = f["fixa_por_item"]
    fp = t["frete_programa"]
    frete = min(base * fp["pct"] / 100.0, fp["teto_por_produto"])
    imposto = base * v["imposto_pct"] / 100.0
    dev = v.get("devolucao") or {}
    devolucao = dev.get("taxa_pct", 0.0) / 100.0 * dev.get("perda_por_devolucao", 0.0)
    produto = v["custo_produto"] + v.get("embalagem_envio", 0.0)
    total = comissao + fixa + frete + imposto + devolucao + produto
    return {"faixa": f, "pct_comissao": pct_com, "comissao": comissao, "fixa": fixa, "frete": frete,
            "imposto": imposto, "devolucao": devolucao, "produto": produto, "total": total}


def sobra(base, v, afiliado=False, anuncio=False):
    c = custos(base, v)
    s = base - c["total"]
    if afiliado:
        s -= base * v.get("afiliado_pct", 0.0) / 100.0
    if anuncio:
        s -= base / v["roi_anuncio"]
    return s


def preco_empate(v, afiliado=False, anuncio=False):
    """Menor preço (base) em que a sobra fica >= 0, varrendo centavo a centavo: a faixa de R$ 50 e o teto do
    frete fazem a conta mudar de inclinação, e a varredura não depende disso."""
    limite = max(10 * v["preco_vitrine"], 500.0)
    centavos = 1
    while centavos / 100.0 <= limite:
        p = centavos / 100.0
        if sobra(p, v, afiliado, anuncio) >= 0:
            return p
        centavos += 1
    return None


def ler_data(s):
    return datetime.date.fromisoformat(s)


def conferir(v, hoje):
    erros, avisos = [], []
    for campo in OBRIGATORIOS:
        if campo not in v or v[campo] in (None, ""):
            erros.append(f"falta o campo obrigatório '{campo}'")
    if erros:
        return erros, avisos
    t = v["tarifas"]
    for campo in ("conferida_em", "comissao", "frete_programa"):
        if campo not in t:
            erros.append(f"falta 'tarifas.{campo}' (a tabela precisa da data e dos ids da base viva)")
    if erros:
        return erros, avisos
    idade = (hoje - ler_data(t["conferida_em"])).days
    if idade > 180:
        erros.append(f"[VELHO] tabela de tarifas conferida há {idade} dias (mais de 180): atualize a base viva antes")
    elif idade > 90:
        avisos.append(f"tabela de tarifas conferida há {idade} dias (mais de 90): recomendo a atualização rápida")
    if t.get("reconferir_ate") and hoje > ler_data(t["reconferir_ate"]):
        avisos.append("a tabela passou da data de reconferir (" + t["reconferir_ate"] + "): item vencido da base")
    base = v["preco_vitrine"] - v.get("desconto_vendedor", 0.0)
    if base <= 0:
        erros.append("preço depois do desconto do vendedor é zero ou negativo")
        return erros, avisos
    if v.get("roi_anuncio") is not None and v["roi_anuncio"] <= 0:
        erros.append("roi_anuncio tem de ser maior que zero (ROI = GMV / gasto)")
    if v.get("devolucao") is None:
        avisos.append("taxa de devolução não informada: a conta usa zero [CONFERIR com o histórico da loja]")
    if 45 <= base < 55:
        avisos.append("preço perto de R$ 50, onde muda a faixa: veja a comparação dos dois lados abaixo")
    return erros, avisos


def calcular(v, hoje):
    erros, avisos = conferir(v, hoje)
    if erros and "tarifas" not in v:
        return None, erros, avisos
    if erros and any(e.startswith("falta") or "negativo" in e or "roi_anuncio" in e for e in erros):
        return None, erros, avisos
    base = v["preco_vitrine"] - v.get("desconto_vendedor", 0.0)
    c = custos(base, v)
    tem_afil = v.get("afiliado_pct", 0.0) > 0
    tem_anun = v.get("roi_anuncio") is not None
    r = {"base": base, "custos": c, "linhas": {}}
    r["linhas"]["direta"] = sobra(base, v)
    if tem_anun:
        r["linhas"]["direta com anúncio"] = sobra(base, v, anuncio=True)
    if tem_afil:
        r["linhas"][f"afiliado {pct(v['afiliado_pct'])}"] = sobra(base, v, afiliado=True)
    if tem_afil and tem_anun:
        r["linhas"][f"afiliado {pct(v['afiliado_pct'])} com anúncio"] = sobra(base, v, afiliado=True, anuncio=True)
    d = r["linhas"]["direta"]
    a = sobra(base, v, afiliado=True) if tem_afil else None
    r["roi_empate_direta"] = base / d if d > 0 else None
    r["roi_empate_afiliado"] = (base / a if a and a > 0 else None) if tem_afil else None
    r["preco_empate"] = {"direta": preco_empate(v)}
    if tem_afil:
        r["preco_empate"]["afiliado"] = preco_empate(v, afiliado=True)
    if tem_anun:
        r["preco_empate"]["direta com anúncio"] = preco_empate(v, anuncio=True)
    if tem_afil and tem_anun:
        r["preco_empate"]["afiliado com anúncio"] = preco_empate(v, afiliado=True, anuncio=True)
    mm = v.get("margem_minima_pct")
    if mm is not None:
        m = base * mm / 100.0
        r["margem_minima"] = m
        r["comissao_maxima_pct"] = (d - m) / base * 100.0 if d - m > 0 else None
        r["roi_alvo_direta"] = base / (d - m) if d - m > 0 else None
        if tem_afil:
            r["roi_alvo_afiliado"] = base / (a - m) if a - m > 0 else None
    # travas e avisos da conta
    if d < 0:
        erros.append(f"a venda direta dá prejuízo ({brl(d)} por venda): este preço não se paga no TikTok Shop; "
                     "leve a conta ao MIDAS")
    for nome, s in r["linhas"].items():
        if nome != "direta" and s < 0:
            saida = []
            if "afiliado" in nome:
                saida.append("baixe a comissão")
            if "anúncio" in nome:
                saida.append("suba o ROI-alvo")
            avisos.append(f"a linha '{nome}' dá prejuízo ({brl(s)} por venda): " + ", ".join(saida)
                          + " ou não use esta linha")
        if mm is not None and s >= 0 and s < r["margem_minima"]:
            avisos.append(f"a linha '{nome}' sobra {brl(s)}, abaixo da margem mínima do MIDAS "
                          f"({brl(r['margem_minima'])})")
    if tem_anun:
        roi = v["roi_anuncio"]
        if r["roi_empate_direta"] is not None and roi < r["roi_empate_direta"]:
            erros.append(f"ROI do anúncio {num(roi)} abaixo do ROI de empate da venda direta "
                         f"({num(r['roi_empate_direta'])}): toda venda com anúncio dá prejuízo")
        if tem_afil and r["roi_empate_afiliado"] is not None and roi < r["roi_empate_afiliado"]:
            avisos.append(f"ROI do anúncio {num(roi)} abaixo do ROI de empate da venda por afiliado "
                          f"({num(r['roi_empate_afiliado'])}): o GMV Max com posts de afiliado dá prejuízo nessas vendas")
    if 45 <= base < 55:
        lado = {}
        for p in (49.90, 50.00):
            cc = custos(p, v)
            lado[p] = cc["comissao"] + cc["fixa"]
        r["perto_de_50"] = lado
    return r, erros, avisos


def relatorio(v, r, erros, avisos):
    linhas = []
    linhas.append(f"CONTA DA VENDA · TikTok Shop · {v.get('produto', '?')}")
    t = v.get("tarifas", {})
    linhas.append(f"Tarifas: {t.get('base_viva', '?')}, conferida em {t.get('conferida_em', '?')}, "
                  f"itens {t.get('itens', '?')}, {t.get('forca', '')}".rstrip(", "))
    if r:
        c = r["custos"]
        f = c["faixa"]
        linhas.append("")
        linhas.append(rotulo("Preço da vitrine", brl(v["preco_vitrine"])))
        linhas.append(rotulo("Desconto do vendedor", brl(v.get("desconto_vendedor", 0.0))))
        linhas.append(rotulo(f"Base (faixa {nome_faixa(f)})", brl(r["base"])))
        isento = " (vendedor novo, isenta)" if v.get("vendedor_novo_isento") else ""
        linhas.append(rotulo(f"Comissão da plataforma {pct(c['pct_comissao'])}{isento}", brl(c["comissao"])))
        linhas.append(rotulo("Tarifa fixa por item", brl(c["fixa"])))
        linhas.append(rotulo("Programa de Taxas de Envio", brl(c["frete"])))
        linhas.append(rotulo(f"Imposto {pct(v['imposto_pct'])} (MIDAS)", brl(c["imposto"])))
        linhas.append(rotulo("Produto + embalagem", brl(c["produto"])))
        linhas.append(rotulo("Devolução esperada", brl(c["devolucao"])))
        if v.get("afiliado_pct", 0.0) > 0:
            linhas.append(rotulo(f"Afiliado {pct(v['afiliado_pct'])} (só nas vendas dele)",
                                 brl(r["base"] * v["afiliado_pct"] / 100)))
        if v.get("roi_anuncio") is not None:
            linhas.append(rotulo(f"Anúncio com ROI {num(v['roi_anuncio'])} (base ÷ ROI)",
                                 brl(r["base"] / v["roi_anuncio"]) + f" · ACOS {pct(100 / v['roi_anuncio'])}"))
        linhas.append("")
        linhas.append("SOBRA POR VENDA")
        for nome, s in r["linhas"].items():
            linhas.append(f"  {nome:<34} {brl(s):>12}   ({pct(s / r['base'] * 100)} da base)")
        linhas.append("")
        rd = r["roi_empate_direta"]
        linhas.append("ROI DE EMPATE (abaixo dele, a venda com anúncio dá prejuízo)")
        linhas.append(f"  venda direta ........ {num(rd)}" if rd else "  venda direta ........ não existe (sobra <= 0)")
        if v.get("afiliado_pct", 0.0) > 0:
            ra = r["roi_empate_afiliado"]
            linhas.append(f"  venda de afiliado ... {num(ra)}" if ra else "  venda de afiliado ... não existe (sobra <= 0)")
        linhas.append("PREÇO DE EMPATE (preço depois do desconto do vendedor em que a sobra é zero)")
        for nome, p in r["preco_empate"].items():
            linhas.append(f"  {nome:<22} {brl(p) if p else 'não encontrado até 10x o preço'}")
        if "margem_minima" in r:
            linhas.append(f"COM A MARGEM MÍNIMA DO MIDAS ({pct(v['margem_minima_pct'])} = {brl(r['margem_minima'])} por venda)")
            cm = r["comissao_maxima_pct"]
            linhas.append(f"  comissão máxima de afiliado ... {pct(cm) if cm else 'nenhuma cabe'}")
            ra = r["roi_alvo_direta"]
            linhas.append(f"  ROI-alvo, venda direta ........ {num(ra)}" if ra else "  ROI-alvo, venda direta ........ não cabe anúncio")
            if "roi_alvo_afiliado" in r:
                rb = r["roi_alvo_afiliado"]
                linhas.append(f"  ROI-alvo, venda de afiliado ... {num(rb)}" if rb else "  ROI-alvo, venda de afiliado ... não cabe anúncio")
        if "perto_de_50" in r:
            l49, l50 = r["perto_de_50"][49.90], r["perto_de_50"][50.00]
            linhas.append(f"PERTO DE R$ 50: comissão + tarifa fixa a R$ 49,90 = {brl(l49)}; a R$ 50,00 = {brl(l50)}")
    for p in v.get("pendencias", []):
        linhas.append(f"[CONFERIR] {p}")
    for a in avisos:
        linhas.append(f"AVISO: {a}")
    for e in erros:
        linhas.append(f"ERRO: {e}")
    if not erros:
        linhas.append("Sem ERRO: a conta pode ir ao MIDAS (preço, comissão e verba são decisão dele).")
    return "\n".join(linhas)


def data_br(s):
    d = ler_data(s)
    return d.strftime("%d/%m/%Y")


def ficha(v, r, erros):
    t = v["tarifas"]
    c = r["custos"]
    f = c["faixa"]
    fp = t["frete_programa"]
    afil = v.get("afiliado_pct", 0.0)
    roi = v.get("roi_anuncio")
    trava = "; ".join(v.get("pendencias", [])) or "nenhuma conhecida"
    if erros:
        trava = "ERRO NA CONTA: " + "; ".join(erros) + ". " + trava
    l = r["linhas"]
    sobras = [f"direta {brl(l['direta'])}"]
    for nome in l:
        if nome != "direta":
            sobras.append(f"{nome} {brl(l[nome])}")
    pe = r["preco_empate"]
    out = [
        f"## Ficha do canal — TikTok Shop · {v.get('loja', '[CONFERIR loja]')} · {v['produto']} — conferida em {data_br(t['conferida_em'])}",
        "- Tipo de venda: no app (vídeo, LIVE e Vitrine), direta e por afiliado",
        f"- Comissão {pct(c['pct_comissao'])} sobre o preço depois do desconto do vendedor ({brl(r['base'])})"
        + (" (vendedor novo: parte em % isenta, A2.5)" if v.get("vendedor_novo_isento") else ""),
        f"- Tarifa fixa {brl(c['fixa'])} por item (faixa {nome_faixa(f)})",
        f"- Frete que o vendedor paga: Programa de Taxas de Envio, {pct(fp['pct'])} com teto de {brl(fp['teto_por_produto'])} = {brl(c['frete'])} por venda",
        "- Logística: Enviados pela Plataforma (o TikTok escolhe a transportadora), sem armazenagem pelo TikTok: R$ 0 de armazenagem",
        (f"- Ads: {brl(r['base'] / roi)} por venda com ROI {num(roi)} (gasto = preço ÷ ROI; ROI = GMV ÷ gasto; ACOS = 1 ÷ ROI = {pct(100 / roi)})"
         if roi else "- Ads: sem anúncio nesta conta"),
        "- Repasse: liquida 7 dias depois da entrega, disponível no 8º dia, já sem comissões e taxas [SECUNDÁRIA, A3.1]",
        f"- Devolução: o cliente pede até 30 dias depois da entrega; a taxa do frete pode não voltar; perda esperada {brl(c['devolucao'])} por venda (A3.2, A2.4)",
        f"- Imposto: retenção pela plataforma [CONFERIR, A2.7]; na conta, {pct(v['imposto_pct'])} do MIDAS = {brl(c['imposto'])}",
        f"- Regra que trava a venda: {trava}",
        f"- Sobra por venda: {' · '.join(sobras)}; preço de empate {brl(pe['direta']) if pe['direta'] else '?'} (direta)"
        + (f", {brl(pe['afiliado'])} (afiliado)" if pe.get("afiliado") else ""),
        f"- Fonte e força: base de {data_br(t['conferida_em'])}, itens {t.get('itens', '?')} {t.get('forca', '')}, "
        f"reconferir até {data_br(t['reconferir_ate']) if t.get('reconferir_ate') else '[CONFERIR]'}.",
    ]
    if afil and roi and r.get("roi_empate_afiliado"):
        out.append(f"- ROI de empate: direta {num(r['roi_empate_direta'])} · afiliado {num(r['roi_empate_afiliado'])}")
    return "\n".join(out)


def main(argv):
    if "--exemplo" in argv:
        print(json.dumps(EXEMPLO, ensure_ascii=False, indent=2))
        return 0
    hoje = datetime.date.today()
    if "--hoje" in argv:
        hoje = ler_data(argv[argv.index("--hoje") + 1])
    arquivos = [a for a in argv[1:] if a.endswith(".json")]
    if not arquivos:
        print(__doc__)
        return 2
    with open(arquivos[0], encoding="utf-8") as fh:
        v = json.load(fh)
    r, erros, avisos = calcular(v, hoje)
    if "--ficha" in argv and r:
        print(ficha(v, r, erros))
    else:
        print(relatorio(v, r, erros, avisos))
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
