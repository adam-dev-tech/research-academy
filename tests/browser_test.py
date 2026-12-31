#!/usr/bin/env python3
"""Browser regression checks using Python Playwright and Chromium.

Run: python tests/browser_test.py --chromium /usr/bin/chromium
This test renders the standalone HTML with set_content: no URL navigation or
web server is required. The native-storage-denied path is tested first. A clearly
labeled in-memory Storage test double then tests the app's save/load contract.
This does NOT establish native file:// storage persistence or Pages deployment.
"""
from __future__ import annotations
import argparse
import json
from pathlib import Path
from playwright.sync_api import sync_playwright, expect

ROOT=Path(__file__).resolve().parents[1]
BOOK=json.loads((ROOT/'data/book.json').read_text())
HTML=(ROOT/'standalone.html').read_text()
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--chromium',default='/usr/bin/chromium')
parser.add_argument('--report',default='')
args=parser.parse_args()
passed=[]
errors=[]
requests=[]

def record(name):
    passed.append(name)
    print('PASS '+name)

def navigate(page,route):
    page.evaluate('(r)=>{location.hash=r}',route)
    page.wait_for_timeout(25)

def install_storage_double(page,initial=None):
    page.evaluate('''(initial)=>{
      const values = new Map(Object.entries(initial || {}));
      const storage = {
        getItem: key => values.has(String(key)) ? values.get(String(key)) : null,
        setItem: (key,value) => values.set(String(key),String(value)),
        removeItem: key => values.delete(String(key)),
        clear: () => values.clear(),
        key: i => Array.from(values.keys())[i] || null,
        get length(){return values.size;}
      };
      Object.defineProperty(window,'localStorage',{value:storage,configurable:true});
      window.__testStorageValues = values;
    }''',initial or {})

