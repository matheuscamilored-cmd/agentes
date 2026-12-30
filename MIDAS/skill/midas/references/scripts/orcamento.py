#!/usr/bin/env python3
"""MIDAS · orcamento: a conta do preço e o papel da venda (orçamento, pedido, solicitação de compra e carta de
pagamento) no layout do Hygge ERP, em uma página A4. Só a biblioteca do Python; não usa a internet; grava só o --saida.

  conta margem   preço pela margem sobre a venda (base ÷ (1 − m)) ao lado do acréscimo (base × (1 + m)), para nunca trocar
  conta lida     dado o custo e o preço, diz a margem e o acréscimo que estão ali
  conta seguida  acréscimos e descontos em sequência (+15 −10 dá +3,5, não +5)
  conta caixa    arredonda a quantidade para caixas fechadas
  conta dividir  confere se as partes somam o total (carta de pagamento em dois emitentes)
  cnpj           confere só os dígitos do CNPJ (existir e estar ativo é na consulta pública)
  montar         JSON -> HTML do documento; com --pdf, gera o PDF no Chromium local e reduz até caber em uma A4
  conferir       procura no nome e no texto do arquivo o que o cliente não pode ver (margem, custo, fornecedor...)
  --testar       confere o script

O JSON com dado real de cliente, CNPJ, custo ou chave Pix nunca vai para o repositório: "montar" recusa saída dentro de
uma pasta com .git. O exemplo inventado está em MIDAS/modelos/exemplo_orcamento.json.

uso:
  python3 -I orcamento.py conta margem 1000 23
  python3 -I orcamento.py conta lida 1000 1298,70
  python3 -I orcamento.py conta seguida 1000 +15 -10
  python3 -I orcamento.py conta caixa 200 60
  python3 -I orcamento.py conta dividir 1500 900,50 599,50
  python3 -I orcamento.py cnpj 11.222.333/0001-81
  python3 -I orcamento.py montar dados.json --saida Orcamento_2026-0001_Natal.html [--pdf]
  python3 -I orcamento.py conferir Orcamento_2026-0001_Natal.pdf [--proibido "Fornecedor X"]
"""
import datetime, glob, html, json, os, re, shutil, subprocess, sys, tempfile, unicodedata
from decimal import Decimal as D, InvalidOperation, ROUND_CEILING, ROUND_HALF_UP

AQUI = os.path.dirname(os.path.abspath(__file__))
MODELOS = os.path.join(os.path.dirname(AQUI), "modelos")
TIPOS = {
    "orcamento": ("Orçamento", "Dados do cliente", "Cliente", "Vendedor responsável", "Itens do orçamento"),
    "pedido": ("Pedido", "Dados do cliente", "Cliente", "Vendedor responsável", "Itens do pedido"),
    "solicitacao": ("Solicitação de compra", "Dados do fornecedor", "Fornecedor", "Solicitante", "Itens da solicitação"),
    "carta": ("Carta de pagamento", "Destinatário", "Cliente", "Responsável", ""),
}
# palavras que denunciam a conta interna; o nome do fornecedor entra por --proibido ou pelo campo "proibidos" do JSON
INTERNAS = ["margem", "markup", "custo", "lucro", "fornecedor", "preço de tabela", "tabela base", "nota cheia", "comissão"]
CHAVES = {"tipo", "numero", "status", "data", "validade", "emitente", "cliente", "vendedor", "itens", "desconto", "credito",
          "frete", "pagamento", "observacoes", "assinatura", "proibidos", "valor", "ja_pago", "pix", "instrucoes"}
CHAVES_ITEM = {"codigo", "nome", "quantidade", "unitario", "total"}
MESES = "janeiro fevereiro março abril maio junho julho agosto setembro outubro novembro dezembro".split()


class Erro(Exception):
    pass


# ---------- números ----------
def num(v):
    """'1.234,56', '1234.56', 1234.56 ou 'R$ 10' -> Decimal. Formato ambíguo ('1.234') é recusado, não adivinhado."""
    if isinstance(v, bool) or v is None:
        raise Erro(f"número inválido: {v!r}")
    s = re.sub(r"[R$\s%\u00a0]", "", str(v))
    if "," in s:
        if not re.fullmatch(r"[+-]?(\d{1,3}(\.\d{3})+|\d+),\d+", s):
            raise Erro(f"número inválido: {v!r}")
        s = s.replace(".", "").replace(",", ".")
    elif isinstance(v, str) and re.fullmatch(r"[+-]?\d{1,3}(\.\d{3})+", s):
        raise Erro(f"{v!r} é ambíguo: escreva {s.replace('.', '')} ou {s},00")
    try:
        d = D(s)
    except InvalidOperation:
        raise Erro(f"número inválido: {v!r}")
    if not d.is_finite():
        raise Erro(f"número inválido: {v!r}")
    return d


def cent(d):
    return d.quantize(D("0.01"), ROUND_HALF_UP)


def br(d, casas=2):
    s = f"{d.quantize(D(1).scaleb(-casas), ROUND_HALF_UP):,.{casas}f}"
    return s.replace(",", "_").replace(".", ",").replace("_", ".")


def reais(d):
    return ("-" if d < 0 else "") + "R$ " + br(abs(cent(d)))


