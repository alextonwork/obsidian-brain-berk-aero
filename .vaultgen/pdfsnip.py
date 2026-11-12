"""Find passages in the library PDFs (text extracted with pdftotext -layout) and return page + cleaned snippet."""
import os, re, subprocess, functools
PDFS = '/mnt/project-files/berk-aero-vault/pdfs'
CACHE = '/mnt/project-files/berk-aero-vault/pdftxt'  # persists between nightly runs; not in git (copyright)

RAW = ('High Voltage', 'DC-DC', 'Building Reliable', 'PCB Quality', 'The Art')  # multi-column / slide docs read better unformatted

@functools.lru_cache(None)
def pages(fname):
    os.makedirs(CACHE, exist_ok=True)
    raw = fname.startswith(RAW)
    txt = os.path.join(CACHE, fname[:-4] + ('.raw' if raw else '') + '.txt')
    if not os.path.exists(txt):
        subprocess.run(['pdftotext'] + ([] if raw else ['-layout']) + [os.path.join(PDFS, fname), txt], check=True)
    return open(txt, encoding='utf-8', errors='replace').read().split('\f')

def find(fname, pat, before=1, after=8, nth=0, keep_ws=False):
    """Return (page_no, snippet) for the nth regex match; snippet = lines around the match, whitespace collapsed."""
    rx = re.compile(pat, re.I | re.S)
    hits = 0
    for i, pg in enumerate(pages(fname)):
        flat = re.sub(r'[ \t]+', ' ', pg)
        m = None
        for mm in rx.finditer(flat):
            ln = flat[flat.rfind('\n', 0, mm.start()) + 1: flat.find('\n', mm.end()) if flat.find('\n', mm.end()) > 0 else None]
            if '....' in ln or '. . .' in ln:
                continue
            m = mm; break
        if not m:
            continue
        if hits < nth:
            hits += 1; continue
        lines = (pg if keep_ws else flat).split('\n')
        start = flat[:m.start()].count('\n')
        end = flat[:m.end()].count('\n')
        seg = lines[max(0, start - before): end + after + 1]
        return i + 1, seg
    return None, None

if __name__ == '__main__':
    import sys
    f = [x for x in os.listdir(PDFS) if x.lower().startswith(sys.argv[1].lower())][0]
    for k in range(int(sys.argv[3]) if len(sys.argv) > 3 else 1):
        p, s = find(f, sys.argv[2], nth=k)
        print('=== page', p); print('\n'.join(s or []))
