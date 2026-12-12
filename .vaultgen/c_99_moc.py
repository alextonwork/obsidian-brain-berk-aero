"""Maps of content, home page, glossary and image embeds. Runs last (sorted import)."""
import collections
from core import N, NOTES, add_section
import records

MF = '01 Maps of Content'

# ---------- embed plots into the notes they illustrate ----------
EMB = {
    'Microstrip impedance': ['plot_microstrip_z0.png'],
    'Fire window one-shot': ['plot_fire_window_rc.png', 'anim_sequencer.gif'],
    'Fire window calculation': ['plot_fire_window_rc.png'],
    'Fire current worst case calculation': ['plot_fire_current_vs_loop.png'],
    'eFuse limit dissipation calculation': ['plot_fire_current_vs_loop.png'],
    'Battery current vs BATFET limit': ['plot_battery_current_batfet.png'],
    'BATFET': ['plot_battery_current_batfet.png'],
    'NTC divider calculation': ['plot_ntc_divider.png'],
    'NTC temperature window': ['plot_ntc_divider.png'],
    'Biot-Savart law': ['plot_biot_savart.png'],
    'Magnetometer': ['plot_biot_savart.png'],
    'Pulse power rating': ['plot_pulse_resistor.png'],
    'Pyro current limiting resistor': ['plot_pulse_resistor.png'],
    'Optocoupler': ['plot_opto_ctr.png'],
    'SYNC link Board 1 to box': ['plot_opto_ctr.png', 'plot_clock_drift.png'],
    'Boost converter': ['anim_boost_inductor.gif', 'plot_boost_current.png'],
    'Boost converter current calculation': ['anim_boost_inductor.gif', 'plot_boost_current.png'],
    'Inductor saturation': ['plot_boost_current.png'],
    'Hardware sequencer': ['anim_sequencer.gif', 'lcp_fig_sequencer.svg'],
    'Ripple counter timer': ['anim_4060_counter.gif'],
    'Dead-man LAUNCH button': ['anim_sequencer.gif'],
    'Load cell': ['plot_load_cell.png'],
    'Load cell counts per kg derivation': ['plot_load_cell.png'],
    'Tare and calibration': ['plot_load_cell.png'],
    'Launch controller state machine': ['lcp_fig_states.svg', 'lcp_fig_timing.svg'],
    'Monte Carlo tolerance analysis': ['lcp_fig_mc.svg'],
    'Dead bus fire path': ['lcp_fig_block.svg', 'lcp_fig_schematic.svg'],
    'Status lamps': ['lcp_fig_panel.svg'],
    'Solid ground plane': ['board1_in1_gnd_plane.png'],
    'Teardrop': ['board1_teardrops.png'],
    'Pyro channel': ['board1_pyro_before.png', 'board1_pyro_after.png'],
    'PMID capacitor loop': ['board1_charger_before.png', 'board1_charger_after.png'],
    'Critical analog track': ['carrier_v3_routing_plot.png'],
}
for t, imgs in EMB.items():
    if t in NOTES:
        body = NOTES[t]['body']
        new = [i for i in imgs if f'![[{i}]]' not in body]
        if new:
            add_section(t, '## Figures\n' + '\n'.join(f'![[{i}]]' for i in new))

# ---------- helpers ----------
def by(pred):
    return sorted(t for t, n in NOTES.items() if pred(t, n))

def bullet(ts):
    return '\n'.join(f'- [[{t}]]' for t in ts) if ts else '- (none)'

def folder_is(prefix):
    return lambda t, n: n['folder'].startswith(prefix)

def first_line(n):
    b = n['body']
    for line in b.split('\n'):
        s = line.strip().lstrip('>').strip()
        if s and not s.startswith('[!') and not s.startswith('#') and not s.startswith('**Board') and not s.startswith('!['):
            return s[:160]
    return ''

def table(ts):
    rows = ['| Note | What it is |', '|---|---|']
    for t in ts:
        d = first_line(NOTES[t]).replace('|', '/').replace('[[', '').replace(']]', '')
        rows.append(f'| [[{t}]] | {d} |')
    return '\n'.join(rows)

