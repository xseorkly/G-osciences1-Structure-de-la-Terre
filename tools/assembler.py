#!/usr/bin/env python3
"""Assemble index.html à partir de src/ (à lancer après chaque modification) : python3 tools/assembler.py"""
import glob, os
R = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
lire = lambda p: open(p, encoding='utf-8').read()
page = ''.join(lire(f) for f in sorted(glob.glob(os.path.join(R, 'src', '0*.html'))))
data = '\n'.join(lire(os.path.join(R, 'src', f'data_{x}.js')) for x in ('A', 'A2', 'B', 'R'))
assert page.count('__DATA__') == 1
open(os.path.join(R, 'index.html'), 'w', encoding='utf-8').write(page.replace('__DATA__', data))
print('index.html assemblé')
