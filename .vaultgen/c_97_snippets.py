"""Key passages: the actual text from each library PDF that a rule or decision rests on, with page number,
a plain explanation of how it ties to our boards, and embeds of that passage in the notes that use it.
Text is pulled from the PDFs at build time (pdfsnip.py), so the quote is always the real wording."""
import re
from core import NOTES, ALIAS, add_section
import pdfsnip
from sources import LIB

FILE = {t: pdf.split('/', 1)[1] for t, pdf, *_ in LIB}
ECSS12, ECSS61 = 'ECSS-Q-ST-70-12C Design rules for PCBs', 'ECSS-Q-ST-70-61C High reliability assembly'
HDBK, JPL = 'NASA-HDBK-4001A Electrical grounding architecture', 'JPL PD-ED-1226 Thermal design practices'
TSENS, TRES = 'TI SNOA967A Temperature sensor PCB guidelines', 'TI SNOAA47 PCB thermal resistance in temperature sensing'
LCA, HS = 'NASA SpaceCube life cycle analysis (physics of failure)', 'TI SCAA082A High speed layout guidelines'
EEE, GEVS = 'NASA-STD-8739.10 EEE parts assurance', 'GSFC-STD-7000B GEVS'
QA, CRK1 = 'GSFC-STD-8001 QA requirements for PCBs', 'Teverovsky Cracking problems in low-voltage chip ceramic capacitors'
CRK2, HV = 'Teverovsky Cracking failures in ceramic capacitors and screening', 'NASA High voltage design guidelines'
SEE, RAD = 'NASA SEECA Single event effect criticality analysis', 'NASA Space radiation effects on electronic systems'
WHISK, SOOD1 = 'NASA The art of metal whisker appreciation', 'Sood Building reliable PCBs lessons learned'
SOOD2, BOOST = 'Sood PCB quality metrics that drive reliability', 'TI SLVA773 Five steps to a good boost layout'
BUCK = 'Bhargava 2011 Buck converter EMI reduction by layout'

