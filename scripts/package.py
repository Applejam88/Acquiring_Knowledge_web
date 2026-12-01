"""Package explicit public project paths. Never include raw files or user notes."""
from pathlib import Path
import zipfile
ROOT=Path(__file__).resolve().parents[1]
ALLOWED=['AGENTS.md','README.md','LICENSE','THIRD_PARTY_NOTICES.md','VALIDATION.md','.gitignore','index.html','sources','drafts','wiki','questions','templates','reviews','logs','scripts','tests','web','dist']
def included(relative):
    p=Path(relative)
    return p.parts[0] in ALLOWED and not any(x in {'raw','private','.work','__pycache__','.git','node_modules'} for x in p.parts) and p.as_posix() not in ['reviews/USER_REVIEW.md','reviews/review_versions.json'] and p.suffix.lower() not in ['.pyc','.pdf','.epub']
def package(destination=None):
    destination=Path(destination) if destination else ROOT.parent/'learning-llm-wiki-v2.zip'
    with zipfile.ZipFile(destination,'w',zipfile.ZIP_DEFLATED) as z:
        for name in ALLOWED:
            p=ROOT/name
            for f in ([p] if p.is_file() else p.rglob('*')):
                if f.is_file() and included(f.relative_to(ROOT)):
                    z.write(f,'learning-wiki-v2/'+f.relative_to(ROOT).as_posix())
    print(destination);return destination
if __name__=='__main__':package()
