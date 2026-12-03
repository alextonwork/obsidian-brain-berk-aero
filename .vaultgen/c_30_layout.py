from core import C
F = '20 Concepts/PCB Layout'
B1, CV, LC = 'Board 1', 'Carrier v3', 'LC1'

C('Solid ground plane', F, r'''
A whole copper layer (or nearly whole) connected to ground with no tracks, slots or splits in it, sitting right under the signal layer.''',
img=['board1_in1_gnd_plane.png'],
how=['Every signal trace and the plane under it form a transmission line; the return current flows in the plane directly beneath the trace.',
     'At high frequency the return current crowds under the trace because that path has the lowest inductance (smallest loop area).',
     'A continuous plane lets that happen for every signal at once, and every part grounds with one short via.'],
why=['Small loops mean low inductance, low radiation and low pickup — the single biggest noise-control step on a board.',
     'If the plane is cut, the return current detours around the cut and the loop opens up ([[Plane splits]]).',
     'That is why Board 1 keeps In1 with no tracks at all, LC1 has two solid inner planes, and carrier v3 keeps B.Cu 89 % copper with no B.Cu in the analog zones.'],
math=r'''Loop inductance of a trace of length $\ell$ at height $h$ over a plane, width $w$ (rough microstrip estimate): $$L \approx \frac{\mu_0 \ell}{2\pi}\ln\!\left(\frac{8h}{w}\right)$$ Halving $h$ (closer plane) or removing a detour cuts $L$ and the radiated field.''',
used='Board 1 In1 (verified by script: no tracks, no splits); carrier v3 B.Cu plane with "hops" only (DEC-01, DEC-02); LC1 In1 and In2 both GND (DEC-013).',
fails='Routing on the plane layer, splitting it into islands, or leaving long slots → return detours → crosstalk, EMI, ground bounce, ADC noise.',
alts=['Split AGND and DGND planes', 'Hatched copper pours'],
sources=['TI SCAA082A High speed layout guidelines', 'ECSS-Q-ST-70-12C Design rules for PCBs', 'NASA-HDBK-4001A Electrical grounding architecture'],
see=['Return current path', 'Plane splits', 'Stackup', 'Analog and digital zoning', 'GND stitching vias'],
tags=['layout', 'grounding', 'emc'], aliases=['ground plane', 'GND plane', 'reference plane', 'solid GND plane'], boards=[B1, CV, LC])

C('Return current path', F, r'''
The path the current takes back to its source. Every signal and power current flows in a loop; the "ground" half of the loop is the return path.''',
how=['At DC, return current spreads out and takes the lowest-resistance path.', 'Above roughly a few kHz it takes the lowest-inductance path: directly under the outgoing trace.', 'So the shape of the ground copper under a trace decides where the return flows.'],
why=['The loop area between outgoing and return current sets inductance, radiation and pickup.', 'Return currents of noisy circuits flowing under quiet ones cause shared-impedance noise.', 'Placement therefore keeps the pyro return under the pyro block and far from the sensors ([[Placement by noise and function]]).'],
sources=['TI SCAA082A High speed layout guidelines', 'NASA-HDBK-4001A Electrical grounding architecture'],
see=['Solid ground plane', 'Plane splits', 'Ground loop', 'Common impedance coupling'], tags=['layout', 'grounding'], aliases=['return path', 'return current', 'return paths'], boards=[B1, CV, LC])

C('Plane splits', F, r'''
Gaps or slots that divide a ground (or power) plane into separate regions.''',
how=['A signal crossing a split has no plane under it for that stretch.', 'Its return current must go around the end of the split, enlarging the loop.', 'The two plane halves also form a slot antenna driven by that detour.'],
why=['SCAA082A: do not split planes, never route over a gap; place blocks so no split is needed.', 'Carrier v2 was effectively split by 1.5 m of track on each layer: SCK1 was 40 of 41 mm not over a plane ([[CV3 FND-03]]).', 'v3 measured: SCK0 70 mm (was 91) not over plane.'],
alts=['Split AGND and DGND planes'], sources=['TI SCAA082A High speed layout guidelines', 'ECSS-Q-ST-70-12C Design rules for PCBs'],
see=['Solid ground plane', 'Return current path'], tags=['layout', 'grounding'], aliases=['split plane', 'plane split', 'slots in the plane'], boards=[CV])

C('Analog and digital zoning', F, r'''
Separating analog and digital circuits by **placement** on the board (different regions) while keeping one shared, unsplit ground.''',
img=['carrier_v3_routing_plot.png'],
how=['Put analog parts and their connectors in one zone, digital in another.', 'Route digital signals only in the digital zone, so their return currents stay there.', 'The shared plane joins the zones but the currents do not mix because each return stays under its own trace.'],
why=['ECSS 70-12C 13.14 asks for separate analog and digital zones.', 'SCAA082A says do not split the plane to do it.', 'On the carrier the ADS1220 modules have one GND pin each, so a split ground would force digital return current across the gap ([[Split AGND and DGND planes]]).'],
used='Carrier v3: Teensy and digital left (x 50-118), analog right (x 120-200), thermocouples bottom row ([[CV3 DEC-03]]). Board 1: noisy converters bottom, sensors in the middle.',
sources=['ECSS-Q-ST-70-12C Design rules for PCBs', 'TI SCAA082A High speed layout guidelines'],
see=['Solid ground plane', 'Placement by noise and function', 'CV3 LR-22'], tags=['layout', 'analog'], aliases=['zoning', 'analog/digital zoning'], boards=[CV, B1])

C('Placement by noise and function', F, r'''
Placing parts so noisy and sensitive circuits are far apart, each block is next to what it connects to, and cables leave from one edge.''',
how=['Group each IC with its own passives.', 'Order blocks along the board from noisiest to quietest.', 'Put connectors where the cables go, with protection (load switch, filter) right at the connector.'],
why=['Distance is the cheapest filter: coupled field falls off with distance.', 'Short connections mean short loops.', 'Board 1 order: ports → radio → sensors (quiet middle) → pyro → power converters (bottom).'],
used='Board 1 pyro limiter moved from 7 mm to ≥ 28.6 mm from the baro and mag ([[B1 FND-005]]); BMP581 33-57 mm from heat sources; carrier TC row ≥ 30 mm from U1, D1, Teensy ([[CV3 TMP-002]]).',
sources=['TI SNOA967A Temperature sensor PCB guidelines', 'NASA-HDBK-4001A Electrical grounding architecture'],
see=['Analog and digital zoning', 'Board 1 layout walkthrough', 'Critical analog track'], tags=['layout'], aliases=['placement', 'component placement'], boards=[B1, CV, LC])

