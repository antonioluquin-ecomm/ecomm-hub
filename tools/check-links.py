"""Verifica que las URLs de las tarjetas de index.html respondan.

Uso (desde la raíz del repo):
  python tools/check-links.py

Lee los href de las tarjetas (<a class="card" ...>) y pide cada URL.
Sale con código 1 si alguna no devuelve 2xx (los redireccionamientos se siguen).
Solo biblioteca estándar. Es una herramienta local: no se publica ni la usa la app.
"""
import re
import sys
import urllib.error
import urllib.request
from pathlib import Path

HTML = Path(__file__).resolve().parent.parent / 'index.html'
CARD = re.compile(r'<a class="card"[^>]*?data-name="([^"]*)"[^>]*?href="([^"]*)"')


def check(url):
    req = urllib.request.Request(url, headers={'User-Agent': 'ecomm-hub-link-check'})
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            return resp.status, resp.geturl()
    except urllib.error.HTTPError as e:
        return e.code, url
    except Exception as e:  # red caída, DNS, certificado, timeout
        return None, f'{type(e).__name__}: {e}'


def main():
    cards = CARD.findall(HTML.read_text(encoding='utf-8'))
    if not cards:
        print('ERROR  no se encontraron tarjetas en index.html')
        return 1
    bad = 0
    for name, url in cards:
        status, final = check(url)
        ok = status is not None and 200 <= status < 300
        bad += not ok
        nota = '' if final == url or not ok else f'  (redirige a {final})'
        print(f"{'OK    ' if ok else 'FALLA '} {status or '---'}  {name}  {url}{nota if ok else '  ' + str(final)}")
    print(f'\n{len(cards) - bad} de {len(cards)} responden.')
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
