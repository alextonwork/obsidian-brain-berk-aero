"""Files for bro's Obsidian plugins: Excalidraw diagrams, Templater templates, Iconize icons, Git / Templater /
Omnisearch settings. Diagrams and templates are regenerated each build; plugin settings are only seeded
(sync_repo.py copies them into the repo only if they are not there yet, so bro's own changes win)."""
import json, os, random

# ---------------------------------------------------------------- Excalidraw
COL = {'board': '#ffd400', 'system': '#ffd400', 'concept': '#00d0ff', 'part': '#ff9a1f', 'moc': '#e8e8e8', 'link': '#a3e635'}

class Drawing:
    def __init__(self):
        self.el, self.texts, self.rng = [], [], random.Random(42)

    def _id(self):
        return ''.join(self.rng.choice('abcdefghijklmnopqrstuvwxyz0123456789') for _ in range(8))

    def _base(self, typ, x, y, w, h, stroke='#1e1e1e', bg='transparent', **kw):
        e = dict(id=self._id(), type=typ, x=x, y=y, width=w, height=h, angle=0, strokeColor=stroke, backgroundColor=bg,
                 fillStyle='solid', strokeWidth=2, strokeStyle='solid', roughness=1, opacity=100, groupIds=[], frameId=None,
                 roundness={'type': 3} if typ == 'rectangle' else None, seed=self.rng.randint(1, 2**31), version=1,
                 versionNonce=self.rng.randint(1, 2**31), isDeleted=False, boundElements=[], updated=1, link=None, locked=False)
        e.update(kw)
        self.el.append(e)
        return e

    def text(self, x, y, s, size=20, color='#1e1e1e', container=None, w=None):
        lines = s.split('\n')
        w = w or max(len(l) for l in lines) * size * 0.55
        h = len(lines) * size * 1.25
        e = self._base('text', x, y, w, h, stroke=color, text=s, rawText=s, originalText=s, fontSize=size, fontFamily=1,
                       textAlign='center', verticalAlign='middle', containerId=container, lineHeight=1.25, baseline=int(size * 0.9),
                       autoResize=True)
        e['roundness'] = None
        self.texts.append((e['id'], s))
        return e

    def box(self, x, y, w, h, label, note=None, kind='concept', size=20):
        r = self._base('rectangle', x, y, w, h, bg=COL.get(kind, '#00d0ff'), link=f'[[{note}]]' if note else None)
        t = self.text(x, y, label, size=size, container=r['id'], w=w - 10)
        t['x'] = x + 5; t['y'] = y + (h - t['height']) / 2; t['width'] = w - 10
        r['boundElements'] = [{'type': 'text', 'id': t['id']}]
        return r

    def arrow(self, a, b, label='', dashed=False, color='#1e1e1e', lpos=0.5, dx=0, dy=0):
        ax, ay = a['x'] + a['width'] / 2, a['y'] + a['height'] / 2
        bx, by = b['x'] + b['width'] / 2, b['y'] + b['height'] / 2
        # start and end on the box edges (vertical or horizontal, whichever is longer)
        if abs(by - ay) >= abs(bx - ax):
            sy = a['y'] + (a['height'] if by > ay else 0); ey = b['y'] + (0 if by > ay else b['height']); sx, ex = ax, bx
        else:
            sx = a['x'] + (a['width'] if bx > ax else 0); ex = b['x'] + (0 if bx > ax else b['width']); sy, ey = ay, by
        e = self._base('arrow', sx, sy, abs(ex - sx), abs(ey - sy), stroke=color, strokeStyle='dashed' if dashed else 'solid',
                       points=[[0, 0], [ex - sx, ey - sy]], lastCommittedPoint=None, startBinding={'elementId': a['id'], 'focus': 0, 'gap': 4},
                       endBinding={'elementId': b['id'], 'focus': 0, 'gap': 4}, startArrowhead=None, endArrowhead='arrow', elbowed=False)
        e['roundness'] = {'type': 2}
        a['boundElements'].append({'type': 'arrow', 'id': e['id']}); b['boundElements'].append({'type': 'arrow', 'id': e['id']})
        if label:
            mx, my = sx + (ex - sx) * lpos, sy + (ey - sy) * lpos
            t = self.text(mx, my, label, size=14, color='#555555')
            t['textAlign'] = 'left'
            if abs(ey - sy) >= abs(ex - sx):   # vertical-ish: label to the right of the line
                t['x'] = mx + 8; t['y'] = my - t['height'] / 2
            else:                               # horizontal-ish: label above the line
                t['x'] = mx - t['width'] / 2; t['y'] = my - t['height'] - 6
            t['x'] += dx; t['y'] += dy
        return e

    def title(self, x, y, s):
        t = self.text(x, y, s, size=32); t['textAlign'] = 'left'
        return t

    def render(self, intro, links):
        data = {'type': 'excalidraw', 'version': 2, 'source': 'https://github.com/zsviczian/obsidian-excalidraw-plugin',
                'elements': self.el, 'appState': {'gridSize': None, 'viewBackgroundColor': '#ffffff'}, 'files': {}}
        txt = '\n\n'.join(f'{s} ^{i}' for i, s in self.texts)
        lk = '\n'.join(f'[[{l}]]' for l in links)
        return ('---\nexcalidraw-plugin: parsed\ntags: [excalidraw, diagram]\ncssclasses:\n  - bk-moc\n---\n'
                '==⚠  Switch to EXCALIDRAW VIEW in the MORE OPTIONS menu of this document. ⚠== '
                'You can decompress Drawing data with the command palette: \'Decompress current Excalidraw file\'.\n\n'
                f'{intro}\n\nEvery box is clickable: it opens the note it names.\n\n# Excalidraw Data\n\n## Text Elements\n{txt}\n\n'
                f'## Element Links\n{lk}\n\n%%\n## Drawing\n```json\n{json.dumps(data, indent=1)}\n```\n%%')


