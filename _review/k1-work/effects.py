import os, re, sys, json, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = sys.argv[1]
import importlib.util
spec = importlib.util.spec_from_file_location('m', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'import_matrix.py'))
EXTS = ('.ts', '.js', '.mjs', '.cjs')
PATS = {
 'SPAWN': re.compile(r"\b(spawn|spawnSync|execFile|execFileSync|detachChild|crossSpawn)\s*\("),
 'HTTP_CLIENT': re.compile(r"\bfetch\s*\(|https?\.request\s*\("),
 'HTTP_SERVER': re.compile(r"createServer\s*\("),
 'GIT_CMD': re.compile(r"simple-git|simpleGit|['\"]git['\"]\s*,"),
 'FS_WRITE': re.compile(r"writeFile|writeFileSync|outputFile|fs\.write|fse?\.write|ensureDir|copyFile|appendFile"),
}
res = collections.defaultdict(lambda: collections.Counter())
examples = collections.defaultdict(list)
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in {'node_modules','dist','.git','website'}]
    for f in fn:
        if not f.endswith(EXTS): continue
        full = os.path.join(dp, f); rel = os.path.relpath(full, ROOT)
        if '__tests__' in rel or '.test.' in rel or 'test/' in rel or 'testing' in rel: continue
        try: text = open(full, encoding='utf-8', errors='ignore').read()
        except Exception: continue
        for k, p in PATS.items():
            if p.search(text):
                res[k][rel.split('/')[0] if not rel.startswith('src/') else 'src/' + (rel.split('/')[1] if rel.count('/')>1 else '')] += 1
                if len(examples[k]) < 40: examples[k].append(rel)
out = {k: dict(v.most_common(25)) for k, v in res.items()}
print(json.dumps(out, indent=1))