# ---------- concept MOCs ----------
CONCEPT_MOCS = [
    ('MOC Power', '20 Concepts/Power', 'Converters, chargers, batteries, protection, thermal and copper for current.'),
    ('MOC PCB layout', '20 Concepts/Layout', 'Grounding, stackup, RF, vias, pads, mask, rules and routing.'),
    ('MOC Signals and isolation', '20 Concepts/Signals and isolation', 'Buses, links between boxes, grounding between systems, user interface.'),
    ('MOC Sensors and measurement', '20 Concepts/Sensors and measurement', 'Load cell, pressure, temperature, IMU, baro, mag and how they are read.'),
    ('MOC Pyro and launch safety', '20 Concepts/Pyro and launch safety', 'Igniters, pyro channels, the dead-bus launch controller and how it is proven safe.'),
    ('MOC Fabrication and assembly', '20 Concepts/Fabrication and assembly', 'Files to the fab, finishes, assembly and reliability mechanisms.'),
    ('MOC Components', '20 Concepts/Components', 'Capacitors, dielectrics, derating, diodes, MOSFETs, fuses, packages.'),
    ('MOC Process and tools', '25 Process and tools', 'The evidence workflow, CI, DRC, generators, bring-up and test tools.'),
    ('MOC Parts', '30 Parts', 'Every specific IC and module, with its job on our boards.'),
    ('MOC Calculations', '35 Calculations', 'Every worked calculation with formula, derivation and our real numbers.'),
    ('MOC Alternatives not chosen', '45 Alternatives Not Chosen', 'Every option we considered and rejected, with why and when it would be right.'),
]
for title, folder, desc in CONCEPT_MOCS:
    ts = by(folder_is(folder))
    N(title, MF, f'[[00 Home]] · [[Glossary]]\n\n> [!tip] {desc}\n\n{len(ts)} notes.\n\n' + table(ts), tags=['moc'], kind='moc')

# ---------- record MOCs per board ----------
REC = [('Requirements', '60 Requirements'), ('Findings and failures', '50 Findings and Failures'),
       ('Decisions', '40 Decisions'), ('Changes', '55 Changes'), ('Verification', '62 Verification'),
       ('Unknowns', '65 Unknowns'), ('Extracted library rules', '70 Sources/Extracted rules')]
for name, folder in REC:
    parts = []
    for ns, board in records.BOARD.items():
        ts = by(lambda t, n, f=folder, b=board: n['folder'].startswith(f) and b in n['boards'])
        if ts:
            parts.append(f'## {board}\n{len(ts)} records.\n\n' + bullet(ts))
    rest = by(lambda t, n, f=folder: n['folder'].startswith(f) and not n['boards'])
    if rest:
        parts.append('## Other\n' + bullet(rest))
    N(f'MOC {name}', MF, f'> [!tip] Every {name.lower()} record, generated from the evidence files in the three repos.\n\n' + '\n\n'.join(parts), tags=['moc'], kind='moc')

# ---------- sources MOC ----------
src = by(folder_is('70 Sources/Library'))
oth = by(folder_is('70 Sources/Datasheets'))
pdfs = by(folder_is('70 Sources/Library PDFs'))
N('MOC Sources', MF, '> [!tip] Every document the boards cite. Library notes list which board cites them under which SRC id, what the document is, and how we used it.\n\n'
  f'## Library ({len(src)})\n' + bullet(src) + f'\n\n## Datasheets and project docs ({len(oth)})\n' + bullet(oth), tags=['moc'], kind='moc')

# ---------- per-board MOCs ----------
for ns, board in records.BOARD.items():
    con = by(lambda t, n, b=board: b in n['boards'] and n['folder'][:2] in ('10', '20', '25', '30', '35', '45'))
    N(f'MOC {board}', MF, f'> [!tip] Everything that applies to [[{board}]]: concepts, parts, calculations and alternatives. Its records are listed in the record MOCs and on the board note itself.\n\n' + table(con), tags=['moc'], kind='moc', boards=[board])