def system_map():
    d = Drawing()
    d.title(40, -90, 'Berk Aero hardware map')
    box = {}
    box['box'] = d.box(40, 40, 260, 80, 'Static test\nmeasurement box', 'Static test measurement box', 'system')
    box['cv3'] = d.box(40, 200, 260, 70, 'Carrier v3', 'Carrier v3', 'board')
    box['teensy'] = d.box(40, 340, 260, 60, 'Teensy 4.1', 'Teensy 4.1', 'part')
    box['vtvl'] = d.box(420, 40, 300, 80, 'VTVL avionics\nsystem', 'VTVL avionics system', 'system')
    box['b1'] = d.box(420, 200, 300, 70, 'Board 1 flight computer', 'Board 1', 'board')
    box['b2'] = d.box(320, 360, 230, 70, 'Board 2 perception', 'Board 2 perception board', 'board')
    box['b3'] = d.box(590, 360, 230, 70, 'Board 3 gimbal', 'Board 3 gimbal board', 'board')
    box['lcp'] = d.box(880, 40, 260, 80, 'LC paper design', 'LC paper design', 'system')
    box['lc1'] = d.box(880, 200, 260, 70, 'LC1 launch controller', 'LC1', 'board')
    box['ign'] = d.box(880, 360, 260, 70, 'Igniter / pyro', 'igniter', 'concept')
    box['case'] = d.box(40, 500, 260, 60, 'Pelican case', 'Pelican case integration', 'concept')
    d.arrow(box['box'], box['cv3']); d.arrow(box['cv3'], box['teensy'])
    d.arrow(box['vtvl'], box['b1']); d.arrow(box['lcp'], box['lc1'])
    d.arrow(box['b1'], box['b2'], 'CAN-FD + 5 V\n+ SYNC', lpos=0.55, dx=-150)
    d.arrow(box['b1'], box['b3'], 'CAN-FD + 5 V\n+ MOTOR_EN', lpos=0.55, dx=45)
    d.arrow(box['b1'], box['cv3'], 'SYNC (opto)', color='#2f9e44')
    d.arrow(box['lc1'], box['box'], 'UDP over Ethernet', dashed=True, color='#2f9e44', lpos=0.2, dy=-10)
    d.arrow(box['lc1'], box['ign'], 'fire path', color='#e03131')
    d.arrow(box['teensy'], box['case'], dashed=True)
    links = ['Static test measurement box', 'Carrier v3', 'Teensy 4.1', 'VTVL avionics system', 'Board 1', 'Board 2 perception board',
             'Board 3 gimbal board', 'LC paper design', 'LC1', 'igniter', 'Pelican case integration']
    return d.render('All the boards and how they talk to each other. Colours match the graph: yellow boards, cyan concepts, orange parts.', links)


