import sys, json, os
sys.path.insert(0, '/home/claude/rt')
from rtlib import *
import giflib as G
import numpy as np
OUT = '/mnt/user-data/outputs'
NOTES = []
def views(tag, board, refs, nets=(), co=(), caps=None, sch=True, d3=True, margin=6.0, side='F', pcb_kw=None, bname=None, sch_refs=None, sch_co=None):
    """Return [(file, caption)]; caps = dict(pcb=..., sch=..., d3=...). Skips views that aren't possible."""
    bname = bname or board; res = []
    caps = caps or {}
    f = '%s_%s_pcb.png' % (tag, bname)
    pcb_view(board, refs, nets, f, margin=margin, callouts=co, side=side, **(pcb_kw or {}))
    res.append((f, caps.get('pcb', '')))
    if sch:
        f = '%s_%s_sch.png' % (tag, bname)
        r = sch_view(board, sch_refs or refs, f, callouts=sch_co or co)
        if r: res.append((f, caps.get('sch', '')))
    if d3:
        f = '%s_%s_3d.png' % (tag, bname)
        r = view3d(board, refs, f, callouts=co, side=side)
        if r: res.append((f, caps.get('d3', '')))
    return res
def note(id, entries, progress):
    NOTES.append(dict(id=id, entries=entries, progress=progress))
def finish(name):
    json.dump({'notes': NOTES}, open('%s/_edits_%s.json' % (OUT, name), 'w'), ensure_ascii=False, indent=1)
    files = sorted({e[0] for n in NOTES for e in n['entries']})
    print('notes', len(NOTES), 'assets', len(files))
    return files
def grow(vals, k=12):
    return [[v * a for v in vals] for a in np.linspace(0.02, 1, k)]
