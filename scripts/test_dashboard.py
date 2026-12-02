from pathlib import Path
import sys,json
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1];sys.path.insert(0,str(R/'dashboard'))
from spacex_dash_app import app,df,get_pie_chart,get_scatter_chart
checks=[]
client=app.server.test_client()
assert client.get('/').status_code==200
for site in ['ALL',*df['Launch Site'].unique()]:
 fig=get_pie_chart(site)
 expected=int(df['class'].sum()) if site=='ALL' else len(df[df['Launch Site']==site])
 assert sum(fig.data[0].values)==expected
 for bounds in [[0,10000],[2000,5000],[0,0]]:
  fig=get_scatter_chart(site,bounds)
  expected=df[df['Payload Mass (kg)'].between(*bounds)]
  if site!='ALL':expected=expected[expected['Launch Site']==site]
  assert sum(len(t.x) for t in fig.data)==len(expected)
  payload={'output':'success-payload-scatter-chart.figure','outputs':{'id':'success-payload-scatter-chart','property':'figure'},'inputs':[{'id':'site-dropdown','property':'value','value':site},{'id':'payload-slider','property':'value','value':bounds}],'changedPropIds':['payload-slider.value'],'state':[]}
  assert client.post('/_dash-update-component',json=payload).status_code==200
 checks.append({'site':site,'callback_ranges_tested':3,'status':'PASS'})
best=df.groupby('Launch Site')['class'].sum().idxmax()
with sync_playwright() as p:
 browser=p.chromium.launch(headless=True)
 page=browser.new_page(viewport={'width':1440,'height':1100})
 page.goto('http://127.0.0.1:8050');page.wait_for_selector('.js-plotly-plot .main-svg')
 page.screenshot(path=str(R/'outputs/screenshots/dashboard_all_sites.png'),full_page=True)
 print(page.locator('#site-dropdown').inner_text(),flush=True)
 browser.close()
(R/'outputs/metrics/dashboard_tests.json').write_text(json.dumps({'checks':checks,'best_site':best,'site_summary':df.groupby('Launch Site')['class'].agg(['count','sum','mean']).reset_index().to_dict('records')},indent=2))
print('Callback checks PASS; best site',best)
