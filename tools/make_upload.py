"""Collect every file changed since the last GitHub upload into one folder, ready to drag into GitHub.

Usage:  python3 tools/make_upload.py <label> [--since 2026-12-12T20:19:20Z]

Creates _github_upload/<YYYY-MM-DD_HHMM>_<label>/ with the changed files in the same sub-folders as the project
(index.html at the top, tests/..., tools/..., banks/...), plus FILES.txt listing them. On GitHub: Add file ->
Upload files, open the new folder, select everything inside it (Ctrl+A) and drag it onto the page, then commit.
The time of this run is saved in _github_upload/.last_upload so the next run picks up only newer changes.
Backups, build outputs, caches and reference material are never included."""
import os, sys, shutil, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '_github_upload')
MARK = os.path.join(OUT, '.last_upload')
SKIP_DIRS = {'backups', '_github_upload', '__pycache__', 'node_modules', 'Non App Folders', '.git'}
SKIP_FILES = {'CONTENT_RIGHTS.md', 'academy_build.html', 'index LIVE.html', 'index_backup_2026-12-01_before-academy.html'}

def skip(rel):
    parts = rel.split(os.sep)
    if any(p in SKIP_DIRS for p in parts[:-1]): return True
    name = parts[-1]
    return (name in SKIP_FILES or name.endswith('.pyc') or name.startswith('index_backup_')
            or name.startswith('baseline_index') or '.pre-' in name or name.startswith('.'))

def main():
    args = sys.argv[1:]
    label = next((a for a in args if not a.startswith('--') and not a[:4].isdigit()), 'changes')
    since = None
    if '--since' in args:
        since = datetime.datetime.fromisoformat(args[args.index('--since') + 1].replace('Z', '+00:00')).timestamp()
    elif os.path.exists(MARK):
        since = float(open(MARK).read().strip())
    if since is None:
        sys.exit('No previous upload recorded; pass --since <ISO time of your last GitHub upload>.')
    files = []
    for d, dirs, names in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for n in names:
            p = os.path.join(d, n); rel = os.path.relpath(p, ROOT)
            if not skip(rel) and os.path.getmtime(p) > since: files.append(rel)
    files.sort()
    if not files: print('Nothing changed since the last upload.'); return
    stamp = datetime.datetime.now().strftime('%Y-%m-%d_%H%M')
    dest = os.path.join(OUT, f'{stamp}_{label}')
    for rel in files:
        os.makedirs(os.path.dirname(os.path.join(dest, rel)) or dest, exist_ok=True)
        shutil.copy2(os.path.join(ROOT, rel), os.path.join(dest, rel))
    total = sum(os.path.getsize(os.path.join(ROOT, r)) for r in files)
    with open(os.path.join(OUT, f'{stamp}_{label}_FILES.txt'), 'w') as f:
        f.write(f'Upload {stamp} ({label}): {len(files)} files, {total / 1e6:.1f} MB\n')
        f.write('GitHub: Add file -> Upload files; open the folder, select everything inside it, drag it in, commit.\n\n')
        f.write('\n'.join(files) + '\n')
    os.makedirs(OUT, exist_ok=True)
    open(MARK, 'w').write(str(datetime.datetime.now().timestamp()))
    print(f'{len(files)} files ({total / 1e6:.1f} MB) -> {os.path.relpath(dest, ROOT)}')
    for r in files: print('  ' + r)

if __name__ == '__main__':
    main()
