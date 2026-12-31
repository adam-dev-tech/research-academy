#!/usr/bin/env python3
"""Check internal educational-content structure, not academic validity."""
import json
import re
from pathlib import Path
from urllib.parse import urlparse
ROOT=Path(__file__).resolve().parents[1]
b=json.loads((ROOT/'data/book.json').read_text())
assert len(b['lessons'])==64
assert len(b['phases'])==16
assert len(b['resources'])==27
assert len(b['templates'])==24
assert len(b['glossary'])==231
assert len(b['caseStudies'])==4
assert len(b['defenseQuestions'])==40
ids={r['id'] for r in b['resources']}
terms={g['term'] for g in b['glossary']}
lesson_ids={l['id'] for l in b['lessons']}
assert len(lesson_ids)==64
for i,l in enumerate(b['lessons'],1):
    assert l['n']==i and l['id']==f'lesson-{i:02d}'
    assert l['phase']==(i-1)//4
    assert len(l['sections'])==4 and all(len(s['text'].split())>=40 for s in l['sections'])
    assert len(l['quiz'])==3 and all(len(q['options'])==3 and 0<=q['correct']<3 for q in l['quiz'])
    assert len(l['flow'])==4
    assert all(l[k] for k in ['hook','goals','practice','answer','homework','summary','steps','mistakes'])
    assert set(l['vocab'])<=terms and set(l['refs'])<=ids
    assert set(re.findall(r'\[(R\d{2})\]',json.dumps(l)))<=ids
    if l['example']['headers']:
        assert all(len(row)==len(l['example']['headers']) for row in l['example']['rows'])
for r in b['resources']:
    assert urlparse(r['url']).scheme=='https' and r['scope']
for t in b['templates']:
    assert (ROOT/'templates'/(t['id']+'.md')).is_file()
for c in b['caseStudies']:
    assert len(c['sections'])==6 and set(c['refs'])<=ids
    assert all(1<=n<=64 for n in c['lessons'])
# All modular runtime files exist, use relative paths, and require no CDN.
index=(ROOT/'index.html').read_text()
for path in re.findall(r'(?:src|href)="(assets/[^\"]+)"',index):assert (ROOT/path).is_file(),path
standalone=(ROOT/'standalone.html').read_text()
assert not re.search(r'<script[^>]+src=',standalone)
assert not re.search(r'<link[^>]+rel="stylesheet"',standalone)
assert 'fetch(' not in (ROOT/'assets/app.js').read_text()
assert '<script' not in (ROOT/'book-print.html').read_text()
print('PASS: 64 lessons, 192 questions, 64 maps, 231 definitions, 24 templates, 4 cases, 40 defense prompts, 27 source IDs, and offline runtime references.')
print('These tests do not validate research originality, university compliance, or every external source claim.')
