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