C('Board 1 layout walkthrough', F, r'''
The guided tour of [[Board 1]]: why each block sits where it does (from `board1/LAYOUT_WALKTHROUGH.md`).''',
how=['Stackup first: F.Cu signals + pour, In1 solid GND, In2 signals + pour, B.Cu signals + pour.', 'Then placement top to bottom: ports, J_BOX1, radio, sensors, GPS at the right edge, pyro middle-right, power at the bottom, Teensy lower-left.', 'Then routing: Freerouting on F/In2/B, a path-finder for leftovers, signals 0.2 mm, power 0.5 mm or pours, pyro 1.0 mm (0.6 min).'],
why=['Each placement shortens one loop or increases one distance.', 'DRC only proves legality, so the walkthrough has an "honest list" of what still needs a human look.', 'The rework superseded parts of it; where it disagrees, the board and the rework doc win.'],
extra=r'''**KiCad keys used while reading:** Ctrl+Shift+F find a ref · Ctrl+click a pad to highlight its net · +/− step layers · Ctrl+H high-contrast · Ctrl+B unfill zones, B refill · Alt+3 3D view.''',
img=['board1_full_after.png'],
see=['Placement by noise and function', 'Solid ground plane', 'Autorouter blind spots', 'KiCad hotkeys'], tags=['layout', 'board1'], aliases=['layout walkthrough'], boards=[B1])

C('Stackup', F, r'''
The order, thickness and material of every copper and dielectric layer in a PCB.''',
img=['board1_r35_layers.png'],
how=['Copper layers are separated by core (cured laminate) and prepreg (glass cloth with resin that bonds the layers).', r'Each dielectric has a thickness and a relative permittivity $\\varepsilon_r$.', 'These set trace impedance, plane-to-signal spacing and capacitance between layers.'],
why=['Impedance calculations need the real thickness and εr ([[Microstrip impedance]]).', 'A plane close under the signal layer gives tight return loops.', 'So Board 1 and LC1 assume JLC04161H-7628, and bro must pick it at order ([[B1 UNK-003]]).'],
used='Board 1: 4 layers 1.6 mm, JLC04161H-7628, 1 oz/1 oz. LC1: 4 layers, In1/In2 GND. Carrier v3: 2 layers, B.Cu as plane.',
alts=['4-layer carrier board'], sources=['JLCPCB JLC04161H-7628 stackup data'],
see=['JLC04161H-7628 stackup', 'Prepreg and core', 'Dielectric constant', 'Solid ground plane'], tags=['layout', 'fab'], aliases=['stack-up', 'layer stack', '4-layer stackup'], boards=[B1, LC, CV])

C('JLC04161H-7628 stackup', F, r'''
JLCPCB's standard 4-layer 1.6 mm stackup using 7628 glass prepreg: outer prepreg about 0.2104 mm, εr about 4.4.''',
how=['Top copper → 0.2104 mm 7628 prepreg → In1 → core → In2 → prepreg → bottom.', r'Data mirrored from JLC\'s API at github.com/gsuberland/jlcpcb_autogenerated_stackups.', 'Inner copper 0.5 oz or 1 oz options.'],
why=['It is the cheap default, and its numbers are published, so impedance is calculable.', 'Board 1 GPS feed 0.36 mm → 51.0 Ω only holds on this stackup.', '7628 is a coarse glass weave, relevant to CAF ([[B1 FND-023]]).'],
sources=['JLCPCB JLC04161H-7628 stackup data'], see=['Stackup', 'Microstrip impedance', 'Conductive anodic filament'], tags=['fab', 'layout'], aliases=['JLC04161H-7628', '7628'], boards=[B1, LC])

C('Prepreg and core', F, r'''
The two dielectric materials in a multilayer PCB. **Core** is fully cured laminate with copper on both sides; **prepreg** is resin-impregnated glass cloth that is cured during lamination to bond layers.''',
how=['Glass weave styles (7628, 2116, 1080...) differ in thickness and resin content.', 'Resin content changes the effective εr.', 'Lamination presses cores and prepreg together under heat.'],
why=['The prepreg under the top layer sets microstrip impedance.', 'Coarse weaves leave resin-poor gaps that can host CAF.', 'Fabs publish their stackups so designers can calculate.'],
see=['Stackup', 'Dielectric constant', 'Conductive anodic filament', 'FR-4'], tags=['fab'], aliases=['prepreg', 'core'], boards=[B1])

C('Dielectric constant', F, r'''
Relative permittivity $\\varepsilon_r$ of the PCB insulation: how much it slows signals and increases capacitance compared with vacuum. FR-4 is about 4.2-4.6.''',
how=[r'Signal speed $v = c/\sqrt{\varepsilon_{eff}}$.', r'A microstrip sees a mix of board and air, so $\\varepsilon_{eff}$ is between 1 and εr.', 'Capacitance per length scales with εr.'],
why=['It sets impedance and wavelength on the board.', 'At 1.575 GHz on FR-4, a wavelength on the board is about 10 cm.', 'An 18 mm GPS trace is then 0.17 λ — long enough that impedance matters ([[B1 FND-007]]).'],
math=r'''$$\lambda = \frac{c}{f\sqrt{\varepsilon_{eff}}} = \frac{3\times10^8}{1.575\times10^9\sqrt{3.3}}\approx 0.105\ \text{m}$$''',
see=['Microstrip impedance', 'Stackup', 'Electrical length'], tags=['rf', 'layout'], aliases=['εr', 'permittivity', 'er'], boards=[B1])

