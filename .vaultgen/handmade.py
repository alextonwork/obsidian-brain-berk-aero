"""Keep hand-made additions that live inside generated folders (bro's study-visuals batch of 2026-11-27).

The repo copy of the vault is the store: each build reads it back and puts these into the new output, so the
nightly rebuild does not delete them.
- '## On our boards' sections of 20 Concepts notes (written by 99 Templates/render-tools/apply_edits.py)
- images/GIFs in assets/ that the generator does not make
- 20 Concepts/_visuals_progress.md and 99 Templates/render-tools/
New hand-made nodes should still go to '90 My notes/Q&A Concepts' (see the vault's CLAUDE.md)."""
import os, re, shutil

SEC = re.compile(r'^## On our boards\n.*?(?=^## |\Z)', re.M | re.S)
VIS = re.compile(r'^## Visual\n.*?(?=^## |\Z)', re.M | re.S)   # flex-crack batch: GIF with a caption

def _insert(t, sec, rx=SEC):
    m = rx.search(t)
    if m:
        return t[:m.start()] + sec + t[m.end():]
    for rx in (r'^## How it works', r'^## '):
        m = re.search(rx, t, re.M)
        if m:
            return t[:m.start()] + sec + t[m.start():]
    return t.rstrip('\n') + '\n\n' + sec

def keep(out, repo='/home/user/obsidian-brain-berk-aero'):
    if not os.path.isdir(os.path.join(repo, '20 Concepts')):
        print('handmade: no repo copy, nothing kept'); return
    kept, lost = 0, []
    base = os.path.join(repo, '20 Concepts')
    for d, _, fs in os.walk(base):
        for f in fs:
            if not f.endswith('.md'):
                continue
            rel = os.path.relpath(os.path.join(d, f), repo)
            t = open(os.path.join(repo, rel), encoding='utf-8').read().replace('\r\n', '\n')
            m, v = SEC.search(t), VIS.search(t)
            if not (m or v):
                continue
            dst = os.path.join(out, rel)
            if not os.path.exists(dst):
                lost.append(rel); continue
            g0 = g = open(dst, encoding='utf-8').read()
            if v and not VIS.search(g):
                vis = v.group(0).rstrip('\n') + '\n\n'
                for img in re.findall(r'!\[\[[^\]]+\]\]', vis):   # the generator writes the bare embed; drop it
                    g = re.sub(r'^' + re.escape(img) + r'\n\n?', '', g, count=1, flags=re.M)
                g = _insert(g, vis, VIS)
            if m:
                sec = m.group(0).rstrip('\n') + '\n\n'
                if sec not in g:
                    g = _insert(g, sec)
            if g != g0:
                open(dst, 'w', encoding='utf-8').write(g)
            kept += 1
    a_src, a_dst = os.path.join(repo, 'assets'), os.path.join(out, 'assets')
    extra = 0
    for f in os.listdir(a_src) if os.path.isdir(a_src) else []:
        if not os.path.exists(os.path.join(a_dst, f)):
            shutil.copy2(os.path.join(a_src, f), a_dst); extra += 1
    p = '20 Concepts/_visuals_progress.md'
    if os.path.exists(os.path.join(repo, p)) and not os.path.exists(os.path.join(out, p)):
        shutil.copy2(os.path.join(repo, p), os.path.join(out, p))
    rt = '99 Templates/render-tools'
    if os.path.isdir(os.path.join(repo, rt)) and not os.path.exists(os.path.join(out, rt)):
        shutil.copytree(os.path.join(repo, rt), os.path.join(out, rt))
    print('handmade: kept', kept, 'board-visual sections,', extra, 'extra assets; lost (note gone):', lost)
