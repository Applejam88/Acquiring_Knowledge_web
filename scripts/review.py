"""Local Markdown review ledger. Sync/plan are read-only with respect to curriculum.

Only --apply consumes explicit, current-version '核准' decisions. No build calls apply.
"""
from pathlib import Path
import argparse,hashlib,json,re,sys
from datetime import datetime,timezone,timedelta
ROOT=Path(__file__).resolve().parents[1]
LEDGER='reviews/USER_REVIEW.md'
VERSIONS='reviews/review_versions.json'
BEGIN='<!-- BEGIN REVIEW TABLES -->'
END='<!-- END REVIEW TABLES -->'
VOLATILE={'status','reviewed_by','reviewed_at','review_note','reviewed_content_sha256','updated','path'}
DECISIONS={'待審','需修改','核准'}
def load(p):return json.loads(p.read_text(encoding='utf-8'))
def write(p,x):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
def page(p):
    m=re.fullmatch(r'---\s*\n(.*?)\n---\s*\n(.*)',p.read_text(encoding='utf-8'),re.S)
    if not m:raise ValueError('Invalid lesson: '+p.name)
    return json.loads(m[1]),m[2]
def canonical(x):return {k:v for k,v in x.items() if k not in VOLATILE}
def digest(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def inventory(root=ROOT):
    rows={};checks={};questions={}
    for rel in ['drafts/checks.json','questions/checks.json']:
        f=root/rel
        for q in load(f) if f.exists() else []:
            if q['id'] in checks:raise ValueError('Duplicate check ID')
            checks[q['id']]=(q,f)
    for folder in ['drafts/exercises','questions/exercises']:
        for f in (root/folder).glob('*.json'):
            for q in load(f):
                if q['id'] in questions:raise ValueError('Duplicate question ID')
                questions[q['id']]=(q,f)
    bylesson={q['lesson']:q for q,f in checks.values()}
    for folder in ['drafts/lessons','wiki/lessons']:
        for f in (root/folder).rglob('*.md'):
            meta,body=page(f);q=bylesson.get(meta['id']);payload={'lesson':canonical(meta),'body':body.strip(),'check':canonical(q) if q else None}
            # Review the same demonstration that the reader sees.
            if meta.get('demo'):payload['demo_code_sha256']=hashlib.sha256((root/'web/python-trace.js').read_bytes()).hexdigest()
            if meta['id'] in ['histograms','boxplots','center-measures','variability','shape','percentiles']:payload['statistics_demo_sha256']=hashlib.sha256((root/'web/stats.js').read_bytes()).hexdigest()
            if meta['id'] in rows:raise ValueError('Duplicate lesson ID: '+meta['id'])
            h=digest(payload);rows[meta['id']]={'id':meta['id'],'book':meta['book'],'title':meta['title'],'kind':'lesson','hash':h,'version':h[:16],'path':f.relative_to(root).as_posix(),'meta':meta,'body':body,'check':q,'order':meta['order']}
    datasets=load(root/'sources/datasets/statistics.json')
    for q,f in questions.values():
        payload={'question':canonical(q)}
        if q.get('lab'):payload['dataset']=datasets[q['lab']]
        if q.get('figure'):payload['figure_sha256']=hashlib.sha256((root/'web/assets'/(q['figure']+'.png')).read_bytes()).hexdigest()
        h=digest(payload);rows[q['id']]={'id':q['id'],'book':q['book'],'title':q['prompt'],'kind':'question','hash':h,'version':h[:16],'path':f.relative_to(root).as_posix(),'meta':q,'order':q['chapter']*1000+q['number']}
    return rows
def parse(text):
    rows={}
    if BEGIN in text and END in text:text=text[text.index(BEGIN)+len(BEGIN):text.index(END)]
    for line in text.splitlines():
        if not line.lstrip().startswith('|'):continue
        cells=[c.strip() for c in re.split(r'(?<!\\)\|',line.strip())[1:-1]]
        if not cells:continue
        identifier=cells[0].strip('`')
        if identifier in ['ID','題目 ID'] or re.fullmatch(r'[- :]+',identifier or '-'):continue
        if not re.fullmatch(r'[a-z][a-z0-9-]*',identifier):raise ValueError('Invalid review row ID: '+identifier)
        if len(cells) not in [5,6]:raise ValueError('Review row needs 5 or 6 cells; escape a literal pipe as \\|: '+identifier)
        if identifier in rows:raise ValueError('Duplicate review row: '+identifier)
        body=cells[3];check=cells[4] if len(cells)==6 else None;note=cells[-1].replace('\\|','|');version=cells[2].strip('`')
        if body not in DECISIONS or check not in DECISIONS|{None,'—'}:raise ValueError('Use 待審／需修改／核准: '+identifier)
        if not re.fullmatch(r'[0-9a-f]{16}',version):raise ValueError('Do not edit the version field: '+identifier)
        rows[identifier]={'id':identifier,'version':version,'body':body,'check':check,'note':note}
    return rows
def cell(s):return str(s).replace('|','\\|').replace('\n',' ')
def sync(root=ROOT):
    inv=inventory(root);p=root/LEDGER;old=p.read_text(encoding='utf-8') if p.exists() else '';decisions=parse(old)
    unknown=set(decisions)-set(inv)
    if unknown:raise ValueError('Review rows no longer match curriculum; preserve and resolve before sync: '+', '.join(sorted(unknown)))
    books=load(root/'sources/registry.json')['books'];versions=load(root/VERSIONS) if (root/VERSIONS).exists() else {'schema':1,'versions':{}}
    out=[BEGIN]
    for b in books:
        bookrows=sorted([r for r in inv.values() if r['book']==b['id']],key=lambda r:r['order'])
        if not bookrows:continue
        out+=['',f"## {b['short_title']}",'','### 小節：本文／範例與小檢查分別決定','','| ID | 小節 | 版本（勿改） | 本文 | 小檢查 | 意見 |','|---|---|---|---|---|---|']
        for r in [x for x in bookrows if x['kind']=='lesson']:
            oldrow=decisions.get(r['id']);d=oldrow or {'version':r['version'],'body':'核准' if r['meta']['status']=='approved' else '待審','check':'核准' if r['check'] and r['check']['status']=='approved' else '待審','note':''}
            label=f"[{cell(r['title'])}](../{r['path']})"
            if d['version']!=r['version']:label+='（版本已變，請重新確認）'
            out.append('| '+ ' | '.join([r['id'],label,'`'+d['version']+'`',d['body'],d['check'] or '待審',cell(d['note'])])+' |')
        out+=['','### 題目：獨立核准，不隨小節自動通過','','| 題目 ID | 題目摘要 | 版本（勿改） | 結果 | 意見 |','|---|---|---|---|---|']
        for r in [x for x in bookrows if x['kind']=='question']:
            d=decisions.get(r['id']) or {'version':r['version'],'body':'核准' if r['meta']['status']=='approved' else '待審','note':''};label=cell(r['title'][:48])
            if d['version']!=r['version']:label+='（版本已變，請重新確認）'
            out.append('| '+ ' | '.join([r['id'],label,'`'+d['version']+'`',d['body'],cell(d['note'])])+' |')
    out+=['',END]
    generated='\n'.join(out)
    if old:
        if BEGIN not in old or END not in old:raise ValueError('Review markers missing; do not overwrite user text')
        result=old[:old.index(BEGIN)]+generated+old[old.index(END)+len(END):]
    else:result='''# 我的教材審閱（全專案一份）

審閱者：本機使用者

只需修改「本文／小檢查／結果／意見」；名稱、ID、版本由 Codex 維護。
結果只用：待審、需修改、核准。意見含直線符號時寫成 \\|，或把較長說明放到表格外。
本文欄涵蓋本節解說、範例及所附示範；小檢查獨立決定，章節綜合題在題目表。

操作：讀網頁 → 在這裡填結果與意見 → 存檔 → 對 Codex 說「請讀取 reviews/USER_REVIEW.md，先檢查版本，再套用我的審閱結果並重新建置」。
存檔不會自動改網頁，也不會自動上傳 GitHub。只有明確標「核准」且版本一致的項目才能正式核准。填「需修改」會繼續待審，由 Codex 查核及修訂。
如果版本已變，原決定會保留但不能套用；請先重新試讀，讓 Codex 更新版本欄後再做決定。已核准頁若要修改，請寫需修改與原因，保留原核准版並另建修訂草稿。
本檔為本機個人紀錄，不進 Git／公開 ZIP；請自行另外備份。

'''+generated+'\n\n## 其他補充（此區會保留）\n\n'
    p.parent.mkdir(parents=True,exist_ok=True);p.write_text(result,encoding='utf-8')
    for r in inv.values():versions['versions'].setdefault(r['id'],{})[r['version']]={'sha256':r['hash'],'kind':r['kind']}
    write(root/VERSIONS,versions);return inv
def plan(root=ROOT):
    inv=inventory(root);p=root/LEDGER
    if not p.exists():raise ValueError('Run review.py --sync first')
    decisions=parse(p.read_text(encoding='utf-8'));versions=load(root/VERSIONS);items=[]
    for identifier,d in decisions.items():
        if identifier not in inv:raise ValueError('Unknown review ID: '+identifier)
        r=inv[identifier];record=versions['versions'].get(identifier,{}).get(d['version'])
        stale=not record or record['sha256']!=r['hash'];actions=[]
        if d['body']=='核准' and r['meta']['status']!='approved':actions.append('approve-'+r['kind'])
        if d['check']=='核准' and r.get('check') and r['check']['status']!='approved':
            if d['body']!='核准' and r['meta']['status']!='approved':raise ValueError('Approve the lesson before its check: '+identifier)
            actions.append('approve-check')
        if 'approve-question' in actions:
            parent=inv[r['meta']['lesson']]
            if parent['meta']['status']!='approved' and decisions.get(parent['id'],{}).get('body')!='核准':raise ValueError('Approve the related lesson before its exercise: '+identifier)
        if stale and actions:raise ValueError('Stale approval; reread and refresh the review version: '+identifier)
        if actions:
            sources={x['id']:x for x in load(root/'sources/registry.json')['sources']}
            if any(sid not in sources or not sources[sid].get('public_use_allowed') for sid in r['meta'].get('sources',[])):raise ValueError('Source rights must be cleared before approval: '+identifier)
        items.append({**d,'actions':actions,'stale':stale,'needs_changes':d['body']=='需修改' or d['check']=='需修改'})
    return inv,items
def apply(root=ROOT):
    inv,items=plan(root);text=(root/LEDGER).read_text(encoding='utf-8');m=re.search(r'^審閱者：[ \t]*([^\r\n]+)$',text,re.M);reviewer=m[1].strip() if m else ''
    if not reviewer:raise ValueError('Review author is required')
    stamp=datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds');changes=[]
    def approve(obj,r):return {**obj,'status':'approved','reviewed_by':reviewer,'reviewed_at':stamp,'review_note':'依本機審閱表明確核准，版本 '+r['version'],'reviewed_content_sha256':r['hash']}
    # All decisions and versions have been checked before any curriculum write.
    for item in items:
        r=inv[item['id']]
        if 'approve-lesson' in item['actions']:
            source=root/r['path'];target=root/'wiki/lessons'/r['book']/(r['id']+'.md')
            if target.exists():raise ValueError('Approved target already exists: '+r['id'])
    # Preflight every JSON target before moving any lesson.
    for item in items:
        r=inv[item['id']]
        for action in item['actions']:
            if action not in ['approve-check','approve-question']:continue
            q=r['check'] if action=='approve-check' else r['meta'];dest=root/'questions/checks.json' if action=='approve-check' else root/'questions/exercises'/(r['book']+'.json')
            if dest.exists() and any(x['id']==q['id'] for x in load(dest)):raise ValueError('Approved JSON ID already exists: '+q['id'])
    for item in items:
        r=inv[item['id']]
        if 'approve-lesson' in item['actions']:
            source=root/r['path'];target=root/'wiki/lessons'/r['book']/(r['id']+'.md');target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text('---\n'+json.dumps(approve(r['meta'],r),ensure_ascii=False,indent=2)+'\n---\n\n'+r['body'].lstrip(),encoding='utf-8');source.unlink();changes.append(r['id'])
    # JSON items are moved individually, preserving all unrelated draft decisions.
    check_ids={inv[i['id']]['check']['id'] for i in items if 'approve-check' in i['actions']}
    question_ids={i['id'] for i in items if 'approve-question' in i['actions']}
    for rel,targets in [('drafts/checks.json',check_ids)]+[(p.relative_to(root).as_posix(),question_ids) for p in (root/'drafts/exercises').glob('*.json')]:
        p=root/rel
        if not p.exists():continue
        original=load(p);selected=[q for q in original if q['id'] in targets]
        if not selected:continue
        for q in selected:
            r=inv[q['lesson']] if q['id'] in check_ids else inv[q['id']];dest=root/'questions/checks.json' if q['id'] in check_ids else root/'questions/exercises'/(q['book']+'.json');existing=load(dest) if dest.exists() else []
            if any(x['id']==q['id'] for x in existing):raise ValueError('Approved JSON ID already exists')
            write(dest,existing+[approve(q,r)]);changes.append(q['id'])
        write(p,[q for q in original if q['id'] not in targets])
    if changes:
        log=root/'reviews/REVIEW_LOG.md';log.write_text(log.read_text(encoding='utf-8')+'\n'+stamp+'：依使用者審閱表核准 '+', '.join(changes)+'。個人意見不複製至公開紀錄。\n',encoding='utf-8')
        index=root/'wiki/index.md';index.write_text(index.read_text(encoding='utf-8')+'\n\n## '+stamp+' 核准更新\n\n'+', '.join(changes)+'\n',encoding='utf-8')
        changelog=root/'logs/log.md';changelog.write_text(changelog.read_text(encoding='utf-8')+'\n'+stamp+'：套用審閱表，核准 '+str(len(changes))+' 個項目；未發布。\n',encoding='utf-8')
    sync(root);return changes
def main():
    p=argparse.ArgumentParser();g=p.add_mutually_exclusive_group();g.add_argument('--sync',action='store_true');g.add_argument('--apply',action='store_true');args=p.parse_args()
    try:
        if args.sync:print('REVIEW LEDGER SYNCED:',len(sync()),'rows; curriculum unchanged')
        elif args.apply:print('APPLIED:',', '.join(apply()) or 'no new approvals')
        else:
            _,items=plan();print('REVIEW PLAN:',sum(bool(i['actions']) for i in items),'approval rows,',sum(i['needs_changes'] for i in items),'change requests; no files changed')
    except (ValueError,KeyError) as e:print('REVIEW ERROR:',e,file=sys.stderr);return 1
    return 0
if __name__=='__main__':raise SystemExit(main())