C('Microstrip impedance', F, r'''
The characteristic impedance $Z_0$ of a trace on an outer layer over a ground plane, set by trace width $w$, dielectric height $h$, copper thickness $t$ and εr.''',
how=['A trace and its plane are a transmission line with capacitance and inductance per unit length.', r'$Z_0 = \sqrt{L/C}$; wider trace → more C → lower $Z_0$.', 'Hammerstad–Jensen closed-form equations give $Z_0$ to about 1 %.'],
why=['RF parts (GPS, radio) are designed for 50 Ω; a mismatch reflects power.', r'Reflection coefficient $\\Gamma = (Z-50)/(Z+50)$: 67 Ω gives Γ = 0.15, about 2 % power lost — small, but free to fix.', 'Board 1 changed the GPS feed from 0.2 mm (68 Ω) to 0.36 mm (51.0 Ω) and shortened it from 18 to 6.1 mm ([[B1 DEC-004]]).'],
math=r'''Hammerstad–Jensen (for $w/h \ge 1$, simplified):
$$\varepsilon_{eff} = \frac{\varepsilon_r+1}{2}+\frac{\varepsilon_r-1}{2}\left(1+\frac{12h}{w}\right)^{-1/2}$$
$$Z_0 = \frac{120\pi}{\sqrt{\varepsilon_{eff}}\left[\frac{w}{h}+1.393+0.667\ln\left(\frac{w}{h}+1.444\right)\right]}$$
Board 1: $h=0.2104$ mm, $\varepsilon_r=4.4$, $w=0.36$ mm → $Z_0\approx 51$ Ω. See [[GPS microstrip calculation]].''',
img=['plot_microstrip_z0.png'],
used='GPS_RF_IN on Board 1; teardrops skipped on that net so its width stays constant ([[B1 DEC-005]]).',
sources=['JLCPCB JLC04161H-7628 stackup data'], see=['Dielectric constant', 'Coplanar waveguide', 'GPS antenna feed', 'Electrical length'],
tags=['rf', 'layout'], aliases=['characteristic impedance', '50 ohm trace', 'Z0', 'Hammerstad-Jensen', '50 Ω'], boards=[B1])

C('Electrical length', F, r'''
A trace's length measured in wavelengths at the signal frequency. Rule of thumb: above about λ/10 a trace must be treated as a transmission line.''',
how=[r'Wavelength on the board $\\lambda = c/(f\\sqrt{\\varepsilon_{eff}})$.', r'Electrical length $= \\ell/\\lambda$.', 'Short lines (< λ/20) barely transform the impedance.'],
why=['GPS 1.575 GHz: λ ≈ 105 mm, so 18 mm ≈ 0.17 λ (matters) and 6.1 mm ≈ 0.06 λ (minor).', 'CAN at 1 Mbit/s: edges of tens of ns, line lengths of cm on the board are electrically short.', 'SPI at a few MHz over 50-70 mm: fine.'],
math=r'$$\frac{\ell}{\lambda} = \frac{18\,\text{mm}}{105\,\text{mm}} \approx 0.17$$', see=['Microstrip impedance', 'Dielectric constant'], tags=['rf'], aliases=['wavelength'], boards=[B1])

C('Coplanar waveguide', F, r'''
A trace with ground copper on both sides on the same layer (CPWG when there is also a plane below), often with via fences.''',
how=['The side grounds add capacitance, lowering $Z_0$ for a given width.', 'Via fences tie the side grounds to the plane.', 'The gap to the pour is part of the design.'],
why=['It shields the RF trace from neighbours.', 'It was offered as an option in the audit B1 fix.', 'Board 1 used plain microstrip with a ≥ 0.6 mm pour gap instead, and no via fence was added (REWORK note).'],
see=['Microstrip impedance', 'Via fence'], tags=['rf', 'layout'], aliases=['CPWG', 'grounded coplanar waveguide'], boards=[B1])

C('Via fence', F, r'''
A row of ground vias along both sides of an RF trace, stitching the side copper to the plane.''',
how=['Vias spaced well under λ/10 apart.', 'They block fields leaking sideways.', 'They also give the return current a direct path near the trace.'],
why=['Recommended in the GPS fix (B1 audit).', 'Not added on Board 1 because the feed is only 6.1 mm.', 'Open item for any longer RF run.'],
see=['Coplanar waveguide', 'GND stitching vias'], tags=['rf', 'layout'], aliases=['via fencing'], boards=[B1])

C('GND stitching vias', F, r'''
Vias that tie ground pours on different layers together at regular spacing (Board 1: about every 3 mm).''',
how=['Each pour on F/In2/B is joined to the In1 plane.', 'Spacing short compared with the wavelengths of noise.', 'Removes floating or resonating islands.'],
why=['An unstitched pour can act as an antenna.', 'Stitching gives return currents many short paths.', 'Five were removed on Board 1 to fit the 25.4 mm RFM96W row spacing — DRC clean.'],
see=['Solid ground plane', 'Copper pour', 'Copper islands'], tags=['layout', 'grounding'], aliases=['stitching vias', 'ground stitching'], boards=[B1])

C('Copper pour', F, r'''
A zone that fills empty board area with copper of one net (usually GND), with clearance to other nets.''',
how=['Drawn as a zone outline with a net and priority.', 'The fill algorithm floods it around other copper (KiCad: press B to refill).', 'Connection to pads is solid or thermal relief.'],
why=['More copper = lower impedance ground, better shielding, better heat spreading.', 'Balanced copper also helps the fab (less warp).', 'Pours must be refilled after edits, or Gerbers carry stale copper — release.py refills on a temp copy.'],
see=['Solid ground plane', 'Thermal relief', 'Copper islands', 'Hatched copper pours'], tags=['layout'], aliases=['pour', 'zone', 'zones', 'GND pour', 'zone fill'], boards=[B1, CV, LC])

C('Copper islands', F, r'''
Isolated pieces of copper left by a pour that connect to nothing (or to their net by a single thin neck).''',
how=['Pours flood every gap including tiny ones.', 'Islands with no connection float.', 'KiCad can remove them; Board 1 scripts (islands.py) connected the last GND islands.'],
why=['A floating island couples noise and can resonate.', 'Very small islands can lift (ECSS: features ≥ 0.1 mm).', 'So islands are removed or stitched.'],
see=['Copper pour', 'GND stitching vias', 'Slivers'], tags=['layout'], aliases=['islands', 'floating copper'], boards=[B1])

C('Slivers', F, r'''
Very thin copper or solder-mask features that can peel or break off during fabrication.''',
how=['Created where pours squeeze between pads.', 'ECSS 70-12C 7.7a: copper and dielectric features ≥ 0.1 mm.', 'Zone minimum width (carrier 0.2 mm) prevents them.'],
why=['A loose sliver can short two nets.', 'Mask slivers lift and expose copper.', 'So minimum widths are set in the board rules.'],
see=['Copper islands', 'Solder mask', 'CV3 LR-07'], tags=['fab', 'layout'], aliases=['sliver'], boards=[CV])

