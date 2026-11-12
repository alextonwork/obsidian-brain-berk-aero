import tokenize, io, sys
for fn in sys.argv[1:]:
    src = open(fn).read()
    toks = list(tokenize.generate_tokens(io.StringIO(src).readline))
    out = src.splitlines(keepends=True)
    edits = []
    for t in toks:
        if t.type == tokenize.STRING and '\\' in t.string and not t.string.lower().startswith(('r', 'rb', 'br', 'f')):
            edits.append(t.start)
    for (row, col) in sorted(edits, reverse=True):
        line = out[row-1]
        out[row-1] = line[:col] + 'r' + line[col:]
    open(fn, 'w').write(''.join(out))
    print(fn, len(edits))