def board1_power():
    d = Drawing()
    d.title(40, -90, 'Board 1 power tree')
    usb = d.box(40, 40, 200, 60, 'USB 5 V in', 'Battery charging CC-CV', 'concept')
    chg = d.box(320, 40, 220, 60, 'BQ25622 charger', 'BQ25622', 'part')
    bat = d.box(620, 40, 220, 60, '1S LiHV cell', 'LiHV cell', 'concept')
    boost = d.box(320, 180, 220, 60, 'TPS61088 boost 5 V', 'TPS61088', 'part')
    buck = d.box(40, 330, 220, 60, 'TLV62569 buck 3.3 V', 'TLV62569', 'part')
    ls1 = d.box(320, 330, 220, 60, 'TPS2557 port 1', 'TPS2557', 'part')
    ls2 = d.box(600, 330, 220, 60, 'TPS2557 port 2', 'TPS2557', 'part')
    b2 = d.box(320, 470, 220, 60, 'Board 2', 'Board 2 perception board', 'board')
    b3 = d.box(600, 470, 220, 60, 'Board 3', 'Board 3 gimbal board', 'board')
    sens = d.box(40, 470, 220, 60, 'Sensors, radio, CAN', 'Decoupling capacitor', 'concept')
    pyro = d.box(880, 180, 220, 60, 'Pyro channels', 'Pyro channel', 'concept')
    d.arrow(usb, chg); d.arrow(chg, bat, 'BATFET'); d.arrow(chg, boost, 'VSYS 3.3-4.35 V')
    d.arrow(boost, buck); d.arrow(boost, ls1, '5V_SYS'); d.arrow(boost, ls2)
    d.arrow(ls1, b2, '1.80-2.28 A limit'); d.arrow(ls2, b3, '1.39-1.82 A limit'); d.arrow(buck, sens)
    d.arrow(bat, pyro, 'limiter resistor', color='#e03131')
    return d.render('Where Board 1 power comes from and where it goes. See [[Battery current vs BATFET limit]] and [[Boost converter current calculation]].',
                    ['Battery charging CC-CV', 'BQ25622', 'LiHV cell', 'TPS61088', 'TLV62569', 'TPS2557', 'Board 2 perception board',
                     'Board 3 gimbal board', 'Decoupling capacitor', 'Pyro channel', 'Battery current vs BATFET limit', 'Boost converter current calculation'])


def lc1_fire_path():
    d = Drawing()
    d.title(40, -90, 'LC1 fire path: everything that must agree before current flows')
    key = d.box(40, 40, 220, 60, 'Key switch', 'Key switch and ABORT', 'concept')
    arm = d.box(930, 160, 220, 60, 'Arming plug', 'Arming plug', 'concept')
    seq = d.box(330, 40, 240, 60, 'Hardware sequencer', 'Hardware sequencer', 'concept')
    timer = d.box(330, 160, 240, 60, 'Ripple counter timer', 'Ripple counter timer', 'concept')
    win = d.box(330, 280, 240, 60, 'Fire window one-shot', 'Fire window one-shot', 'concept')
    btn = d.box(40, 280, 220, 60, 'Dead-man LAUNCH', 'Dead-man LAUNCH button', 'concept')
    wd = d.box(640, 40, 220, 60, 'Window watchdog', 'Window watchdog', 'concept')
    gate = d.box(640, 160, 220, 60, 'Enable AND gates', 'Partial power-down Ioff', 'concept')
    efuse = d.box(640, 280, 220, 60, 'eFuse + fuse', 'eFuse', 'concept')
    ign = d.box(640, 400, 220, 60, 'Igniter', 'igniter', 'concept')
    cont = d.box(200, 400, 240, 60, 'Continuity sense', 'Continuity sense', 'concept')
    d.arrow(key, seq); d.arrow(arm, gate); d.arrow(seq, timer, 'countdown'); d.arrow(timer, win)
    d.arrow(btn, win, 'held'); d.arrow(wd, gate, 'MCU alive'); d.arrow(win, gate); d.arrow(gate, efuse)
    d.arrow(efuse, ign, 'fire current', color='#e03131'); d.arrow(cont, ign, 'test current only', dashed=True)
    return d.render('The independent conditions in the LC1 fire path. See [[Launch controller state machine]] and [[Cut set]].',
                    ['Key switch and ABORT', 'Arming plug', 'Hardware sequencer', 'Ripple counter timer', 'Fire window one-shot',
                     'Dead-man LAUNCH button', 'Window watchdog', 'Partial power-down Ioff', 'eFuse', 'igniter', 'Continuity sense',
                     'Launch controller state machine', 'Cut set'])

