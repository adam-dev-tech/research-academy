"""Optional, local-only integration into the verified GitHub base. No network or Git writes."""
import argparse
import hashlib
import shutil
from pathlib import Path

BASE_SHA = '8b9276b17d3853ee86047126e336235cfa2c897e'
ANCHOR = b'<nav id="main-nav" aria-label="Main navigation"></nav>'
LINK = b'\n  <a class="nav-link" href="v3-study-planner/index.html">V3 Study design &amp; evidence planner</a>'

def git_blob_sha(content):
    return hashlib.sha1(b'blob '+str(len(content)).encode()+b'\0'+content).hexdigest()

def patch(content):
    if content.count(ANCHOR) != 1 or LINK in content:
        raise ValueError('Expected navigation anchor not found exactly once, or already patched.')
    return content.replace(ANCHOR, ANCHOR+LINK, 1)

def install(root):
    index = root / 'index.html'
    content = index.read_bytes()
    if git_blob_sha(content) != BASE_SHA:
        raise ValueError('Base differs from the verified GitHub version. No files changed. Use the manual link instead.')
    patched = patch(content)
    backup = root / 'index.html.before-study-planner'
    target = root / 'v3-study-planner'
    if backup.exists() or target.exists():
        raise ValueError('Backup or module folder already exists. No files changed.')
    shutil.copytree(Path(__file__).resolve().parent / 'v3-study-planner', target)
    backup.write_bytes(content)
    index.write_bytes(patched)
    print('Added one link and copied the module. Original index backed up. No network or Git operations performed.')

if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('repo',type=Path,help='Path to local Research Academy checkout')
    args=parser.parse_args()
    try: install(args.repo)
    except (OSError,ValueError) as exc: parser.exit(1,f'{exc}\n')
