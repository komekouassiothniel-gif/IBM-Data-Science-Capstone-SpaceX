from pathlib import Path
import nbformat,json,time,sys
from nbclient import NotebookClient
R=Path(__file__).resolve().parents[1]
report={}
pth=R/'reports/execution.json'
if pth.exists(): report=json.loads(pth.read_text())
for p in sorted((R/'notebooks').glob('*.ipynb')):
 if len(sys.argv)>1 and not any(p.name.startswith(x) for x in sys.argv[1:]):continue
 n=nbformat.read(p,as_version=4);start=time.time()
 try:
  NotebookClient(n,timeout=1200,kernel_name='python3',resources={'metadata':{'path':str(R/'notebooks')}}).execute()
  report[p.name]={'status':'PASS','seconds':time.time()-start,'code_cells':sum(c.cell_type=='code' for c in n.cells)}
 except Exception as e:
  report[p.name]={'status':'FAIL','seconds':time.time()-start,'error':str(e)}
 nbformat.write(n,p);pth.write_text(json.dumps(report,indent=2));print(p.name,report[p.name]['status'],report[p.name].get('error','')[-1800:],flush=True)
