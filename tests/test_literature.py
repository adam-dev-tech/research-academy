from pathlib import Path
import json,tempfile,sys
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from install import ANCHOR, LINK, git_blob_sha
from install_workspaces import HUB, patched
fixture=b'<html>'+ANCHOR+b'<script>original lessons</script></html>'
assert patched(fixture,git_blob_sha(fixture)).replace(HUB,b'')==fixture
assert patched(fixture.replace(ANCHOR,ANCHOR+LINK),git_blob_sha(fixture)).replace(HUB,b'')==fixture
try: patched(fixture)
except ValueError: pass
else: raise AssertionError('Wrong base accepted')
print('PASS: original and previous-patch fixture preserve original bytes; unknown base rejected')
with sync_playwright() as p:
    browser=p.chromium.launch(executable_path='/usr/bin/chromium',args=['--no-sandbox'])
    page=browser.new_page(viewport={'width':1280,'height':900},accept_downloads=True)
    errors=[]; requests=[]
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    page.on('dialog',lambda d:d.accept())
    module=root/'v3-literature-studio'
    html=(module/'index.html').read_text().replace('<link rel="stylesheet" href="style.css">','<style>'+(module/'style.css').read_text()+'</style>').replace('<script src="app.js" defer></script>','')
    page.set_content(html)
    page.evaluate("Object.defineProperty(window,'localStorage',{configurable:true,value:{data:{},getItem(k){return this.data[k]??null},setItem(k,v){this.data[k]=v}}})")
    page.add_script_tag(content=(module/'app.js').read_text())
    page.locator('#demo').click(); assert page.locator('#records article').count()==3
    assert '0 real records' in page.locator('#practiceCount').inner_text()
    page.locator('#demo').click(); assert page.locator('#records article').count()==3
    page.locator('#question').fill('Do programming tutorials improve accuracy?')
    page.locator('#title').fill('<img src=x onerror=alert(1)> source')
    page.locator('#decision').select_option('Included');page.locator('#saveRecord').click()
    assert 'reason' in page.locator('#formStatus').inner_text(); assert page.locator('#records article').count()==3
    page.locator('#reason').fill('Matches criteria');page.locator('#finding').fill('Observed outcome');page.locator('#theme').fill('Tutorials');page.locator('#verified').check();page.locator('#saveRecord').click()
    assert page.locator('#records article').count()==4 and page.locator('img').count()==0
    assert '1 real records' in page.locator('#practiceCount').inner_text();assert 'Tutorials' in page.locator('#themes').inner_text()
    page.locator('#filter').select_option('Included');assert page.locator('#records article').count()==3
    page.locator('#find').fill('source'); assert page.locator('#records article').count()==1
    page.locator('#records button').filter(has_text='Edit').click();page.locator('#finding').fill('Revised finding');page.locator('#saveRecord').click();assert 'Revised finding' in page.locator('#themes').inner_text()
    page.locator('#database').fill('University library');page.locator('#date').fill('2026-12-31');page.locator('#query').fill('programming AND tutorial');page.locator('#hits').fill('42');page.locator('#searchForm button').click();assert '42' in page.locator('#searches').inner_text()
    print('PASS: practice isolation, screening validation, record editing, filtering, theme aggregation, search log, safe text rendering')
    with tempfile.TemporaryDirectory() as d:
        d=Path(d)
        with page.expect_download() as dl: page.locator('#exportJson').click()
        dl.value.save_as(d/'backup.json');data=json.loads((d/'backup.json').read_text());assert len(data['records'])==4 and data['searches'][0]['hits']=='42'
        with page.expect_download() as dl: page.locator('#exportMd').click()
        dl.value.save_as(d/'draft.md');draft=(d/'draft.md').read_text();assert 'Revised finding' in draft and 'Practice A' not in draft and '42' in draft
        page.locator('#clear').click();assert '0 real records' in page.locator('#practiceCount').inner_text()
        page.locator('#import').set_input_files(str(d/'backup.json'));page.wait_for_function("document.querySelector('#importStatus').textContent==='Backup restored.'")
        assert '1 real records' in page.locator('#practiceCount').inner_text()
        (d/'bad.json').write_text('{"version":1}');page.locator('#import').set_input_files(str(d/'bad.json'));page.wait_for_function("document.querySelector('#importStatus').textContent.startsWith('Import failed:')")
        assert '1 real records' in page.locator('#practiceCount').inner_text()
    print('PASS: JSON backup, practice-free Markdown evidence list, reset, restore, invalid backup rejection')
    for width in [390,768,1280]:
        page.set_viewport_size({'width':width,'height':900});assert page.evaluate('document.documentElement.scrollWidth<=innerWidth')
    assert not errors and not requests,(errors,requests)
    print('PASS: 390/768/1280 px, no browser errors or external requests (injected assets; mocked storage)')
    browser.close()