def qtd(d):
    return br(d, 0) if d == d.to_integral_value() else br(d, 2).rstrip("0")


def preco_margem(base, m):
    if not 0 <= m < 100:
        raise Erro("margem sobre a venda vai de 0 a menos de 100")
    return base / (1 - m / 100)


def lida(custo, preco):
    if custo <= 0 or preco <= 0:
        raise Erro("custo e preço precisam ser maiores que zero")
    return (preco - custo) / preco * 100, (preco - custo) / custo * 100


def caixas(q, por):
    if q <= 0 or por <= 0:
        raise Erro("quantidade e caixa precisam ser maiores que zero")
    n = (q / por).to_integral_value(ROUND_CEILING)
    return n, n * por


# ---------- CNPJ ----------
def cnpj_ok(txt):
    """Confere os dígitos, no formato numérico e no alfanumérico (Receita, desde 07/2026: valor = código ASCII − 48)."""
    s = re.sub(r"[.\-/\s]", "", txt).upper()
    if not re.fullmatch(r"[0-9A-Z]{12}\d{2}", s) or len(set(s)) == 1:
        return False
    for n in (12, 13):
        pesos = ([5, 4, 3, 2] if n == 12 else [6, 5, 4, 3, 2]) + [9, 8, 7, 6, 5, 4, 3, 2]
        r = sum((ord(c) - 48) * p for c, p in zip(s[:n], pesos)) % 11
        if int(s[n]) != (0 if r < 2 else 11 - r):
            return False
    return True


# ---------- Pix estático (BR Code) ----------
def crc16(s):
    c = 0xFFFF
    for b in s.encode("utf-8"):
        c ^= b << 8
        for _ in range(8):
            c = ((c << 1) ^ 0x1021 if c & 0x8000 else c << 1) & 0xFFFF
    return f"{c:04X}"


def ascii_(s, n):
    s = unicodedata.normalize("NFD", s).encode("ascii", "ignore").decode()
    return re.sub(r"[^A-Za-z0-9 .-]", "", s).strip()[:n].strip()


def pix_codigo(chave, nome, cidade, valor, txid="***"):
    t = lambda i, v: f"{i}{len(v):02d}{v}"
    chave = str(chave).strip()
    if re.fullmatch(r"\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}|\d{3}\.\d{3}\.\d{3}-\d{2}", chave):
        chave = re.sub(r"\D", "", chave)  # CPF e CNPJ vão só com os números
    if not chave or len(chave) > 77:
        raise Erro("chave Pix vazia ou longa demais")
    if txid != "***" and not re.fullmatch(r"[A-Za-z0-9]{1,25}", txid):
        raise Erro("identificador do Pix: só letras e números, até 25")
    nome, cidade = ascii_(nome, 25), ascii_(cidade, 15)
    if not nome or not cidade:
        raise Erro("Pix precisa do nome e da cidade de quem recebe")
    if valor <= 0:
        raise Erro("valor do Pix precisa ser maior que zero")
    s = (t("00", "01") + t("26", t("00", "br.gov.bcb.pix") + t("01", chave)) + t("52", "0000") + t("53", "986")
         + t("54", f"{cent(valor):.2f}") + t("58", "BR") + t("59", nome) + t("60", cidade) + t("62", t("05", txid)) + "6304")
    return s + crc16(s)


# ---------- QR Code (modo byte, correção M, versões 1 a 13) ----------
ECC = [10, 16, 26, 18, 24, 16, 18, 22, 22, 26, 30, 22, 22]
BLOCOS = [1, 1, 1, 2, 2, 4, 4, 4, 5, 5, 5, 8, 9]


def _mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = (a << 1) ^ (0x11D if a & 0x80 else 0)
        b >>= 1
    return r


def _rs(dados, n):
    g, raiz = [0] * (n - 1) + [1], 1
    for _ in range(n):
        for j in range(n):
            g[j] = _mul(g[j], raiz) ^ (g[j + 1] if j + 1 < n else 0)
        raiz = _mul(raiz, 2)
    r = [0] * n
    for b in dados:
        f = b ^ r.pop(0)
        r.append(0)
        r = [x ^ _mul(c, f) for x, c in zip(r, g)]
    return r


def _brutos(v):
    r = (16 * v + 128) * v + 64
    if v >= 2:
        a = v // 7 + 2
        r -= (25 * a - 10) * a - 55
        if v >= 7:
            r -= 36
    return r // 8


def _penalidade(m):
    n, p = len(m), 0
    for linhas in (m, [list(c) for c in zip(*m)]):
        for l in linhas:
            s = "".join("1" if x else "0" for x in l)
            p += sum(len(g.group()) - 2 for g in re.finditer(r"0{5,}|1{5,}", s))
            p += 40 * len(re.findall(r"(?=00001011101|10111010000)", s))
    p += 3 * sum(m[y][x] == m[y][x + 1] == m[y + 1][x] == m[y + 1][x + 1] for y in range(n - 1) for x in range(n - 1))
    pretos = sum(map(sum, m))
    return p + 10 * int(abs(pretos * 20 - n * n * 10) / (n * n))


