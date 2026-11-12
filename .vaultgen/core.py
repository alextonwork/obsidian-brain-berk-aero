"""Vault generator core: note registry, auto-linker, writer, checks."""
import os, re, json, shutil, collections

NOTES = collections.OrderedDict()   # title -> note dict
ALIAS = {}                           # term -> title (explicit aliases)
NOLINK_TERMS = set()

def slug_ok(title):
    bad = set('\\/:*?"<>|#^[]')
    assert not any(c in bad for c in title), title
    return title

_ASCII = {'×': 'x', '–': '-', '—': '-', '−': '-', 'Ω': 'ohm', 'µ': 'u', 'μ': 'u', '≥': 'ge', '≤': 'le', '°': 'deg', '²': '2',
          '³': '3', '±': '+-', '→': 'to', '’': "'", '‘': "'", '“': "'", '”': "'", 'é': 'e', 'ü': 'u', 'β': 'beta', 'ε': 'eps',
          '·': '-', '…': '...', '≈': '~', 'Δ': 'delta', 'θ': 'theta', 'η': 'eta', '…': '...'}

def asciify(t):
    import unicodedata
    out = ''.join(_ASCII.get(c, c) for c in t)
    out = unicodedata.normalize('NFKD', out).encode('ascii', 'ignore').decode()
    return re.sub(r'\s+', ' ', out).strip()

def N(title, folder, body, tags=(), aliases=(), kind='concept', boards=(), links=(), autolink=True, extra_fm=None):
    orig = title
    title = asciify(title)
    if orig != title:
        aliases = list(aliases) + [orig]
    slug_ok(title)
    if title in NOTES:
        raise ValueError('duplicate note ' + title)
    NOTES[title] = dict(title=title, folder=folder, body=body.strip('\n'), tags=list(tags),
                        aliases=list(aliases), kind=kind, boards=list(boards), links=list(links),
                        autolink=autolink, extra_fm=extra_fm or {})
    for a in aliases:
        if (a in ALIAS and ALIAS[a] != title) or (a in NOTES and a != title):
            print(f'WARN alias clash {a}: {ALIAS.get(a, a)} keeps it, dropped from {title}')
            NOTES[title]['aliases'].remove(a)
            continue
        ALIAS[a] = title
    return title

def add_section(title, text):
    NOTES[title]['body'] += '\n\n' + text.strip('\n')

# ---------------- auto-linking ----------------
PROTECT = re.compile(
    r'(^>  .*?$|```.*?```|\$\$.*?\$\$|\$[^$\n]+?\$|\[\[.*?\]\]|!\[.*?\]\(.*?\)|\[[^\]\n]*\]\([^)\n]*\)|`[^`\n]+`|<[^>\n]+>|https?://\S+|^#.*?$|^---\n.*?\n---\n)',
    re.S | re.M)

def _terms():
    t = {}
    for title, n in NOTES.items():
        if not n['autolink']:
            continue
        for term in [title] + n['aliases']:
            if term in NOLINK_TERMS or len(term) < 3:
                continue
            t[term] = title
    return t

def build_regex(terms):
    parts = []
    for term in sorted(terms, key=len, reverse=True):
        esc = re.escape(term)
        parts.append(esc)
    # word-ish boundaries
    return re.compile(r'(?<![\w\-/])(' + '|'.join(parts) + r')(?![\w])')

def resolve_aliases():
    rx = re.compile(r'(!?)\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]')
    def rep(m):
        bang, tgt, anc, lab = m.group(1), m.group(2).strip(), m.group(3) or '', m.group(4) or ''
        if bang or tgt in NOTES or tgt not in ALIAS:
            return m.group(0)
        real = ALIAS[tgt]
        return f'[[{real}{anc}{lab or "|" + tgt}]]'
    for n in NOTES.values():
        n['body'] = rx.sub(rep, n['body'])
        n['links'] = [ALIAS.get(l, l) if l not in NOTES else l for l in n['links']]

def autolink_all(max_links_per_note=400):
    terms = _terms()
    # case-insensitive lookup for multiword lowercase terms; exact for others
    exact = dict(terms)
    lower = {}
    for term, title in terms.items():
        if term.lower() == term or (' ' in term and not term.isupper()):
            lower.setdefault(term.lower(), title)
    rx_exact = build_regex(exact.keys())
    rx_lower = re.compile(rx_exact.pattern, re.I)
    for title, n in NOTES.items():
        body = n['body']
        linked = set(re.findall(r'\[\[([^\]|#]+)', body))
        linked.add(title)
        out = []
        pos = 0
        count = 0
        segs = []
        for m in PROTECT.finditer(body):
            segs.append((body[pos:m.start()], False))
            segs.append((m.group(0), True))
            pos = m.end()
        segs.append((body[pos:], False))
        for text, prot in segs:
            if prot:
                out.append(text); continue
            def rep(m):
                nonlocal count
                w = m.group(1)
                tgt = exact.get(w) or lower.get(w.lower())
                if tgt is None or tgt in linked or count >= max_links_per_note:
                    return w
                # case-insensitive match only allowed for lower-registered terms
                if w not in exact and w.lower() not in lower:
                    return w
                linked.add(tgt)
                count += 1
                if w == tgt:
                    return f'[[{tgt}]]'
                return f'[[{tgt}|{w}]]'
            out.append(rx_lower.sub(rep, text))
        n['body'] = ''.join(out)

