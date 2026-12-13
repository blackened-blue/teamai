import os, re, sys, json, collections
ROOT = sys.argv[1]
EXTS = ('.ts', '.js', '.mjs', '.cjs', '.tsx')
SKIP_DIRS = {'node_modules', 'dist', '.git'}
COMP_NAMES = [
 'CLI core', 'Resource sync', 'Workflow engine', 'Dashboard', 'Hooks', 'Git providers',
 'Codebase knowledge', 'Sessions and scoring', 'Tool adapters', 'Runtimes',
 'Default resources', 'Shared utilities', 'Dev and verification']
def comp_of_path(rel):
    r = rel
    if r.startswith('packages/'):
        p = r.split('/')[1]
        if p == 'provider-core': return 'Git providers'
        if p.startswith('tool-'): return 'Tool adapters'
        if p.startswith('runtime-'): return 'Runtimes'
        if p == 'shared': return 'Shared utilities'
        return 'Shared utilities'
    if r.startswith('runtimes/') or r.startswith('sandboxes/'): return 'Runtimes'
    if r.startswith('skills/') or r.startswith('skill-data/') or r.startswith('rules/') or r.startswith('agents/') or r.startswith('workflows/') or r.startswith('drivers/') or r.startswith('scorers/') or r.startswith('hooks/') or r.startswith('examples/'):
        return 'Hooks' if r.startswith('hooks/') else 'Default resources'
    if r.startswith('scripts/') or r.startswith('oxlint-plugin-teamai/') or r.startswith('.github/') or r.startswith('website/') or r.startswith('docs/') or re.match(r'vitest.*|tsup.config.ts', r):
        return 'Dev and verification'
    if r.startswith('src/'):
        s = r[4:]
        if s.startswith('workflow/') or re.match(r'workflow[-.]', s): return 'Workflow engine'
        if s.startswith('dashboard'): return 'Dashboard'
        if s.startswith('resources/') or re.match(r'(pull|push)', s): return 'Resource sync'
        if re.match(r'hook|.*-hooks\.ts$|builtin-hooks', s): return 'Hooks'
        if s.startswith('providers/'): return 'Git providers'
        if s.startswith('wiki-engine/') or re.match(r'(import|codebase)', s): return 'Codebase knowledge'
        if s.startswith('session') or re.match(r'score|scorers/', s) or s.startswith('token-usage') or s.startswith('benchmark'): return 'Sessions and scoring'
        if re.match(r'tool|launch-registry|tools', s) or s.startswith('launch'): return 'Tool adapters'
        if s.startswith('utils/'): return 'Shared utilities'
        return 'CLI core'
    return None
pat = re.compile(r"""(?:from\s+|import\s*\(\s*|import\s+|require\s*\(\s*)['"]([^'"]+)['"]""")
edges = collections.Counter()
examples = collections.defaultdict(list)
files_per = collections.Counter()
for dp, dn, fn in os.walk(ROOT):
    dn[:] = [d for d in dn if d not in SKIP_DIRS]
    for f in fn:
        if not f.endswith(EXTS): continue
        full = os.path.join(dp, f)
        rel = os.path.relpath(full, ROOT)
        if rel.startswith('website/') or '__tests__' in rel or '.test.' in rel or '.spec.' in rel or '/test/' in rel or 'testing' in rel.split('/')[-1]: 
            continue
        src = comp_of_path(rel)
        if src is None: continue
        files_per[src] += 1
        try: text = open(full, encoding='utf-8', errors='ignore').read()
        except Exception: continue
        for m in pat.finditer(text):
            spec = m.group(1)
            target = None
            if spec.startswith('.'):
                tgt = os.path.normpath(os.path.join(os.path.dirname(rel), spec))
                tgt = re.sub(r'\.(js|ts)$', '', tgt)
                if tgt.startswith('..'): continue
                target = comp_of_path(tgt + '.ts')
            elif spec.startswith('@teamai/'):
                pkg = '/'.join(spec.split('/')[:2])
                name = pkg.split('/')[1]
                target = comp_of_path('packages/' + name + '/index.ts')
            if target and target != src:
                edges[(src, target)] += 1
                if len(examples[(src, target)]) < 2: examples[(src, target)].append(f"{rel}")
out = {'files_per_component': files_per, 'edges': {f"{a} -> {b}": c for (a, b), c in edges.items()}, 'examples': {f"{a} -> {b}": v for (a, b), v in examples.items()}}
print(json.dumps(out, indent=1, default=dict))
