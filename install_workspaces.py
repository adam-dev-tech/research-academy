"""Install both V3 workspaces locally without changing original lessons or publishing."""
import argparse, hashlib, shutil, tempfile
from pathlib import Path
from install import BASE_SHA, ANCHOR, LINK, git_blob_sha
HERE = Path(__file__).resolve().parent
HUB = b'\n  <a class="nav-link" href="v3-workspaces/index.html">V3 Thesis workspaces</a>'
MODULES = ('v3-study-planner','v3-literature-studio','v3-workspaces')

def patched(content, expected=BASE_SHA):
    original=content.replace(LINK,b'',1) if content.count(LINK)==1 else content
    if git_blob_sha(original)!=expected or original.count(ANCHOR)!=1:
        raise ValueError('Unknown base; no change. Follow manual installation in README.')
    if HUB in original: raise ValueError('Hub already linked.')
    return original.replace(ANCHOR, ANCHOR+HUB,1)

def install(root):
    index=root/'index.html'; content=index.read_bytes(); result=patched(content)
    backup=root/'index.html.before-v3-workspaces'
    if backup.exists(): raise ValueError('Backup already exists.')
    copy=[]
    for name in MODULES:
        dest=root/name
        if dest.exists():
            src=HERE/name
            if not dest.is_dir() or any(not (dest/f.relative_to(src)).is_file() or (dest/f.relative_to(src)).read_bytes()!=f.read_bytes() for f in src.rglob('*') if f.is_file()):
                raise ValueError(f'Existing module differs: {name}; review manually.')
        else: copy.append(name)
    created=[]; replaced=False
    try:
        backup.write_bytes(content)
        for name in copy:
            created.append(root/name); shutil.copytree(HERE/name,root/name)
        with tempfile.NamedTemporaryFile(dir=root,delete=False) as f:
            tmp=Path(f.name); f.write(result)
        try: tmp.replace(index); replaced=True
        finally: tmp.unlink(missing_ok=True)
    except Exception:
        if replaced: index.write_bytes(content)
        for d in created: shutil.rmtree(d,ignore_errors=True)
        backup.unlink(missing_ok=True); raise
    print('Installed V3 workspaces locally. Original index backed up. No Git or network actions.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('repo',type=Path);args=p.parse_args()
    try: install(args.repo)
    except (ValueError,OSError) as e: p.exit(1,str(e)+'\n')