# ---------------- writer ----------------
def frontmatter(n):
    fm = ['---']
    if n['aliases']:
        fm.append('aliases:')
        for a in n['aliases']:
            fm.append('  - "' + a.replace('"', "'") + '"')
    tags = list(dict.fromkeys(n['tags'] + [n['kind']]))
    fm.append('tags:')
    for t in tags:
        fm.append('  - ' + t.replace(' ', '-').lower())
    fm.append('type: ' + n['kind'])
    fm.append('cssclasses:\n  - bk-' + n['kind'])
    if n['boards']:
        fm.append('boards:')
        for b in n['boards']:
            fm.append('  - "[[' + b + ']]"')
    for k, v in n['extra_fm'].items():
        fm.append(f'{k}: {json.dumps(v)}')
    fm.append('---')
    return '\n'.join(fm)

_TBL = re.compile(r'\[\[[^\]]*?\|[^\]]*?\]\]')

def write_all(root):
    if os.path.exists(root):
        shutil.rmtree(root)
    os.makedirs(root)
    for title, n in NOTES.items():
        d = os.path.join(root, n['folder'])
        os.makedirs(d, exist_ok=True)
        body = n['body']
        rel = ''
        if n['links']:
            rel = '\n\n## Related\n' + '\n'.join(f'- [[{l}]]' for l in dict.fromkeys(n['links']) if l != title)
        body = '\n'.join(_TBL.sub(lambda m: m.group(0).replace('|', '\\|'), ln) if ln.lstrip().startswith('|') else ln
                         for ln in body.split('\n'))
        txt = frontmatter(n) + '\n\n# ' + title + '\n\n' + body + rel + '\n'
        with open(os.path.join(d, title + '.md'), 'w', encoding='utf-8') as f:
            f.write(txt)

# ---------------- checks ----------------
def check_links(root, asset_dir='assets'):
    names = {}
    for dp, dn, fn in os.walk(root):
        for f in fn:
            names[f] = os.path.join(dp, f)
            if f.endswith('.md'):
                names[f[:-3]] = os.path.join(dp, f)
    broken = collections.Counter()
    inbound = collections.Counter()
    outbound = collections.Counter()
    for dp, dn, fn in os.walk(root):
        if '.obsidian' in dp:
            continue
        for f in fn:
            if not f.endswith('.md'):
                continue
            src = f[:-3]
            txt = open(os.path.join(dp, f), encoding='utf-8').read()
            for m in re.finditer(r'!?\[\[([^\]|#]+)(#[^\]|]*)?(\|[^\]]*)?\]\]', txt):
                tgt = m.group(1).strip().rstrip('\\')
                if tgt not in names:
                    broken[(src, tgt)] += 1
                else:
                    inbound[tgt] += 1
                    outbound[src] += 1
    mds = [k for k in names if not k.endswith('.md') and not os.path.splitext(k)[1]]
    orphans = [k for k in mds if inbound[k] == 0]
    return broken, orphans, inbound, outbound

# ---------------- concept helper ----------------
def C(title, folder, definition, how=(), why=(), used='', math='', fails='', alts=(), sources=(), see=(),
      tags=(), aliases=(), kind='concept', boards=(), img=None, extra=''):
    b = [f'> [!abstract] Definition\n> ' + definition.strip().replace('\n', '\n> ')]
    if img:
        for i in ([img] if isinstance(img, str) else img):
            b.append(f'![[{i}]]')
    if how:
        b.append('## How it works (3 layers of "how?")')
        for k, h in enumerate(how):
            b.append(f'{"  " * k}- **{"How" if k == 0 else "And how does that work"}?** {h.strip()}')
    if why:
        b.append('## Why it matters (3 layers of "why?")')
        for k, h in enumerate(why):
            b.append(f'{"  " * k}- **{"Why" if k == 0 else "But why"}?** {h.strip()}')
    if math:
        b.append('## The math\n' + math.strip())
    if used:
        b.append('## How we used it\n' + used.strip())
    if fails:
        b.append('## How it fails if done wrong\n' + fails.strip())
    if alts:
        b.append('## Alternatives we did not choose\n' + '\n'.join(f'- [[{a}]]' for a in alts))
    if extra:
        b.append(extra.strip())
    if sources:
        b.append('## Sources\n' + '\n'.join(f'- {s}' if (s.startswith('[[') or s.startswith('http')) else f'- [[{s}]]' for s in sources))
    return N(title, folder, '\n\n'.join(b), tags=tags, aliases=aliases, kind=kind, boards=boards, links=see)

def A(title, definition, rejected_because, chosen, context='', boards=(), sources=(), see=(), aliases=(), deeper=''):
    """Alternative-not-chosen node."""
    b = [f'> [!warning] Not chosen\n> {definition.strip()}',
         '## Why we did not choose it\n' + rejected_because.strip(),
         '## What we chose instead\n' + chosen.strip()]
    if context:
        b.append('## When it would be the right choice\n' + context.strip())
    if deeper:
        b.append(deeper.strip())
    if sources:
        b.append('## Sources\n' + '\n'.join(f'- [[{s}]]' if not s.startswith('[[') else f'- {s}' for s in sources))
    return N(title, '45 Alternatives Not Chosen', '\n\n'.join(b), tags=['alternative'], aliases=aliases,
             kind='alternative', boards=boards, links=see)
