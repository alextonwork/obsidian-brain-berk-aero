All hardware work happens in `alextonwork/berk-aero-hardware`. The old repos are archived and read-only. Old paths map through `docs/MIGRATION.md`.

# Berk Aero vault — two-thread workflow

Remote: https://github.com/alextonwork/obsidian-brain-berk-aero (branch `main`).

The user runs two Claude sessions in this folder. A session learns its role from the user's first message:
"you are the **question thread**" or "you are the **vault updater**".

## Where new nodes go (both threads must know this)

- `.vaultgen` regenerates `20 Concepts`, `assets` and the other numbered folders every night and **replaces them**.
  Never hand-write in those folders: the next refresh deletes the work.
- New nodes go in `90 My notes/Q&A Concepts/<Topic>.md`. Their images go in `90 My notes/Q&A Concepts/img/`.
  The sync never touches `90 My notes`.
- Obsidian resolves `[[Note]]` and `![[image.png]]` by name, so these notes can link to and embed anything in the vault.

## Question thread

1. Answer the user's question normally.
2. If the answer gives a definition of a topic that has **no note yet**, hand it off. Check with a search for the
   topic name and its aliases across `*.md`, including `aliases:` frontmatter.
   Definitions that only repeat an existing note are not handed off; a real addition to an existing note is.
3. Hand-off: `ListAgents`, pick the session whose name contains "vault" or "updater", then `SendMessage` to it:
   ```
   VAULT-UPDATE
   topic: <name>            aliases: <a, b>
   definition: <1-2 sentences, as you gave it>
   context: <the user's question, and which board/part/finding it touched>
   related: [[Existing note]], [[Another]]
   reply-to: <this session's name>
   ```
   If no updater session is found, append the same block to `.vaultgen/inbox.md` instead.
4. Do not wait for the updater. When its reply arrives, tell the user which new nodes were made.

## Vault updater

On start, and again whenever a message arrives, drain `.vaultgen/inbox.md` (delete each block once done) and handle
each `VAULT-UPDATE` request:

1. Re-check that no note covers the topic. If one does, link to it and report "exists" (`90 My notes` notes may be edited).
2. Write `90 My notes/Q&A Concepts/<Topic>.md` in the house concept style (copy the layout of
   `20 Concepts/Components/Ferrite bead.md`): frontmatter `aliases`, `tags: [concept, qa]`, `type: concept`,
   `cssclasses: [bk-concept]`, `boards:`; then a `> [!abstract] Definition` callout, `## On our boards`,
   `## How it works (3 layers of "how?")`, `## Why it matters (3 layers of "why?")`, `## Sources`. Link related notes
   with `[[...]]`.
3. **Photos are required.** At least one image under "On our boards", each with a bold caption. In this order:
   - a real photo or render from the board repo `berk-aero-hardware`, cloned in
     `C:\Users\AlexT\Downloads\repos-photos\berk-aero-hardware` (run `git -C <repo> pull -q` first; if it is missing,
     `git clone https://github.com/alextonwork/berk-aero-hardware` there. The old three repos are read-only archives).
     Copy it into `90 My notes/Q&A Concepts/img/` under a topic-prefixed name;
   - else an existing image in `assets/` that shows the topic (embed it by name; do not copy it);
   - else a matplotlib plot or GIF in the style of `.vaultgen/plots.py`, saved to `img/`.
4. Add the note to `90 My notes/Q&A Concepts/_Index.md` (one line: `- [[Topic]] — definition hook`).
5. Commit **only the files you made** (`git add` explicit paths; the user keeps other edits uncommitted) with the
   message `Q&A node: <Topic>`, then `git pull --rebase -q && git push`.
6. `SendMessage` back to the `reply-to` session, and tell the user in this thread: the new nodes (paths), the images
   used, and any links added.
