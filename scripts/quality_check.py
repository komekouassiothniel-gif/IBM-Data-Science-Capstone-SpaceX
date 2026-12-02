from pathlib import Path
import json,hashlib,re,nbformat
R=Path(__file__).resolve().parents[1];checks=[]
for p in sorted((R/'notebooks').glob('*.ipynb')):
 n=nbformat.read(p,as_version=4);nbformat.validate(n)
 codes=[c for c in n.cells if c.cell_type=='code' and c.source.strip() and not all(x.strip().startswith('#') or not x.strip() for x in c.source.splitlines())]
 assert all(c.execution_count is not None for c in codes),p
 assert not any(o.output_type=='error' for c in codes for o in c.outputs),p
 checks.append({'notebook':p.name,'executed_cells':len(codes),'errors':0,'status':'PASS'})
assert len(checks)==7
assert len(list((R/'outputs/sql').glob('query_*.csv')))==10
for p in (R/'outputs').rglob('*.png'): assert p.read_bytes().startswith(b'\x89PNG\r\n\x1a\n')
for p in (R/'outputs/maps').glob('*.html'):assert 'L.map(' in p.read_text()
patterns=[r'gh[pousr]_[A-Za-z0-9]{30,}',r'github_pat_[A-Za-z0-9_]{30,}',r'AKIA[0-9A-Z]{16}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']
scanned=[]
for directory in ['notebooks','scripts','dashboard','reports','outputs']:
 for p in (R/directory).rglob('*'):
  if p.is_file() and p.suffix in ['.py','.md','.json','.html','.ipynb','.sql','.txt']:
   text=p.read_text()
   assert not any(re.search(pattern,text) for pattern in patterns),f'Potential secret: {p}'
   scanned.append(str(p.relative_to(R)))
report={'notebooks':checks,'charts':len(list((R/'outputs/charts').glob('*.png'))),'maps':len(list((R/'outputs/maps').glob('*.html'))),'dashboard_screenshots':len(list((R/'outputs/screenshots').glob('dashboard_*.png'))),'map_screenshots':len(list((R/'outputs/screenshots').glob('map_*.png'))),'sql_queries':10,'secret_pattern_scan':'PASS','scanned_files':len(scanned),'note':'Pattern scan is not a formal guarantee. Publication excludes raw/processed datasets, virtualenv, caches and unrelated files.'}
(R/'reports/quality_checks.json').write_text(json.dumps(report,indent=2));print(json.dumps(report,indent=2))