C('Hatched copper pours', F, r'''
Pours made of a crosshatch grid instead of solid copper.''',
how=['Copper lines in a mesh.', 'Less copper area.', 'ECSS 70-12C 7.6: large planes should be hatched for venting.'],
why=['In vacuum, solid planes can trap moisture that outgasses and delaminates.', 'Hatching raises plane impedance about 2.5× (SRC-010 7.6 note).', 'Ground use does not have vacuum, so the carrier stays solid ([[CV3 DEV-02]]).'],
see=['Copper pour', 'Solid ground plane'], tags=['layout', 'fab'], aliases=['hatched pour', 'hatching'], kind='alternative', boards=[CV])

C('Via', F, r'''
A plated hole that connects copper on different layers. Described by drill (hole) diameter and pad (ring) diameter, e.g. 0.6/0.3 mm.''',
how=['Drilled, then the barrel is copper plated.', 'The ring around the hole on each layer is the annular ring.', 'Vias add a little inductance (about 0.5-1 nH) and resistance.'],
why=['They let traces change layers and connect parts to planes.', 'Each via in a hot loop adds inductance.', 'Sizes trade density against reliability ([[Annular ring]]).'],
used='Board 1: 0.6/0.3 standard plus 0.45/0.2 GND vias at tight IC pins (both JLC standard). Carrier v3: 0.9/0.3 to meet ECSS hole + 0.6 ([[CV3 DEC-10]]). LC1 FIRE netclass 1.0/0.5.',
see=['Annular ring', 'Via in pad', 'Tented via', 'Teardrop', 'Via inductance', 'Vias per amp'], tags=['layout', 'fab'], aliases=['vias', 'plated via'], boards=[B1, CV, LC])

C('Via inductance', F, r'''
The small series inductance of a via barrel, roughly $L \approx 0.2\,h[\ln(4h/d)+1]$ nH with $h$ and $d$ in mm.''',
math=r'For a 1.6 mm board, 0.3 mm hole: $L\approx0.2\times1.6\times[\ln(21.3)+1]\approx 1.3$ nH through the whole board; about 0.2-0.4 nH to In1.',
how=['A via is a short wire.', 'Its inductance adds to whatever loop it is in.', 'Parallel vias divide it.'],
why=[r'In a hot loop each via adds $L\\,di/dt$ spike.', 'That is why hot loops are kept on one layer ([[PMID capacitor loop]]).', 'And why decoupling caps have their own via next to the pad.'],
see=['Via', 'Hot loop'], tags=['layout', 'emc'], aliases=[], boards=[B1])

C('Annular ring', F, r'''
The copper ring left around a drilled hole: $(D_{pad} - D_{hole})/2$.''',
how=['Drills wander a little and the layers misregister.', 'A bigger ring tolerates more wander before the hole breaks out of the pad.', 'ECSS 70-12C 7.5.3: component pad hole + ≥ 0.8 mm, via pad hole + ≥ 0.6 mm.'],
why=['Breakout weakens the joint and can crack the plating connection.', 'NASA Sood: thin annular rings are a known failure mechanism.', 'Carrier v3 raised PTH pads 1.7 → 1.8 mm and vias 0.6 → 0.9 mm pad ([[CV3 FND-05]], [[CV3 FND-06]]).'],
math=r'$$AR = \frac{D_{pad}-D_{hole}}{2}$$ Carrier v2 via 0.6/0.3 → 0.15 mm ring; v3 0.9/0.3 → 0.3 mm.',
sources=['ECSS-Q-ST-70-12C Design rules for PCBs', 'Sood Building reliable PCBs lessons learned'], see=['Via', 'Pad size'], tags=['fab', 'layout'], aliases=['annular rings', 'ring'], boards=[CV, B1])

C('Pad size', F, r'''
The copper land diameter or shape for a component lead or SMD terminal.''',
how=['Through-hole: pad diameter = hole + ring.', 'SMD: land pattern per the datasheet or IPC-7351.', 'The fab and assembler need a mask opening around each pad.'],
why=['Too small → weak joint, breakout; too big → bridges between pads.', 'Carrier: 2.54 mm pitch headers at 1.8 mm pads leave a 0.74 mm gap.', 'Board 1 checked every IC land pattern against its datasheet (e.g. BQ25622 RYK0018A pad for pad).'],
see=['Annular ring', 'Footprint'], tags=['layout'], aliases=['pads'], boards=[CV, B1])

C('Teardrop', F, r'''
A tapered copper fillet where a narrow track meets a larger pad or via.''',
img=['board1_teardrops.png'],
how=['A small zone joins the track edge smoothly to the pad.', 'It spreads mechanical and thermal stress over a wider neck.', 'It also gives margin if the drill wanders into the junction.'],
why=['ECSS 70-12C recommends them ("should").', 'They reduce cracks at the track-pad joint under vibration and thermal cycling.', 'Board 1 got 472-473 scripted teardrops; GND (poured) and GPS_RF_IN (impedance) skipped ([[B1 DEC-005]], [[B1 CHG-001]]).'],
fails='KiCad 7 SWIG cannot set the teardrop type, so the script text-patches the attribute; whether KiCad 10 keeps them was still to be seen ([[B1 UNK-010]]).',
sources=['ECSS-Q-ST-70-12C Design rules for PCBs'], see=['Via', 'Annular ring'], tags=['layout', 'fab'], aliases=['teardrops'], boards=[B1])

C('Thermal relief', F, r'''
Connecting a pad to a copper pour through a few thin spokes instead of solid copper.''',
how=['Usually 2-4 spokes of fixed width.', 'The spokes slow heat flowing from the pad into the plane.', 'So a soldering iron can bring the pad up to temperature.'],
why=['A through-hole pad solid to a big plane is very hard to hand-solder (cold joints).', 'SMD pads are reflowed, so solid connection gives better ground and heat ([[CV3 DEC-11]]).', 'ECSS 70-12C 14.3.3j asks for thermal relief on PTH to planes.'],
used='Board 1 and carrier: SMD solid, THT thermal relief.', alts=['Thermal relief everywhere'],
see=['Starved thermal relief', 'Copper pour', 'Hand soldering'], tags=['layout', 'assembly'], aliases=['thermal reliefs', 'thermal spokes'], boards=[B1, CV])

