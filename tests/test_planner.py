"""Browser checks using Python Playwright + local Chromium; no network required."""
from pathlib import Path
from playwright.sync_api import sync_playwright
import tempfile, json, sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from install import patch, ANCHOR, LINK, install

root=Path(__file__).resolve().parents[1]
url='http://localhost:8765/v3-study-planner/index.html'
fixture=b'<body>'+ANCHOR+b'<script>original lesson bytes</script></body>'
assert patch(fixture).replace(LINK,b'')==fixture
try: patch(fixture+ANCHOR)
except ValueError: pass
else: raise AssertionError('Duplicate anchor accepted')
with tempfile.TemporaryDirectory() as d:
    p=Path(d); (p/'index.html').write_bytes(fixture)
    try: install(p)
    except ValueError: pass
    else: raise AssertionError('Wrong base accepted')
    assert (p/'index.html').read_bytes()==fixture and not (p/'v3-study-planner').exists()
print('PASS: reversible anchor patch, duplicate anchor rejection, wrong-base rejection')
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; external=[]
    page.on('pageerror',lambda error:errors.append(str(error)))
    def serve(route):
        prefix='http://localhost:8765/v3-study-planner/'
        name=route.request.url.removeprefix(prefix)
        if route.request.url.startswith(prefix) and name in {'index.html','style.css','app.js'}:
            route.fulfill(path=str(root/'v3-study-planner'/name))
        else:
            external.append(route.request.url); route.abort()
    page.route('**/*',serve)
    page.on('dialog',lambda dialog:dialog.accept())
    html=(root/'v3-study-planner/index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+ (root/'v3-study-planner/style.css').read_text()+'</style>').replace('<script src="app.js" defer></script>','')
    page.set_content(html)
    page.evaluate("Object.defineProperty(window,'localStorage',{configurable:true,value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=v}}})")
    page.add_script_tag(content=(root/'v3-study-planner/app.js').read_text())
    assert page.locator('#progress').evaluate('(e)=>e.value')==0
    for design in ['survey','experiment','qualitative','engineering']:
        page.locator('#design').select_option(design); page.locator('#example').click()
        assert page.locator('#progress').evaluate('(e)=>e.value')==8
        assert page.locator('.stage.done').count()==4
        assert page.locator('#gate').inner_text().startswith('0 of 5')
    print('PASS: four fictional designs, visual stage map, progress and cleared self-checks')
    for key in ['permission','consent','privacy','risk','integrity']: page.locator('#'+key).check()
    assert 'NOT approval' in page.locator('#gate').inner_text()
    page.locator('#question').fill('<img src=x onerror=alert(1)> test')
    assert page.evaluate("JSON.parse(localStorage.getItem('research-academy-v3-study-planner-v1')).fields.question")=='<img src=x onerror=alert(1)> test'
    assert page.locator('img').count()==0
    print('PASS: ethics warning, storage writes (mock) and text-only handling')
    with tempfile.TemporaryDirectory() as d:
        d=Path(d)
        with page.expect_download() as info: page.locator('#json').click()
        info.value.save_as(d/'backup.json'); backup=json.loads((d/'backup.json').read_text()); assert backup['checks']['integrity'] is True
        with page.expect_download() as info: page.locator('#md').click()
        info.value.save_as(d/'plan.md'); assert 'no ethics approval' in (d/'plan.md').read_text()
        page.locator('#clear').click(); assert page.locator('#progress').evaluate('(e)=>e.value')==0
        page.locator('#import').set_input_files(str(d/'backup.json')); page.wait_for_function("document.querySelector('#importStatus').textContent==='Backup restored.'")
        assert page.locator('#progress').evaluate('(e)=>e.value')==8
        (d/'bad.json').write_text('{"version":1}')
        page.locator('#import').set_input_files(str(d/'bad.json')); page.wait_for_function("document.querySelector('#importStatus').textContent.startsWith('Import failed:')")
        assert page.locator('#progress').evaluate('(e)=>e.value')==8
    print('PASS: JSON and Markdown export, reset, restore, invalid import preserves work')
    for width in [390,768,1280]:
        page.set_viewport_size({'width':width,'height':844})
        assert page.evaluate('document.documentElement.scrollWidth <= innerWidth')
    assert not external and not errors,(external,errors)
    print('PASS: responsive widths 390/768/1280, no external requests or page errors (assets injected into about:blank; storage mocked)')
    browser.close()
