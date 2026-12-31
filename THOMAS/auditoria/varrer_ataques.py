#!/usr/bin/env python3
"""Varredura rápida do catálogo ATAQUES-E-DEFESAS.md. Só lê; não usa rede nem escreve nada.

Uso: python3 varrer_ataques.py <pasta do projeto>     lista as suspeitas
     python3 varrer_ataques.py --teste                confere as próprias regras

Cada linha é suspeita, não achado. Lista vazia não prova que está seguro.
"""
import json
import os
import re
import sys

PULAR = {"node_modules", ".git", ".next", "dist", "build", "vendor", "coverage", "testes", "tests",
         "__tests__", "test"}
CODIGO = (".js", ".jsx", ".ts", ".tsx", ".mjs", ".cjs", ".html")
SQL = (".sql",)

# (item do catálogo, extensões, expressão, o que perguntar)
REGRAS = [
    ("1 SQL", CODIGO, r"\.unsafe\(", "o texto do comando é fixo ou vem de fora?"),
    ("1 SQL", CODIGO, r"\.(?:or|filter)\([^)\n]{0,80}\$\{", "quem controla esse valor? vírgula e parênteses mudam o filtro"),
    ("1 SQL", CODIGO, r"\b(?:query|execute)\(\s*(?:`[^`\n]*\$\{|['\"][^'\"\n]*['\"]\s*\+)", "valor colado no comando: usar parâmetro"),
    ("1 SQL", SQL, r"(?i)\bexecute\s+(?!format\b|function\b|procedure\b|on\b)(?:[a-z_]\w*\s*(?:;|using\b|into\b|\|\|)|'[^']*'\s*\|\|)", "EXECUTE sem format(): de onde vem o texto?"),
    ("2 Dono", CODIGO, r"\b(?:body|req\.body|req\.query|query)\??\.(?:usuario|usuario_id|user_?id|userId|remetente|login|papel|role|is_?admin)\b", "identidade tem de vir da sessão, não do pedido"),
    ("3 XSS", CODIGO, r"\.textContent\s*=[^;\n]{1,80};\s*return\s+\w+\.innerHTML", "não troca aspas: inseguro dentro de atributo"),
    ("3 XSS", CODIGO, r"\bon[a-z]+=\\?\"[^\"\n]*(?:\$\{|'\s*\+)", "dado dentro de onclick: usar data- e addEventListener"),
    ("3 XSS", CODIGO, r"dangerouslySetInnerHTML", "o HTML vem de alguém de fora?"),
    ("3 XSS", CODIGO + (".json",), r"script-src[^;\n]*'unsafe-inline'", "esta CSP não segura XSS"),
    ("4 Supabase", SQL, r"(?i)\b(?:using|with check)\s*\(\s*true\s*\)", "política aberta: é mesmo público?"),
    ("4 Supabase", SQL, r"(?i)\bgrant\s+(?:all|insert|update|delete)[^;]*\bto\b[^;]*\banon\b", "visitante sem login grava?"),
    ("4 Supabase", SQL, r"(?i)user_metadata", "o próprio usuário muda esse campo; não serve para permissão"),
    ("5 Next", CODIGO, r"hostname:\s*['\"]\*", "curinga em remotePatterns: usar o host exato"),
    ("7 SSRF", CODIGO, r"redirect:\s*['\"]follow['\"]", "o endereço vem de fora? conferir cada salto"),
    ("7 SSRF", CODIGO, r"\bfetch\(\s*(?:req\.|body\.|params\.|input\.)", "servidor buscando endereço do pedido"),
    ("8 Segredo", CODIGO, r"process\.env\.(?!NEXT_PUBLIC_)\w*(?:SECRET|SEGREDO|KEY|TOKEN|CHAVE)\w*\s*(?:\|\||\?\?)\s*['\"]", "sem a variável, libera ou recusa?"),
    ("8 CORS", CODIGO, r"Access-Control-Allow-Origin['\"]?\s*[,:][^\n]{0,80}['\"]\*['\"]", "qualquer site chama esta rota?"),
    ("12 Arquivo", CODIGO, r"\bgetPublicUrl\(", "é dado de cliente? então bucket privado e link curto"),
    ("12 Arquivo", CODIGO, r"\b(?:inflateRaw|inflate|gunzip|unzip|brotliDecompress)(?:Sync)?\((?![^;\n]*maxOutputLength)", "abre comprimido sem teto do que sai: bomba de descompressão"),
    ("12 Arquivo", CODIGO, r"(?:from\s+|require\(|import\()['\"](?:exceljs|xlsx|adm-zip|jszip|unzipper|yauzl|decompress|tar)['\"]", "tem limite do tamanho aberto? conferir a versão e o aviso de segurança dela"),
    ("13 IA", CODIGO, r"(?<![.$\w])(?:eval|new Function)\(", "o que executa aqui vem de fora?"),
]
REGRAS = [(i, e, re.compile(r), p) for i, e, r, p in REGRAS]


def olhar(texto, ext):
    """Devolve [(linha, item, pergunta, trecho)]."""
    saida = []
    for item, exts, regra, pergunta in REGRAS:
        if ext not in exts:
            continue
        for m in regra.finditer(texto):
            n = texto.count("\n", 0, m.start()) + 1
            saida.append((n, item, pergunta, " ".join(m.group(0).split())[:90]))
    return saida


def tabelas_sem_rls(sqls):
    """Tabelas do public criadas nos SQL sem 'enable row level security' escrito com o nome delas."""
    tudo = "\n".join(sqls)
    nome = r"(?:\"?public\"?\.)?\"?(\w+)\"?"
    criadas = set(re.findall(r"(?i)create\s+table\s+(?:if\s+not\s+exists\s+)?" + nome + r"\s*\(", tudo))
    ligadas = set(re.findall(r"(?i)alter\s+table\s+(?:if\s+exists\s+)?(?:only\s+)?" + nome
                             + r"\s+enable\s+row\s+level\s+security", tudo))
    return sorted(criadas - ligadas)


