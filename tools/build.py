#!/usr/bin/env python3
"""Rebuild the offline book with Python's standard library.

Default: load the authored content_*.py modules.
--from-json: use data/book.json instead (for direct JSON editing).
Outputs: data/book.json, assets/book.js, book-print.html, standalone.html,
         templates/*.md, docs/SOURCES.md, docs/CONTENT_INVENTORY.json.
"""
from __future__ import annotations
import argparse
import html
import importlib
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]

def e(value: object) -> str:
    return html.escape(str(value), quote=True)

def rich(text: str) -> str:
    text = e(text)
    text = re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', text)
    text = re.sub(r'`([^`]+)`', r'<code>\1</code>', text)
    return re.sub(r'\[(R\d{2})\]', r'<a href="#source-\1">[\1]</a>', text)

def prose(text: str) -> str:
    result = []
    for para in re.split(r'\n\n+', text):
        if '\n' in para and re.search(r'^(from statistics|scores =|print\(|python3 |git )', para, re.M):
            result.append('<pre><code>' + e(para) + '</code></pre>')
        else:
            result.append('<p>' + rich(para).replace('\n', '<br>') + '</p>')
    return ''.join(result)

def table(headers: list, rows: list) -> str:
    return '<div class="table-scroll"><table><thead><tr>' + ''.join('<th scope="col">'+rich(h)+'</th>' for h in headers) + '</tr></thead><tbody>' + ''.join('<tr>'+''.join('<td>'+rich(str(v))+'</td>' for v in row)+'</tr>' for row in rows) + '</tbody></table></div>'

def list_html(items: list, tag: str = 'ul') -> str:
    return '<'+tag+'>'+''.join('<li>'+rich(item)+'</li>' for item in items)+'</'+tag+'>'