# ---------- glossary ----------
gl = []
for t, n in sorted(NOTES.items(), key=lambda x: x[0].lower()):
    if n['folder'][:2] in ('01', '40', '50', '55', '60', '62', '65') or 'Extracted' in n['folder']:
        continue
    for a in sorted(set(n['aliases']), key=str.lower):
        if a != t:
            gl.append((a, t))
letters = collections.OrderedDict()
for a, t in sorted(gl, key=lambda x: x[0].lower()):
    letters.setdefault(a[0].upper() if a[0].isalpha() else '#', []).append(f'- **{a}** → [[{t}]]')
N('Glossary', MF, '> [!tip] Every term, abbreviation and part number used in the vault, pointing at the note that explains it.\n\n' +
  '\n\n'.join(f'## {k}\n' + '\n'.join(v) for k, v in letters.items()), tags=['moc', 'glossary'], kind='moc', autolink=False)

# ---------- home ----------
counts = collections.Counter(n['kind'] for n in NOTES.values())
home = r'''> [!abstract] What this vault is
> A map of everything in the PCBs we designed together: **Board 1** (VTVL flight computer), the **static test box** carrier boards v1/v2/v3, the **LC1** launch controller PCB and the **LC paper design** it comes from. Every term, part, rule, calculation, decision, failure and rejected option is its own note, linked to the others. Concept notes go three layers deep on *how* and *why*, show the math with our real numbers, say how it fails if done wrong, and link the alternatives we did not choose.

```mermaid
graph LR
  BOX[Static test measurement box] --> CV1[Carrier v1] --> CV2[Carrier v2] --> CV3[Carrier v3]
  VTVL[VTVL avionics system] --> B1[Board 1]
  VTVL --> B2[Board 2 perception board]
  VTVL --> B3[Board 3 gimbal board]
  B3 -- superseded by --> B3B[Board 3 rev B servo board]
  B2 -- rev B --> B2B[Board 2 rev B perception board]
  LCP[LC paper design] --> LC1[LC1]
  B1 -- SYNC opto --> CV3
  LC1 -- UDP over Ethernet --> BOX
  B1 --- CASE[Pelican case integration]
  CV3 --- CASE
```

## Start here
- Boards: [[Static test measurement box]] · [[Carrier v3]] · [[VTVL avionics system]] · [[Board 1]] · [[LC paper design]] · [[LC1]] · [[Pelican case integration]]
- How we work: [[PCB evidence workflow]] · [[Gate status]] · [[Continuous integration]]
- Every term: [[Glossary]]

## Maps of content
| Topic | Map |
|---|---|
| Power | [[MOC Power]] |
| PCB layout and stackup | [[MOC PCB layout]] |
| Signals, buses, isolation | [[MOC Signals and isolation]] |
| Sensors and measurement | [[MOC Sensors and measurement]] |
| Pyro and launch safety | [[MOC Pyro and launch safety]] |
| Fabrication and assembly | [[MOC Fabrication and assembly]] |
| Components | [[MOC Components]] |
| Parts (ICs and modules) | [[MOC Parts]] |
| Worked calculations | [[MOC Calculations]] |
| Alternatives not chosen | [[MOC Alternatives not chosen]] |
| Process and tools | [[MOC Process and tools]] |
| Sources | [[MOC Sources]] |
| Requirements | [[MOC Requirements]] |
| Findings and failures | [[MOC Findings and failures]] |
| Decisions | [[MOC Decisions]] |
| Changes | [[MOC Changes]] |
| Verification | [[MOC Verification]] |
| Unknowns | [[MOC Unknowns]] |
| Library rules (carrier LR) | [[MOC Extracted library rules]] |
| Per board | [[MOC Board 1]] · [[MOC Board 2 perception board]] · [[MOC Board 2 rev B perception board]] · [[MOC Board 3 gimbal board]] · [[MOC Carrier v3]] · [[MOC LC1]] · [[MOC LC paper design]] |

## How to read a concept note
1. **Definition** callout.
2. **How it works**: three nested "how?" layers, each answering the one above.
3. **Why it matters**: three nested "why?" layers.
4. **The math**, **How we used it** (with record links like FND-001), **How it fails if done wrong**.
5. **Alternatives we did not choose**: each is its own note in *45 Alternatives Not Chosen*.
6. **Sources**: library and datasheet notes, which link out to the PDF in *70 Sources/Library PDFs* and the web.

## Graph colours
Every note type has one colour, used in the graph, the folder list, the note title bar and the tag pills.

| Colour | Note type | Folder |
|---|---|---|
| <span style="color:#e8e8e8;font-size:1.4em">&#9632;</span> `#e8e8e8` | Maps of content | 01 |
| <span style="color:#ffd400;font-size:1.4em">&#9632;</span> `#ffd400` | Boards and systems | 10 |
| <span style="color:#00d0ff;font-size:1.4em">&#9632;</span> `#00d0ff` | Concepts | 20 |
| <span style="color:#a3e635;font-size:1.4em">&#9632;</span> `#a3e635` | Process and tools | 25 |
| <span style="color:#ff9a1f;font-size:1.4em">&#9632;</span> `#ff9a1f` | Parts | 30 |
| <span style="color:#ff4fd8;font-size:1.4em">&#9632;</span> `#ff4fd8` | Calculations | 35 |
| <span style="color:#2ecc71;font-size:1.4em">&#9632;</span> `#2ecc71` | Decisions and deviations | 40 |
| <span style="color:#ff3b3b;font-size:1.4em">&#9632;</span> `#ff3b3b` | Alternatives not chosen | 45 |
| <span style="color:#e74c3c;font-size:1.4em">&#9632;</span> `#e74c3c` | Findings and failures | 50 |
| <span style="color:#1abc9c;font-size:1.4em">&#9632;</span> `#1abc9c` | Changes | 55 |
| <span style="color:#3498db;font-size:1.4em">&#9632;</span> `#3498db` | Requirements | 60 |
| <span style="color:#5dade2;font-size:1.4em">&#9632;</span> `#5dade2` | Verification | 62 |
| <span style="color:#95a5a6;font-size:1.4em">&#9632;</span> `#95a5a6` | Unknowns | 65 |
| <span style="color:#b07cd8;font-size:1.4em">&#9632;</span> `#b07cd8` | Sources and rules | 70 |

If colours are missing: Settings (`Ctrl+,`) > Appearance > CSS snippets > turn on **berk-aero-colors**. Graph colours live in Graph view > Groups.

## Status
Generated ''' + '2026-11-12' + r''' from the three repos. Records keep their repo status (PROPOSED, OPEN, APPROVED by bro). Nothing here approves anything: gates and approvals are bro's call.

| Kind | Notes |
|---|---|
''' + '\n'.join(f'| {k} | {v} |' for k, v in sorted(counts.items(), key=lambda x: -x[1]))
N('00 Home', '', home, tags=['moc', 'home'], kind='moc')

# ---------- terms too generic to auto-link (still aliases for search and [[alias]] links) ----------
from core import NOLINK_TERMS
NOLINK_TERMS.update(['key', 'finish', 'package', 'packages', 'display', 'scope', 'radio', 'dial', 'lamps', 'LEDs',
    'ledger', 'divider', 'dividers', 'bridge', 'isolated', 'floating', 'termination', 'comparator', 'tare', 'calibration',
    'pressure', 'gates', 'derate', 'stake', 'parity', 'continuity', 'tenting', 'charger', 'baro', 'mag', 'pyro',
    'encoder', 'watchdog', 'ferrite', 'stencil', 'reflow', 'hot plate', 'P1', 'P2', 'P3', 'P4', 'P5', 'P6', 'P7',
    'USED', 'FET', 'FETs', 'CAN', 'neck', 'necks', 'bulk', 'teardrops', 'runtime', 'inrush', 'fuses', 'Gerber', 'boost', 'buck'])
for t in ('00 Home',):
    pass
