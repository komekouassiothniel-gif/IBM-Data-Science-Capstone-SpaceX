"""Small bounded OSM extracts; data © OpenStreetMap contributors (ODbL)."""
from pathlib import Path
import urllib.request,json,hashlib
r=Path(__file__).resolve().parents[1]
sources={'osm_local.xml':'https://api.openstreetmap.org/api/0.6/map?bbox=-80.61,28.53,-80.55,28.59','osm_city.xml':'https://api.openstreetmap.org/api/0.6/map?bbox=-80.82,28.60,-80.80,28.62'}
manifest=[]
for name,url in sources.items():
 data=urllib.request.urlopen(url,timeout=60).read();(r/'data/raw'/name).write_bytes(data)
 manifest.append({'file':name,'url':url,'sha256':hashlib.sha256(data).hexdigest()})
(r/'reports/geography_source.json').write_text(json.dumps({'sources':manifest,'credit':'© OpenStreetMap contributors, ODbL; https://www.openstreetmap.org/copyright','scope':'Bounded local road/rail/coast extract and separate Titusville area; not exhaustive nearest-city search.'},indent=2))
