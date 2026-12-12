from core import asciify as core_asciify
"""Record notes generated from the evidence CSV/MD files of the three repos."""
import csv, re, os
from core import N, NOTES, ALIAS

R = '/home/user'
B1 = R + '/avionics-board/board1/evidence'
CV = R + '/static-test-rig/carrier_v3/evidence'
LC = R + '/berk-launch-controller/lc1/evidence'
LCS = R + '/berk-launch-controller/spec'

BOARD = {'B1': 'Board 1', 'CV3': 'Carrier v3', 'LC1': 'LC1', 'LCP': 'LC paper design',
         'B2': 'Board 2 perception board', 'B3': 'Board 3 gimbal board', 'B3B': 'Board 3 rev B servo board',
         'B2B': 'Board 2 rev B perception board'}
FOLD = {'B2': 'Board 2', 'B3': 'Board 3', 'B3B': 'Board 3 rev B', 'B2B': 'Board 2 rev B'}   # short folder names
GH = {'B1': 'https://github.com/alextonwork/avionics-board/blob/main/board1/evidence/',
      'CV3': 'https://github.com/alextonwork/static-test-rig/blob/main/carrier_v3/evidence/',
      'LC1': 'https://github.com/alextonwork/berk-launch-controller/blob/claude/project-thread-s399a9/lc1/evidence/',
      'LCP': 'https://github.com/alextonwork/berk-launch-controller/blob/main/spec/',
      'B2': 'https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2/evidence/',
      'B3': 'https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3/evidence/',
      'B3B': 'https://github.com/alextonwork/avionics-board/blob/claude/project-thread-ixy8w2/board3b/evidence/',
      'B2B': 'https://github.com/alextonwork/avionics-board/blob/claude/project-thread-287ypa/board2b/evidence/'}

# id -> title maps per board namespace
IDX = {k: {} for k in BOARD}
EXTRA = {}   # (ns, id) -> extra markdown commentary, filled by content modules before build

def clean(s, n=60):
    s = core_asciify(s)
    s = re.sub(r'[\\/:*?"<>|#^\[\]]', '', s)
    s = re.sub(r'\s+', ' ', s).strip()
    s = s.replace('~', 'about ')
    if len(s) > n:
        s = s[:n].rsplit(' ', 1)[0]
    s = s.strip(' ,.;-(')
    s = re.sub(r'\s*\(\d+\)$', '', s)   # dangling list marker '(1)' left by truncation
    return s.strip(' ,.;-(')

def rows(path):
    with open(path, encoding='utf-8') as f:
        return list(csv.DictReader(f))

def md_table_rows(path, first_col_re):
    out = []
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if re.match(first_col_re, cells[0]):
            out.append(cells)
    return out

ID_RX = re.compile(r'\b((?:SRC|DS)-\d+[ab]?|FND-B?\d+|DEC-\d+|CHG-\d+|UNK-B?\d+|DEV-\d+|LR-\d+|VER-\d+|'
                   r'(?:SYS|PWR|PYRO|SENS|GPS|RF|CAN|MECH|ENV|THR|TMP|PRS|SYNC|IF|TEST|FAB)-\d+|LC1-\d+|REQ-B2B?-\d+|B3B?-\d+|DL\d+|D\d{1,2})\b')

def idlink(text, ns, own=None):
    """Turn record ids in text into wikilinks within the namespace."""
    def rep(m):
        key = m.group(1)
        if key.startswith('D') and re.fullmatch(r'D\d{1,2}', key):
            if ns not in ('LCP', 'LC1'):
                return key
            t = IDX['LCP'].get(key)
        else:
            t = IDX[ns].get(key)
            if t is None and ns == 'LC1':
                t = IDX['B1'].get(key) if key.startswith('SRC') else None
        if not t or t == own:
            return key
        return f'[[{t}|{key}]]'
    # avoid touching inside existing links
    parts = re.split(r'(\[\[.*?\]\]|https?://\S+)', text)
    return ''.join(p if (p.startswith('[[') or p.startswith('http')) else ID_RX.sub(rep, p) for p in parts)

PENDING = []   # (title, ns) needing idlink after all ids exist

def rec(ns, rid, short, folder, fields, kind, tags, src_file, extra_body=''):
    title = f'{ns} {rid} {clean(short)}'.strip()
    title = clean(title, 90)
    IDX[ns][rid] = title
    lines = [f'**Board:** [[{BOARD[ns]}]]  ', f'**Record:** `{rid}` in [{src_file}]({GH[ns]}{src_file})', '',
             '| Field | Value |', '|---|---|']
    for k, v in fields:
        if v is None or v == '':
            continue
        v = str(v).replace('|', '/').replace('\n', ' ')
        lines.append(f'| {k} | {v} |')
    body = '\n'.join(lines)
    if extra_body:
        body += '\n\n' + extra_body
    N(title, folder, body, tags=tags + [ns.lower()], aliases=[f'{ns} {rid}'], kind=kind, boards=[BOARD[ns]])
    PENDING.append((title, ns, rid))
    return title

