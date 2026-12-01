"""Build a file://-safe single HTML using only Python's standard library."""
from pathlib import Path
import argparse, base64, html, json, re, sys, hashlib

ROOT=Path(__file__).resolve().parents[1]
REQUIRED={'id','title','chapter','pages','source_section','status','subject','summary','tags','sources','updated','origin','order','related','book','license'}

def read_json(p):return json.loads(p.read_text(encoding='utf-8'))
def parse_page(p):
    t=p.read_text(encoding='utf-8');m=re.fullmatch(r'---\s*\n(.*?)\n---\s*\n(.*)',t,re.S)
    if not m:raise ValueError(f'{p.name}: missing JSON front matter')
    meta=json.loads(m[1]);missing=REQUIRED-meta.keys()
    if missing:raise ValueError(f'{p.name}: missing {sorted(missing)}')
    if not re.fullmatch(r'[a-z][a-z0-9-]*',meta['id']):raise ValueError(f'{p.name}: invalid ID')
    if meta['status'] not in ['draft','approved']:raise ValueError(f'{p.name}: invalid status')
    if meta['status']=='approved' and not all(str(meta.get(k,'')).strip() for k in ['reviewed_by','reviewed_at','review_note']):raise ValueError(f'{p.name}: approval record required')
    meta['body']=m[2];meta['path']=str(p.relative_to(ROOT)).replace('\\','/');return meta

def inline(t):
    t=html.escape(t,quote=True)
    t=re.sub(r'`([^`]+)`',r'<code>\1</code>',t)
    t=re.sub(r'\[\[([a-z0-9-]+)\|([^\]]+)\]\]',r'<a href="#lesson/\1">\2</a>',t)
    t=re.sub(r'\*\*([^*]+)\*\*',r'<strong>\1</strong>',t)
    # External Markdown links: only explicit HTTPS, no executable/raw HTML.
    t=re.sub(r'\[([^\]]+)\]\((https://[^\s)]+)\)',r'<a href="\2" target="_blank" rel="noopener">\1</a>',t)
    return t

def markdown(text):
    out=[];para=[];heads=[];index=0;code=None;lang=''
    def flush():
        if para:out.append('<p>'+inline('\n'.join(para)).replace('\n','<br>')+'</p>');para.clear()
    for line in text.splitlines():
        if line.startswith('```'):
            flush()
            if code is None:code=[];lang=line[3:].strip()
            else:out.append('<pre><code class="language-'+html.escape(lang)+'">'+html.escape('\n'.join(code))+'</code></pre>');code=None
            continue
        if code is not None:code.append(line);continue
        if not line.strip():flush();continue
        m=re.match(r'^(#{1,3}) (.+)$',line)
        if m:
            flush();level=len(m[1]);index+=1;anchor='section-'+str(index);out.append(f'<h{level} id="{anchor}">{inline(m[2])}</h{level}>')
            if level==2:heads.append(dict(id=anchor,text=m[2]))
        else:para.append(line)
    if code is not None:raise ValueError('unclosed code fence')
    flush();return '\n'.join(out),heads

def collect(approved=False):
    import sys
    sys.path.insert(0,str(ROOT/'scripts'))
    from catalog import collect_catalog
    return collect_catalog(ROOT,parse_page,markdown,approved)

def build(approved=False,output=None):
    data=collect(approved);template=(ROOT/'web/template.html').read_text(encoding='utf-8')
    parts={'CSS':(ROOT/'web/styles.css').read_text(encoding='utf-8'),'DATA':json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<','\\u003c').replace('>','\\u003e').replace('&','\\u0026'),'STATS':(ROOT/'web/stats.js').read_text(encoding='utf-8'),'GRAPH':(ROOT/'web/graph.js').read_text(encoding='utf-8'),'APP':(ROOT/'web/app.js').read_text(encoding='utf-8')}
    parts['CSS']+='\n'+(ROOT/'web/multibook.css').read_text(encoding='utf-8')
    parts['TRACE']=(ROOT/'web/python-trace.js').read_text(encoding='utf-8') if data['allowedDemos'] else 'const PythonTrace=null;'
    vendor=ROOT/'web/vendor';manifest=read_json(vendor/'manifest.json')
    for name,key in [('three-0.160.1.min.js','sha256'),('three-LICENSE.txt','license_sha256')]:
        if hashlib.sha256((vendor/name).read_bytes()).hexdigest()!=manifest[key]:raise ValueError('Bundled Three.js integrity mismatch')
    parts['THREE']='/*\n'+(vendor/'three-LICENSE.txt').read_text(encoding='utf-8')+'\n*/\n'+(vendor/'three-0.160.1.min.js').read_text(encoding='utf-8')
    parts['NOTES']='\n'.join((ROOT/'web'/name).read_text(encoding='utf-8') for name in ['notes-json.js','notes-folder.js'])
    for key,value in parts.items():template=template.replace('/*__'+key+'__*/',value)
    hashes=["'sha256-"+base64.b64encode(hashlib.sha256(m.group(1).encode('utf-8')).digest()).decode()+"'" for m in re.finditer(r'<script[^>]*>(.*?)</script>',template,re.S)]
    policy="default-src 'none'; script-src "+' '.join(hashes)+"; style-src 'unsafe-inline'; img-src data:; connect-src 'none'; object-src 'none'; base-uri 'none'; form-action 'none'; frame-src 'none'"
    template=template.replace('<!-- CONTENT_SECURITY_POLICY -->','<meta http-equiv="Content-Security-Policy" content="'+html.escape(policy,quote=True)+'"><meta name="referrer" content="no-referrer">')
    if re.search(r'/\*__[A-Z]+__\*/',template):raise ValueError('unreplaced template marker')
    targets=[Path(output)] if output else [ROOT/'index.html',ROOT/'dist/index.html']
    for target in targets:target.parent.mkdir(parents=True,exist_ok=True);target.write_text(template,encoding='utf-8')
    return data,targets

def main():
    a=argparse.ArgumentParser();a.add_argument('--check',action='store_true');a.add_argument('--approved-only',action='store_true');a.add_argument('--output',type=Path);args=a.parse_args()
    try:
        if args.check:d=collect(args.approved_only);print(f"VALID: {len(d['lessons'])} lessons, {len(d['exercises'])} practice questions, {len(d['checks'])} original checks")
        else:
            d,targets=build(args.approved_only,args.output);print(f"BUILT {'approved-only' if args.approved_only else 'draft preview'}: "+', '.join(str(p) for p in targets))
    except (ValueError,KeyError,TypeError,json.JSONDecodeError) as e:print('VALIDATION ERROR:',e,file=sys.stderr);return 1
    return 0
if __name__=='__main__':raise SystemExit(main())
