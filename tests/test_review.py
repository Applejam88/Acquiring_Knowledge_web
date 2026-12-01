"""Review mutations are tested only in disposable project copies, never real lessons."""
from pathlib import Path
import sys,tempfile,shutil,json,unittest
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/'scripts'))
import review
class ReviewTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=ROOT/'.work');self.root=Path(self.tmp.name)
        for name in ['drafts','wiki','questions','reviews','sources','web','logs']:
            shutil.copytree(ROOT/name,self.root/name,ignore=shutil.ignore_patterns('USER_REVIEW.md','review_versions.json'))
        review.sync(self.root)
    def tearDown(self):self.tmp.cleanup()
    def edit(self,identifier,body='核准',check=None,note='test fixture'):
        p=self.root/review.LEDGER;lines=p.read_text(encoding='utf-8').splitlines()
        for i,line in enumerate(lines):
            if line.startswith('| '+identifier+' |'):
                cells=line.split(' | ');cells[3]=body
                if check:cells[4]=check
                cells[-1]=note+' |';lines[i]=' | '.join(cells);break
        else:self.fail('row not found')
        p.write_text('\n'.join(lines)+'\n',encoding='utf-8')
    def test_sync_preserves_decisions_and_user_notes_without_approving(self):
        self.edit('statistics',body='需修改',note='需要多一個例子');p=self.root/review.LEDGER;p.write_text(p.read_text(encoding='utf-8')+'自訂補充\n',encoding='utf-8');review.sync(self.root)
        self.assertIn('自訂補充',p.read_text(encoding='utf-8'));self.assertEqual(review.parse(p.read_text(encoding='utf-8'))['statistics']['note'],'需要多一個例子')
        self.assertEqual(review.inventory(self.root)['statistics']['meta']['status'],'draft')
    def test_stale_approval_is_rejected_before_any_curriculum_move(self):
        self.edit('statistics');r=review.inventory(self.root)['statistics'];p=self.root/r['path'];p.write_text(p.read_text(encoding='utf-8')+'\n教材已變更\n',encoding='utf-8')
        with self.assertRaisesRegex(ValueError,'Stale approval'):review.apply(self.root)
        self.assertTrue(p.exists());self.assertFalse((self.root/'wiki/lessons/online-statistics/statistics.md').exists())
    def test_apply_moves_only_explicit_current_lesson_check_and_exercise(self):
        self.edit('descriptive',check='核准');self.edit('ch1-q01');changes=review.apply(self.root)
        self.assertEqual(len(changes),3);inv=review.inventory(self.root);self.assertEqual(inv['descriptive']['meta']['status'],'approved');self.assertEqual(inv['descriptive']['check']['status'],'approved');self.assertEqual(inv['ch1-q01']['meta']['status'],'approved')
        self.assertEqual(sum(r['meta']['status']=='approved' for r in inv.values()),2);self.assertEqual(inv['importance']['meta']['status'],'draft')
        from catalog import collect_catalog
        import build
        def parse(p):
            meta,body=review.page(p);return {**meta,'body':body,'path':p.relative_to(self.root).as_posix()}
        d=collect_catalog(self.root,parse,build.markdown,True)
        self.assertEqual([p['id'] for p in d['lessons']],['descriptive']);self.assertEqual([q['id'] for q in d['exercises']],['ch1-q01']);self.assertEqual(len(d['checks']),1);self.assertEqual(d['reviewSummary']['approved'],1)
        self.assertNotIn('需要多一個例子',json.dumps(d,ensure_ascii=False))
    def test_check_or_exercise_needs_its_lesson_approved(self):
        self.edit('statistics',body='待審',check='核准')
        with self.assertRaisesRegex(ValueError,'lesson before its check'):review.plan(self.root)
        self.edit('statistics',body='待審',check='待審');self.edit('ch1-q01')
        with self.assertRaisesRegex(ValueError,'related lesson'):review.plan(self.root)
    def test_version_change_preserves_old_decision_and_flags_rereview(self):
        self.edit('py-variables');before=review.inventory(self.root)['py-variables']['version'];p=self.root/'web/python-trace.js';p.write_text(p.read_text(encoding='utf-8')+'\n// changed demonstration\n',encoding='utf-8');review.sync(self.root)
        text=(self.root/review.LEDGER).read_text(encoding='utf-8');self.assertIn('版本已變，請重新確認',text);self.assertEqual(review.parse(text)['py-variables']['version'],before)
        with self.assertRaisesRegex(ValueError,'Stale approval'):review.plan(self.root)
if __name__=='__main__':unittest.main()
