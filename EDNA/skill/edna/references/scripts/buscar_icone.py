#!/usr/bin/env python3
"""Busca antes de desenhar (EDNA, seção 10.9, v1.17): procura a metáfora nas coleções
abertas do Iconify (o mesmo índice do icones.js.org, ~480 coleções) e diz a licença de cada uma.

Uso:
  python3 EDNA/scripts/buscar_icone.py "copo de agua" water glass [--licencas MIT,Apache-2.0,ISC]
         [--grade 24] [--limite 40] [--baixar pasta] [--local pasta_com_iconify_json]

- Sem --local, usa a API pública https://api.iconify.design (no PC do Matheus funciona;
  neste ambiente da nuvem o endereço é barrado e o script cai no --local, se houver).
- --local aponta para pacotes @iconify-json/<coleção> baixados pelo npm (cada um tem
  icons.json e info.json com a licença): `npm pack @iconify-json/tabler` e descompacte.
- Licença: MIT, Apache-2.0, ISC e OFL entram sem crédito na tela (o crédito vai no
  arquivo de licenças do projeto); CC-BY-4.0 pede crédito visível; o resto fica de fora
  e aparece só com --licencas todas.
- Nunca use ícone de banco em logo ou ícone de marca (seção 10.9, regra 1).
"""
import json
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

LIVRES = {'MIT', 'Apache-2.0', 'ISC', 'OFL-1.1', 'CC0-1.0', 'Unlicense', 'MPL-2.0', 'CC-BY-4.0', 'CC-BY-3.0', 'CC-BY-SA-4.0'}
PEDE_CREDITO = {'CC-BY-4.0', 'CC-BY-3.0', 'CC-BY-SA-4.0'}
API = 'https://api.iconify.design'
PARADA = {'de', 'da', 'do', 'das', 'dos', 'e', 'com', 'para', 'a', 'o', 'um', 'uma', 'no', 'na'}
TRADUCAO = {  # metáforas comuns do Matheus em português -> palavra do índice (em inglês)
    'agua': 'water', 'copo': 'glass', 'casa': 'home', 'carrinho': 'cart', 'sacola': 'bag', 'loja': 'store',
    'coracao': 'heart', 'estrela': 'star', 'usuario': 'user', 'pessoa': 'user', 'configuracao': 'settings',
    'engrenagem': 'settings', 'busca': 'search', 'lupa': 'search', 'sino': 'bell', 'calendario': 'calendar',
    'relogio': 'clock', 'telefone': 'phone', 'mensagem': 'message', 'conversa': 'chat', 'foto': 'camera',
    'camera': 'camera', 'prato': 'plate', 'comida': 'food', 'treino': 'dumbbell', 'haltere': 'dumbbell',
    'corrida': 'run', 'livro': 'book', 'cerebro': 'brain', 'folha': 'leaf', 'vela': 'candle', 'presente': 'gift',
    'caminhao': 'truck', 'entrega': 'truck', 'dinheiro': 'money', 'pagamento': 'credit-card', 'cartao': 'card',
    'mapa': 'map', 'local': 'map-pin', 'trofeu': 'trophy', 'medalha': 'medal', 'sono': 'moon', 'lua': 'moon',
    'sol': 'sun', 'impressora': 'printer', 'cubo': 'cube', 'brinquedo': 'toy', 'grupo': 'users', 'amigos': 'users',
}


def sem_acento(s):
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if unicodedata.category(c) != 'Mn')


def termos(palavras):
    out = []
    for p in palavras:
        for w in sem_acento(p).split():
            if w not in PARADA:
                out.append(TRADUCAO.get(w, w))
    return list(dict.fromkeys(out))


def online(q, limite):
    url = f'{API}/search?' + urllib.parse.urlencode({'query': q, 'limit': max(32, limite)})
    with urllib.request.urlopen(url, timeout=15) as r:
        j = json.load(r)
    cols = {p: {'nome': c.get('name', p), 'lic': (c.get('license') or {}).get('spdx', '?'),
                'grade': c.get('height', '?')} for p, c in (j.get('collections') or {}).items()}
    return [(i.split(':')[0], i.split(':')[1]) for i in j.get('icons', [])], cols


def local(pasta, ts):
    achados, cols = [], {}
    for info in Path(pasta).rglob('info.json'):
        d = info.parent
        try:
            inf = json.loads(info.read_text(encoding='utf-8'))
            ic = json.loads((d / 'icons.json').read_text(encoding='utf-8'))
        except (OSError, json.JSONDecodeError):
            continue
        p = ic.get('prefix', d.name)
        cols[p] = {'nome': inf.get('name', p), 'lic': (inf.get('license') or {}).get('spdx', '?'),
                   'grade': inf.get('height', ic.get('height', '?'))}
        for nome in list(ic.get('icons', {})) + list(ic.get('aliases', {})):
            if all(t in nome for t in ts):
                achados.append((p, nome))
    return achados, cols


def main(a):
    if not a:
        print(__doc__); return 2
    lic, grade, limite, baixar, pasta_local, pal = None, None, 40, None, None, []
    i = 0
    while i < len(a):
        if a[i] == '--licencas': lic = a[i + 1]; i += 2
        elif a[i] == '--grade': grade = a[i + 1]; i += 2
        elif a[i] == '--limite': limite = int(a[i + 1]); i += 2
        elif a[i] == '--baixar': baixar = Path(a[i + 1]); i += 2
        elif a[i] == '--local': pasta_local = a[i + 1]; i += 2
        else: pal.append(a[i]); i += 1
    ts = termos(pal)
    aceitas = LIVRES if lic is None else (None if lic == 'todas' else set(lic.split(',')))
    try:
        if pasta_local:
            raise OSError('local')
        achados, cols = online(' '.join(ts), limite)
        fonte = 'API do Iconify'
    except OSError as e:
        if not pasta_local:
            print(f'API do Iconify fora do alcance ({e}); use --local com os pacotes @iconify-json baixados.')
            return 1
        achados, cols = local(pasta_local, ts)
        fonte = f'pacotes locais em {pasta_local}'
    linhas = []
    for p, n in achados:
        c = cols.get(p, {'nome': p, 'lic': '?', 'grade': '?'})
        if aceitas is not None and c['lic'] not in aceitas:
            continue
        if grade and str(c['grade']) != str(grade):
            continue
        linhas.append((p, n, c))
    linhas.sort(key=lambda x: (x[2]['lic'] in PEDE_CREDITO, x[0], x[1]))
    print(f'Busca "{" ".join(ts)}" em {fonte}: {len(linhas)} achados com licença aceita.')
    for p, n, c in linhas[:limite]:
        cred = ' (pede crédito visível)' if c['lic'] in PEDE_CREDITO else ''
        print(f'  {p}:{n}  · {c["nome"]} · {c["lic"]}{cred} · grade {c["grade"]}  · https://icones.js.org/collection/{p}?icon={n}')
    if baixar and linhas:
        baixar.mkdir(parents=True, exist_ok=True)
        for p, n, c in linhas[:limite]:
            try:
                with urllib.request.urlopen(f'{API}/{p}/{n}.svg', timeout=15) as r:
                    (baixar / f'{p}--{n}.svg').write_bytes(r.read())
            except OSError as e:
                print(f'  não baixou {p}:{n} ({e})')
        (baixar / 'LICENCAS.txt').write_text(''.join(f'{p}:{n} · {c["nome"]} · {c["lic"]}\n' for p, n, c in linhas[:limite]), encoding='utf-8')
        print(f'Baixados em {baixar} com LICENCAS.txt (o crédito vai junto para o projeto).')
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