def varrer(raiz):
    achados, sqls = [], []
    for pasta, subs, nomes in os.walk(raiz):
        subs[:] = [s for s in subs if s not in PULAR]
        for nome in sorted(nomes):
            ext = os.path.splitext(nome)[1].lower()
            if ext not in CODIGO + SQL + (".json",) or nome == "package-lock.json" or ".min." in nome:
                continue
            caminho = os.path.join(pasta, nome)
            if os.path.islink(caminho) or os.path.getsize(caminho) > 3_000_000:
                continue
            with open(caminho, encoding="utf-8", errors="replace") as f:
                texto = f.read()
            if ext == ".sql":
                sqls.append(texto)
            achados += [(item, os.path.relpath(caminho, raiz), n, p, t) for n, item, p, t in olhar(texto, ext)]
    return achados, tabelas_sem_rls(sqls)


def principal(raiz):
    achados, abertas = varrer(raiz)
    grupos = {}
    for item, arq, n, pergunta, trecho in achados:
        grupos.setdefault((item, pergunta), []).append(f"{arq}:{n}  {trecho}")
    for (item, pergunta), linhas in sorted(grupos.items(), key=lambda g: int(g[0][0].split()[0])):
        print(f"\n[{item}] {pergunta} ({len(linhas)})")
        print("\n".join("  " + x for x in linhas[:15]))
        if len(linhas) > 15:
            print(f"  ... e mais {len(linhas) - 15}")
    if abertas:
        print(f"\n[4 Supabase] tabela criada sem RLS escrita com o nome dela ({len(abertas)}); pode estar num laço ou em outro schema")
        print("  " + ", ".join(abertas))
    pacote = os.path.join(raiz, "package.json")
    if os.path.isfile(pacote):
        with open(pacote, encoding="utf-8") as f:
            deps = json.load(f).get("dependencies", {})
        if "next" in deps:
            print(f"\n[5 Next] next {deps['next']}: conferir na página oficial se falta correção de segurança")
        npmrc = os.path.join(raiz, ".npmrc")
        texto = open(npmrc, encoding="utf-8").read() if os.path.isfile(npmrc) else ""
        if deps and "min-release-age" not in texto:
            print("\n[6 npm] sem min-release-age no .npmrc: versão recém-publicada entra na hora")
    print(f"\n{len(achados)} suspeita(s) para ler. Suspeita não é achado, e lista vazia não prova que está seguro.")


def teste():
    ruim = [
        (".ts", "sql.unsafe(q)", "1 SQL"), (".js", "db.from('m').or(`a.eq.${u},b.eq.${u}`)", "1 SQL"),
        (".js", "db.query(`select * from t where id=${id}`)", "1 SQL"), (".js", "db.query('select ' + id)", "1 SQL"),
        (".sql", "execute 'drop table ' || nome;", "1 SQL"), (".sql", "execute comando;", "1 SQL"),
        (".js", "const u = req.body.usuario;", "2 Dono"),
        (".js", "d.textContent = s; return d.innerHTML", "3 XSS"), (".js", "`<b onclick=\"x('${n}')\">`", "3 XSS"),
        (".json", "script-src 'self' 'unsafe-inline'", "3 XSS"), (".sql", "for select using (true)", "4 Supabase"),
        (".sql", "grant insert on t to anon;", "4 Supabase"), (".ts", "hostname: '*.exemplo.com'", "5 Next"),
        (".js", "fetch(body.url)", "7 SSRF"), (".js", "process.env.AUTH_SECRET || ''", "8 Segredo"),
        (".js", "setHeader('Access-Control-Allow-Origin', o || '*')", "8 CORS"),
        (".js", "const t = inflateRawSync(dados);", "12 Arquivo"), (".ts", "import ExcelJS from 'exceljs'", "12 Arquivo"),
    ]
    bom = [
        (".ts", "sql`select * from t where id = ${id}`"), (".js", "db.from('m').eq('a', u)"),
        (".js", "db.query('select * from t where id = $1', [id])"),
        (".sql", "execute format('alter table %I enable row level security', t);"),
        (".sql", "for each row execute function f();"), (".sql", "execute 'create extension x';"), (".sql", "grant execute on function f() to authenticated;"),
        (".js", "const u = sessao.usuario;"), (".js", "`<b data-id=\"${esc(n)}\">`"),
        (".sql", "using (dono = auth.uid())"), (".ts", "hostname: 'abc.supabase.co'"),
        (".js", "if (!process.env.AUTH_SECRET) throw new Error('falta')"),
        (".js", "inflateRawSync(dados, { maxOutputLength: teto })"), (".js", "import { inflateRawSync } from 'node:zlib'"),
    ]
    erros = [f"não pegou: {t}" for e, t, i in ruim if i not in [a[1] for a in olhar(t, e)]]
    erros += [f"alarme falso: {t}" for e, t in bom if olhar(t, e)]
    if tabelas_sem_rls(["create table public.a (id int); create table b (id int);",
                        "alter table a enable row level security;"]) != ["b"]:
        erros.append("tabelas_sem_rls")
    print("\n".join(erros) or f"{len(ruim) + len(bom) + 1} de {len(ruim) + len(bom) + 1} regras conferidas")
    return 1 if erros else 0


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    if sys.argv[1] == "--teste":
        sys.exit(teste())
    if not os.path.isdir(sys.argv[1]):
        sys.exit("Pasta não encontrada: " + sys.argv[1])
    principal(sys.argv[1])
