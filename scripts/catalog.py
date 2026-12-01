"""Validation and publication filtering for books with independent chapter numbers."""
from pathlib import Path
import base64,json,re
from datetime import datetime,timezone,timedelta
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def image(p):return 'data:image/png;base64,'+base64.b64encode(p.read_bytes()).decode()
def approval(x):
    if x['status'] not in ['draft','approved']:raise ValueError('invalid status')
    if x['status']=='approved' and not all(str(x.get(k,'')).strip() for k in ['reviewed_by','reviewed_at','review_note']):raise ValueError('approval record required: '+x['id'])
def collect_catalog(root,parse_page,markdown,approved=False):
    registry=load(root/'sources/registry.json');books={x['id']:x for x in registry['books']};sources={x['id']:x for x in registry['sources']};chapters=registry['chapters'];keys=[(c['book'],c['number']) for c in chapters]
    if len(keys)!=len(set(keys)):raise ValueError('duplicate book/chapter key')
    pages=[parse_page(p) for folder in ['drafts/lessons','wiki/lessons'] for p in (root/folder).rglob('*.md')];pages.sort(key=lambda x:x['order']);ids=[p['id'] for p in pages];page_map={p['id']:p for p in pages}
    if len(ids)!=len(set(ids)):raise ValueError('duplicate lesson IDs')
    for p in pages:
        if p['book'] not in books or (p['book'],p['chapter']) not in keys:raise ValueError('unknown book/chapter: '+p['id'])
        bounds=next(c['pages'] for c in chapters if (c['book'],c['number'])==(p['book'],p['chapter']))
        if not(bounds[0]<=p['pages'][0]<=p['pages'][1]<=bounds[1]):raise ValueError('page range outside chapter')
        for title in ['核心概念','一起算／一起想','常見誤解','知識連結','來源與查核']:
            if '## '+title not in p['body']:raise ValueError('missing section: '+title)
        for target in re.findall(r'\[\[([a-z0-9-]+)\|',p['body']):
            if target not in ids:raise ValueError('broken link: '+target)
        for r in p['related']:
            if r['id'] not in ids or r['type'] not in ['prerequisite','application','analogy','contrast','related'] or not r['reason']:raise ValueError('invalid semantic edge')
        for sid in p['sources']:
            if sid not in sources or not sources[sid]['public_use_allowed']:raise ValueError('source not cleared: '+sid)
        if p['book']=='python' and p['license']!='GFDL-1.1-or-later':raise ValueError('Python adaptation license must be preserved')
    question_files=[f for folder in ['drafts/exercises','questions/exercises'] for f in (root/folder).glob('*.json')]+[f for f in (root/'questions').glob('*.json') if f.name!='checks.json']
    questions=[q for f in question_files for q in load(f)];checks=[q for rel in ['drafts/checks.json','questions/checks.json'] if (root/rel).exists() for q in load(root/rel)];allq=questions+checks;qids=[q['id'] for q in allq]
    if len(qids)!=len(set(qids)):raise ValueError('duplicate question ID')
    datasets=load(root/'sources/datasets/statistics.json')
    for q in allq:
        for k in ['id','book','lesson','chapter','status','origin','prompt','answer','hints']:
            if k not in q:raise ValueError(q.get('id','question')+': missing '+k)
        if q['lesson'] not in ids or len(q['hints'])!=3 or not q['answer'].strip():raise ValueError('invalid question content')
        if q['book']!=page_map[q['lesson']]['book'] or (q['book'],q['chapter']) not in keys:raise ValueError('question book/chapter mismatch')
        approval(q)
        for sid in q.get('sources',[]):
            if sid not in sources or not sources[sid]['public_use_allowed']:raise ValueError('unverified question source: '+sid)
        if q.get('lab') and q['lab'] not in datasets:raise ValueError('missing dataset')
        if q.get('figure') and not(root/'web/assets'/(q['figure']+'.png')).exists():raise ValueError('missing figure')
    coverage=load(root/'sources/COVERAGE.json')
    if {s['lesson'] for s in coverage['sections']}!=set(ids):raise ValueError('section coverage mismatch')
    for group in coverage['exercise_groups']:
        actual=sorted(q['number'] for q in questions if q['book']==group['book'] and q['chapter']==group['chapter'] and q['origin']==group['origin'])
        if actual!=group['numbers']:raise ValueError('exercise coverage mismatch: '+str(group))
    if len(checks)!=len(pages) or len({q['lesson'] for q in checks})!=len(pages):raise ValueError('each lesson requires exactly one check')
    review_summary=dict(total=len(pages),approved=sum(p['status']=='approved' for p in pages),checksApproved=sum(q['status']=='approved' for q in checks),questionsApproved=sum(q['status']=='approved' for q in questions))
    from review import inventory
    versions=inventory(root)
    for r in versions.values():
        if r['meta']['status']=='approved' and r['meta'].get('reviewed_content_sha256') and r['meta']['reviewed_content_sha256']!=r['hash']:raise ValueError('Approved content changed; create a revision draft: '+r['id'])
    for p in pages:p['reviewVersion']=versions[p['id']]['version']
    review_items=[{k:r[k] for k in ['id','book','title','kind','version','path']}|{'status':r['meta']['status']} for r in versions.values()]
    if approved:
        pages=[p for p in pages if p['status']=='approved'];active={p['id'] for p in pages};questions=[q for q in questions if q['status']=='approved' and q['lesson'] in active];checks=[q for q in checks if q['status']=='approved' and q['lesson'] in active]
        for p in pages:
            # Per-subsection review must not require exposing other draft lessons.
            p['body']=re.sub(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]',lambda m:m[0] if m[1] in active else m[2]+'（待審，未公開）',p['body']);p['related']=[r for r in p['related'] if r['id'] in active]
    for p in pages:p['html'],p['headings']=markdown(p.pop('body'));p['text']=re.sub('<[^>]*>',' ',p['html'])
    used={q['lab'] for q in questions if q.get('lab')};figures={q['figure']:image(root/'web/assets'/(q['figure']+'.png')) for q in questions if q.get('figure')}
    reading=(root/'sources/READING_NOTES.md').read_text(encoding='utf-8')
    # Keep the complete source history on disk; HTML describes only current books.
    reading='\n'.join(line for line in reading.splitlines() if not any(word in line for word in ['經濟學','量子計算','資料庫','EPUB']))
    notes=markdown(reading)[0] if not approved else '<p>本版只輸出已核准內容，待審解說保留在個人預覽。</p>'
    licenses={}
    if any(p['book']=='python' for p in pages):
        folder=root/'sources/licenses/thinkcspy';licenses['python']=dict(notice=(folder/'NOTICE.md').read_text(encoding='utf-8'),license=(folder/'GFDL-1.1.txt').read_text(encoding='utf-8'),invariants=[dict(title=title,text=(folder/(title.replace(' ','-')+'.txt')).read_text(encoding='utf-8'),images=[image(folder/'invariant-pages'/f'p{n}.png') for n in range(a,b+1)]) for title,a,b in [('Foreword',5,6),('Preface',7,12),('Contributor List',13,18)]])
    if approved:review_items=[r for r in review_items if r['id'] in {p['id'] for p in pages}|{q['id'] for q in questions}]
    included_books={p['book'] for p in page_map.values()}
    visible_books=[dict(b,mapIndex=i) for i,b in enumerate(b for b in registry['books'] if b['id'] in included_books)]
    return dict(schemaVersion=2,buildDate=datetime.now(timezone(timedelta(hours=8))).date().isoformat(),approvedOnly=approved,reviewSummary=review_summary,reviewItems=review_items,chapters=[c for c in chapters if c['book'] in included_books],books=visible_books,lessons=pages,checks=checks,exercises=questions,datasets={k:v for k,v in datasets.items() if k in used},figures=figures,readingNotesHTML=notes,licenses=licenses,allowedDemos=sorted({p['demo'] for p in pages if p.get('demo')}))
