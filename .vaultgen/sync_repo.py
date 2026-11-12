#!/usr/bin/env python3
"""Copy the generated vault into the git repo. Only generated folders are replaced; anything else is left alone."""
import os, shutil, sys
SRC = '/home/user/vault_out/Berk Aero'
DST = sys.argv[1] if len(sys.argv) > 1 else '/home/user/obsidian-brain-berk-aero'
GEN = ["01 Maps of Content", "10 Systems and Boards", "20 Concepts", "25 Process and tools", "30 Parts", "35 Calculations",
       "40 Decisions", "45 Alternatives Not Chosen", "50 Findings and Failures", "55 Changes", "60 Requirements",
       "62 Verification", "65 Unknowns", "70 Sources", "assets", "05 Diagrams", "99 Templates"]
for d in GEN:
    if os.path.exists(os.path.join(DST, d)):
        shutil.rmtree(os.path.join(DST, d))
    shutil.copytree(os.path.join(SRC, d), os.path.join(DST, d), ignore=shutil.ignore_patterns('Library PDFs'))
shutil.copy(os.path.join(SRC, '00 Home.md'), os.path.join(DST, '00 Home.md'))
os.makedirs(os.path.join(DST, '.obsidian'), exist_ok=True)
shutil.copy(os.path.join(SRC, '.obsidian', 'graph.json'), os.path.join(DST, '.obsidian', 'graph.json'))
shutil.copy(os.path.join(SRC, '.obsidian', 'appearance.json'), os.path.join(DST, '.obsidian', 'appearance.json'))
os.makedirs(os.path.join(DST, '.obsidian', 'snippets'), exist_ok=True)
shutil.copy(os.path.join(SRC, '.obsidian', 'snippets', 'berk-aero-colors.css'), os.path.join(DST, '.obsidian', 'snippets', 'berk-aero-colors.css'))
# seeded once, then bro's: his own notes folder and plugin settings
import glob
seeds = ['90 My notes/Start here.md', '.obsidian/app.json'] + [os.path.relpath(p, SRC) for p in glob.glob(os.path.join(SRC, '.obsidian/plugins/*/data.json'))]
for rel in seeds:
    dst = os.path.join(DST, rel)
    if not os.path.exists(dst):
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy(os.path.join(SRC, rel), dst)
g = os.path.join(DST, '.vaultgen')
if os.path.exists(g):
    shutil.rmtree(g)
shutil.copytree(os.path.dirname(os.path.abspath(__file__)), g, ignore=shutil.ignore_patterns('__pycache__', 'check.json'))
print('synced to', DST)
