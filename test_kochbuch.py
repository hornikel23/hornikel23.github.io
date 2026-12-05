"""Run every code block of the cookbook against the course datasets.

Usage (venv with pandas scipy plotly scikit-learn ucimlrepo liac-arff openml):
    python -I test_kochbuch.py <Klausur-Kochbuch.md>
Run from a folder that holds euroweight.dat.txt and data/ricci.arff (download URLs in the cookbook).
"""
import re, sys, io, contextlib, traceback
import plotly.graph_objects as go
go.Figure.show = lambda self, *a, **k: None
md = open(sys.argv[1], encoding='utf-8').read()
# split into recipe sections
parts = re.split(r'^### ((?:R|K)\d+)[^\n]*$', md, flags=re.M)
sections = {parts[i]: parts[i+1] for i in range(1, len(parts), 2)}
ns = {}
def run(code, label):
    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            exec(code, ns)
        print(f'OK   {label}'); print('     ' + out.getvalue().strip().replace('\n', '\n     ')[:900])
    except Exception:
        print(f'FAIL {label}'); traceback.print_exc(limit=1)
def blocks(r): return re.findall(r'```python\n(.*?)```', sections[r], re.S)
import pandas as pd
cars = None
for r in ['R0','R1','R2','R3','R4','R5','R6','R7','R8']:
    for i, b in enumerate(blocks(r)):
        if r == 'R2' and "data['size']" in b:
            ns['data']['size'] = ['small','medium','large','medium'] * 99 + ['small','large'][:398-396]
        run(b, f'{r}.{i}')
cars_df = ns['data']
# R9 adult
from ucimlrepo import fetch_ucirepo
ns['data'] = fetch_ucirepo(id=2).data.features
for i, b in enumerate(blocks('R9')): run(b, f'R9.{i}')
# R10 coins
ns['data'] = pd.read_csv('euroweight.dat.txt', sep='\t', header=None, index_col=0, names=['Weight','Batch'])
for i, b in enumerate(blocks('R10')): run(b, f'R10.{i}')
# R11 ricci
import arff
with open('data/ricci.arff') as f: d = arff.load(f)
ns['data'] = pd.DataFrame(d['data'], columns=[a[0] for a in d['attributes']])
for i, b in enumerate(blocks('R11')): run(b, f'R11.{i}')
# run ttest again after minority block
run(blocks('R11')[0].split('# 1) F-Test')[1].join(['# 1) F-Test','']) if False else
    "a_=a;b_=b\n" + "\n".join(blocks('R11')[0].split('\n')[4:]), 'R11 minority test')
# R12 student performance
import openml
ds = openml.datasets.get_dataset(43098)
ns['data'], *_ = ds.get_data(dataset_format='dataframe', target=None)
for i, b in enumerate(blocks('R12')): run(b, f'R12.{i}')
# R13 cars
ns['data'] = cars_df
for i, b in enumerate(blocks('R13')): run(b, f'R13.{i}')
# K cards on cars
from ucimlrepo import fetch_ucirepo as f2
c2 = f2(id=9); ns['data'] = c2.data.features.join(c2.data.ids)
for k in sorted(x for x in sections if x.startswith('K')):
    for i, b in enumerate(re.findall(r'```python\n(.*?)```', sections[k], re.S)): run(b, f'{k}.{i}')