def finish():
    for title, ns, rid in PENDING:
        n = NOTES[title]
        ex = EXTRA.get((ns, rid))
        if ex:
            n['body'] += '\n\n## What this means\n' + ex.strip()
        n['body'] = idlink(n['body'], ns, title)

# ---------------------------------------------------------------- requirements
def requirements():
    for ns, path in (('B1', B1 + '/00_requirements/requirements.csv'), ('CV3', CV + '/00_requirements/requirements.csv'),
                     ('LC1', LC + '/00_requirements/requirements.csv')):
        for r in rows(path):
            rec(ns, r['req_id'], r['requirement'], f'60 Requirements/{BOARD[ns]}',
                [('Requirement', r['requirement']), ('Source', r['source']), ('Acceptance', r['acceptance_criterion']),
                 ('Verification method', r['verification_method']), ('Status', r['status'])],
                'requirement', ['requirement'], '00_requirements/requirements.csv')
    for r in rows(LCS + '/requirements.csv'):
        rec('LCP', r['id'], r['requirement'], '60 Requirements/LC paper design',
            [('Group', r['group']), ('Requirement', r['requirement']), ('Source', r['source'])],
            'requirement', ['requirement'], 'requirements.csv')

def verification():
    for r in rows(CV + '/05_verification/verification_matrix.csv'):
        rec('CV3', r['ver_id'], r['check'], '62 Verification/Carrier v3',
            [('Requirements', r['req_ids']), ('Check', r['check']), ('Method', r['method']), ('Who', r['who runs it']),
             ('Evidence', r['evidence file']), ('Result', r['result']), ('Status', r['status'])],
            'verification', ['verification'], '05_verification/verification_matrix.csv')
    for ns, path in (('B1', B1), ('LC1', LC)):
        seen = {}
        for r in rows(path + '/05_verification/verification_matrix.csv'):
            seen[r['req_id']] = seen.get(r['req_id'], 0) + 1
            vid = 'VER-' + r['req_id'] + ('' if seen[r['req_id']] == 1 else f'-{seen[r["req_id"]]}')
            fields = [(k, v) for k, v in r.items()]
            rec(ns, vid, 'check of ' + r['req_id'] + ' ' + r.get('check', r.get('requirement (short)', '')), f'62 Verification/{BOARD[ns]}', fields,
                'verification', ['verification'], '05_verification/verification_matrix.csv')

# ---------------------------------------------------------------- findings
def findings():
    for r in rows(B1 + '/04_reviews/findings_and_waivers.csv'):
        if not r['finding_id'].startswith('FND'):
            continue
        rec('B1', r['finding_id'], r['finding'], '50 Findings and Failures/Board 1',
            [('Severity', r['severity']), ('Audit item', r['was']), ('Finding', r['finding']), ('Source / rule', r['source']),
             ('Requirements', r['req_ids']), ('Change made', r['implementation / change']), ('Evidence', r['evidence']),
             ('Evidence status', r['evidence_status']), ('Human acceptance', r['human_acceptance'])],
            'finding', ['finding'], '04_reviews/findings_and_waivers.csv')
    for r in rows(CV + '/04_reviews/findings_and_waivers.csv'):
        rec('CV3', r['finding_id'], r['finding (v2 as built)'], '50 Findings and Failures/Carrier v3',
            [('Severity', r['severity']), ('Finding', r['finding (v2 as built)']), ('Source / rule', r['source / rule']),
             ('Requirements', r['req_ids']), ('v3 change', r['v3 change']), ('Evidence', r['evidence']),
             ('Evidence status', r['evidence_status']), ('Human acceptance', r['human_acceptance'])],
            'finding', ['finding'], '04_reviews/findings_and_waivers.csv')
    for r in rows(LC + '/04_reviews/findings_and_waivers.csv'):
        rec('LC1', r['finding_id'], r['finding'], '50 Findings and Failures/LC1',
            [('Kind', r['kind']), ('Finding', r['finding']), ('Source', r['source']), ('Requirements', r['req_ids']),
             ('Current implementation', r['current implementation']), ('Action to close', r['action to close']),
             ('Status', r['status'])],
            'finding', ['finding'], '04_reviews/findings_and_waivers.csv')

