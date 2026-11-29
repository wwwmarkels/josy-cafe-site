"""Rebuild index.html from template.html, embedding the photos in images/ as base64.
Usage (from repo root): python3 build.py"""
import base64, pathlib
root = pathlib.Path(__file__).resolve().parent
t = (root / 'template.html').read_text(encoding='utf-8')
for i in range(1, 13):
    b = base64.b64encode((root / 'images' / f'imagem_{i:02d}.jpg').read_bytes()).decode()
    t = t.replace('{{IMG%02d}}' % i, 'data:image/jpeg;base64,' + b)
assert '{{IMG' not in t
(root / 'index.html').write_text(t, encoding='utf-8')
print('index.html rebuilt')
