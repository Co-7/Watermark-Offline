#!/usr/bin/env python3
"""Assemble index.html : intègre pdf-lib et PDF.js dans src/app.html (aucun CDN à l'exécution).

Les bibliothèques sont téléchargées une seule fois depuis le registre npm (npm pack) dans vendor/.
Usage : python3 scripts/build.py
"""
import pathlib, re, subprocess, tarfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
VENDOR = ROOT / 'vendor'
PKGS = {'pdf-lib': '1.17.1', 'pdfjs-dist': '3.11.174'}


def fetch(name, version):
    dest = VENDOR / f'{name}-{version}'
    if not dest.exists():
        VENDOR.mkdir(exist_ok=True)
        tgz = subprocess.check_output(['npm', 'pack', f'{name}@{version}', '--silent'], cwd=VENDOR, text=True).strip().splitlines()[-1]
        with tarfile.open(VENDOR / tgz) as t:
            t.extractall(dest, filter='data')
        (VENDOR / tgz).unlink()
    return dest / 'package'


def lib(path):
    s = re.sub(r'//# sourceMappingURL=\S+', '', path.read_text(encoding='utf-8'))
    low = s.lower()
    assert '</script' not in low and '<!--' not in low and '<script' not in low, path
    return s


pdflib = fetch('pdf-lib', PKGS['pdf-lib'])
pdfjs = fetch('pdfjs-dist', PKGS['pdfjs-dist'])
html = (ROOT / 'src' / 'app.html').read_text(encoding='utf-8')
parts = {
    '/*@@PDFLIB@@*/': f"/*! pdf-lib {PKGS['pdf-lib']} — MIT License — https://github.com/Hopding/pdf-lib */\n" + lib(pdflib / 'dist' / 'pdf-lib.min.js'),
    '/*@@PDFJS@@*/': lib(pdfjs / 'build' / 'pdf.min.js'),
    '/*@@PDFJS_WORKER@@*/': lib(pdfjs / 'build' / 'pdf.worker.min.js'),
}
for marker, code in parts.items():
    assert html.count(marker) == 1, marker
    html = html.replace(marker, code)
out = ROOT / 'index.html'
out.write_text(html, encoding='utf-8')
print(f'{out.name} : {out.stat().st_size // 1024} Kio')