# (source, heading, section label, regex, lines before, lines after, how it relates, notes that embed it)
P = [
 # ---------------- ECSS-Q-ST-70-12C ----------------
 (ECSS12, 'Edge and hole distances (Table 14-1)', 'Table 14-1', r'A1 0,7 mm', 2, 19,
  'These are the numbers behind the carrier rules LR-01 to LR-04: tracks at least 0.7 mm from the board edge, via pads 1.0 mm from mounting holes, screw holes 1.0 mm from the edge. `tools/checks.py` on the carrier measures every one of them. Board 1 and LC1 use JLC limits plus these as a sanity check.',
  ['Edge clearance', 'Mounting holes', 'CV3 LR-01', 'CV3 LR-02', 'CV3 LR-03', 'CV3 LR-04']),
 (ECSS12, 'Pad size for component holes (7.5.3d)', '7.5.3 d', r'd\. For component holes on solder side', 0, 3,
  'A plated hole drifts when it is drilled. A ring of at least 0.8 mm extra diameter keeps copper all the way round the hole after that drift (annular ring). The carrier v2 sockets had +0.7 mm, which is why LR-05 was flagged.',
  ['Annular ring', 'Pad size', 'CV3 LR-05']),
 (ECSS12, 'Pad size for vias (7.5.3f)', '7.5.3 f', r'f\. For via holes and component holes on component side', 0, 3,
  'Same idea for vias: +0.6 mm. The v2 carrier vias were 0.3 mm drill on 0.6 mm pad (+0.3 mm), so they fail this rule (LR-06). JLC builds +0.3 mm fine; the ECSS number is a space-grade margin.',
  ['Via', 'Annular ring', 'CV3 LR-06']),
 (ECSS12, 'No slivers under 0.1 mm (7.7a)', '7.7 a', r'7\.7 Design considerations for the prevention', 0, 9,
  'A thin strip of copper or of bare laminate can peel or break off during etching and short something. That is why zones have a minimum width setting and why the carrier rule LR-07 exists.',
  ['Slivers', 'Copper pour', 'CV3 LR-07']),
 (ECSS12, 'Solder mask web and tented vias (7.8.2.2)', '7.8.2.2 a', r'7\.8\.2\.2 Use of solder mask', 0, 9,
  'Item 2 is the 100 um mask web between openings (LR-08). Item 3 says vias stay open, not tented, because in space a covered via can trap flux and outgas. We tent vias on purpose on hand-built ground boards (fewer solder shorts), which is deviation DEV-01 and the alternative note on untented vias.',
  ['Tented via', 'Solder mask dam', 'Solder mask', 'Untented vias per ECSS', 'CV3 LR-08', 'CV3 LR-09', 'CV3 DEV-01']),
 (ECSS12, 'Hatched copper planes (7.6a)', '7.6 a', r'7\.6 Copper planes in rigid PCB', 0, 6,
  'The grid lets moisture escape from the laminate in vacuum. On the ground there is no vacuum, and a hatched plane has higher impedance, so we kept solid pours (DEV-02).',
  ['Hatched copper pours', 'Solid ground plane', 'CV3 LR-10', 'CV3 DEV-02']),
 (ECSS12, 'Teardrops on pads', '7.4 e', r'teardrop reinforcement', 1, 2,
  'Teardrops widen the joint between a track and its pad so a small drill drift or flexing does not crack it. Board 1 got teardrops in rev r33 (DEC-005).',
  ['Teardrop', 'B1 DEC-005']),
 (ECSS12, 'No tracks under components on outer layers (req 1200394)', '7.4 e, req 1200394', r'ECSS-Q-ST-70-12_1200394', 0, 3,
  'A track under a part cannot be inspected or reworked, and it can short to the part body. This is one of the reasons for the keep-outs under the BMI088 and BMP581 on Board 1.',
  ['Keepout rule area', 'MEMS package stress', 'B1 FND-025', 'B1 FND-026']),
 (ECSS12, 'Board marking with part number and revision (6.4a)', '6.4 a', r'6\.4 Traceability and marking', 0, 4,
  'Every board must say what it is and which revision. Board 1 had no ID on the silkscreen until FND-029; LC1 and carrier v3 carry name and revision on silk.',
  ['Silkscreen', 'B1 FND-029']),
 (ECSS12, 'Highly critical signals (13.13.2.3)', '13.13.2.3 a', r'13\.13\.2\.3 Highly critical signals', 0, 6,
  'The load-cell signal is a few millivolts full scale and the ADC resolves microvolts, so it is "low amplitude, high resolution": highly critical. That is why LC_SIG+/- got the shortest top-layer route on carrier v3 (~10 mm, was ~100 mm in v2).',
  ['Critical analog track', 'Load cell', 'CV3 LR-20', 'CV3 LR-21']),
 (ECSS12, 'Zone management (13.12.2a)', '13.12.2 a', r'13\.12\.2 Zone management and routing', 0, 8,
  'Group the board into blocks (analog, digital, power, RF) and keep them apart. Carrier v3 has the ADS1220 and load-cell inputs in one corner and the Teensy and SPI on the other side; Board 1 keeps the boost and pyro away from the sensors.',
  ['Analog and digital zoning', 'Placement by noise and function', 'CV3 LR-22', 'CV3 LR-23']),
 (ECSS12, 'Mixed analog and digital boards (13.14)', '13.14 a-b', r'13\.14 Mixed analog-digital PCB', 0, 8,
  'ECSS says planes should be separated, but 13.14c/d also allow one plane if splitting hurts. We chose one unbroken ground with zoning by placement, because a split under a crossing signal makes a big return loop (see the TI SCAA082A passage). That choice is carrier DEC-03 and the alternative note on split planes.',
  ['Split AGND and DGND planes', 'Plane splits', 'Analog and digital zoning', 'CV3 LR-24']),
 (ECSS12, 'Track width into a through-hole pad (14.3.5a)', '14.3.5 a', r'14\.3\.5 Fan out of PTH', 0, 5,
  'A track wider than half the pad pulls heat away during hand soldering and gives a cold joint. Power tracks into terminal blocks on the carrier are checked against it (LR-12).',
  ['Thermal relief', 'Hand soldering', 'CV3 LR-12']),
 # ---------------- ECSS-Q-ST-70-61C ----------------
 (ECSS61, 'Parts over 5 g must be supported', '8.x', r'Components weighing more than 5g', 1, 4,
  'Heavy parts on solder joints alone fatigue under vibration. The socketed Teensy, big electrolytics and screw terminals get glue or a hold-down (B1 FND-015, carrier LR-15, DEC-12).',
  ['Staking', 'Solder joint fatigue', 'CV3 LR-15', 'B1 FND-015']),
 (ECSS61, 'Lead-free soldering is out of scope', '1 Scope', r'does not cover lead-free soldering', 1, 1,
  'JLC assembles with lead-free solder, so this standard cannot be claimed for Board 1 or LC1 assembly. We use it for good practice only.',
  ['Reflow soldering', 'JLC capabilities']),
 # ---------------- NASA-HDBK-4001A ----------------
 (HDBK, 'DC ground currents upset magnetometers', 'sec. 4', r'sensitive magnetometer operations', 1, 4,
  'Board current flowing in a loop makes a static magnetic field. On Board 1 the 5V_SYS band near the MMC5983MA can add about 20-40 uT, the same size as the Earth field (FND-027). There was no room to move it, so the mag heading is treated as low-trust and calibrated at known load currents.',
  ['Magnetometer', 'Biot-Savart law', 'Hard-iron calibration', 'Ground loop', 'B1 FND-027']),
 (HDBK, 'Signal returns isolated from shields (5.2.3)', '5.2.3', r'galvanically isolated from harness shields', 3, 3,
  'A cable shield carries noise current. If it is also the signal return, that noise lands in the measurement. The load-cell 5th wire was tied to signal GND in v2 (FND-04); v3 sends it to chassis instead (DEC-04).',
  ['Load cell', 'Chassis bond', 'Common impedance coupling', 'CV3 LR-25', 'CV3 FND-04']),
 (HDBK, 'Pigtail shield terminations', '5.2.8', r'pigtail shield terminations severely degrade', 4, 4,
  'A shield joined through a long wire (pigtail) has inductance, so at high frequency it stops shielding. Keep the load-cell shield connection short and to chassis (DEC-04, LR-26).',
  ['Chassis bond', 'CV3 LR-26', 'CV3 DEC-04']),
 (HDBK, 'Interface isolation of at least 1 MOhm (5.3)', '5.3', r'5\.3 Interface Isolation Circuits', 0, 6,
  'This is why the SYNC pulse from Board 1 to the test box goes through a PC817 optocoupler: the two grounds stay apart (>1 MOhm), so no ground loop forms through the case (LR-27). Ethernet magnetics do the same for the network link, and LC1 shares no conductor with any other board (DEC-014).',
  ['Galvanic isolation', 'Optocoupler', 'SYNC link Board 1 to box', 'Ethernet', 'Ground loop', 'CV3 LR-27', 'LC1 DEC-014']),
 (HDBK, 'Pyrotechnic subsystem interfaces (5.2.6)', '5.2.6', r'5\.2\.6 Pyrotechnic Subsystem Interfaces', 0, 7,
  'Pyro circuits must not fire by accident and must not fail to fire. Board 1 keeps the pyro return local and away from sensors; LC1 adds arming, inhibits and a shorting plug. Carrier LR-28 only has to keep Board 1 ground isolated.',
  ['Pyro channel', 'Arming plug', 'Separation of measurement and firing', 'CV3 LR-28']),
 # ---------------- TI SCAA082A ----------------
 (HS, 'Do not split ground planes or route over a gap', 'Split ground planes', r'Split ground planes act as slot antennas', 0, 6,
  'Return current wants to flow right under its signal. A gap forces it around, making a loop antenna. This is the reason all three boards use solid, unsplit ground planes (B1 In1, carrier B.Cu, LC1 two inner GND layers).',
  ['Return current path', 'Plane splits', 'Solid ground plane', 'Split AGND and DGND planes', 'CV3 LR-23', 'LC1 DEC-013']),
 # ---------------- TI SNOA967A / SNOAA47 ----------------
 (TSENS, 'Ground planes carry heat to the sensor (2.1)', '2.1', r'2\.1 Ground Plane Considerations', 0, 4,
  'Copper conducts heat about 1000 times better than FR-4, so a plane shared with a hot IC warms the sensor. On the carrier, the thermocouple breakout row has no power pour under it (LR-31).',
  ['Sensor self-heating', 'Thermal resistance', 'Cold-junction compensation', 'CV3 LR-31']),
 (TSENS, 'Place the sensor away from heat sources (2.2)', '2.2', r'2\.2 Partitioning the PCB', 0, 4,
  'The MAX31856 cold-junction sensor reads its own die temperature, which must match the thermocouple terminals. So the LDO, diode and Teensy sit away from the TC row (carrier DEC-06, LR-30). Board 1 keeps the BMP581 33-57 mm from heat sources.',
  ['Cold-junction compensation', 'MAX31856', 'Barometer', 'Sensor self-heating', 'CV3 LR-30']),
 (TSENS, 'Isolation island cut-out (2.3)', '2.3', r'2\.3 Isolation Island', 0, 4,
  'A routed slot around a sensor blocks heat through the board. Not used on our boards (modules sit on headers, which already isolate them), noted as an option.',
  ['Sensor self-heating']),
 (TRES, 'Thermal resistance gives offset and lag', 'Eq. 1', r'TOFS is a temperature offset', 1, 6,
  'Whatever thermal resistance sits between the thing you measure and the sensor shows up as an offset and a slow response. Background for the barometer and cold-junction placement; no numbers were used.',
  ['Thermal resistance', 'Cold-junction compensation']),
 # ---------------- JPL thermal ----------------
 (JPL, 'Limit junction temperature', 'Practice', r'limiting the junction temperature', 1, 3,
  'Every active part gets a junction-temperature check: LP2985 on the carrier (58 mW, about 12 C rise), the Board 1 boost (about 45 C rise estimate), the LC1 eFuse with thermal vias (DEC-002).',
  ['Junction temperature', 'Thermal vias', 'CV3 LR-43']),
 # ---------------- NASA-STD-8739.10 ----------------
 (EEE, 'Derating must be specified and analysed (5.3.1)', '5.3.1', r'5\.3\.1 Derating', 0, 9,
  'The standard says derating must exist and be analysed, but gives no numbers. The numbers come from EEE-INST-002 (ceramic caps 0.60 of rated voltage), used on Board 1 (CHG-003). The carrier proposes a stricter 50 % (LR-40, waiting on bro).',
  ['Derating', 'MLCC DC bias derating', 'CV3 LR-40', 'B1 CHG-003']),
 # ---------------- GEVS ----------------
 (GEVS, 'Tailoring the verification plan', '1.x', r'can be tailored', 1, 4,
  'GEVS is written for spacecraft, but explicitly expects projects to tailor it. We keep its structure (verify every requirement, test before and after) and drop the space test levels.',
  ['Executed vs proposed checks', 'Bring-up procedure']),
 (GEVS, 'Comprehensive performance test after each stage (2.3.2)', '2.3.2', r'2\.3\.2 Comprehensive Performance Tests', 0, 5,
  'Same idea as our bring-up: test each board after assembly, then again after it is integrated in the case.',
  ['Bring-up procedure', 'Static test box prototype stages']),
 # ---------------- GSFC-STD-8001 ----------------
 (QA, 'IPC-2221 Class 3 design (5.1.1)', '5.1.1', r'5\.1\.1 PCBs shall be designed in accordance with IPC-2221', 0, 2,
  'NASA flight boards are Class 3. JLC standard builds are Class 2-type; we accepted that for ground hardware (carrier DEV-03).',
  ['IPC classes', 'JLC capabilities', 'CV3 DEV-03']),
 # ---------------- Teverovsky MLCC ----------------
 (CRK1, 'Larger chips crack more (1210 rule of thumb)', 'sec. 3', r'larger chips experience greater stress', 9, 3,
  'Board flex bends the chip; a longer chip sees more strain. LC1 FND-023 checks the 1206/1210 caps against board edges and mounting holes; C28 is C0G, which is stronger than X7R (same list, item 5).',
  ['MLCC cracking', 'C0G dielectric', 'X7R and X5R dielectrics', 'LC1 FND-023']),
 (CRK1, 'Hand-soldering rules for MLCCs (8.1)', '8.1', r'Direct contact by a soldering iron tip often causes thermal cracks', 0, 22,
  'These are the assembly rules attached to Board 1 (FND-022) and LC1: iron on the pad not the chip, short dwell, let it cool on its own, preheat. On the carrier the hand-soldered caps stay leaded (LR-41).',
  ['Hand soldering', 'MLCC cracking', 'CV3 LR-41', 'B1 FND-022']),
 (CRK2, 'Conclusion', 'slide 18', r'Cracking remains the major cause', 1, 12,
  'Background only: screening is not something we do. It confirms the hand-soldering rules above matter.',
  ['MLCC cracking']),
 # ---------------- whiskers ----------------
 (WHISK, 'Pb in Sn is a mitigation, not an elimination', 'slide 25', r'Pb in Sn is a mitigation', 1, 3,
  'Carrier v3 uses leaded HASL, which slows whisker growth but does not stop it (LR-42). Board 1 is ENIG, so there is no tin finish on its pads at all.',
  ['Metal whiskers', 'HASL', 'ENIG', 'CV3 LR-42']),
 # ---------------- Sood ----------------
 (SOOD1, 'Black pad in ENIG', 'slide 42', r'The .Black Pad. phenomenon', 0, 8,
  'The known weak spot of ENIG: a bad nickel layer gives brittle joints. We still chose ENIG for Board 1 (flat pads for QFN and fine pitch, no tin whiskers) because JLC controls the process and the risk is low at our volumes (FND-021).',
  ['Black pad', 'ENIG', 'HASL surface finish for Board 1', 'B1 FND-021']),
 (SOOD2, 'CAF and 7628 glass', 'slide 6', r'7628 Style', 0, 4,
  'Coarse 7628 glass leaves bigger resin gaps where copper can creep between holes (conductive anodic filament). Board 1 uses the JLC 7628 stackup, so FND-023 reviews hole-to-hole spacing on high-voltage nets.',
  ['Conductive anodic filament', 'JLC04161H-7628 stackup', 'FR-4', 'B1 FND-023']),
 # ---------------- boost / buck ----------------
 (BOOST, 'Step 1 output capacitor first', 'Step 1', r'1\. Place and Route the Output Capacitor', 0, 6,
  'In a boost the output cap carries the pulsed current, so its loop with the IC is the hot loop. Board 1 rev B moved the TPS61088 output caps to 1.8, 4.1 and 6.4 mm from the IC (FND-001). The "one via per amp" line is the source of the vias-per-amp rule.',
  ['Hot loop', 'Boost converter', 'Vias per amp', 'Loop inductance', 'B1 FND-001']),
 (BOOST, 'Step 2 inductor and switch node', 'Step 2', r'2\. Place and Route the Inductor and Snubber', 0, 5,
  'Keep the switch node small and keep FB far from it. On Board 1 the boost FB divider sits on the far side of the IC from SW (FND-014).',
  ['Switch node', 'Feedback divider', 'B1 FND-014']),
 (BOOST, 'Step 5 signal ground to power ground at one point', 'Step 5', r'5\. Connect the Signal Ground and Place Polygon Plane', 0, 6,
  'Large switching current must not flow through the quiet ground of the feedback parts.',
  ['Boost converter', 'Common impedance coupling']),
 (BUCK, 'Flat loop over a ground plane radiates least', 'VII Conclusion', r'VII\. CONCLUSION', 0, 6,
  'Supporting source for the Board 1 charger PMID loop fix (DEC-006, CHG-004) and the LC1 buck input cap: keep the high di/dt loop flat on one layer right over ground.',
  ['PMID capacitor loop', 'Hot loop', 'Buck converter', 'B1 DEC-006']),
 # ---------------- not applicable docs ----------------
 (HV, 'What this document covers', 'Abstract', r'corona and Paschen breakdown', 1, 3,
  'Corona and Paschen breakdown start at hundreds of volts. Our highest voltage is about 13 V (Board 1 pyro), so none of this applies. It is registered so the source check knows we looked.',
  []),
 (SEE, 'What this document covers', 'Contents', r'Table of Contents:', 0, 9,
  'Ranking parts by how much a radiation upset would hurt. All three boards are used on the ground, so not applicable.',
  []),
 (RAD, 'What this document covers', 'Introduction', r'In the last 25 years the National Geophysical', 1, 6,
  'Space radiation background. Ground use only, so not applicable.',
  []),
 (LCA, 'Conclusion', 'Conclusions', r'Conclusions\nGiven the outputs', 0, 6,
  'Their model predicted solder joints wearing out far sooner than the mission needed. The lesson we took: board flex near heavy parts drives joint fatigue, so stake heavy parts and hold the socketed Teensy down (B1 FND-015).',
  ['Solder joint fatigue', 'Staking', 'B1 FND-015']),
]