def qr(texto):
    dados = texto.encode("utf-8")
    for v in range(1, 14):
        cap = _brutos(v) - ECC[v - 1] * BLOCOS[v - 1]
        cont = 8 if v < 10 else 16
        if 4 + cont + 8 * len(dados) <= cap * 8:
            break
    else:
        raise Erro("texto longo demais para o QR Code")
    bits = "0100" + format(len(dados), f"0{cont}b") + "".join(f"{b:08b}" for b in dados)
    bits += "0" * min(4, cap * 8 - len(bits))
    bits += "0" * (-len(bits) % 8)
    cw = [int(bits[i:i + 8], 2) for i in range(0, len(bits), 8)]
    cw += [0xEC if i % 2 == 0 else 0x11 for i in range(cap - len(cw))]
    nb, ne, bruto = BLOCOS[v - 1], ECC[v - 1], _brutos(v)
    curto, ncurtos = bruto // nb - ne, nb - bruto % nb
    blocos, k = [], 0
    for i in range(nb):
        t = curto + (i >= ncurtos)
        blocos.append(cw[k:k + t])
        k += t
    eccs = [_rs(b, ne) for b in blocos]
    final = [b[i] for i in range(curto + 1) for b in blocos if i < len(b)] + [e[i] for i in range(ne) for e in eccs]
    n = 17 + 4 * v
    m, fixo = [[False] * n for _ in range(n)], [[False] * n for _ in range(n)]

    def poe(x, y, c):
        m[y][x], fixo[y][x] = bool(c), True

    for i in range(n):
        poe(6, i, i % 2 == 0)
        poe(i, 6, i % 2 == 0)
    for cx, cy in ((3, 3), (n - 4, 3), (3, n - 4)):
        for dy in range(-4, 5):
            for dx in range(-4, 5):
                if 0 <= cx + dx < n and 0 <= cy + dy < n:
                    poe(cx + dx, cy + dy, max(abs(dx), abs(dy)) not in (2, 4))
    if v >= 2:
        na = v // 7 + 2
        passo = (v * 4 + na * 2 + 1) // (na * 2 - 2) * 2
        pos = [6] + sorted(n - 7 - i * passo for i in range(na - 1))
        for i, cx in enumerate(pos):
            for j, cy in enumerate(pos):
                if (i, j) not in ((0, 0), (0, na - 1), (na - 1, 0)):
                    for dy in range(-2, 3):
                        for dx in range(-2, 3):
                            poe(cx + dx, cy + dy, max(abs(dx), abs(dy)) != 1)
    if v >= 7:
        r = v
        for _ in range(12):
            r = (r << 1) ^ ((r >> 11) * 0x1F25)
        b = v << 12 | r
        for i in range(18):
            poe(n - 11 + i % 3, i // 3, b >> i & 1)
            poe(i // 3, n - 11 + i % 3, b >> i & 1)

    def formato(mask):
        r = mask  # nível M = 00
        for _ in range(10):
            r = (r << 1) ^ ((r >> 9) * 0x537)
        b = (mask << 10 | r) ^ 0x5412
        g = lambda i: b >> i & 1
        for i in range(6):
            poe(8, i, g(i))
        poe(8, 7, g(6)); poe(8, 8, g(7)); poe(7, 8, g(8))
        for i in range(9, 15):
            poe(14 - i, 8, g(i))
        for i in range(8):
            poe(n - 1 - i, 8, g(i))
        for i in range(8, 15):
            poe(8, n - 15 + i, g(i))
        poe(8, n - 8, 1)

    formato(0)
    fluxo, i = "".join(f"{b:08b}" for b in final), 0
    for dir_ in range(n - 1, 0, -2):
        if dir_ <= 6:
            dir_ -= 1
        for vert in range(n):
            for x in (dir_, dir_ - 1):
                y = n - 1 - vert if (dir_ + 1) & 2 == 0 else vert
                if not fixo[y][x] and i < len(fluxo):
                    m[y][x] = fluxo[i] == "1"
                    i += 1
    regras = [lambda x, y: (x + y) % 2, lambda x, y: y % 2, lambda x, y: x % 3, lambda x, y: (x + y) % 3,
              lambda x, y: (x // 3 + y // 2) % 2, lambda x, y: x * y % 2 + x * y % 3,
              lambda x, y: (x * y % 2 + x * y % 3) % 2, lambda x, y: ((x + y) % 2 + x * y % 3) % 2]
    base, melhor = m, None
    for k, regra in enumerate(regras):
        m = [[base[y][x] ^ (not fixo[y][x] and regra(x, y) == 0) for x in range(n)] for y in range(n)]
        formato(k)
        p = _penalidade(m)
        if melhor is None or p < melhor[0]:
            melhor = (p, m)
    return melhor[1]


def qr_svg(texto):
    m = qr(texto)
    n = len(m) + 8
    d = "".join(f"M{x + 4},{y + 4}h1v1h-1z" for y, l in enumerate(m) for x, c in enumerate(l) if c)
    return (f'<svg viewBox="0 0 {n} {n}" shape-rendering="crispEdges" role="img" aria-label="QR Code Pix">'
            f'<rect width="{n}" height="{n}" fill="#fff"/><path d="{d}" fill="#000"/></svg>')


# ---------- documento ----------
def data_br(s, extenso=False):
    try:
        d = datetime.date.fromisoformat(str(s))
    except ValueError:
        raise Erro(f"data inválida: {s!r} (use AAAA-MM-DD)")
    return f"{d.day} de {MESES[d.month - 1]} de {d.year}" if extenso else d.strftime("%d/%m/%Y")


def contas(o):
    """Total de cada linha, subtotal, desconto, crédito, frete e valor final. Também devolve os avisos."""
    linhas, avisos = [], []
    for i, it in enumerate(o.get("itens") or [], 1):
        if not str(it.get("nome", "")).strip():
            raise Erro(f"item {i} sem nome")
        fora = set(it) - CHAVES_ITEM
        if fora:
            raise Erro(f"item {i} com campo que não entra no documento: {', '.join(sorted(fora))}")
        if it.get("unitario") is None and it.get("total") is None:
            raise Erro(f"item {i} ({it['nome']}) sem preço: tire do documento e avise o Matheus")
        q = num(it.get("quantidade", 1))
        if q <= 0:
            raise Erro(f"item {i} com quantidade {q}")
        if it.get("total") is not None:
            tot = cent(num(it["total"]))
            un = num(it["unitario"]) if it.get("unitario") is not None else tot / q
            if cent(cent(un) * q) != tot:
                avisos.append(f"item {i}: {qtd(q)} × {reais(un)} não dá {reais(tot)} exato; vale o total e o documento mostra o total")
        else:
            un = num(it["unitario"])
            tot = cent(un * q)
        if un < 0 or tot < 0:
            raise Erro(f"item {i} com valor negativo: use desconto ou credito")
        linhas.append((it.get("codigo") or "—", it["nome"], q, un, tot))
    sub = sum((l[4] for l in linhas), D(0))
    desc = o.get("desconto") or {}
    if desc.get("percentual") is not None and desc.get("valor") is not None:
        raise Erro("desconto: use percentual ou valor, não os dois")
    vd = cent(sub * num(desc["percentual"]) / 100) if desc.get("percentual") is not None else cent(num(desc.get("valor", 0)))
    if vd and not desc.get("motivo"):
        avisos.append("desconto sem motivo: escreva por que ele existe (10.5), por exemplo \"pagamento à vista\"")
    cr = o.get("credito") or {}
    vc = cent(num(cr.get("valor", 0)))
    if vc and not cr.get("origem"):
        raise Erro("crédito abatido precisa da origem (de qual pedido veio)")
    fr = o.get("frete") or {}
    vf = D(0) if fr.get("gratis") else cent(num(fr.get("valor") or 0))
    if min(vd, vc, vf) < 0:
        raise Erro("desconto, crédito e frete não podem ser negativos")
    final = sub - vd - vc + vf
    if final < 0:
        raise Erro("o desconto e o crédito passam do total")
    return linhas, sub, vd, vc, vf, final, avisos


def _nome(texto):
    return unicodedata.normalize("NFD", texto).encode("ascii", "ignore").decode().lower()


def vazamentos(texto, proibidos=(), interno=True):
    t = _nome(re.sub(r"[_\-\s]+", " ", texto))
    alvos = (INTERNAS if interno else []) + [p for p in proibidos if p.strip()]
    return [a for a in alvos if re.search(r"(?<![a-z0-9])" + re.escape(_nome(re.sub(r"[_\-\s]+", " ", a)).strip()) + r"(?![a-z])", t)]


def documento(o, css, zoom=1.0):
    fora = set(o) - CHAVES
    if fora:
        raise Erro("campo que não entra no documento: " + ", ".join(sorted(fora)))
    tipo = o.get("tipo", "orcamento")
    if tipo not in TIPOS:
        raise Erro("tipo: " + ", ".join(TIPOS))
    rot, sec, quem, resp, tit_itens = TIPOS[tipo]
    e = lambda v: html.escape(str(v if v not in (None, "") else "—"))
    em, cl = o.get("emitente") or {}, o.get("cliente") or {}
    if not em.get("nome"):
        raise Erro("falta o emitente (qual das empresas emite)")
    if not o.get("numero"):
        raise Erro("falta o número (AAAA-NNNN, o próximo da sequência)")
    avisos = []
    for n, p in (("emitente", em), (quem.lower(), cl)):
        if p.get("cnpj") and not cnpj_ok(p["cnpj"]):
            raise Erro(f"CNPJ do {n} com dígito errado")
    if not cl.get("nome"):
        avisos.append(f"{quem.lower()} não informado: saiu \"A definir\"")
    det = " &nbsp;·&nbsp; ".join(x for x in [f"CNPJ {e(em['cnpj'])}" if em.get("cnpj") else "", e(em["telefone"]) if em.get("telefone") else ""] if x)
    P = "orcamento-pdf-"
    h = [f'<div class="{P}container"><div class="{P}accent-bar"></div><div class="{P}header"><div class="{P}empresa">'
         f'<div class="{P}empresa-nome">{e(em["nome"])}</div>'
         + (f'<div class="{P}empresa-razao">{e(em["razao"])}</div>' if em.get("razao") else "")
         + f'<div class="{P}empresa-detalhes">{det}</div>'
         + (f'<div class="{P}empresa-endereco">{e(em["endereco"])}</div>' if em.get("endereco") else "")
         + (f'<div class="{P}empresa-email">{e(em["email"])}</div>' if em.get("email") else "")
         + f'</div><div class="{P}titulo"><span class="{P}doc-label">{rot}</span><h2>Nº {e(o["numero"])}</h2>'
         + (f'<span class="orcamento-status-badge orcamento-status-{re.sub("[^a-z]", "", _nome(o["status"]))}">{e(o["status"])}</span>' if o.get("status") else "")
         + f'<div class="{P}datas"><div><span>Emissão</span><strong>{data_br(o.get("data"))}</strong></div>'
         + ("" if tipo == "carta" else f'<div><span>Validade</span><strong>{data_br(o["validade"]) if o.get("validade") else "30 dias"}</strong></div>')
         + "</div></div></div>",
         f'<div class="{P}section"><div class="{P}section-title">{sec}</div><div class="{P}cliente"><div class="grid-cliente">'
         f'<div><strong>{quem}</strong><span>{e(cl.get("nome") or "A definir")}</span></div>'
         f'<div><strong>Telefone</strong><span>{e(cl.get("telefone"))}</span></div>'
         f'<div><strong>Documento</strong><span>{e("CNPJ: " + cl["cnpj"] if cl.get("cnpj") else cl.get("documento"))}</span></div>'
         f'<div><strong>Endereço</strong><span>{e(cl.get("endereco"))}</span></div></div>'
         f'<div class="divider-vendedor"><strong>{resp}</strong><span>{e(o.get("vendedor") or em["nome"])}</span></div></div></div>']
    linha = lambda a, b, c="": f'<div class="row{c}"><span>{e(a)}</span><span>{e(b)}</span></div>'
    if tipo == "carta":
        if o.get("itens"):
            raise Erro("carta de pagamento leva só valores, sem a lista de itens")
        bruto, pago = cent(num(o.get("valor"))), cent(num(o.get("ja_pago", 0)))
        final = bruto - pago
        if pago < 0 or final <= 0:
            raise Erro("o valor já pago cobre ou passa do total: não há o que cobrar")
        px = o.get("pix") or {}
        if not px.get("chave"):
            raise Erro("carta de pagamento sem chave Pix")
        cod = pix_codigo(px["chave"], px.get("nome") or em["nome"], px.get("cidade") or "", final, px.get("txid") or "***")
        avisos.append("confirme com o Matheus que a chave está mesmo cadastrada como Pix e leia o QR Code de volta antes de mandar")
        h.append(f'<div class="{P}section"><div class="{P}section-title">Valores</div><div class="{P}totals"><div class="{P}totals-inner">'
                 + linha("Valor total", reais(bruto)) + (linha("Valor já pago", "-" + reais(pago), " is-desconto") if pago else "")
                 + linha("Valor a pagar", reais(final), " total") + "</div></div></div>")
        h.append(f'<div class="{P}section"><div class="{P}section-title">Pagamento por Pix</div><div class="orc-pix">{qr_svg(cod)}<div>'
                 + "".join(f'<div class="{P}extra-row"><span>{a}</span><strong>{e(b)}</strong></div>' for a, b in
                           [("Favorecido", px.get("nome") or em["nome"]), ("Chave Pix", px["chave"]), ("Valor", reais(final))]
                           + ([("Identificador", px["txid"])] if px.get("txid") else []))
                 + f'</div></div><p class="orc-assina-doc">Pix copia e cola:</p><div class="orc-pix-codigo">{e(cod)}</div></div>')
    else:
        linhas, sub, vd, vc, vf, final, av = contas(o)
        if not linhas:
            raise Erro("sem itens")
        avisos += av
        fr, cr, desc = o.get("frete") or {}, o.get("credito") or {}, o.get("desconto") or {}
        h.append(f'<div class="{P}section"><div class="{P}section-title">{tit_itens}</div><table class="{P}table"><thead><tr><th>Código</th>'
                 '<th>Produto / Serviço</th><th class="text-center">Qtd</th><th class="text-right">Preço unit.</th>'
                 '<th class="text-right">Desconto</th><th class="text-right">Total</th></tr></thead><tbody>'
                 + "".join(f'<tr><td>{e(c)}</td><td>{e(n)}</td><td class="text-center">{qtd(q)}</td><td class="text-right">{reais(u)}</td>'
                           f'<td class="text-right">—</td><td class="text-right"><strong>{reais(t)}</strong></td></tr>' for c, n, q, u, t in linhas)
                 + "</tbody></table></div>")
        vfrete = "Grátis" if fr.get("gratis") else reais(vf) if fr.get("valor") is not None else "A combinar"
        extra = [("Transportadora", fr.get("transportadora") or "A combinar"), ("Valor do frete", vfrete),
                 ("Prazo de entrega", fr.get("prazo") or "A combinar")] + ([("Observação", fr["obs"])] if fr.get("obs") else [])
        meios = o.get("pagamento") or ["A combinar"]
        h.append(f'<div class="{P}bottom-grid"><div class="{P}extra"><div class="{P}extra-card"><h4>Entrega e frete</h4>'
                 + "".join(f'<div class="{P}extra-row"><span>{a}</span><strong>{e(b)}</strong></div>' for a, b in extra)
                 + f'</div><div class="{P}extra-card"><h4>Forma de pagamento</h4><div class="{P}pill-list">'
                 + "".join(f'<span class="{P}pill">{e(m)}</span>' for m in meios)
                 + f'</div></div></div><div class="{P}totals"><div class="{P}totals-inner">' + linha("Subtotal", reais(sub))
                 + (linha("Desconto" + (f" ({desc['motivo']})" if desc.get("motivo") else ""), "-" + reais(vd), " is-desconto") if vd else "")
                 + (linha("Valor de crédito abatido", "-" + reais(vc), " is-desconto") if vc else "")
                 + linha("Frete", vfrete) + linha("Valor final", reais(final), " total") + "</div></div></div>")
        if vc:
            o = dict(o, observacoes=(str(o.get("observacoes") or "") + f"\nCrédito abatido: {reais(vc)}, referente a {cr['origem']}.").strip())
    obs = o.get("observacoes") or o.get("instrucoes")
    if obs:
        h.append(f'<div class="{P}section"><div class="{P}section-title">Observações</div><div class="{P}obs-box">{e(obs)}</div></div>')
    if o.get("assinatura"):
        if not em.get("cidade"):
            raise Erro("assinatura pede a cidade do emitente")
        doc = " · ".join(x for x in [em.get("razao"), "CNPJ " + em["cnpj"] if em.get("cnpj") else ""] if x)
        h.append(f'<div class="{P}section"><div class="{P}section-title">Assinatura</div><div class="orc-assina">'
                 f'<div class="orc-assina-data">{e(em["cidade"])}, {data_br(o.get("data"), True)}.</div><div class="orc-assina-bloco">'
                 '<div class="orc-assina-caixa"><span>Espaço para assinatura digital (Gov.br)</span></div>'
                 f'<div class="orc-assina-nome">{e(em.get("assina") or em["nome"])}</div><div class="orc-assina-doc">{e(doc)}</div></div></div></div>')
    h.append(f'<div class="{P}footer"><div class="footer-left"><span><strong>{e(em["nome"])}</strong></span>'
             f'<span>Documento gerado eletronicamente, não possui valor fiscal.</span></div><div>{data_br(o.get("data"))}</div></div></div>')
    corpo = "\n".join(h)
    # o cliente nunca lê a conta interna; na solicitação de compra quem lê é o fornecedor, então a palavra "fornecedor" pode
    v = vazamentos(re.sub(r"<[^>]+>", " ", html.unescape(corpo)), o.get("proibidos") or [], interno=tipo != "solicitacao")
    if v:
        raise Erro("o documento mostra o que não pode sair: " + ", ".join(v))
    titulo = f"{rot} {o['numero']}"
    return (f'<!DOCTYPE html><html lang="pt-BR"><head><meta charset="utf-8"><title>{e(titulo)}</title><style>{css}\n'
            f'.orcamento-pdf-container{{zoom:{zoom:.2f}}}</style></head><body>{corpo}</body></html>'), avisos


def no_repositorio(caminho):
    d = os.path.dirname(os.path.realpath(caminho))
    while True:
        if os.path.exists(os.path.join(d, ".git")):
            return d
        if os.path.dirname(d) == d:
            return None
        d = os.path.dirname(d)


def navegador():
    c = [os.environ.get("CHROME"), *(shutil.which(n) for n in ("chromium", "chromium-browser", "google-chrome", "chrome", "msedge"))]
    c += ["/opt/pw-browsers/chromium", *sorted(glob.glob("/opt/pw-browsers/chromium-*/chrome-linux/chrome"))]
    c += [os.path.join(os.environ.get(v, ""), p) for v in ("PROGRAMFILES", "PROGRAMFILES(X86)")
          for p in (r"Google\Chrome\Application\chrome.exe", r"Microsoft\Edge\Application\msedge.exe")]
    return next((x for x in c if x and os.path.isfile(x)), None)


def gerar_pdf(faz_html, destino):
    """Imprime do maior para o menor zoom e fica com o primeiro que coube em uma página."""
    nav = navegador()
    if not nav:
        raise Erro("não achei Chromium, Chrome ou Edge: abra o HTML e use Imprimir > Salvar como PDF")
    with tempfile.TemporaryDirectory() as t:
        h, p = os.path.join(t, "d.html"), os.path.join(t, "d.pdf")
        for z in (1.0, .94, .88, .82, .76, .70, .64, .58):
            with open(h, "w", encoding="utf-8") as f:
                f.write(faz_html(z))
            r = subprocess.run([nav, "--headless", "--no-sandbox", "--disable-gpu", "--no-pdf-header-footer", "--user-data-dir=" + os.path.join(t, "u"),
                                "--host-resolver-rules=MAP * ~NOTFOUND", "--print-to-pdf=" + p, "file://" + h], capture_output=True, timeout=120)
            if r.returncode or not os.path.exists(p):
                raise Erro("o navegador não gerou o PDF")
            with open(p, "rb") as f:
                n = len(re.findall(rb"/Type\s*/Page(?![s\w])", f.read()))
            if n == 1:
                shutil.copy(p, destino)
                return z
    raise Erro("não coube em uma A4 legível: corte texto ou divida os itens")


def montar(entrada, saida, pdf=False):
    if no_repositorio(saida):
        raise Erro("a saída está dentro de um repositório: documento de cliente não vai para o git")
    with open(entrada, encoding="utf-8") as f:
        o = json.load(f)
    with open(os.path.join(MODELOS, "documento.css"), encoding="utf-8") as f:
        css = f.read()
    v = vazamentos(os.path.basename(saida), o.get("proibidos") or [], interno=o.get("tipo") != "solicitacao")
    if v:
        raise Erro("o nome do arquivo mostra o que não pode sair: " + ", ".join(v))
    doc, avisos = documento(o, css)
    if pdf:
        destino = os.path.splitext(saida)[0] + ".pdf"
        z = gerar_pdf(lambda z: documento(o, css, z)[0], destino)
        doc = documento(o, css, z)[0]
        avisos.append(f"PDF em uma página A4 (zoom {z:.2f}): {destino}")
    with open(saida, "w", encoding="utf-8") as f:
        f.write(doc)
    return avisos


def texto_do_arquivo(arq):
    if arq.lower().endswith(".pdf"):
        if not shutil.which("pdftotext"):
            raise Erro("sem pdftotext para ler o PDF: confira o HTML que gerou o PDF")
        t = subprocess.run(["pdftotext", "-layout", arq, "-"], capture_output=True, text=True, encoding="utf-8", errors="replace")
        i = subprocess.run(["pdfinfo", arq], capture_output=True, text=True, encoding="utf-8", errors="replace") if shutil.which("pdfinfo") else None
        if t.returncode or not t.stdout.strip():
            raise Erro("não consegui ler o texto do PDF: olhe a página antes de mandar")
        return t.stdout + (i.stdout if i else "")
    with open(arq, encoding="utf-8") as f:
        s = f.read()
    return html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r"(?s)<style.*?</style>", " ", s)))


