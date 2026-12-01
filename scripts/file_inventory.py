"""Build-time book file inventory; never scans a reader's filesystem from HTML."""
def book_files(root,registry,versions,approved=False):
    result={}
    for b in registry['books']:
        rows=[]
        for name in b.get('files',[]):
            p=root/'raw'/name
            rows.append(dict(path='raw/'+name,kind='raw',bytes=p.stat().st_size if p.exists() else None,presentAtBuild=p.exists()))
        if not approved:
            paths=sorted({r['path'] for r in versions.values() if r['book']==b['id']})
            for rel in paths:
                p=root/rel
                rows.append(dict(path=rel,kind='curriculum',bytes=p.stat().st_size,presentAtBuild=True))
        result[b['id']]=rows
    return result