def unknowns():
    for ns, path in (('B1', B1), ('CV3', CV), ('LC1', LC)):
        for r in rows(path + '/00_requirements/assumptions_and_unknowns.csv'):
            rec(ns, r['id'], r['item'], f'65 Unknowns/{BOARD[ns]}',
                [('Item', r['item']), ('Current value / assumption', r['current value / assumption']),
                 ('Why it matters', r['why it matters']), ('Owner', r['owner']), ('Plan', r['resolution plan']),
                 ('Status', r['status'])],
                'unknown', ['unknown'], '00_requirements/assumptions_and_unknowns.csv')

# ---------------------------------------------------------------- decisions
def decisions():
    for c in md_table_rows(B1 + '/02_design/design_decisions.md', r'DEC-\d+'):
        rec('B1', c[0], c[1], '40 Decisions/Board 1',
            [('Decision', c[1]), ('Why', c[2]), ('Sources', c[3]), ('Requirements', c[4]), ('Status', c[5])],
            'decision', ['decision'], '02_design/design_decisions.md')
    for c in md_table_rows(CV + '/02_design/design_decisions.md', r'DEC-\d+'):
        rec('CV3', c[0], c[1], '40 Decisions/Carrier v3',
            [('Decision', c[1]), ('Why (source)', c[2]), ('Alternatives considered', c[3]), ('Status', c[4])],
            'decision', ['decision'], '02_design/design_decisions.md')
    for c in md_table_rows(CV + '/02_design/design_decisions.md', r'DEV-\d+'):
        rec('CV3', c[0], c[1] + ' deviation', '40 Decisions/Carrier v3',
            [('Rule', c[1]), ('Deviation', c[2]), ('Why', c[3])],
            'deviation', ['deviation', 'decision'], '02_design/design_decisions.md')
    for c in md_table_rows(LC + '/02_design/design_decisions.md', r'DEC-\d+'):
        rec('LC1', c[0], c[2], '40 Decisions/LC1',
            [('Date', c[1]), ('Decision', c[2]), ('Why', c[3]), ('Sources', c[4]), ('Status', c[5])],
            'decision', ['decision'], '02_design/design_decisions.md')
    for c in md_table_rows(LCS + '/decisions.md', r'D\d+$'):
        rec('LCP', c[0], c[2], '40 Decisions/LC paper design',
            [('Date', c[1]), ('Decision', c[2]), ('Reason', c[3])],
            'decision', ['decision'], 'decisions.md')

def changes():
    txt = open(B1 + '/06_releases/CHANGES.md', encoding='utf-8').read()
    for m in re.finditer(r'^## (CHG-\d+|REV-B) (.*?)$\n(.*?)(?=^## |\Z)', txt, re.M | re.S):
        rid, head, body = m.group(1), m.group(2), m.group(3).strip()
        title = f'B1 {rid} {clean(re.sub(r"[(].*?[)]", "", head))}'
        title = clean(title, 90)
        IDX['B1'][rid] = title
        N(title, '55 Changes/Board 1',
          f'**Board:** [[Board 1]]  \n**Record:** `{rid}` in [06_releases/CHANGES.md]({GH["B1"]}06_releases/CHANGES.md)\n\n' + body,
          tags=['change', 'b1'], aliases=[f'B1 {rid}'], kind='change', boards=['Board 1'])
        PENDING.append((title, 'B1', rid))

# ---------------------------------------------------------------- library rules (carrier LR-xx)
def library_rules():
    path = CV + '/01_references/LIBRARY_REVIEW.md'
    for line in open(path, encoding='utf-8'):
        if not line.startswith('| LR-'):
            continue
        c = [x.strip() for x in line.strip().strip('|').split('|')]
        if len(c) == 6:
            lid, src, rule, reason, applies, ver = c
        else:
            lid, src, rule, applies, ver = c[:5]; reason = ''
        rec('CV3', lid, rule, '70 Sources/Extracted rules (carrier LR)',
            [('Source / section', src), ('Rule (as written)', rule), ('Reason', reason), ('Applies here', applies),
             ('Verification', ver)], 'rule', ['rule', 'library-rule'], '01_references/LIBRARY_REVIEW.md')

# ---------------------------------------------------------------- Boards 2 and 3 (read straight from git, any checkout state)
B23_REF = {'B2': ('claude/project-thread-287ypa', 'board2'), 'B3': ('claude/project-thread-ixy8w2', 'board3'),
           'B3B': ('claude/project-thread-ixy8w2', 'board3b'),
           'B2B': ('claude/project-thread-287ypa', 'board2b')}   # Board 3 rev A + rev B (servo) until that branch merges
B23_DIR = '/tmp/vaultgen_b23'