# ---------- testes ----------
def testar():
    ok = tot = 0

    def ve(nome, cond):
        nonlocal ok, tot
        tot += 1
        ok += bool(cond)
        if not cond:
            print("FALHOU:", nome)

    def recusa(nome, fn):
        try:
            fn()
            ve(nome, False)
        except Erro:
            ve(nome, True)

    ve("br", num("1.234,56") == D("1234.56") and num("R$ 10") == 10 and num(3.5) == D("3.5"))
    recusa("ambíguo", lambda: num("1.234"))
    recusa("nan", lambda: num("NaN"))
    recusa("letra", lambda: num("12a"))
    ve("reais", reais(D("1234567.895")) == "R$ 1.234.567,90" and reais(D("-2")) == "-R$ 2,00")
    ve("margem", cent(preco_margem(D(1000), D(23))) == D("1298.70"))
    recusa("margem 100", lambda: preco_margem(D(1), D(100)))
    m, a = lida(D(100), D(125))
    ve("lida", m == 20 and a == 25)
    ve("caixa", caixas(D(200), D(60)) == (4, 240) and caixas(D(180), D(60)) == (3, 180))
    ve("cnpj", cnpj_ok("11.222.333/0001-81") and not cnpj_ok("11.222.333/0001-82") and not cnpj_ok("0" * 14))
    ve("cnpj alfanumérico", cnpj_ok("12.ABC.345/01DE-35"))
    ve("crc", crc16("123456789") == "29B1")
    c = pix_codigo("11.222.333/0001-81", "João Ção", "São Paulo", D("10.5"), "PED1")
    ve("pix", "0114112223330001815204" in c and "540510.50" in c and "5908Joao Cao" in c and crc16(c[:-4]) == c[-4:])
    recusa("txid", lambda: pix_codigo("a", "b", "c", D(1), "com espaço"))
    recusa("pix zero", lambda: pix_codigo("a", "b", "c", D(0)))
    ve("rs", _rs([32, 91, 11, 120, 209, 114, 220, 77, 67, 64, 236, 17, 236, 17, 236, 17], 10) == [196, 35, 39, 119, 235, 215, 231, 226, 93, 23])
    q = qr(c)
    ve("qr", len(q) in range(21, 70, 4) and all(q[0][:7]) and not any(q[7][:8]))
    recusa("qr longo", lambda: qr("x" * 400))
    ve("vaza", vazamentos("Tabela_margem23.pdf") == ["margem"] and vazamentos("Loja-X natal", ["loja x"]) == ["loja x"])
    ve("não vaza", not vazamentos("Orçamento 2026-0001: customizado, à margens"))
    with open(os.path.join(MODELOS, "exemplo_orcamento.json"), encoding="utf-8") as f:
        ex = json.load(f)
    d, av = documento(ex, "")
    ve("exemplo", "Valor final" in d and "R$ 1.876,40" in d and "Gov.br" not in d and "Valor de crédito abatido" in d)
    ve("assinatura", "Gov.br" in documento(dict(ex, assinatura=True), "")[0])
    ve("escapa", "<script>" not in documento(dict(ex, observacoes="<script>x</script>"), "")[0])
    recusa("custo no item", lambda: documento(dict(ex, itens=[{"nome": "a", "unitario": 1, "custo": 1}]), ""))
    recusa("margem no texto", lambda: documento(dict(ex, observacoes="margem de 23%"), ""))
    recusa("fornecedor no texto", lambda: documento(dict(ex, observacoes="peça da Zeta Luz", proibidos=["Zeta Luz"]), ""))
    recusa("sem preço", lambda: documento(dict(ex, itens=[{"nome": "a"}]), ""))
    recusa("sem número", lambda: documento(dict(ex, numero=""), ""))
    recusa("desconto maior", lambda: documento(dict(ex, desconto={"valor": 99999, "motivo": "x"}), ""))
    recusa("crédito sem origem", lambda: documento(dict(ex, credito={"valor": 1}), ""))
    recusa("campo estranho", lambda: documento(dict(ex, margem=23), ""))
    ve("sem cliente", "A definir" in documento(dict(ex, cliente={}), "")[0])
    ve("total não divide", any("não dá" in x for x in contas({"itens": [{"nome": "a", "quantidade": 3, "total": 100}]})[6]))
    sc = documento(dict(ex, tipo="solicitacao"), "")[0]
    ve("solicitação", "Dados do fornecedor" in sc and "Solicitante" in sc)
    carta = {k: ex[k] for k in ("numero", "data", "emitente", "cliente")}
    carta.update(tipo="carta", valor="1.500,00", ja_pago=500, pix={"chave": "11.222.333/0001-81", "cidade": "São Paulo", "txid": "PED1"})
    k = documento(carta, "")[0]
    ve("carta", "R$ 1.000,00" in k and "54071000.00" in k and "<svg" in k)
    recusa("carta com itens", lambda: documento(dict(carta, itens=ex["itens"]), ""))
    recusa("carta quitada", lambda: documento(dict(carta, ja_pago=1500), ""))
    with tempfile.TemporaryDirectory() as t:
        os.makedirs(os.path.join(t, "r", ".git"))
        e = os.path.join(MODELOS, "exemplo_orcamento.json")
        recusa("git", lambda: montar(e, os.path.join(t, "r", "x.html")))
        recusa("nome do arquivo", lambda: montar(e, os.path.join(t, "Tabela_margem23.html")))
        s = os.path.join(t, "Orcamento_2026-0001_Natal.html")
        montar(e, s)
        ve("grava", not vazamentos(texto_do_arquivo(s)))
        if navegador():
            montar(e, s, True)
            ve("pdf", os.path.getsize(s[:-5] + ".pdf") > 1000)
        else:
            print("aviso: sem navegador, o teste do PDF ficou de fora")
    print(f"{ok} de {tot} conferências passaram")
    return 0 if ok == tot else 1