def make_print(book: dict) -> str:
    out = ['<div class="print-tools no-print"><a href="index.html">Return to the interactive book</a><p>This reading edition works without JavaScript. Use your browser\'s Print command to print or save as PDF. Private notebook entries are not included.</p></div>']
    out.append('<header class="print-intro"><div class="eyebrow">RESEARCH ACADEMY / EDITION 1.0</div><h1>'+e(book['title'])+'</h1><p class="page-lead">'+e(book['subtitle'])+'</p><p>Bachelor\'s / S1 | Informatics &amp; Computer Engineering Education<br>Simple English | 3-6 month planning horizon | Prepared 29 December 2026</p><div class="callout warning">This is a learning resource, not a completed thesis, institutional approval, or a promise of error-free work. Your university handbook and supervisor take priority. Numerical examples, cases, and simulations are invented for teaching, not real research findings.</div><h2>Contents</h2>')
    for phase in book['phases']:
        out.append('<h3>Phase '+str(phase['id']).zfill(2)+': '+e(phase['title'])+'</h3><ol>')
        for lesson in book['lessons']:
            if lesson['phase'] == phase['id']:
                out.append('<li value="'+str(lesson['n'])+'"><a href="#'+lesson['id']+'">'+e(lesson['title'])+'</a></li>')
        out.append('</ol>')
    out.append('</header>')
    for lesson in book['lessons']:
        l = lesson
        out.append('<article class="print-lesson" id="'+l['id']+'"><div class="eyebrow">PHASE '+str(l['phase']).zfill(2)+' / LESSON '+str(l['n']).zfill(2)+'</div><h1>'+e(l['title'])+'</h1><p class="page-lead">'+rich(l['hook'])+'</p><h2>Learning goals</h2>'+list_html(l['goals'])+'<p><strong>Vocabulary:</strong> '+', '.join(e(x) for x in l['vocab'])+'</p>')
        for section in l['sections']:
            out.append('<h2>'+e(section['title'])+'</h2>'+prose(section['text']))
        out.append('<h2>Conceptual map</h2>'+table(['Step','Meaning'], [[x['label'],x['detail']] for x in l['flow']]))
        ex=l['example']
        out.append('<div class="example-box"><h2>'+e(ex['title'])+'</h2>'+prose(ex['text']))
        if ex['headers']:
            out.append(table(ex['headers'],ex['rows']))
        if ex['takeaway']:
            out.append(prose(ex['takeaway']))
        out.append('</div><h2>Your next small steps</h2>'+list_html(l['steps'],'ol')+'<h2>Common mistakes</h2>'+table(['Avoid','Better approach'],l['mistakes'])+'<h2>Practice</h2>'+prose(l['practice'])+'<h3>Model response</h3>'+prose(l['answer'])+'<h2>Knowledge check and explanations</h2>')
        for i,q in enumerate(l['quiz']):
            out.append('<p><strong>'+str(i+1)+'. '+e(q['q'])+'</strong></p>'+list_html(q['options'],'ol')+'<p class="answer-key"><strong>Answer: '+e(q['options'][q['correct']])+'.</strong> '+e(q['why'])+'</p>')
        out.append('<h2>Homework</h2>'+prose(l['homework'])+'<h2>Lesson summary</h2>'+prose(l['summary'])+'<p><strong>Resources:</strong> '+' '.join(rich('['+r+']') for r in l['refs'])+'</p></article>')
    out.append('<section class="print-lesson"><h1>Worked casebook</h1><p>Fictional planning examples, not established gaps, approved protocols, or actual studies.</p>')
    for c in book['caseStudies']:
        out.append('<h2>'+e(c['title'])+'</h2>'+prose(c['intro']))
        for title,text in c['sections']:
            out.append('<h3>'+e(title)+'</h3>'+prose(text))
        out.append('<p>Resources: '+' '.join(rich('['+r+']') for r in c['refs'])+'</p>')
    out.append('</section><section class="print-lesson"><h1>Research glossary</h1>')
    for g in book['glossary']:
        out.append('<p><strong>'+e(g['term'])+'.</strong> '+e(g['definition'])+'</p>')
    out.append('</section><section class="print-lesson"><h1>Research workbook templates</h1><p>Complete these prompts using genuine project information. Brackets mark items for you to fill in.</p>')
    for t in book['templates']:
        out.append('<h2>'+e(t['title'])+'</h2>'+prose(t['description'])+'<pre>'+e(t['text'])+'</pre>')
    out.append('</section><section class="print-lesson"><h1>Defense practice prompts</h1>'+list_html(book['defenseQuestions'],'ol')+'</section><section class="print-lesson"><h1>Source library</h1>')
    for r in book['resources']:
        out.append('<h3 id="source-'+r['id']+'">['+r['id']+'] '+e(r['title'])+'</h3><p>'+e(r['publisher'])+'<br><a href="'+e(r['url'])+'">'+e(r['url'])+'</a></p>'+prose(r['use'])+'<p><small>'+e(r['scope'])+' Checked: '+e(r['checked'])+'</small></p>')
    out.append('</section>')
    css = (ROOT/'assets/style.css').read_text(encoding='utf-8')
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Thesis From Zero to Hero - Complete Reading Edition</title><style>'+css+'\nbody{padding:40px 22px}.print-book{max-width:850px} @media print{body{padding:0}}</style></head><body><main class="print-book">'+''.join(out)+'</main></body></html>'