def b23_tree():
    import subprocess, shutil
    repo = R + '/avionics-board'
    shutil.rmtree(B23_DIR, ignore_errors=True); os.makedirs(B23_DIR)
    for ns, (ref, sub) in B23_REF.items():
        # Board 2 may have been merged and its branch deleted: fall back to main
        for r in (ref, 'main'):
            if subprocess.run(['git', '-C', repo, 'fetch', '-q', 'origin', r]).returncode == 0:
                a = subprocess.run(['git', '-C', repo, 'archive', 'FETCH_HEAD', sub], capture_output=True)
                if a.returncode == 0:
                    subprocess.run(['tar', '-x', '-C', B23_DIR], input=a.stdout, check=True)
                    if r != ref:
                        GH[ns] = GH[ns].replace(ref, 'main')
                    break
    return {ns: os.path.join(B23_DIR, sub) for ns, (ref, sub) in B23_REF.items()}

def _fields(r, skip=()):
    return [(k.strip().capitalize(), v) for k, v in r.items() if k and k not in skip]

def _first(r, *keys):
    for k in keys:
        if r.get(k):
            return r[k]
    return ''

def md_table_dicts(path, first_col_re):
    head, out = None, []
    for line in open(path, encoding='utf-8'):
        if not line.startswith('|'):
            continue
        cells = [c.strip() for c in line.strip().strip('|').split('|')]
        if cells and cells[0] == 'ID':
            head = cells; continue
        if head and re.match(first_col_re, cells[0]):
            out.append(dict(zip(head, cells)))
    return out

B23_STATUS = {}   # ns -> GATE_STATUS.md text

def boards23():
    import sources
    lib_by_file = {pdf.split('/', 1)[1]: t for t, pdf, *_ in sources.LIB}
    for ns, root in b23_tree().items():
        ev, F = root + '/evidence', FOLD[ns]
        if not os.path.isdir(ev):
            print('WARN no evidence for', ns); continue
        # sources: library PDFs map onto the shared library notes, the rest get a record note each
        lm = {r['src_id']: r['library_file'].split('/', 1)[1] for r in rows(ev + '/01_references/library_map.csv')}
        for r in rows(ev + '/01_references/source_register.csv'):
            sid = r['src_id']
            if sid in lm and lm[sid] in lib_by_file:
                t = lib_by_file[lm[sid]]
                IDX[ns][sid] = t
                if BOARD[ns] not in NOTES[t]['boards']:
                    NOTES[t]['boards'].append(BOARD[ns])
                continue
            app = [k for k in r if k.startswith('applicability')]
            rec(ns, sid, r['title'], f'70 Sources/{F}',
                [('Identifier', r['identifier']), ('Title', r['title']), ('Organization', r['organization']),
                 ('Revision / date', r['revision / date']), ('Location', r['location']), ('Kind', r['kind']),
                 ('Applicability', r[app[0]] if app else '')], 'source', ['source'], '01_references/source_register.csv')
        for r in rows(ev + '/00_requirements/requirements.csv'):
            rec(ns, r['req_id'], r['requirement'], f'60 Requirements/{F}', _fields(r, ('req_id',)),
                'requirement', ['requirement'], '00_requirements/requirements.csv')
        for r in rows(ev + '/00_requirements/assumptions_and_unknowns.csv'):
            rec(ns, r['id'], r['item'], f'65 Unknowns/{F}', _fields(r, ('id',)), 'unknown', ['unknown'],
                '00_requirements/assumptions_and_unknowns.csv')
        for r in rows(ev + '/04_reviews/findings_and_waivers.csv'):
            fid = _first(r, 'finding_id', 'fnd_id')
            rec(ns, fid, r['finding'], f'50 Findings and Failures/{F}', _fields(r, ('finding_id', 'fnd_id')),
                'finding', ['finding'], '04_reviews/findings_and_waivers.csv')
        for r in md_table_dicts(ev + '/02_design/design_decisions.md', r'DEC-\d+'):
            rec(ns, r['ID'], r['Decision'], f'40 Decisions/{F}', _fields(r, ('ID',)), 'decision', ['decision'],
                '02_design/design_decisions.md')
        seen = {}
        for r in rows(ev + '/05_verification/verification_matrix.csv'):
            seen[r['req_id']] = seen.get(r['req_id'], 0) + 1
            vid = 'VER-' + r['req_id'] + ('' if seen[r['req_id']] == 1 else f'-{seen[r["req_id"]]}')
            rec(ns, vid, 'check of ' + r['req_id'] + ' ' + r['check'], f'62 Verification/{F}', _fields(r),
                'verification', ['verification'], '05_verification/verification_matrix.csv')
        B23_STATUS[ns] = open(ev + '/GATE_STATUS.md', encoding='utf-8').read()

def build_all():
    requirements(); findings(); unknowns(); decisions(); changes(); library_rules(); verification(); boards23()