def main(a):
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--testar":
        return testar()
    if a[0] == "conta" and len(a) >= 4:
        v = [num(x) for x in a[2:]]
        if a[1] == "margem" and len(v) == 2:
            p, q = preco_margem(*v), v[0] * (1 + v[1] / 100)
            print(f"Margem de {br(v[1])}% sobre a venda (÷ {br(1 - v[1] / 100, 4)}): {reais(p)}\n"
                  f"Acréscimo de {br(v[1])}% sobre a base (× {br(1 + v[1] / 100, 4)}): {reais(q)}\nDiferença: {reais(p - q)}. Diga ao Matheus qual das duas usou.")
            return 0
        if a[1] == "lida" and len(v) == 2:
            m, x = lida(*v)
            print(f"Margem sobre a venda: {br(m)}%\nAcréscimo sobre o custo: {br(x)}%")
            return 0
        if a[1] == "seguida":
            p = v[0]
            for x in v[1:]:
                p *= 1 + x / 100
                print(f"{'+' if x >= 0 else ''}{br(x)}%: {reais(p)}")
            if v[0]:
                print(f"No total: {br((p / v[0] - 1) * 100)}%")
            return 0
        if a[1] == "caixa" and len(v) == 2:
            n, t = caixas(*v)
            print(f"{qtd(n)} caixa(s) fechada(s) de {qtd(v[1])} = {qtd(t)} unidades ({qtd(t - v[0])} a mais que o pedido)")
            return 0
        if a[1] == "dividir":
            s = sum(v[1:], D(0))
            print(f"Partes somam {reais(s)}; total {reais(v[0])}; " + ("confere" if s == v[0] else f"DIFERENÇA de {reais(s - v[0])}"))
            return 0 if s == v[0] else 1
    if a[0] == "cnpj" and len(a) == 2:
        ok = cnpj_ok(a[1])
        print("Dígitos certos. Falta a consulta pública: nome e situação ativa." if ok else "Dígito errado: peça o número de novo, não adivinhe.")
        return 0 if ok else 1
    if a[0] == "montar" and "--saida" in a[2:-1]:
        for x in montar(a[1], a[a.index("--saida") + 1], "--pdf" in a):
            print("-", x)
        print("Feito.")
        return 0
    if a[0] == "conferir" and len(a) >= 2:
        proib = [a[i + 1] for i, x in enumerate(a[:-1]) if x == "--proibido"]
        v = vazamentos(os.path.basename(a[1]) + "\n" + texto_do_arquivo(a[1]), proib)
        print("Não pode ir para o cliente. Achei: " + ", ".join(v) if v else "Nada interno no nome, no texto nem no título do arquivo."
              + ("" if proib else " Nome de fornecedor não foi conferido: passe com --proibido."))
        return 1 if v else 0
    print("Uso errado. Veja --help.")
    return 2


if __name__ == "__main__":
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    try:
        sys.exit(main(sys.argv[1:]))
    except (Erro, OSError, json.JSONDecodeError, subprocess.TimeoutExpired) as x:
        print("ERRO:", x)
        sys.exit(1)