PRE = {'Edge and hole distances (Table 14-1)'}

DROP = re.compile(r'DOCUMENT APPROVED|Copyright|Submit Documentation Feedback|To be presented|www\.ti\.com|Check the GSFC Technical|'
                  r'^\s*ECSS-Q-ST-70-\d+_\d+\s*$|^\s*\d+\s*$|^\s*\d+ of \d+\s*$|SLVA773|NASA-HDBK-4001A\s*$|^\s*ECSS-Q-ST-70-\d+C?\s*Rev|^\s*$')

def clean(lines, limit=1400):
    out = []
    for ln in lines:
        if DROP.search(ln):
            if out and out[-1] != '':
                out.append('')
            continue
        out.append(ln.strip())
    # join wrapped lines into paragraphs, keep list items and ECSS ids on their own line
    paras, cur = [], ''
    for ln in out:
        if ln == '':
            if cur: paras.append(cur); cur = ''
            continue
        if re.match(r'^([a-z]\.|\d+\.|•|–|o |NOTE|ECSS-Q-ST)', ln) and cur:
            paras.append(cur); cur = ln
        else:
            cur = (cur + ' ' + ln).strip() if cur else ln
    if cur: paras.append(cur)
    if paras and paras[0][:1].islower():          # started mid-sentence: start at the next sentence
        m = re.search(r'[.;:] (?=[A-Z(])', paras[0])
        paras[0] = paras[0][m.end():] if m else paras[0]
    txt, n = [], 0
    for p in paras:
        p = re.sub(r'(\w)- (\w)', r'\1\2', p) if re.search(r'\w- \w', p) and not re.search(r'\w- (and|or) ', p) else p
        if n + len(p) > limit and txt:
            break
        txt.append(p); n += len(p)
    if txt and not re.search(r'[.:;)\]]$', txt[-1]):  # ended mid-sentence: stop at the last full stop
        m = list(re.finditer(r'[.;:](?= |$)', txt[-1]))
        if m:
            txt[-1] = txt[-1][:m[-1].end()]
        elif len(txt) > 1:
            txt.pop()
    return txt

