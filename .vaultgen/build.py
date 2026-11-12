import sys, os, shutil, glob, importlib, json
sys.path.insert(0, os.path.dirname(__file__))
import core, records, sources

OUT = '/home/user/vault_out/Berk Aero'

sources.build()
records.build_all()
MODULES = sorted(os.path.basename(p)[:-3] for p in glob.glob(os.path.dirname(__file__) + '/c_*.py'))
for m in MODULES:
    importlib.import_module(m)
records.finish()
# content modules may register EXTRA after finish? no: they register at import time.
core.resolve_aliases()
core.autolink_all()
core.write_all(OUT)

# assets and pdfs
A = os.path.join(OUT, 'assets')
os.makedirs(A, exist_ok=True)
for f in glob.glob(os.path.dirname(os.path.abspath(__file__)) + '/assets/*'):
    shutil.copy(f, A)
P = os.path.join(OUT, '70 Sources', 'Library PDFs')
os.makedirs(P, exist_ok=True)
for title, pdf, *_ in sources.LIB:
    src = '/mnt/project-files/' + pdf
    dst = os.path.join(P, pdf.split('/', 1)[1])
    if os.path.exists(src) and '--nopdf' not in sys.argv:
        shutil.copy(src, dst)
    elif not os.path.exists(dst):
        open(dst, 'wb').close()

broken, _, inbound, outbound = core.check_links(OUT)
orph = [t for t in core.NOTES if inbound[t] == 0]
print('notes', len(core.NOTES), 'broken', len(broken), 'orphans', len(orph))
for (s, t), c in list(broken.items())[:60]:
    print('  BROKEN', s, '->', t)
print('orphans sample', orph[:40])
json.dump({'broken': [list(k) for k in broken], 'orphans': orph}, open(os.path.dirname(os.path.abspath(__file__)) + '/check.json', 'w'), indent=1)

# graph colour groups (keeps bro's other graph settings)
def rgb(h): return int(h.lstrip('#'), 16)
G = {"collapse-filter": True, "search": "", "showTags": False, "showAttachments": False, "hideUnresolved": False, "showOrphans": True,
     "collapse-color-groups": False, "colorGroups": [], "collapse-display": True, "showArrow": False, "textFadeMultiplier": 0,
     "nodeSizeMultiplier": 1, "lineSizeMultiplier": 1, "collapse-forces": True, "centerStrength": 0.518713248970312,
     "repelStrength": 10, "linkStrength": 1, "linkDistance": 250, "scale": 1, "close": True}
GROUPS = [('tag:#moc', '#ffffff'), ('tag:#board OR tag:#system', '#ffd400'), ('tag:#calculation', '#ff4fd8'), ('tag:#alternative', '#ff3b3b'),
          ('tag:#part', '#ff9a1f'), ('tag:#finding', '#c0392b'), ('tag:#decision OR tag:#deviation', '#2ecc71'), ('tag:#change', '#16a085'),
          ('tag:#requirement', '#3498db'), ('tag:#verification', '#5dade2'), ('tag:#unknown', '#95a5a6'),
          ('tag:#source OR tag:#rule', '#9b59b6'), ('tag:#concept', '#00d0ff')]
G['colorGroups'] = [{"query": q, "color": {"a": 1, "rgb": rgb(c)}} for q, c in GROUPS]
os.makedirs(os.path.join(OUT, '.obsidian'), exist_ok=True)
json.dump(G, open(os.path.join(OUT, '.obsidian', 'graph.json'), 'w'), indent=2)