DIAGRAMS = {'Berk Aero hardware map': system_map, 'Board 1 power tree': board1_power, 'LC1 fire path': lc1_fire_path}
# note title -> diagram it embeds
EMBED = {'00 Home': 'Berk Aero hardware map', 'VTVL avionics system': 'Berk Aero hardware map', 'Board 1': 'Board 1 power tree',
         'LC1': 'LC1 fire path'}

# ---------------------------------------------------------------- Templater
TEMPLATES = {
 'My note': '''---
tags: [mine]
created: <% tp.date.now("YYYY-MM-DD") %>
board: <% await tp.system.suggester(["Board 1", "Board 2", "Board 3", "Carrier v3", "LC1", "none"], ["[[Board 1]]", "[[Board 2 perception board]]", "[[Board 3 gimbal board]]", "[[Carrier v3]]", "[[LC1]]", ""]) %>
---
# <% tp.file.title %>

<% tp.file.cursor() %>

## Related
- [[00 Home]]
''',
 'Bench test log': '''---
tags: [mine, bench-test]
created: <% tp.date.now("YYYY-MM-DD HH:mm") %>
board: <% await tp.system.suggester(["Board 1", "Board 2", "Board 3", "Carrier v3", "LC1"], ["[[Board 1]]", "[[Board 2 perception board]]", "[[Board 3 gimbal board]]", "[[Carrier v3]]", "[[LC1]]"]) %>
result: <% await tp.system.suggester(["PASS", "FAIL", "PARTIAL"], ["PASS", "FAIL", "PARTIAL"]) %>
---
# <% tp.file.title %>

**What I tested:** <% tp.file.cursor() %>
**Requirement / check:** (paste the VER or REQ note link)
**Setup:** supply, load, instruments ([[FNIRSI 2C53T scope]]?)

## Expected
## Measured
| Point | Expected | Measured | OK? |
|---|---|---|---|
|  |  |  |  |

## Photos / scope shots
## Notes
''',
 'Decision draft': '''---
tags: [mine, decision-draft]
created: <% tp.date.now("YYYY-MM-DD") %>
---
# <% tp.file.title %>

> Draft only. The real record goes in the repo's design_decisions.md; the vault picks it up on the next nightly rebuild.

**Decision:** <% tp.file.cursor() %>
**Why:**
**Alternatives not chosen:**
**Sources (SRC id + page):**
**Requirements:**
''',
 'Datasheet reading notes': '''---
tags: [mine, datasheet]
created: <% tp.date.now("YYYY-MM-DD") %>
part: <% await tp.system.prompt("Part number") %>
---
# <% tp.file.title %>

**Link:**
**Sections I read:**

## Numbers that matter to our board
| Parameter | Value | Page |
|---|---|---|
|  |  |  |

## Layout rules from the datasheet
<% tp.file.cursor() %>
''',
}

MYNOTES_README = '''# Your own notes go here

This folder is yours. The nightly rebuild never touches it (it only replaces the numbered generated folders).

- New note in this folder: Templater fills it from the "My note" template automatically.
- Other templates (`Alt+E` or the Templater ribbon icon): Bench test log, Decision draft, Datasheet reading notes.
- Link generated notes freely, e.g. [[Board 1]], [[Load cell]].

Back to [[00 Home]].
'''

