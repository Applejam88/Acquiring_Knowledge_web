"""Read-only local inventory. The report is private; never stages or uploads files."""
from pathlib import Path
import subprocess,json
from package import ROOT,included
def audit(root=ROOT):
    rows=[]
    for p in sorted(root.rglob('*')):
        if not p.is_file():continue
        rel=p.relative_to(root)
        if any(x in {'.git','.work','__pycache__','node_modules'} for x in rel.parts):continue
        rows.append(dict(path=rel.as_posix(),bytes=p.stat().st_size,package=included(rel)))
    tracked=[];staged=[];git_status='未找到 Git 儲存庫，或 Git 無法執行。'
    try:
        prefix=subprocess.run(['git','rev-parse','--show-prefix'],cwd=root,capture_output=True,check=True,text=True,encoding='utf-8').stdout.strip()
        for args,target in [(['ls-files','-z'],tracked),(['diff','--cached','--name-only','-z'],staged)]:
            result=subprocess.run(['git',*args],cwd=root,capture_output=True,check=True).stdout.decode('utf-8').split('\0');target.extend(x for x in result if x)
        git_status='已讀取 Git 追蹤與暫存清單（專案在儲存庫中的路徑：'+(prefix or '根目錄')+'）。未變更 Git 狀態。'
    except (OSError,subprocess.CalledProcessError):pass
    report=['# 本機檔案與 GitHub 上傳前清單','','本報告只讀取檔案與 Git 狀態，未上傳。ZIP 規則與 Git 追蹤清單分開看；忽略規則不會取消既有追蹤。','',git_status,'','## 可放入公開 ZIP 的檔案','','| 相對路徑 | 位元組 |','|---|---:|']
    report+=['| `'+r['path'].replace('|','\\|')+'` | '+str(r['bytes'])+' |' for r in rows if r['package']]
    report+=['','## 排除於公開 ZIP 的檔案','','工作暫存、Git 內部檔案與套件快取不逐一列出。','']+['- `'+r['path']+'`' for r in rows if not r['package']]
    report+=['','## Git 已追蹤清單','']+(['- `'+x+'`' for x in tracked] or ['（無，或尚未建立儲存庫）'])
    report+=['','## Git 暫存清單：下次提交的檔名','']+(['- `'+x+'`' for x in staged] or ['（無，或尚未建立儲存庫）'])
    report+=['','提交前逐一確認上述清單沒有 raw、PDF／EPUB、個人審閱表、review_versions.json、private、.work 或筆記匯出檔。也要檢查暫存內容與既有提交紀錄；這份檔名清單不會檢查提交歷史或代替人工授權判斷。','']
    target=root/'.work';target.mkdir(exist_ok=True);(target/'upload-audit.md').write_text('\n'.join(report),encoding='utf-8');(target/'upload-audit.json').write_text(json.dumps(dict(files=rows,tracked=tracked,staged=staged,gitStatus=git_status),ensure_ascii=False,indent=2),encoding='utf-8')
    return rows
if __name__=='__main__':
    rows=audit();print('AUDIT:',sum(r['package'] for r in rows),'package files;',sum(not r['package'] for r in rows),'excluded; .work/upload-audit.md')
