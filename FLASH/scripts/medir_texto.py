"""Régua do FLASH: mede um texto em português, sem IA (FLASH v1.0, seção 15).

Conta o que se calcula, para ninguém "achar" que ficou simples: palavras, frases, palavras por frase,
frases longas, linhas que passam do limite de caracteres, sílabas por palavra (aproximado), índice de
Flesch adaptado ao português (Martins et al., 1996), palavras difíceis com a troca simples, palavras vagas
e frases inteiras em MAIÚSCULAS.

Uso, com Python 3 e sem instalar nada:
  python3 medir_texto.py peca.txt                    mede um texto
  python3 medir_texto.py peca.txt --linha 40         limite de caracteres por linha (padrão 40)
  python3 medir_texto.py antes.txt depois.txt        compara antes e depois
  echo "texto" | python3 medir_texto.py -            lê da entrada

Cada linha não vazia conta como uma frase quando não termina em ponto: numa peça (folder, tela, slide),
a linha é a unidade que o olho lê. O respiro "/" de roteiro falado não divide a frase (DÉDALO 9.1).
Sílabas e Flesch são aproximados (erro esperado de alguns pontos): servem para comparar antes e depois
do mesmo texto, não para dar nota absoluta. Flesch só aparece com 100 palavras ou mais.
"""
import re, sys, unicodedata

VOGAIS = 'aeiouáéíóúâêôãõàüy'
ACENTUADAS = 'áéíóúâêô'
SEMIVOGAIS = 'iu'

# Troca simples (palavra difícil -> palavra do dia a dia). Lista curta de propósito: só o que aparece muito.
TROCAS = {
    'utilizar': 'usar', 'utilize': 'use', 'utilizando': 'usando', 'utilização': 'uso',
    'adquirir': 'comprar', 'adquira': 'compre', 'aquisição': 'compra',
    'efetuar': 'fazer', 'efetue': 'faça', 'realizar': 'fazer', 'realize': 'faça',
    'solicitar': 'pedir', 'solicite': 'peça', 'solicitação': 'pedido',
    'visualizar': 'ver', 'visualize': 'veja', 'selecionar': 'escolher', 'selecione': 'escolha',
    'finalizar': 'terminar', 'finalize': 'termine', 'iniciar': 'começar', 'inicie': 'comece',
    'auxiliar': 'ajudar', 'auxilia': 'ajuda', 'disponibilizar': 'dar', 'disponibiliza': 'dá',
    'posteriormente': 'depois', 'anteriormente': 'antes', 'aproximadamente': 'cerca de',
    'mediante': 'com', 'residência': 'casa', 'estabelecimento': 'loja', 'funcionalidade': 'função',
    'funcionalidades': 'funções', 'informamos': '(corte: diga direto)', 'gostaríamos': '(corte: diga direto)',
    'objetivo': 'meta', 'possibilita': 'deixa', 'possibilitar': 'deixar', 'necessário': 'preciso',
    'necessita': 'precisa', 'verificar': 'ver', 'verifique': 'veja', 'encaminhar': 'mandar', 'encaminhe': 'mande',
    'requisitos': 'o que precisa', 'eventualmente': 'às vezes', 'devidamente': '(corte)',
}
# Palavras vagas: dizem que é bom sem dizer o quê. Troque por um fato que dá para ver.
VAGAS = ['proporciona', 'proporcionar', 'significativamente', 'custo-benefício', 'soluções', 'solução completa',
         'inovador', 'inovadora', 'inovação', 'otimizar', 'otimiza', 'alavancar', 'diferenciado', 'diferenciada',
         'excelência', 'experiência única', 'versátil', 'robusto', 'sinergia', 'potencializar', 'potencializa',
         'tecnologia de ponta', 'alta qualidade', 'qualidade superior', 'incrível', 'revolucionário',
         'revolucionária', 'exclusivo', 'exclusiva', 'perfeito', 'perfeita', 'ideal para você']

def silabas(palavra):
    w = palavra.lower()
    w = re.sub(r'q[uü](?=[eiéí])', 'q', w); w = re.sub(r'g[uü](?=[eiéí])', 'g', w)
    w = re.sub(r'([qg])u(?=[aoáó])', r'\1', w)
    n, ant = 0, ''
    for c in w:
        if c in VOGAIS:
            ditongo = ant and ant in VOGAIS and (
                (c in SEMIVOGAIS and ant not in SEMIVOGAIS + 'íú') or   # pai, céu, boi, mau
                (ant in 'ãõ' and c in 'oe') or (ant == 'u' and c == 'i') or (ant == 'i' and c == 'u'))
            if not ditongo:
                n += 1
        ant = c
    return max(n, 1)

