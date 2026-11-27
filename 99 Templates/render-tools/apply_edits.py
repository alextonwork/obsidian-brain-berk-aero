"""Run ON THE PC (device_bash). usage: python3 apply_edits.py edits.json
edits.json = {"notes":[{"id":"Components/Ferrite bead","entries":[["file.png","caption"],...],"progress":"assets: ... ; boards: ..."}]}
Inserts/replaces '## On our boards' right after the Definition callout (before '## How it works'), ticks progress file, verifies."""
import json, os, re, sys
V = os.path.expanduser('~/mnt/obsidian vault for circuits')
C = V + '/20 Concepts'; A = V + '/assets'
def section(entries):
    s = '## On our boards\n\n'
    for f, cap in entries:
        s += '![[%s]]\n%s\n\n' % (f, cap.strip())
    return s
def main(p):
    E = json.load(open(p, encoding='utf8'))
    prog = open(C + '/_visuals_progress.md', encoding='utf8').read()
    for n in E['notes']:
        f = '%s/%s.md' % (C, n['id'])
        raw = open(f, 'rb').read().decode('utf8')
        crlf = '\r\n' in raw
        t = raw.replace('\r\n', '\n')
        sec = section(n['entries'])
        # remove existing section
        m = re.search(r'^## On our boards\n.*?(?=^## |\Z)', t, re.M | re.S)
        if m:
            t = t[:m.start()] + sec + t[m.end():]
        else:
            m2 = re.search(r'^## How it works', t, re.M)
            if m2:
                t = t[:m2.start()] + sec + t[m2.start():]
            else:
                m3 = re.search(r'^## ', t, re.M)
                t = (t[:m3.start()] + sec + t[m3.start():]) if m3 else t.rstrip('\n') + '\n\n' + sec
        if crlf: t = t.replace('\n', '\r\n')
        open(f, 'wb').write(t.encode('utf8'))
        # verify
        t2 = open(f, encoding='utf8').read()
        miss = [e[0] for e in n['entries'] if ('![[%s]]' % e[0]) not in t2 or not os.path.exists(A + '/' + e[0])]
        old = '- [ ] ' + n['id']
        new = '- [x] ' + n['id'] + ' - ' + n['progress']
        if old in prog: prog = prog.replace(old, new, 1)
        else:
            prog = re.sub(r'^- \[x\] ' + re.escape(n['id']) + r'( - .*)?$', lambda _: new, prog, flags=re.M)
        print(('OK   ' if not miss else 'MISSING %s ' % miss) + n['id'])
    open(C + '/_visuals_progress.md', 'w', encoding='utf8').write(prog)
main(sys.argv[1])
