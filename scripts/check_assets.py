import re
import os

with open('ar/index.html', encoding='utf-8') as f:
    text = f.read()

refs = re.findall(r'(?:src|href)="([^"]+)"', text)
for r in refs:
    if not r.startswith(('http', 'tel:', 'mailto:', '#')):
        p = os.path.normpath(os.path.join('ar', r))
        if not os.path.exists(p):
            print('MISSING:', r, '->', p)