C('Starved thermal relief', F, r'''
A thermal relief where fewer spokes than required actually connect, because other copper blocks the rest.''',
how=['Tracks or clearances cut the pour around the pad.', 'The fill can only reach the pad on one side.', 'KiCad DRC flags it as starved_thermal.'],
why=['One thin spoke is a high-resistance, unreliable ground.', 'Carrier v2 accepted 2; v3 had 7 and fixed them by spoke angle and short stubs ([[CV3 FND-07]], [[CV3 FND-13]]).', 'Board 1: KiCad 10 found 4 on U12/U13 exposed-pad vias that KiCad 7 missed ([[B1 FND-019]]).'],
see=['Thermal relief', 'KiCad 7 versus KiCad 10'], tags=['layout', 'drc'], aliases=['starved thermal', 'starved thermals', 'starved_thermal'], boards=[B1, CV])

C('Tented via', F, r'''
A via covered by solder mask instead of left with exposed copper.''',
how=['The mask layer simply has no opening over the via.', 'JLC tents vias by default when asked.', 'Holes may still be partly open from below.'],
why=['Prevents solder bridging to nearby pads during hand assembly.', 'Protects the plane from scratches.', 'ECSS says no tented vias in space (trapped contaminants and outgassing), so the carrier records it as a deviation ([[CV3 DEV-01]]).'],
alts=['Untented vias per ECSS'], see=['Via', 'Solder mask', 'Via in pad'], tags=['fab'], aliases=['tented vias', 'tenting'], boards=[B1, CV])

C('Via in pad', F, r'''
A via placed inside an SMD pad.''',
how=['Without filling and capping, the open hole wicks solder away from the joint during reflow.', 'The joint starves or voids.', 'Filled-and-capped via-in-pad is a paid fab option.'],
why=['ECSS: no vias in component pads.', 'Board 1: none left in any component pad, only on test pads and a J_BOX1 mechanical tab.', 'U8 CE via ring overlapping its pin was moved 0.1 mm ([[B1 CHG-002]]).'],
see=['Via', 'Same-net via to pad spacing'], tags=['fab', 'layout'], aliases=['via-in-pad', 'vias in pads'], boards=[B1])

C('Same-net via to pad spacing', F, r'''
A via very close to a pad of the **same** net. Electrically fine; for the fab it can leave no room for a solder-mask dam between them.''',
how=['DRC ignores same-net spacing.', 'JLC DFM flags vias 0.02-0.09 mm from pads.', 'Without a mask dam, solder can flow from the pad into the via.'],
why=['It causes a fab query or a starved joint.', 'CHG-006 moved 15 vias; 7 boxed-in ones stayed, all tented ([[B1 FND-020]]).', 'jlc_precheck does not cover this case (handoff note).'],
see=['Solder mask dam', 'JLC DFM', 'Via in pad'], tags=['fab', 'dfm'], aliases=['via-to-pad'], boards=[B1])

C('Solder mask', F, r'''
The coloured polymer layer over the copper, with openings only where parts are soldered.''',
how=['Applied as liquid photo-imageable ink, exposed and developed.', 'Openings are slightly larger than pads (expansion).', 'Minimum web between openings about 0.1 mm (ECSS 7.8.2.2: ≥ 100 µm).'],
why=['Stops solder bridging and protects copper.', 'Under the BMP581, mask creates a step that stresses the MEMS — Bosch says no mask under the sensor ([[B1 FND-026]]).', 'Mask openings exposing traces are DFM dangers ([[B1 FND-031]]).'],
see=['Solder mask dam', 'Tented via', 'Silkscreen'], tags=['fab'], aliases=['soldermask', 'mask'], boards=[B1, CV, LC])

C('Solder mask dam', F, r'''
The strip of solder mask left between two adjacent openings (also called a web or bridge).''',
how=['Needs a minimum width (JLC green 1 oz: about 0.1 mm).', 'If openings overlap, the dam disappears.', 'JLC DFM reports "mask bridge" when it is too thin.'],
why=['Without a dam, solder flows between pads or into vias.', 'Board 1 r36 DFM: mask bridge 0.01 mm (3) — all inside stock footprints, same net.', 'Moving 15 vias in CHG-006 made room for dams.'],
see=['Solder mask', 'Same-net via to pad spacing'], tags=['fab'], aliases=['mask dam', 'mask web', 'mask bridge'], boards=[B1])

C('Silkscreen', F, r'''
The printed ink layer with reference designators, polarity marks, labels and logos.''',
how=['Printed after the mask.', 'Minimum text height and line width at the fab (JLC: 1.0 mm high, 0.15 mm line).', 'Ink is clipped where it would land on pads or holes.'],
why=['Labels prevent assembly and wiring mistakes (polarity!).', 'ECSS 6.4 req 1200015: mark the board with part number and revision ([[B1 FND-029]]).', 'Silk on pads stops solder wetting, so DFM flags silk-to-pad.'],
used='Board 1 r36: + / - on both batteries both sides, ARM PLUG, CH1/CH2, SYNC>BOX, VTVL BOARD 1, REV B r36, "PYRO: DUMMY LOAD ONLY UNTIL REVIEWED". Carrier: "SYNC" / "B1 GND" so nobody ties it to box GND; 18 labels widened 0.12 → 0.15 mm ([[CV3 FND-15]]). Berk Aero logo (2026-11-12): Board 1 r37 top silk ([[B1 CHG-010]]) and LC1 front silk ([[LC1 DEC-031]], proposed); the finest logo strokes are about 0.2 mm, close to the 0.15 mm minimum, so they may print soft.',
see=['Reference designator', 'JLC DFM'], tags=['fab'], aliases=['silk', 'silkscreen labels', 'silk labels'], boards=[B1, CV, LC])

C('Reference designator', F, r'''
The unique label of each part (R21, U9, C5...).''',
how=['Assigned in the schematic.', 'Shown on silkscreen and the Fab layer.', 'Used in BOM and CPL.'],
why=['Links the schematic, board and assembly.', 'Board 1 hid about 110 refs on silk for space but kept them on F.Fab.', 'Findings cite refs so a human can find the spot (Ctrl+Shift+F in KiCad).'],
see=['Silkscreen', 'BOM'], tags=['fab'], aliases=['refdes', 'reference designators', 'refs'], boards=[B1])