# ---------------------------------------------------------------- plugin settings (seeded only)
ICONS = {
 '01 Maps of Content': 'LiMap', '05 Diagrams': 'LiPenTool', '10 Systems and Boards': 'LiCpu', '20 Concepts': 'LiLightbulb',
 '20 Concepts/Power': 'LiZap', '20 Concepts/PCB Layout': 'LiLayers', '20 Concepts/Signals and isolation': 'LiActivity',
 '20 Concepts/Sensors and measurement': 'LiGauge', '20 Concepts/Pyro and launch safety': 'LiFlame',
 '20 Concepts/Components': 'LiPackage', '20 Concepts/Fabrication and assembly': 'LiFactory',
 '25 Process and tools': 'LiWrench', '30 Parts': 'LiPackage', '35 Calculations': 'LiCalculator', '40 Decisions': 'LiCheckCircle',
 '45 Alternatives Not Chosen': 'LiXCircle', '50 Findings and Failures': 'LiBug', '55 Changes': 'LiGitCommit',
 '60 Requirements': 'LiListChecks', '62 Verification': 'LiClipboardCheck', '65 Unknowns': 'LiHelpCircle', '70 Sources': 'LiBookOpen',
 '90 My notes': 'LiNotebookPen', '99 Templates': 'LiFileText', 'assets': 'LiImage',
 '00 Home.md': 'LiHome', '10 Systems and Boards/Board 1.md': 'LiRocket', '10 Systems and Boards/Board 2 perception board.md': 'LiCamera',
 '10 Systems and Boards/Board 3 gimbal board.md': 'LiCog', '10 Systems and Boards/LC1.md': 'LiFlame',
 '10 Systems and Boards/Carrier v3.md': 'LiScale',
}

PLUGIN_DATA = {
 'obsidian-icon-folder': ICONS,
 'templater-obsidian': {'templates_folder': '99 Templates', 'trigger_on_file_creation': True, 'auto_jump_to_cursor': True,
                        'enable_folder_templates': True,
                        'folder_templates': [{'folder': '90 My notes', 'template': '99 Templates/My note.md'}]},
 'obsidian-git': {'autoPullOnBoot': True, 'autoPullInterval': 60, 'autoSaveInterval': 0, 'autoPushInterval': 0,
                  'pullBeforePush': True, 'syncMethod': 'merge', 'disablePopups': False,
                  'commitMessage': 'vault: my notes {{date}}', 'autoCommitMessage': 'vault: my notes {{date}}'},
 'omnisearch': {'ignoreDiacritics': True, 'showExcerpt': True, 'renderLineReturnInExcerpts': True, 'PDFIndexing': True,
                'imagesIndexing': False, 'unsupportedFilesIndexing': 'no'},
}
APP_JSON = {'userIgnoreFilters': ['99 Templates/'], 'newFileLocation': 'folder', 'newFileFolderPath': '90 My notes',
            'attachmentFolderPath': 'assets', 'alwaysUpdateLinks': True}


def write(out, notes):
    """Write diagrams, templates and seed files into the built vault. `notes` is core.NOTES (for embeds, done before write_all)."""
    os.makedirs(os.path.join(out, '05 Diagrams'), exist_ok=True)
    for name, fn in DIAGRAMS.items():
        open(os.path.join(out, '05 Diagrams', name + '.excalidraw.md'), 'w', encoding='utf-8').write(fn())
    os.makedirs(os.path.join(out, '99 Templates'), exist_ok=True)
    for name, t in TEMPLATES.items():
        open(os.path.join(out, '99 Templates', name + '.md'), 'w', encoding='utf-8').write(t)
    os.makedirs(os.path.join(out, '90 My notes'), exist_ok=True)
    open(os.path.join(out, '90 My notes', 'Start here.md'), 'w', encoding='utf-8').write(MYNOTES_README)
    for pid, data in PLUGIN_DATA.items():
        d = os.path.join(out, '.obsidian', 'plugins', pid)
        os.makedirs(d, exist_ok=True)
        json.dump(data, open(os.path.join(d, 'data.json'), 'w'), indent=2)
    json.dump(APP_JSON, open(os.path.join(out, '.obsidian', 'app.json'), 'w'), indent=2)


def add_embeds(notes, add_section):
    for title, dia in EMBED.items():
        if title in notes:
            add_section(title, f'## Diagram\n![[{dia}.excalidraw]]')
