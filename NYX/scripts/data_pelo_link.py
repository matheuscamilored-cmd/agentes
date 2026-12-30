"""Data de publicação de um vídeo pelo endereço, sem abrir nada (NYX v1.12, seção 10.1). Sem rede, só Python 3.

Uso:  python3 NYX/scripts/data_pelo_link.py < links.txt        (um link por linha)
      python3 NYX/scripts/data_pelo_link.py LINK [LINK ...]
      python3 NYX/scripts/data_pelo_link.py --testar

TikTok: o número do /video/N guarda a hora nos bits de cima (N >> 32 = segundos).
Instagram: o código do /reel/ ou /p/ vira um número; (n >> 23) + 1314220021721 = milissegundos.
Não é recurso oficial das redes: data absurda sai como "sem data". O YouTube não põe data no endereço.
"""
import datetime as dt
import re
import sys

LETRAS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789-_'
UTC = dt.timezone.utc
INSTA_ZERO = 1314220021721


def data(link):
    """Data em UTC, ou None quando o endereço não traz data."""
    m = re.search(r'tiktok\.com/.*/(?:video|photo)/(\d{15,20})(?!\d)', link)
    if m:
        s = int(m.group(1)) >> 32
    else:
        m = re.search(r'instagram\.com/(?:[\w.]+/)?(?:reels?|p)/([\w-]{11})(?![\w-])', link)
        if not m:
            return None
        n = 0
        for c in m.group(1):
            if c not in LETRAS:
                return None
            n = n * 64 + LETRAS.index(c)
        s = ((n >> 23) + INSTA_ZERO) / 1000
    d = dt.datetime.fromtimestamp(s, UTC)
    return d if dt.datetime(2010, 10, 1, tzinfo=UTC) < d < dt.datetime.now(UTC) + dt.timedelta(days=1) else None


def linha(link, agora):
    d = data(link)
    return f'{(agora - d).days:5d} dias  {d:%d/%m/%Y %H:%M} UTC  {link}' if d else f'     sem data                      {link}'


def testar():
    falhas = 0

    def ok(cond, nome):
        nonlocal falhas
        falhas += not cond
        print(('ok    ' if cond else 'FALHA ') + nome)

    alvo = dt.datetime(2026, 12, 22, 15, 30, tzinfo=UTC)
    tk = (int(alvo.timestamp()) << 32) + 12345
    ok(data(f'https://www.tiktok.com/@conta/video/{tk}?lang=pt') == alvo, 'TikTok ida e volta')
    n, cod = (int(alvo.timestamp() * 1000) - INSTA_ZERO << 23) + 77, ''
    while n:
        n, r = divmod(n, 64)
        cod = LETRAS[r] + cod
    ok(len(cod) == 11, 'código do Instagram tem 11 letras')
    for forma in ('reel/{}/', 'p/{}/?img_index=1', 'conta.x/reel/{}'):
        d = data('https://www.instagram.com/' + forma.format(cod))
        ok(d is not None and abs((d - alvo).total_seconds()) < 1, 'Instagram ' + forma)
    ok(data('https://www.youtube.com/shorts/abcdefghijk') is None, 'YouTube fica sem data')
    ok(data('https://www.tiktok.com/@conta') is None, 'perfil fica sem data')
    ok(data('https://www.tiktok.com/@conta/video/999999999999999999') is None or
       data('https://www.tiktok.com/@conta/video/999999999999999999').year >= 2010, 'número estranho não quebra')
    ok('sem data' in linha('texto qualquer', dt.datetime.now(UTC)), 'texto solto não quebra')
    print(f'{falhas} falha(s)')
    return 1 if falhas else 0


if __name__ == '__main__':
    if sys.argv[1:] == ['--testar']:
        sys.exit(testar())
    agora = dt.datetime.now(UTC)
    for l in (sys.argv[1:] or sys.stdin):
        if l.strip():
            print(linha(l.strip(), agora))
