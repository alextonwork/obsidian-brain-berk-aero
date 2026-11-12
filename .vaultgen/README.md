# Berk Aero vault generator

Builds the Obsidian vault from the evidence records in the three board repos
(avionics-board, static-test-rig, berk-launch-controller) plus hand-written concept modules.

- `core.py`: note registry, auto-linker, writer, link checker (`N`, `C` concept, `A` alternative helpers)
- `records.py`: requirement/finding/decision/change/verification/unknown notes from each repo's `evidence/`
- `sources.py`: library PDFs and datasheets
- `c_*.py`: content modules, imported in name order; `c_99_moc.py` builds maps of content, glossary, home
- `plots.py`: matplotlib plots and GIFs into `assets/`
- `build.py`: runs everything, writes `/home/user/vault_out/Berk Aero`, checks links (must be 0 broken, 0 orphans)
- `sync_repo.py`: copies the generated folders into this repo (only generated folders are replaced)

Run: clone the three repos into /home/user, then `python3 plots.py && python3 build.py --nopdf && ./sync_repo.py`.
Library PDFs are not committed (copyright); they live in the project files and in bro's local vault.

## PDF passages (c_97_snippets.py, pdfsnip.py)
Each library source note gets a "Key passages from the PDF" section: the exact text, pulled from the PDF with pdftotext at build time,
with its page number, a link that opens the PDF at that page (`[[file.pdf#page=N]]`), and how it ties to our boards. Concept and record
notes that rely on a passage embed it under "From the library" (`![[Source#Heading]]`). PDFs are read from
/mnt/project-files/berk-aero-vault/pdfs; extracted text is cached in `pdftxt/` (git-ignored).

## Obsidian plugins (plugins.py)
bro uses Excalidraw, Templater, Git, Iconize, Omnisearch and Smart Connections. Each build writes the Excalidraw diagrams
(`05 Diagrams`, regenerated) and Templater templates (`99 Templates`, regenerated). Plugin settings (`.obsidian/plugins/*/data.json`,
`.obsidian/app.json`) and `90 My notes/Start here.md` are only seeded: sync_repo.py copies them if the repo does not have them,
so bro's own settings and notes are never overwritten. `90 My notes` is never replaced.

## Boards 2 and 3 (records.boards23)
Read with `git archive` from avionics-board: Board 3 from main, Board 2 from claude/project-thread-287ypa (falls back to main once merged).
