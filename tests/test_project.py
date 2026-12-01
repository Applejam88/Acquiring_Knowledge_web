from pathlib import Path
import importlib.util, json, re, tempfile, unittest, zipfile
from unittest.mock import patch

ROOT=Path(__file__).resolve().parents[1]
spec=importlib.util.spec_from_file_location('wiki_build',ROOT/'scripts/build.py');build=importlib.util.module_from_spec(spec);spec.loader.exec_module(build)
ps=importlib.util.spec_from_file_location('wiki_package',ROOT/'scripts/package.py');package=importlib.util.module_from_spec(ps);ps.loader.exec_module(package)

class ProjectTests(unittest.TestCase):
    def test_complete_scope_and_all_original_exercises(self):
        d=build.collect();self.assertEqual(len(d['lessons']),49);self.assertEqual(len(d['checks']),49)
        for ch,n in [(1,18),(2,29),(3,31)]:self.assertEqual([q['number'] for q in d['exercises'] if q['book']=='online-statistics' and q['chapter']==ch],list(range(1,n+1)))
        self.assertTrue(all(q['status']=='draft' for q in d['exercises']+d['checks']))
        self.assertTrue(all(len(set(q['hints']))==3 for q in d['exercises']))
        self.assertEqual(len({tuple(q['hints']) for q in d['exercises'] if q['book']=='online-statistics'}),78)

    def test_approved_export_excludes_all_draft_curriculum(self):
        d=build.collect(True);self.assertEqual(d['lessons'],[]);self.assertEqual(d['checks'],[]);self.assertEqual(d['exercises'],[]);self.assertEqual(d['figures'],{});self.assertEqual(d['datasets'],{})

    def test_single_html_has_embedded_content_and_no_local_fetch(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'.work') as t:
            target=Path(t)/'index.html';d,_=build.build(output=target);text=target.read_text(encoding='utf-8')
            self.assertIn('統計在回答什麼問題',text);self.assertNotIn('/*__DATA__*/',text)
            self.assertFalse(re.search(r'<script[^>]+\bsrc=',text));self.assertFalse(re.search(r'<link[^>]+\brel=["\x27]stylesheet',text))
            for name in ['app.js','notes-json.js','graph.js','stats.js','python-trace.js']:self.assertFalse(re.search(r'\bfetch\s*\(', (ROOT/'web'/name).read_text(encoding='utf-8')))
            self.assertIn("connect-src &#x27;none&#x27;",text)
            m=re.search(r'<script id="wiki-data" type="application/json">(.*?)</script>',text,re.S);decoded=json.loads(m[1]);self.assertEqual(len(decoded['exercises']),91)
            self.assertTrue(all(x.startswith('data:image/png;base64,') for x in decoded['figures'].values()))
            self.assertEqual(text.count('<script'),7);self.assertEqual(text.count('</script>'),7)

    def test_markdown_cannot_inject_markup_or_javascript(self):
        text,_=build.markdown('<script>alert(1)</script>\n\n[link](javascript:alert(1))\n\n[[statistics|<img src=x onerror=evil()>]]')
        self.assertNotIn('<script>',text);self.assertNotIn('<img',text);self.assertNotIn('href="javascript:',text);self.assertIn('href="#lesson/statistics"',text)

    def test_every_lesson_has_question_and_clear_source(self):
        d=build.collect();checks={q['lesson'] for q in d['checks']}
        self.assertEqual(checks,{l['id'] for l in d['lessons']})
        for l in d['lessons']:
            self.assertEqual(l['sources'][0],'thinkcspy' if l['book']=='python' else 'online-statistics');self.assertGreater(len(l['text']),450)

    def test_packaging_excludes_raw_notes_and_processing_files(self):
        with tempfile.TemporaryDirectory(dir=ROOT/'.work') as t:
            target=package.package(Path(t)/'project.zip')
            with zipfile.ZipFile(target) as z:
                names=z.namelist();self.assertTrue(any(n.endswith('/AGENTS.md') for n in names));self.assertTrue(any(n.endswith('/index.html') for n in names))
                self.assertFalse(any(any(p in n.split('/') for p in ['raw','private','.work','__pycache__']) for n in names));self.assertFalse(any(n.endswith(('.pdf','.epub','.pyc')) for n in names))
                self.assertFalse(any(n.endswith(('USER_REVIEW.md','review_versions.json')) for n in names))

    def test_source_files_are_unchanged(self):
        import hashlib
        r=build.read_json(ROOT/'sources/registry.json')
        if any(not(ROOT/item['local_path']).exists() for item in r['files'] if item.get('local_status')!='removed-by-user'):self.skipTest('Local raw is absent; public ZIP/Git intentionally excludes original books')
        for item in r['files']:
            f=ROOT/item['local_path']
            if item.get('local_status')=='removed-by-user':self.assertFalse(f.exists());continue
            self.assertEqual(hashlib.sha256(f.read_bytes()).hexdigest(),item['sha256'])

    def test_python_scope_and_license_preservation(self):
        d=build.collect();ls=[l for l in d['lessons'] if l['book']=='python'];qs=[q for q in d['exercises'] if q['book']=='python']
        self.assertEqual(len(ls),17);self.assertEqual({l['source_section'] for l in ls},{f'1.{i}' for i in range(1,7)}|{f'2.{i}' for i in range(1,12)})
        self.assertEqual(sum(q['origin']=='project-original' for q in qs),8);self.assertEqual(sum(q['origin']!='project-original' for q in qs),5)
        x=d['licenses']['python'];self.assertIn('0. PREAMBLE',x['license']);self.assertIn('10. FUTURE REVISIONS',x['license']);self.assertEqual(len(x['license'].splitlines()),320)
        self.assertEqual([s['title'] for s in x['invariants']],['Foreword','Preface','Contributor List']);self.assertEqual(sum(len(s['images']) for s in x['invariants']),14)
        self.assertTrue(all(l['license']=='GFDL-1.1-or-later' for l in ls))

    def test_per_subsection_approval_does_not_publish_linked_drafts(self):
        original=build.parse_page
        def reviewed(p):
            l=original(p)
            if l['id']=='statistics':l.update(status='approved',reviewed_by='test fixture',reviewed_at='2026-11-30',review_note='Isolated test, no file changes')
            return l
        with patch.object(build,'parse_page',reviewed):d=build.collect(True)
        self.assertEqual([l['id'] for l in d['lessons']],['statistics']);self.assertEqual(d['exercises'],[]);self.assertNotIn('href="#lesson/inference"',d['lessons'][0]['html']);self.assertIn('待審，未公開',d['lessons'][0]['html']);self.assertEqual(d['allowedDemos'],[])

    def test_python_single_review_keeps_license_and_limits_demo_menu(self):
        original=build.parse_page
        def reviewed(p):
            l=original(p)
            if l['id']=='py-variables':l.update(status='approved',reviewed_by='test fixture',reviewed_at='2026-11-30',review_note='Isolated fixture')
            return l
        with patch.object(build,'parse_page',reviewed):d=build.collect(True)
        self.assertEqual([l['id'] for l in d['lessons']],['py-variables']);self.assertIn('python',d['licenses']);self.assertEqual(d['allowedDemos'],['binding']);self.assertNotIn('href="#lesson/variables"',d['lessons'][0]['html'])

    def test_code_fences_are_preserved_and_escaped(self):
        s,_=build.markdown('```python\nprint("<script>")\n```');self.assertIn('<pre><code class="language-python">',s);self.assertIn('&lt;script&gt;',s);self.assertNotIn('<script>',s)

    def test_book_chapter_keys_are_unique_without_renaming_legacy_lessons(self):
        d=build.collect();keys=[(c['book'],c['number']) for c in d['chapters']];self.assertEqual(len(keys),len(set(keys)));self.assertIn(('python',1),keys);self.assertIn(('online-statistics',1),keys)
        original_ids={'statistics','importance','descriptive','inference','variables','percentiles','measurement','distributions','summation','linear','logarithms','literacy-one'}
        self.assertTrue(original_ids.issubset({l['id'] for l in d['lessons']}))

if __name__=='__main__':unittest.main()