C('Courtyard', F, r'''
The keep-out outline around a footprint that no other part's courtyard may overlap.''',
how=['Drawn on the F.Courtyard/B.Courtyard layer of each footprint.', 'DRC checks overlap.', 'It reserves room for the part body, solder fillet and tools.'],
why=['Overlapping courtyards mean parts collide or cannot be soldered.', 'KiCad 10 caught R8/TP7 touching ([[B1 FND-019]]).', 'v2 had a J19/C9 courtyard overlap fixed in v3.'],
see=['Footprint', 'DRC'], tags=['layout'], aliases=['courtyards'], boards=[B1, CV])

C('Footprint', F, r'''
The PCB land pattern of a part: pads, holes, silk, courtyard and fab outline.''',
how=[r'Drawn from the datasheet\'s recommended land pattern.', 'Pad 1 position and orientation must match the symbol.', 'Libraries: KiCad stock or custom (`vtvl_board1.pretty`, `lc1.pretty`).'],
why=['A wrong footprint means a dead board.', 'Board 1 checked BQ25622 pad for pad; MMC5983MA pin 1 is rotated 90° vs the drawing; RFM96W rows are 25.4 mm not 26.67.', 'LC1 swapped parts whose footprint could not be verified (TPS25947, IRLHS6342, SiS444DN).'],
see=['Pad size', 'Courtyard', 'Land pattern verification'], tags=['layout'], aliases=['footprints', 'land pattern'], boards=[B1, CV, LC])

C('Land pattern verification', F, r'''
Checking a footprint's pads against the manufacturer's drawing: positions, sizes, pitch, pin 1, exposed pad.''',
how=['Read the mechanical drawing and recommended land pattern.', 'Measure the KiCad footprint (scripted or with the measure tool).', 'Confirm pin 1 marking against the symbol.'],
why=['Library footprints can differ from the specific part.', r'LC1 FND-002: KiCad BQ25886 EP 2.6 mm vs TI example 2.7 mm — solderable, bro\'s call.', r'The paper design\'s parts were changed where this check could not be done.'],
see=['Footprint'], tags=['process', 'layout'], aliases=[], boards=[B1, LC])

C('Keepout rule area', F, r'''
A KiCad rule area that forbids tracks, vias, copper or pads on chosen layers inside a region.''',
how=['Drawn like a zone with "keepout" rules.', 'DRC enforces it.', 'Board 1 keep_U2_BMI088 and keep_U4_BMP581 on F.Cu only.'],
why=['Bosch: no routing or structures on the top layer under an inertial sensor; inner/bottom allowed.', 'A rule area makes the rule survive future edits.', 'Residual: 2 vias at the BMI088 east edge stay outside it ([[B1 FND-025]]).'],
see=['MEMS package stress', 'B1 DEC-007'], tags=['layout'], aliases=['rule area', 'keepout', 'keep-out'], boards=[B1])

C('Netclass', F, r'''
A named set of nets that share routing rules (track width, clearance, via size).''',
how=['Assign nets to a class in the project.', r'The router and DRC use that class\'s rules.', 'Custom .kicad_dru rules can add conditions.'],
why=['Fire/pyro nets need wide tracks; ISO nets need extra clearance.', 'LC1: FIRE 0.8 mm / 0.2 mm / 1.0-0.5 vias, PWR 0.5 mm, default 0.2 ([[LC1 DEC-012]]).', 'Carrier: ISO netclass keeps B1_GND ≥ 0.8 mm from box copper. Board 1: HiCurrent for pyro.'],
fails='pcbnew SaveBoard overwrites the .kicad_pro and drops netclasses, so LC1 write_project() runs after every save.',
see=['Clearance', 'Custom design rules', 'Isolation clearance'], tags=['layout'], aliases=['netclasses', 'net class'], boards=[B1, CV, LC])

C('Clearance', F, r'''
The minimum distance between copper of different nets.''',
how=['Set per board, per netclass and by custom rules.', 'JLC standard: 0.10 mm (2L) / 0.09 mm (multilayer) minimum.', 'Higher voltage or isolation needs more.'],
why=['Too close → shorts from fab tolerance or contamination.', 'The carrier ISO rule (≥ 0.8 mm) keeps grounds isolated.', 'Boards use 0.15-0.2 mm, comfortably above JLC.'],
see=['Isolation clearance', 'Netclass', 'JLC capabilities'], tags=['layout'], aliases=['clearances', 'spacing'], boards=[B1, CV, LC])

C('Isolation clearance', F, r'''
Extra copper spacing between two circuits that must never connect, such as Board 1 ground and the box ground on the carrier.''',
how=['B1_GND lives on its own island at J19 and the opto LED side.', 'A custom DRC rule (ISO netclass) enforces ≥ 0.8 mm.', 'The opto bridges the gap with light, not copper.'],
why=['A contaminated or too-narrow gap could leak current and tie the grounds.', 'Verified by geometry script: nearest carrier copper 0.80 mm (B.Cu), 1.50 mm (F.Cu).', 'NASA-HDBK-4001A asks for hard isolation ≥ 1 MΩ across such interfaces.'],
see=['Galvanic isolation', 'Optocoupler', 'Netclass'], tags=['layout', 'isolation'], aliases=['ISO netclass', 'ISO clearance'], boards=[CV])

C('Track width', F, r'''
The width of a copper trace; sets resistance, current capacity and (on RF) impedance.''',
how=['Default signals 0.2 mm on these boards.', 'Power 0.5 mm or pours; pyro/fire 0.6-1.0 mm.', 'Narrowed (necked) only at fine-pitch pins.'],
why=['Wider = less drop and heat, but needs room.', 'RF width is fixed by impedance, not current.', 'ECSS 14.3.5: track into a PTH pad ≤ half the pad diameter (carrier check R6).'],
see=['Trace current capacity', 'Neck-down', 'Microstrip impedance'], tags=['layout'], aliases=['trace width', 'track widths'], boards=[B1, CV, LC])

C('Neck-down', F, r'''
A short narrow section where a wide track must enter a small pad at fine pitch.''',
how=['A 0.8 mm fire track cannot enter a 0.4 mm pad at 0.65 mm pitch.', 'So the last mm is pad-width.', 'LC1 places pad-width stubs to a locked 0.6 mm bar, and the router only lands full width on the bar ([[LC1 DEC-015]]).'],
why=['The autorouter has no neck-down feature.', 'A short neck adds little resistance and is heat-sunk at both ends.', 'Board 1 BQ25622 BAT neck 0.2 × 1.3 mm at up to 5 A: about 3.5 mΩ, ~5 °C local rise ([[B1 FND-028]]).'],
math=r'$R = \rho L/(wt) = 1.7\times10^{-8}\times1.3\,\text{mm}/(0.2\,\text{mm}\times35\,\mu m)\approx 3.2$ mΩ; at 5 A $P = 80$ mW.',
see=['Track width', 'Trace current capacity'], tags=['layout'], aliases=['neck', 'necks', 'necking'], boards=[B1, LC])