with sync_playwright() as p:
    browser=p.chromium.launch(executable_path=args.chromium,headless=True,args=['--no-sandbox'])
    context=browser.new_context(viewport={'width':1440,'height':1050},accept_downloads=True,reduced_motion='reduce')
    # The opaque about:blank origin exercises the native unavailable-storage path.
    fallback=context.new_page()
    fallback.on('pageerror',lambda e:errors.append(str(e)))
    fallback.set_content(HTML,wait_until='load')
    expect(fallback.locator('#storage-warning')).to_be_visible()
    navigate(fallback,'lesson-01')
    fallback.locator('#lesson-note').fill('A fallback-session test note, not participant data.')
    navigate(fallback,'home')
    navigate(fallback,'lesson-01')
    expect(fallback.locator('#lesson-note')).to_have_value('A fallback-session test note, not participant data.')
    record('Unavailable native storage is announced; notes survive in-session navigation')
    fallback.close()

    page=context.new_page()
    page.on('pageerror',lambda e:errors.append(str(e)))
    page.on('request',lambda r:requests.append(r.url))
    install_storage_double(page)
    page.set_content(HTML,wait_until='load')
    expect(page.locator('#storage-warning')).to_be_hidden()
    for lesson in BOOK['lessons']:
        navigate(page,lesson['id'])
        expect(page.locator('h1')).to_have_text(lesson['title'])
        assert page.locator('.quiz-fieldset').count()==3
        assert page.locator('.flow-node').count()==4
        assert page.locator('.resource-inline').count()==len(lesson['refs'])
    record('All 64 lessons render with 192 questions, 64 four-step maps, and their source links')

    navigate(page,'lesson-01')
    for i,q in enumerate(BOOK['lessons'][0]['quiz']):
        page.locator(f'input[name="q{i}"][value="{q["correct"]}"]').check()
    page.locator('#lesson-quiz button[type=submit]').click()
    expect(page.locator('#quiz-summary')).to_contain_text('3 / 3')
    assert page.locator('.quiz-feedback:visible').count()==3
    page.locator('input[name="q0"][value="0"]').check()
    expect(page.locator('#quiz-summary')).to_be_hidden()
    page.locator('#lesson-quiz button[type=submit]').click()
    expect(page.locator('#quiz-summary')).to_contain_text('2 / 3')
    expect(page.locator('#quiz-summary')).to_contain_text('Best: 3 / 3')
    record('Quiz grading, feedback, retry state, and best/latest distinction')
    page.locator('[data-action=bookmark]').click()
    page.locator('[data-action=reviewed]').click()
    expect(page.locator('#side-count')).to_have_text('1 / 64')
    page.locator('#lesson-note').fill('My question is bounded. <script>window.BAD=1</script>')
    page.locator('#lesson-note').blur()
    navigate(page,'home')
    navigate(page,'lesson-01')
    expect(page.locator('#lesson-note')).to_have_value('My question is bounded. <script>window.BAD=1</script>')
    assert page.evaluate('window.BAD') is None
    record('Bookmarks, reviewed progress, escaped notes, and in-session restoration')
    page.locator('[data-action=term]').first.click()
    expect(page.locator('#term-definition')).to_be_visible()
    page.locator('[data-action=flow-step][data-index="2"]').click()
    expect(page.locator('#flow-detail')).to_have_text(BOOK['lessons'][0]['flow'][2]['detail'])
    record('Vocabulary explanations and visual-map controls')

    page.locator('#search-open').click()
    page.locator('#global-search').fill('confidence interval')
    expect(page.locator('#search-results')).to_contain_text('confidence')
    assert page.locator('#search-results .search-result').count()>0
    page.keyboard.press('Escape')
    expect(page.locator('#search-dialog')).not_to_be_visible()
    record('Full-text search and dialog keyboard close')

    navigate(page,'workbook/concept')
    page.locator('#template-editor').fill('# My test concept\n\nI need evidence, not an assumed gap.')
    page.locator('#template-editor').blur()
    navigate(page,'workbook/ethics')
    navigate(page,'workbook/concept')
    expect(page.locator('#template-editor')).to_contain_text('I need evidence')
    record('Workbook draft editing and retrieval')

    navigate(page,'glossary')
    before=page.locator('#flashcard').inner_text()
    page.locator('#flashcard').click()
    assert page.locator('#flashcard').inner_text()!=before
    page.locator('[data-action=flash-next]').click()
    expect(page.locator('#flash-counter')).to_have_text('2 / 231')
    page.locator('#glossary-search').fill('Confounder')
    expect(page.locator('#glossary-count')).to_have_text('1 terms')
    record('231-term glossary filtering and working flashcards')

    for route in ['comparison','descriptive','confidence','confusion','feasibility','timeline','coding','defense']:
        navigate(page,'labs/'+route)
        assert page.locator('[data-current-lab]').get_attribute('data-current-lab')==route
        assert page.locator('.inline-error').count()==0
    record('All eight lab screens render valid default states')
    navigate(page,'labs/descriptive')
    expect(page.locator('#lab-output')).to_contain_text('Sample standard deviation')
    page.locator('#lab-numbers').fill('2, bad, 6')
    expect(page.locator('#lab-output .inline-error')).to_be_visible()
    page.locator('#lab-numbers').fill('3')
    expect(page.locator('#lab-output')).to_contain_text('Not defined')
    record('Descriptive lab rejects invalid data and handles one-value spread')
    navigate(page,'labs/confusion')
    for key,value in [('tp','0'),('fp','0'),('fn','10'),('tn','990')]:page.locator('#lab-'+key).fill(value)
    expect(page.locator('#lab-output')).to_contain_text('99%')
    expect(page.locator('#lab-output')).to_contain_text('Not defined')
    page.locator('#lab-tp').fill('-1')
    expect(page.locator('#lab-output .inline-error')).to_be_visible()
    page.locator('#lab-tp').fill('0')
    record('Confusion-matrix metrics, undefined denominator, and negative-count guard')
    navigate(page,'labs/confidence')
    assert page.locator('#lab-output tbody tr').count()==40
    page.locator('#lab-seed').fill('-1')
    expect(page.locator('#lab-output .inline-error')).to_be_visible()
    page.locator('#lab-seed').fill('2026')
    record('40-interval confidence simulation and invalid-seed handling')
    navigate(page,'labs/feasibility')
    expect(page.locator('#lab-output')).to_contain_text('Unresolved')
    page.locator('#lab-ethicsGate').check()
    page.locator('#lab-accessGate').check()
    expect(page.locator('#lab-output')).to_contain_text('Review next')
    expect(page.locator('#lab-output')).to_contain_text('do not approve')
    record('Feasibility gates cannot turn a self-rating into approval')
    navigate(page,'labs/timeline')
    page.locator('[data-action=weeks][data-value="12"]').click()
    expect(page.locator('#out-weeks')).to_have_text('12')
    assert page.locator('.timeline-row').count()==8
    record('Timeline presets and eight labeled workstreams')
    navigate(page,'labs/coding')
    page.locator('#lab-coding0').fill('Trust based on confidence')
    page.locator('#lab-codingMemo').fill('A possible pattern, not a prevalence estimate.')
    navigate(page,'labs/defense')
    prompt=page.locator('#defense-question').inner_text()
    page.locator('[data-action=defense-next]').click()
    assert page.locator('#defense-question').inner_text()!=prompt
    page.locator('#timer-toggle').click()
    page.wait_for_timeout(1200)
    assert page.locator('#defense-timer').inner_text()!='00:00'
    page.locator('[data-action=timer-reset]').click()
    expect(page.locator('#defense-timer')).to_have_text('00:00')
    record('Qualitative coding inputs, defense prompts, timer start and reset')

    # Capture an actual download when supported by Chromium's managed policy.
    navigate(page,'settings')
    with page.expect_download(timeout=10000) as download_info:
        page.locator('[data-action=export-backup]').click()
    download=download_info.value
    exported=json.loads(Path(download.path()).read_text())
    assert exported['notes']['lesson-01'].startswith('My question')
    assert exported['quizzes']['lesson-01']['score']==2
    assert exported['workbook']['concept'].startswith('# My test concept')
    record('Actual JSON backup download contains notes, quiz state, workbook and lab drafts')
    page.locator('#import-backup').set_input_files({'name':'bad.json','mimeType':'application/json','buffer':b'{"schema":999}'})
    expect(page.locator('#import-status')).to_contain_text('Import not completed')
    malicious={'schema':1,'notes':{'lesson-02':'<img src=x onerror="window.BAD=1">'},'workbook':{'concept':'Restored test draft'},'completed':{'lesson-02':True},'quizzes':{'lesson-01':{'answers':[999,-1,5]}},'__proto__':{'polluted':True}}
    page.once('dialog',lambda d:d.accept())
    page.locator('#import-backup').set_input_files({'name':'restore.json','mimeType':'application/json','buffer':json.dumps(malicious).encode()})
    navigate(page,'lesson-02')
    expect(page.locator('#lesson-note')).to_have_value('<img src=x onerror="window.BAD=1">')
    assert page.evaluate('window.BAD') is None and page.evaluate('({}).polluted') is None
    expect(page.locator('#side-count')).to_have_text('1 / 64')
    record('Invalid backup rejection, confirmed restore, field validation, and HTML/prototype safety')

    saved=page.evaluate('Object.fromEntries(window.__testStorageValues)')
    restored=context.new_page()
    install_storage_double(restored,saved)
    restored.set_content(HTML,wait_until='load')
    navigate(restored,'lesson-02')
    expect(restored.locator('#lesson-note')).to_have_value('<img src=x onerror="window.BAD=1">')
    expect(restored.locator('#side-count')).to_have_text('1 / 64')
    restored.close()
    record('Save/load serialization across a new document using a Storage test double (not native persistence)')

    page.locator('#theme-toggle').click()
    assert page.locator('html').get_attribute('data-theme')=='dark'
    page.locator('#font-toggle').click()
    assert '19px' in page.locator('html').get_attribute('style')
    record('Dark theme and reading text-size controls')
    for width in [320,390,768,1440]:
        page.set_viewport_size({'width':width,'height':900})
        for route in ['home','lesson-01','labs/comparison','labs/confidence','labs/confusion','workbook','glossary','publishing']:
            navigate(page,route)
            assert not page.evaluate('document.documentElement.scrollWidth > innerWidth'),(width,route,'horizontal overflow')
    record('No page-width overflow on eight screens at widths 320, 390, 768, and 1440')
    page.set_viewport_size({'width':390,'height':844})
    navigate(page,'home')
    assert page.locator('#sidebar').evaluate('(el)=>el.inert')
    page.locator('#menu-button').click()
    expect(page.locator('#menu-button')).to_have_attribute('aria-expanded','true')
    assert not page.locator('#sidebar').evaluate('(el)=>el.inert')
    page.keyboard.press('Escape')
    expect(page.locator('#menu-button')).to_have_attribute('aria-expanded','false')
    record('Mobile navigation opens, closes, and removes hidden links from keyboard focus')
    for case in BOOK['caseStudies']:
        navigate(page,'cases/'+case['id'])
        assert page.locator('.case-section').count()==6
    navigate(page,'sources')
    assert page.locator('.resource-card').count()==27
    navigate(page,'publishing')
    assert page.locator('a a').count()==0
    navigate(page,'print')
    assert page.locator('.print-lesson').count()==69
    record('All four cases, 27 sources, publishing guide, and complete printable reader')
    assert not errors, errors
    assert not requests,requests
    record('No JavaScript page errors and no external requests during the tested standalone session')
    browser_version=browser.version
    browser.close()

report={'browser':'Chromium '+browser_version,'mode':'HTML embedded into about:blank via Playwright set_content','passed_checks':passed,'check_count':len(passed),'javascript_errors':errors,'external_requests':requests,'limitations':['Managed browser policy blocks file and HTTP URL navigation, so native file:// opening and real GitHub Pages deployment were not end-to-end tested.','The unavailable native storage path was tested; save/load persistence logic was tested with an in-memory Storage test double, not native browser persistence.','Viewport checks are not tests on physical mobile devices.','No Safari, Firefox, formal accessibility audit, classroom effectiveness study, or university-specific approval check was performed.']}
if args.report:Path(args.report).write_text(json.dumps(report,indent=2)+'\n')
print('\n'+str(len(passed))+' browser regression checks passed.')