def validate(book: dict) -> dict:
    assert len(book['lessons']) == 64, 'Expected 64 lessons'
    ids = {r['id'] for r in book['resources']}
    glossary = {g['term'] for g in book['glossary']}
    for i,l in enumerate(book['lessons'],1):
        assert l['n']==i and l['id']==f'lesson-{i:02d}'
        assert len(l['sections'])>=4 and len(l['quiz'])==3 and len(l['flow'])==4
        assert set(l['vocab']) <= glossary, (l['id'],'missing vocabulary')
        assert set(l['refs']) <= ids, (l['id'],'missing source')
        assert all(0<=q['correct']<len(q['options']) for q in l['quiz'])
        for r in re.findall(r'\[(R\d{2})\]',json.dumps(l)):
            assert r in ids
    assert len({g['term'].casefold() for g in book['glossary']})==len(book['glossary'])
    def strings(obj):
        if isinstance(obj,str): yield obj
        elif isinstance(obj,list):
            for item in obj: yield from strings(item)
        elif isinstance(obj,dict):
            for key,value in obj.items():
                if key not in {'id','refs','url','checked','scope','lab'}: yield from strings(value)
    words = sum(len(re.findall(r"\b[\w'-]+\b",text)) for text in strings(book))
    return {'edition':book['edition'],'lessons':len(book['lessons']),'phases':len(book['phases']),'quiz_questions':sum(len(l['quiz']) for l in book['lessons']),'conceptual_maps':len(book['lessons']),'glossary_terms':len(book['glossary']),'templates':len(book['templates']),'case_studies':len(book['caseStudies']),'defense_prompts':len(book['defenseQuestions']),'resources':len(book['resources']),'approximate_content_words':words,'word_count_note':'Approximate words across authored content fields; includes goals, questions, templates and source descriptions, excludes source URLs and metadata. Not page count.'}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--from-json',action='store_true')
    args=parser.parse_args()
    if args.from_json:
        book=json.loads((ROOT/'data/book.json').read_text(encoding='utf-8'))
    else:
        from content_base import BOOK
        for i in range(1,9):importlib.import_module(f'content_{i:02d}')
        import extras  # noqa: F401; appends original glossary, templates, and cases
        book=BOOK
    inventory=validate(book)
    (ROOT/'data/book.json').write_text(json.dumps(book,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    safe_json=json.dumps(book,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('\u2028','\\u2028').replace('\u2029','\\u2029')
    (ROOT/'assets/book.js').write_text('/* Original teaching content. Generated by tools/build.py. */\nwindow.THESIS_BOOK = '+safe_json+';\n',encoding='utf-8')
    (ROOT/'book-print.html').write_text(make_print(book),encoding='utf-8')
    index=(ROOT/'index.html').read_text(encoding='utf-8')
    index=index.replace('<link rel="stylesheet" href="assets/style.css">','<style>\n'+(ROOT/'assets/style.css').read_text(encoding='utf-8')+'\n</style>')
    # Inline classic scripts at the end of body so all HTML elements exist first.
    for filename in ['book.js','math.js','academy.js','workspace.js','ultimate.js','capstone.js','app.js']:
        index=index.replace('<script defer src="assets/'+filename+'"></script>','')
    script='\n'.join('<script>\n'+(ROOT/'assets'/name).read_text(encoding='utf-8').replace('</script','<\\/script')+'\n</script>' for name in ['book.js','math.js','academy.js','workspace.js','ultimate.js','capstone.js','app.js'])
    index=index.replace('</body>',script+'\n</body>')
    index=index.replace('The project also includes <a href="book-print.html">a complete, non-interactive reading edition</a>.','The project ZIP also includes book-print.html, a complete reading edition that does not need JavaScript.')
    (ROOT/'standalone.html').write_text(index,encoding='utf-8')
    for t in book['templates']:
        (ROOT/'templates'/(t['id']+'.md')).write_text('# '+t['title']+'\n\n'+t['description']+'\n\n'+t['text']+'\n',encoding='utf-8')
    sources=['# Source library and verification scope\n','Prepared 29 December 2026. This is a learning-resource index, not the bibliography or a systematic literature review for the learner\'s eventual thesis. Links can change.\n']
    for r in book['resources']:
        sources.append('## '+r['id']+' - '+r['title']+'\n\n'+r['publisher']+'\n\n'+r['url']+'\n\nPurpose: '+r['use']+'\n\nVerification scope: '+r['scope']+'\n\nChecked: '+r['checked']+'\n')
    (ROOT/'docs/SOURCES.md').write_text('\n'.join(sources),encoding='utf-8')
    (ROOT/'docs/CONTENT_INVENTORY.json').write_text(json.dumps(inventory,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(inventory,indent=2))
    print('Built the modular website, standalone HTML, no-JavaScript reading edition, and templates.')

if __name__=='__main__':main()
