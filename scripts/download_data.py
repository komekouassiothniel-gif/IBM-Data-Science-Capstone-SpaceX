"""Download original historical sources with TLS verification and provenance."""
from pathlib import Path
import re,json,hashlib,urllib.request
ROOT=Path(__file__).resolve().parents[1]
(ROOT/'data/raw').mkdir(parents=True,exist_ok=True)
(ROOT/'data/processed').mkdir(parents=True,exist_ok=True)
manifest_path=ROOT/'reports/source_manifest.json'
urls={entry['url'] for entry in json.loads(manifest_path.read_text()) if entry.get('status')=='OK'} if manifest_path.exists() else set()
for p in (ROOT/'notebooks').glob('*.ipynb'):
 for c in json.loads(p.read_text())['cells']:
  s=''.join(c['source'])
  urls.update(re.findall(r'https://[^\s\'"<>]+\.(?:csv|json)',s))
urls.add('https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBM-DS0321EN-SkillsNetwork/datasets/spacex_launch_dash.csv')
urls.add('https://en.wikipedia.org/w/index.php?title=List_of_Falcon_9_and_Falcon_Heavy_launches&oldid=1027686922')
manifest=[]
for url in sorted(urls):
 name=url.split('/')[-1] if 'oldid=' not in url else 'wikipedia_1027686922.html'
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (educational capstone)'})
  with urllib.request.urlopen(req,timeout=60) as response: data=response.read()
  (ROOT/'data/raw'/name).write_bytes(data)
  manifest.append(dict(url=url,file=name,bytes=len(data),sha256=hashlib.sha256(data).hexdigest(),status='OK'))
  print(name,len(data),flush=True)
 except Exception as e:
  manifest.append(dict(url=url,file=name,status='ERROR',error=str(e))); print(name,str(e),flush=True)
(ROOT/'reports/source_manifest.json').write_text(json.dumps(manifest,indent=2))