C('Critical analog track', F, r'''
A trace carrying a low-amplitude, high-resolution analog signal. ECSS 70-12C calls these "highly critical": ground plane, minimum length, one layer, minimal vias, and priority in placement.''',
how=['Load cell full scale ≈ 2 mV/V × 3.3 V = 6.6 mV.', 'Keep the + and − traces together as a pair so both pick up the same noise (common mode, rejected by the ADC).', 'Place the ADC next to the connector so the pair is millimetres long.'],
why=['At gain 128, 24-bit, one count is about 3 nV input-referred: µV of pickup is ruinous.', 'Carrier v2: 106/102 mm, two layers, vias ([[CV3 FND-01]]). v3: 9.5/9.5 mm, F.Cu, 0 vias.', 'The proposed limit is ≤ 25 mm, one layer, no vias ([[CV3 THR-002]]).'],
used='checks.py M1/M2 measure length, layers, vias and length not over plane.',
alts=['Long shielded pair to the ADS1220'], sources=['ECSS-Q-ST-70-12C Design rules for PCBs'],
see=['Load cell', 'Differential signal', 'Analog and digital zoning', 'Geometry checks script'], tags=['layout', 'analog'], aliases=['highly critical analog', 'critical tracks'], boards=[CV])

C('Differential signal', F, r'''
A signal carried as the difference between two wires, so noise that hits both equally (common mode) cancels.''',
how=['Two conductors close together see the same interference.', 'A differential receiver (ADC input, CAN transceiver, INA) subtracts them.', 'Rejection ratio (CMRR) tells how well.'],
why=['Load cell AIN1-AIN2, CAN_H-CAN_L, INA333 continuity sense all rely on it.', 'Routing the pair together keeps the noise equal.', 'Mismatch in length at low speed hardly matters (CAN 2.3 mm mismatch irrelevant at 1 Mbit/s).'],
see=['Common-mode voltage', 'CAN bus', 'Critical analog track', 'Instrumentation amplifier'], tags=['signals', 'analog'], aliases=['differential pair', 'differential'], boards=[CV, B1, LC])

C('Capacitive coupling', F, r'''
Noise injected from one conductor into a nearby one through their mutual capacitance: $i = C_m\,dV/dt$.''',
how=['Two traces form a tiny capacitor.', 'A fast voltage edge on one pushes current into the other.', r'The victim\'s impedance turns that current into voltage.'],
why=['Switch nodes have huge dV/dt.', 'Board 1 I2C passes 0.18-0.6 mm from charger SW copper: about 0.1 pF, a few mV spike, accepted with a scope check ([[B1 FND-017]]).', 'Distance and a ground between them reduce it.'],
math=r'$$i = C_m\frac{dV}{dt}$$', see=['Switch node', 'Crosstalk'], tags=['emc'], aliases=['crosstalk coupling'], boards=[B1])

C('Crosstalk', F, r'''
Unwanted signal transfer between neighbouring traces, capacitive and inductive.''',
how=['Capacitive: through mutual C, proportional to dV/dt.', 'Inductive: through mutual inductance, proportional to dI/dt.', 'Spacing, a ground plane and short parallel runs reduce both.'],
why=['SPI clocks near analog inputs could inject counts into the ADC.', 'Carrier zoning keeps SPI clocks out of the analog zone.', 'SCAA082A: keep clocks over unbroken planes.'],
see=['Capacitive coupling', 'Analog and digital zoning'], tags=['emc', 'signals'], aliases=[], boards=[CV])

C('Edge clearance', F, r'''
Distance from copper to the board edge.''',
how=['Routing and depanelling tolerances need margin.', 'ECSS: track to edge ≥ 0.7 mm, conductive pattern ≥ 0.25 mm; JLC: 0.2 mm.', 'Carrier v2 AVDD_SEL was 0.47 mm from the edge ([[CV3 FND-02]]).'],
why=['Copper at the edge can be exposed or shorted by the case.', 'Edge damage in handling can cut tracks.', 'checks.py R1 enforces it on the carrier.'],
see=['Board outline', 'Mounting holes'], tags=['layout', 'fab'], aliases=['copper to edge', 'track-to-edge'], boards=[CV, B1])

C('Board outline', F, r'''
The Edge.Cuts shape of the PCB: what the fab routes out.''',
how=['Drawn on Edge.Cuts as a closed outline.', 'Every hole and pad must sit inside it.', 'The drill file includes every hole, whether inside or not.'],
why=['Board 1 r35 had 4 NPTH relief holes 13 mm outside the 74 mm outline — in the drill file, so a fab query or mis-drill ([[B1 FND-024]]).', 'r36 removed them ([[B1 DEC-009]]).', 'So outline checks belong in every release check.'],
see=['Drill file', 'Edge clearance', 'NPTH and PTH'], tags=['fab'], aliases=['Edge.Cuts', 'outline'], boards=[B1, CV, LC])

C('Mounting holes', F, r'''
Holes for screws/standoffs (M3 here), with keepouts so screw heads cannot touch copper.''',
how=['3.2 mm hole for M3.', 'ECSS: via pad to hole ≥ 1.0 mm, track to screw ≥ 0.5 mm, hole edge to board edge ≥ 1.0 mm.', 'Screw head about 5.5 mm assumed ([[CV3 UNK-010]]).'],
why=['A screw or standoff touching copper shorts a net to chassis.', 'Flex near holes cracks MLCCs.', 'Carrier H3 is plated on purpose: it bonds the shield to the tray (CHASSIS) ([[CV3 DEC-04]]).'],
see=['Edge clearance', 'Chassis bond', 'MLCC cracking'], tags=['mechanical'], aliases=['mounting hole', 'M3 holes'], boards=[B1, CV, LC])