def frases(texto):
    t = texto.replace(' / ', ' ')
    out = []
    for linha in t.split('\n'):
        linha = linha.strip(' \t-•*#>|')
        if not linha:
            continue
        for f in re.split(r'(?<=[.!?…])\s+', linha):
            if re.search(r'\w', f):
                out.append(f.strip())
    return out

def palavras(texto):
    return re.findall(r"[0-9A-Za-zÀ-ÿ]+(?:[-'][A-Za-zÀ-ÿ]+)*", texto)

def medir(texto, limite_linha=40):
    fs = frases(texto)
    ps = palavras(texto)
    sil = [silabas(p) for p in ps if not p.isdigit()]
    linhas = [l.rstrip() for l in texto.split('\n') if l.strip()]
    longas = [l for l in linhas if len(l.strip()) > limite_linha]
    por_frase = [(len(palavras(f)), f) for f in fs]
    baixo = texto.lower()
    trocas = sorted({p.lower() for p in ps if p.lower() in TROCAS})
    vagas = [v for v in VAGAS if re.search(r'(?<![\wÀ-ÿ])' + re.escape(v) + r'(?![\wÀ-ÿ])', baixo)]
    gritos = [l for l in linhas if len(palavras(l)) >= 4 and l.upper() == l and re.search('[A-ZÀ-Ý]', l)]
    r = {
        'palavras': len(ps), 'frases': len(fs), 'linhas': len(linhas),
        'palavras_por_frase': round(len(ps) / len(fs), 1) if fs else 0,
        'maior_frase': max((n for n, _ in por_frase), default=0),
        'frases_acima_15': [f for n, f in por_frase if n > 15],
        'frases_acima_12': sum(1 for n, _ in por_frase if n > 12),
        'linhas_acima_limite': longas, 'limite_linha': limite_linha,
        'silabas_por_palavra': round(sum(sil) / len(sil), 2) if sil else 0,
        'palavras_longas_pct': round(100 * sum(1 for s in sil if s >= 4) / len(sil)) if sil else 0,
        'trocas': trocas, 'vagas': vagas, 'maiusculas': gritos,
    }
    if len(ps) >= 100 and fs and sil:
        r['flesch'] = round(248.835 - 1.015 * (len(ps) / len(fs)) - 84.6 * (sum(sil) / len(sil)), 1)
    else:
        r['flesch'] = None
    return r

def ler(arg):
    return sys.stdin.read() if arg == '-' else open(arg, encoding='utf-8').read()

def mostrar(nome, r):
    print(f'== {nome}')
    print(f"palavras {r['palavras']} · frases {r['frases']} · linhas {r['linhas']} · "
          f"palavras por frase {r['palavras_por_frase']} · maior frase {r['maior_frase']}")
    print(f"frases acima de 12 palavras: {r['frases_acima_12']} · acima de 15: {len(r['frases_acima_15'])}")
    for f in r['frases_acima_15']:
        print('   > ' + (f if len(f) < 140 else f[:137] + '...'))
    print(f"linhas acima de {r['limite_linha']} caracteres: {len(r['linhas_acima_limite'])}")
    print(f"sílabas por palavra {r['silabas_por_palavra']} (aprox.) · palavras de 4+ sílabas {r['palavras_longas_pct']}%")
    print('Flesch (português, aprox.): ' + (str(r['flesch']) if r['flesch'] is not None else 'não se aplica (menos de 100 palavras)'))
    if r['trocas']:
        print('troca simples: ' + ', '.join(f'{p} -> {TROCAS[p]}' for p in r['trocas']))
    if r['vagas']:
        print('palavras vagas (troque por um fato): ' + ', '.join(r['vagas']))
    if r['maiusculas']:
        print(f"linhas inteiras em MAIÚSCULAS (4+ palavras): {len(r['maiusculas'])}")

def main(args):
    limite = 40
    if '--linha' in args:
        i = args.index('--linha'); limite = int(args[i + 1]); args = args[:i] + args[i + 2:]
    if len(args) == 1:
        mostrar(args[0], medir(ler(args[0]), limite)); return 0
    if len(args) == 2:
        a, d = medir(ler(args[0]), limite), medir(ler(args[1]), limite)
        mostrar('ANTES ' + args[0], a); mostrar('DEPOIS ' + args[1], d)
        corte = round(100 * (1 - d['palavras'] / a['palavras'])) if a['palavras'] else 0
        print(f"== resumo: {a['palavras']} -> {d['palavras']} palavras ({corte}% a menos); "
              f"maior frase {a['maior_frase']} -> {d['maior_frase']}; "
              f"linhas longas {len(a['linhas_acima_limite'])} -> {len(d['linhas_acima_limite'])}")
        return 0
    print(__doc__); return 2

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
