from pathlib import Path
import json
from playwright.sync_api import sync_playwright
R=Path(__file__).resolve().parents[1]
with sync_playwright() as p:
 b=p.chromium.launch(headless=True);page=b.new_page(viewport={'width':1440,'height':1100})
 page.goto('http://127.0.0.1:8050');page.wait_for_selector('.js-plotly-plot .main-svg')
 page.locator('#site-dropdown').click()
 print(page.locator('body').inner_text()[:1800],flush=True)
 print(page.get_by_role('option').count(),flush=True)
 page.get_by_role('option',name='KSC LC-39A',exact=True).click()
 page.wait_for_function("document.querySelector('#success-pie-chart .js-plotly-plot').layout.title.text.includes('KSC LC-39A')")
 page.screenshot(path=str(R/'outputs/screenshots/dashboard_best_site.png'),full_page=True)
 page.locator('#site-dropdown').click();page.get_by_role('option',name='CCAFS LC-40',exact=True).click()
 page.wait_for_function("document.querySelector('#success-pie-chart .js-plotly-plot').layout.title.text.includes('CCAFS LC-40')")
 page.screenshot(path=str(R/'outputs/screenshots/dashboard_individual_site.png'),full_page=True)
 page.locator('#site-dropdown').click();page.get_by_role('option',name='All Sites',exact=True).click()
 page.wait_for_function("document.querySelector('#success-pie-chart .js-plotly-plot').layout.title.text.includes('Successful')")
 print('sliders',page.get_by_role('slider').count(),flush=True)
 handle=page.get_by_role('slider').first
 handle.focus();handle.press('ArrowRight');handle.press('ArrowRight')
 page.wait_for_function("Array.from(document.querySelector('#success-payload-scatter-chart .js-plotly-plot').data).every(t=>Array.from(t.x).every(x=>x>=2000))")
 page.locator('#success-payload-scatter-chart').screenshot(path=str(R/'outputs/screenshots/dashboard_payload_scatter.png'))
 (R/'outputs/metrics/browser_tests.json').write_text(json.dumps({'dropdown':'PASS','slider':'PASS','screenshots':4},indent=2))
 for f in sorted((R/'outputs/maps').glob('*.html')):
  page.goto(f.as_uri());page.wait_for_selector('.leaflet-container');page.wait_for_function("typeof L !== 'undefined'")
  page.wait_for_function("document.querySelectorAll('.leaflet-tile-loaded').length > 0",timeout=60000)
  page.wait_for_function("Array.from(document.querySelectorAll('.leaflet-tile')).every(i=>i.complete)",timeout=60000)
  assert page.locator('.leaflet-marker-icon, .awesome-marker').count()>0
  page.screenshot(path=str(R/'outputs/screenshots'/f'map_{f.stem}.png'))
 b.close()