C('NPTH and PTH', F, r'''
**PTH**: plated through-hole (copper barrel, electrical). **NPTH**: non-plated through-hole (mechanical only).''',
how=['They come in separate drill files.', 'NPTH used for mounting, strain-relief and alignment holes.', 'PTH for leads, vias, plated mounting holes.'],
why=['A hole in the wrong file is mis-made.', 'Board 1 off-board holes were NPTH ([[B1 FND-024]]).', 'Carrier H3 changed from NPTH to plated to carry CHASSIS.'],
see=['Drill file', 'Board outline', 'Via'], tags=['fab'], aliases=['NPTH', 'PTH', 'plated through-hole'], boards=[B1, CV])

C('Test points', F, r'''
Dedicated pads (or hooks) for probing a net with a meter or scope.''',
how=['A pad or hole separate from component pads (ECSS 14.3.3g).', 'Carrier v3: 2 mm pads with 1 mm holes for scope hooks.', 'LC1: 13 test points on sequencer signals (COUNT_OK, USED, NOT_EXPIRED, HS_EN, LS_GATE, WDOG_OK...).'],
why=['Bring-up needs to see every rail and key signal.', 'Probing a component pad can damage the joint or short pins.', r'bro\'s FNIRSI scope needs a hook and a ground per block ([[CV3 DEC-09]]).'],
see=['Bring-up procedure', 'FNIRSI 2C53T scope'], tags=['test', 'layout'], aliases=['test point', 'TPs', 'TP'], boards=[CV, LC, B1])

C('Autorouter blind spots', F, r'''
What an autorouter (Freerouting here) does not know: hot loops, return paths, analog criticality, current capacity, thermal, mechanical stress.''',
how=['It sees nets and clearance rules only.', 'It treats a 5 A net like a signal unless told.', 'It optimises completion and length, not loop area or layer changes.'],
why=['Board 1 rev A passed DRC but failed its datasheets ([[B1 FND-001]]–[[B1 FND-003]]).', 'Root cause in the audit: "the autorouter treated power nets like signals".', 'So power and analog are placed and routed by script or hand first, then the router fills in.'],
see=['Freerouting', 'DRC passes is not the same as good', 'Hot loop'], tags=['layout', 'process', 'lesson'], aliases=['autorouter', 'autorouting'], boards=[B1, CV, LC])

C('DRC passes is not the same as good', F, r'''
The lesson from Board 1: a board with 0 DRC errors can still be electrically bad.''',
how=['DRC checks rules you wrote: clearances, connections, widths, courtyards.', 'It cannot check rules you did not write: datasheet layout guidance, current, thermal, EMI.', 'Those need measurement against the datasheet and a human look.'],
why=['Board 1 rev A: DRC 0/0 yet 6 must-fix items.', 'Every later board got a datasheet-by-datasheet layout check and geometry scripts.', r'The walkthrough states it plainly: "DRC only proves the board is legal, not that it\'s good."'],
see=['DRC', 'Autorouter blind spots', 'Geometry checks script', 'PCB evidence workflow'], tags=['lesson', 'process'], aliases=['DRC is not quality'], boards=[B1])

C('Freerouting', F, r'''
An open-source Java autorouter that reads a Specctra DSN file exported from KiCad and writes a SES session file back.''',
how=['Export DSN (pcb_prep.py sets classes and plane).', '`xvfb-run -a java -jar freerouting.jar -mt 1` (single-thread, bro-approved).', 'Import SES (ses_import.py), then pours and post-route scripts.'],
why=['Routes hundreds of signal nets in minutes.', 'Single-thread is deterministic.', 'Its blind spots required post-processing ([[Autorouter blind spots]]).'],
used=r'Board 1 rev A, carrier v1, LC1 (route.py stages all/dsn/finish). Carrier v3 used Claude\'s own grid router instead ([[Grid router]]).',
see=['Autorouter blind spots', 'Grid router', 'Board generator pipeline'], tags=['tools', 'layout'], aliases=['Freerouting 1.9'], boards=[B1, LC, CV])

C('Grid router', F, r'''
The small A*/maze router written for carrier v3 (`tools_routing/router3.py`) with line-of-sight smoothing, used instead of Freerouting.''',
how=['A grid over the board marks blocked cells (pads, keepouts, the analog B.Cu zones).', 'A* finds the cheapest path with a penalty for B.Cu and vias.', 'Line-of-sight smoothing straightens the result.'],
why=['It can forbid B.Cu in the analog zones, which Freerouting could not express easily.', 'It produced 214 mm of B.Cu track (v2: 1569).', 'Honest note: angled runs and about 100 vias under the Teensy still need a human look.'],
see=['Freerouting', 'Carrier v3', 'Solid ground plane'], tags=['tools', 'layout'], aliases=['router3', 'A* router', 'maze router'], boards=[CV, LC])

# ---- added 2026-12-03: MLCC flex cracking study notes ----
C('MLCC placement for board flex', F, r'''Layout rules that keep [[MLCC|ceramic capacitors]], especially big ones, out of the places where the board bends most, so they don't get [[Flex crack|flex cracks]].''',
how=['Strain is highest near board edges, [[V-score]] and [[Breakaway tabs|breakaway]] lines, [[Mounting holes|mounting holes]] and connectors, where the board is held, snapped or pushed.', 'A chip whose long axis crosses a bend line has its two ends at different points on the curve, so they get pulled apart. Turning it parallel to the line keeps both ends at the same strain.', 'Longer chips cover more of the curve, so size matters as much as position.'],
why=['So: big MLCCs go away from edges, toward the middle. "Small parts in the middle, big parts at the edges" is backwards.', 'When a big cap has to go somewhere risky, use a soft-termination part ([[MLCC terminations]]) or split it into several smaller caps.', '[[Board 1]] goes further: no MLCC 1210 or larger anywhere.'],
used=r'''[[Board 1]] rule: no MLCC 1210 or larger; the biggest are the 1206 boost caps. [[LC1]] C28 (220 nF C0G capacitor) is a 1210, the most flex-sensitive chip on that board.''',
fails=r'''A 1206 or 1210 placed across the bend line next to a screw hole or snap edge can crack the first time the board is screwed down or depanelled, then short its rail weeks later.''',
see=['MLCC cracking', 'Board flex', 'MLCC terminations', 'Mounting holes', 'Edge clearance', 'Placement by noise and function'], tags=['layout', 'mechanical', 'reliability'], aliases=['big MLCCs away from edges', 'MLCC orientation', 'MLCC keepout'], img='mlcc_placement_flex.gif', boards=[B1, LC])