def resolve(t):
    return t if t in NOTES else ALIAS.get(t)

missing = []
by_src = {}
for src, head, sec, pat, before, after, rel, embed in P:
    page, seg = pdfsnip.find(FILE[src], pat, before=before, after=after)
    if page is None:
        missing.append((src, head)); continue
    if head in PRE:
        raw = pdfsnip.find(FILE[src], pat, before=before, after=after, keep_ws=True)[1]
        quote = '> ```\n' + '\n'.join('> ' + l.rstrip() for l in raw if l.strip()) + '\n> ```'
    else:
        paras = clean(seg)
        quote = '\n>\n'.join('>  ' + p.replace('$', '\\$') for p in paras)
    users = [r for r in (resolve(e) for e in embed) if r]
    bad = [e for e in embed if not resolve(e)]
    if bad:
        print('WARN snippet embed target not found', head, bad)
    block = (f'### {head}\n'
             f'> [!quote] Page {page}, {sec}. [[{FILE[src]}#page={page}|Open the PDF at page {page}]]\n>\n{quote}\n\n'
             f'**How this ties to our boards:** {rel}')
    if users:
        block += '\n\n**Used in:** ' + ', '.join(f'[[{u}]]' for u in dict.fromkeys(users))
    by_src.setdefault(src, []).append(block)
    for u in dict.fromkeys(users):
        n = NOTES[u]
        if '## From the library' not in n['body']:
            add_section(u, '## From the library\nThe exact text this note relies on, quoted from the PDF (click the page link to open it there).')
        n['body'] += f'\n\n![[{src}#{head}]]'
        n['links'].append(src)

for src, blocks in by_src.items():
    add_section(src, '## Key passages from the PDF\nThe parts of this document we actually used, quoted word for word, with the page to jump to. '
                     'You should not need to open the PDF for these.\n\n' + '\n\n'.join(blocks))

print('snippets', sum(len(b) for b in by_src.values()), 'from', len(by_src), 'docs; missing', missing)
