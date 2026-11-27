"""Reusable render/annotate tools for the circuits vault (KiCad 7 + matplotlib).
Copy kept in vault: 99 Templates/render-tools/rtlib.py
Main entry points:
  pcb_view(board, refs, nets, out, margin, callouts, layers)   -> KiCad-colour PCB editor crop
  sch_view(board, refs, out, margin, callouts)                  -> schematic crop (from kicad-cli SVG)
  render3d_view(board, refs, out, callouts)                     -> crop of existing 3D render
  gif(...) helpers live in giflib.py
"""
import json, os, re, subprocess, glob, io
import numpy as np
from PIL import Image, ImageFilter
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

W = '/home/claude/work'
CACHE = W + '/cache'
ASSETS = '/mnt/user-data/outputs/assets'
os.makedirs(ASSETS, exist_ok=True)

NAVY = (0x00, 0x10, 0x23)
COL = {'B.Cu': (0x4D, 0x7F, 0xC4), 'F.Cu': (0xC8, 0x34, 0x34), 'F.SilkS': (0xF2, 0xED, 0xA1),
       'B.SilkS': (0xE8, 0xB2, 0xA7), 'Edge.Cuts': (0xD0, 0xD2, 0xCD)}
HL = ['#00FF7F', '#FF00FF', '#00E5FF', '#FFA500']  # highlight colours for nets

_db = {}
def db(board):
    if board not in _db:
        _db[board] = json.load(open('%s/%s.json' % (CACHE, board)))
    return _db[board]

def part_bbox(board, refs, pad=0.0):
    d = db(board)
    xs0, ys0, xs1, ys1 = [], [], [], []
    for r in refs:
        b = d['parts'][r]['bbox']
        xs0.append(b[0]); ys0.append(b[1]); xs1.append(b[2]); ys1.append(b[3])
    return [min(xs0) - pad, min(ys0) - pad, max(xs1) + pad, max(ys1) + pad]

# ---------------------------------------------------------------- PCB layers
def _svg_path(board, layer):
    return '%s/%s_%s.svg' % (CACHE, board, layer)

def ensure_layers(board, layers=('F.Cu', 'B.Cu', 'F.SilkS', 'B.SilkS', 'Edge.Cuts')):
    from boarddb import prep, BOARDS
    for L in layers:
        p = _svg_path(board, L)
        if not os.path.exists(p):
            t = prep(board)
            subprocess.run(['kicad-cli', 'pcb', 'export', 'svg', '--black-and-white', '--layers', L,
                            '--page-size-mode', '0', '--exclude-drawing-sheet', '-o', p, t],
                           capture_output=True)

def _crop_svg_to_png(svgfile, box, ppm):
    """box = [x0,y0,x1,y1] in mm. returns RGBA np array (h,w,4)."""
    s = open(svgfile, encoding='utf8').read()
    w = box[2] - box[0]; h = box[3] - box[1]
    pw, ph = int(round(w * ppm)), int(round(h * ppm))
    s = re.sub(r'width="[^"]*"\s+height="[^"]*"\s+viewBox="[^"]*"',
               'width="%d" height="%d" viewBox="%f %f %f %f"' % (pw, ph, box[0], box[1], w, h), s, count=1)
    tmp = '/tmp/_crop_%d.svg' % os.getpid()
    open(tmp, 'w', encoding='utf8').write(s)
    out = '/tmp/_crop_%d.png' % os.getpid()
    subprocess.run(['rsvg-convert', '-w', str(pw), '-h', str(ph), '-o', out, tmp], check=True)
    return np.array(Image.open(out).convert('RGBA'))

def _colorize(rgba, color):
    a = rgba[..., 3].astype(float) / 255.0
    return a

def carrier_raster(box, ppm=24, side='F'):
    """Carrier v3 (KiCad 10 file, not loadable in KiCad 7): draw parsed segments/pads/vias/zone polygons with matplotlib."""
    d = db('carrier')
    from matplotlib.patches import Polygon
    wmm, hmm = box[2] - box[0], box[3] - box[1]
    fig = plt.figure(figsize=(wmm * ppm / 100, hmm * ppm / 100), dpi=100, facecolor=[c / 255 for c in NAVY])
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(box[0], box[2]); ax.set_ylim(box[3], box[1]); ax.axis('off')
    pt = ppm * 0.72  # points per mm at dpi 100
    first, second = ('B.Cu', 'F.Cu') if side == 'F' else ('F.Cu', 'B.Cu')
    for L in (first, second):
        col = [c / 255 for c in COL[L]]; al = 0.55 if L == first else 0.9
        for pl in d['polys']:
            if pl['layer'] == L:
                ax.add_patch(Polygon(pl['pts'], closed=True, fc=col, ec='none', alpha=al * 0.28, zorder=1))
        for t in d['tracks']:
            if t['layer'] == L:
                ax.plot([t['x1'], t['x2']], [t['y1'], t['y2']], color=col, lw=t['w'] * pt, alpha=al, solid_capstyle='round', zorder=2)
        for r, p in d['parts'].items():
            if (p['side'] == 'F') == (L == 'F.Cu') or True:
                for pd in p['pads']:
                    ax.add_patch(Rectangle((pd['x'] - pd['w'] / 2, pd['y'] - pd['h'] / 2), pd['w'], pd['h'], fc=col, ec='none',
                                           alpha=al if (p['side'] == 'F') == (L == 'F.Cu') else 0.0, zorder=3))
    for v in d['vias']:
        ax.add_patch(plt.Circle((v['x'], v['y']), v['d'] / 2, fc='#c0c0c0', ec='none', alpha=.8, zorder=4))
        ax.add_patch(plt.Circle((v['x'], v['y']), v['drill'] / 2, fc=[c / 255 for c in NAVY], ec='none', zorder=5))
    for o in d['outline']:
        pts = o[1:]
        if o[0] == 'gr_rect' and len(pts) >= 2:
            (a, b) = pts[0], pts[1]
            ax.add_patch(Rectangle((min(a[0], b[0]), min(a[1], b[1])), abs(a[0] - b[0]), abs(a[1] - b[1]), fc='none', ec='#D0D2CD', lw=1.2, zorder=6))
        elif o[0] == 'gr_line':
            ax.plot([pts[0][0], pts[1][0]], [pts[0][1], pts[1][1]], color='#D0D2CD', lw=1.2, zorder=6)
    for r, p in d['parts'].items():
        b = p['bbox']; ax.add_patch(Rectangle((b[0], b[1]), b[2] - b[0], b[3] - b[1], fc='none', ec=[c / 255 for c in COL['F.SilkS']], lw=.6, zorder=6, alpha=.7))
        if (b[2] - b[0]) > 1.5:
            ax.text((b[0] + b[2]) / 2, (b[1] + b[3]) / 2, r, color=[c / 255 for c in COL['F.SilkS']], fontsize=max(5, 1.2 * pt * 0.55), ha='center', va='center', zorder=7)
    fig.canvas.draw()
    arr = np.asarray(fig.canvas.buffer_rgba())[..., :3].astype(float) / 255
    plt.close(fig)
    return arr

def pcb_raster(board, box, ppm=24, side='F', pour_dim=0.28, show_silk=True):
    """KiCad-colour composite as float RGB array. side F: B.Cu under F.Cu."""
    if board == 'carrier':
        return carrier_raster(box, ppm, side)
    ensure_layers(board)
    h = int(round((box[3] - box[1]) * ppm)); w = int(round((box[2] - box[0]) * ppm))
    img = np.zeros((h, w, 3), float) + np.array(NAVY) / 255.0
    order = ['B.Cu', 'F.Cu'] if side == 'F' else ['F.Cu', 'B.Cu']
    for L in order:
        a = _colorize(_crop_svg_to_png(_svg_path(board, L), box, ppm), COL[L])
        # dim big pours (survive an opening) so tracks and pads read clearly
        im = Image.fromarray((a * 255).astype('uint8'))
        k = int(max(3, round(1.6 * ppm))) | 1
        opened = im.filter(ImageFilter.MinFilter(k)).filter(ImageFilter.MaxFilter(k))
        pour = np.array(opened).astype(float) / 255.0
        pour = np.array(Image.fromarray((pour * 255).astype('uint8')).filter(ImageFilter.MaxFilter(3))).astype(float) / 255
        alpha = a * (1 - pour * (1 - pour_dim))
        alpha = np.clip(alpha, 0, 1)[..., None]
        if L == 'B.Cu' and side == 'F':
            alpha = alpha * 0.55  # bottom copper seen through the board
        elif L == 'F.Cu' and side == 'B':
            alpha = alpha * 0.55
        img = img * (1 - alpha) + np.array(COL[L]) / 255.0 * alpha
    layers = ['Edge.Cuts'] + (['F.SilkS' if side == 'F' else 'B.SilkS'] if show_silk else [])
    for L in layers:
        a = _colorize(_crop_svg_to_png(_svg_path(board, L), box, ppm), COL[L])[..., None]
        img = img * (1 - a) + np.array(COL[L]) / 255.0 * a
    return np.clip(img, 0, 1)

# ---------------------------------------------------------------- annotate
def _place_callouts(ax, callouts, box, targets_xy):
    """callouts: list of dict(text, xy=(x,y)mm | ref, side='L'|'R'|None). Text boxes go to the margins in
    columns so they never overlap; arrows point at the target."""
    x0, y0, x1, y1 = box
    cx = (x0 + x1) / 2
    left = [c for c in callouts if c['_side'] == 'L']
    right = [c for c in callouts if c['_side'] == 'R']
    for col, side in ((left, 'L'), (right, 'R')):
        col.sort(key=lambda c: c['_xy'][1])
        n = len(col)
        for i, c in enumerate(col):
            ty = y0 + (i + 0.5) * (y1 - y0) / max(n, 1) if n > 1 else c['_xy'][1]
            ty = min(max(ty, y0 + 0.04 * (y1 - y0)), y1 - 0.04 * (y1 - y0))
            tx = x0 - 0.02 * (x1 - x0) if side == 'L' else x1 + 0.02 * (x1 - x0)
            ax.annotate(c['text'], xy=c['_xy'], xytext=(tx, ty), textcoords='data', annotation_clip=False,
                        ha='right' if side == 'L' else 'left', va='center', fontsize=c.get('fs', 8.5), color='white',
                        bbox=dict(boxstyle='round,pad=0.35', fc='#1b2a44', ec=c.get('color', '#FFD400'), lw=1.4),
                        arrowprops=dict(arrowstyle='-|>', color=c.get('color', '#FFD400'), lw=1.6,
                                        shrinkA=0, shrinkB=2, connectionstyle='arc3,rad=0.0'))

def _prep_callouts(callouts, board, box):
    d = db(board) if board else None
    cx = (box[0] + box[2]) / 2
    out = []
    for c in callouts:
        c = dict(c)
        if 'ref' in c:
            p = d['parts'][c['ref']]
            c['_xy'] = (p['x'], p['y'])
        else:
            c['_xy'] = c['xy']
        c['_side'] = c.get('side') or ('L' if c['_xy'][0] < cx else 'R')
        out.append(c)
    return out

def _finish(fig, out, dpi=130):
    p = out if os.path.isabs(out) else os.path.join(ASSETS, out)
    fig.savefig(p, dpi=dpi, facecolor=fig.get_facecolor(), bbox_inches='tight', pad_inches=0.15)
    plt.close(fig)
    return p

def pcb_view(board, refs=(), nets=(), out='x.png', margin=4.0, callouts=(), box=None, side='F',
             ppm=24, title=None, outline_refs=True, minw=30.0, minh=20.0):
    d = db(board)
    if box is None:
        bb = part_bbox(board, list(refs), margin)
        # enforce minimum viewing size (centred)
        w, h = bb[2] - bb[0], bb[3] - bb[1]
        if w < minw: bb[0] -= (minw - w) / 2; bb[2] += (minw - w) / 2
        if h < minh: bb[1] -= (minh - h) / 2; bb[3] += (minh - h) / 2
        box = bb
    bd = d['bbox']
    box = [max(box[0], bd[0] - 1), max(box[1], bd[1] - 1), min(box[2], bd[2] + 1), min(box[3], bd[3] + 1)]
    img = pcb_raster(board, box, ppm=ppm, side=side)
    wmm, hmm = box[2] - box[0], box[3] - box[1]
    fig = plt.figure(figsize=(max(5.5, wmm / 4.2 + 5.5), max(3.6, hmm / 4.2 + 0.8)), facecolor='#0b1220')
    ax = fig.add_axes([0.2, 0.04, 0.6, 0.92])
    ax.imshow(img, extent=[box[0], box[2], box[3], box[1]], interpolation='lanczos')
    ax.set_xlim(box[0], box[2]); ax.set_ylim(box[3], box[1]); ax.axis('off')
    pxmm = ax.get_position().width * fig.get_figwidth() * 72 / wmm  # points per mm
    for i, n in enumerate(nets):
        col = HL[i % len(HL)]
        for t in d['tracks']:
            if t['net'] == n and (t['layer'] == ('F.Cu' if side == 'F' else 'B.Cu') or True):
                if max(t['x1'], t['x2']) < box[0] or min(t['x1'], t['x2']) > box[2] or max(t['y1'], t['y2']) < box[1] or min(t['y1'], t['y2']) > box[3]:
                    continue
                onlayer = t['layer'] == ('F.Cu' if side == 'F' else 'B.Cu')
                ax.plot([t['x1'], t['x2']], [t['y1'], t['y2']], color=col, lw=max(1.0, t['w'] * pxmm * 1.0),
                        alpha=0.95 if onlayer else 0.45, solid_capstyle='round', zorder=5)
        for v in d['vias']:
            if v['net'] == n and box[0] <= v['x'] <= box[2] and box[1] <= v['y'] <= box[3]:
                ax.add_patch(plt.Circle((v['x'], v['y']), v['d'] / 2, fc='none', ec=col, lw=1.3, zorder=6))
        for r, p in d['parts'].items():
            for pd in p['pads']:
                if pd['net'] == n and box[0] <= pd['x'] <= box[2] and box[1] <= pd['y'] <= box[3]:
                    ax.add_patch(Rectangle((pd['x'] - pd['w'] / 2, pd['y'] - pd['h'] / 2), pd['w'], pd['h'], fc=col,
                                           ec='none', alpha=0.55, zorder=4))
    for r in (refs if outline_refs else []):
        b = d['parts'][r]['bbox']
        ax.add_patch(Rectangle((b[0] - .3, b[1] - .3), b[2] - b[0] + .6, b[3] - b[1] + .6, fc='none', ec='#FFD400', lw=1.4,
                               ls='--', zorder=7))
        ax.text(b[0], b[1] - 0.6, r, color='#FFD400', fontsize=7.5, weight='bold', ha='left', va='bottom', zorder=8,
                bbox=dict(fc='#0b1220', ec='none', pad=0.6, alpha=0.8))
    cs = _prep_callouts(list(callouts), board, box)
    _place_callouts(ax, cs, box, None)
    leg = ['%s net' % n for n in nets]
    ttl = title or ('%s PCB (%s side)' % (board, 'top' if side == 'F' else 'bottom'))
    fig.text(0.5, 0.995, ttl + ('   |   highlighted: ' + ', '.join('%s' % n for n in nets) if nets else ''),
             color='#cfd8ea', fontsize=8.5, ha='center', va='top')
    return _finish(fig, out)

# ---------------------------------------------------------------- schematic
_schcache = {}
def sch_files(board):
    R = '/home/claude/'
    roots = {'board1': R + 'avionics-board/board1/vtvl_board1/vtvl_board1.kicad_sch',
             'board3': R + 'avionics-board/board3/kicad/vtvl_board3.kicad_sch',
             'board3b': R + 'avionics-board/board3b/kicad/vtvl_board3b.kicad_sch',
             'lc1': R + 'berk-launch-controller/lc1/kicad/launch_controller.kicad_sch'}
    return roots[board]

def sch_index(board):
    """-> {ref: (sheetname, x, y, sheet_svg_path)} by exporting SVGs and parsing every .kicad_sch."""
    if board in _schcache:
        return _schcache[board]
    root = sch_files(board)
    outdir = '%s/sch_%s' % (CACHE, board)
    if not os.path.isdir(outdir) or not glob.glob(outdir + '/*.svg'):
        os.makedirs(outdir, exist_ok=True)
        subprocess.run(['kicad-cli', 'sch', 'export', 'svg', '-o', outdir, root], capture_output=True)
    base = os.path.dirname(root)
    idx = {}
    sheets = {}
    for f in glob.glob(base + '/*.kicad_sch'):
        t = open(f, encoding='utf8').read()
        m = re.search(r'\(title_block \(title "([^"]*)"', t)
        sheets[f] = m.group(1) if m else os.path.basename(f)
    svgs = glob.glob(outdir + '/*.svg')
    for f in glob.glob(base + '/*.kicad_sch'):
        t = open(f, encoding='utf8').read()
        # svg for this sheet: root sheet named <rootname>.svg; others <root>-<sheetname>.svg
        svg = None
        if f == root:
            svg = [s for s in svgs if os.path.basename(s) == os.path.basename(root)[:-10] + '.svg']
        else:
            tt = sheets[f]
            sn = tt.split(' - ')[-1] if ' - ' in tt else tt
            cand = [s for s in svgs if sn.replace('/', '_') in os.path.basename(s)]
            svg = cand
        svg = svg[0] if svg else None
        # symbols at top level (after lib_symbols)
        i = t.find('(lib_symbols')
        depth = 0; j = i
        while True:
            c = t[j]
            if c == '(':
                depth += 1
            elif c == ')':
                depth -= 1
                if depth == 0:
                    break
            j += 1
        body = t[j + 1:]
        for m in re.finditer(r'\(symbol\s+\(lib_id "[^"]*"\)\s+\(at ([-\d.]+) ([-\d.]+) ([-\d.]+)\)', body):
            seg = body[m.end():m.end() + 1800]
            r = re.search(r'\(property "Reference" "([^"]+)"', seg)
            if r and not r.group(1).startswith('#'):
                idx[r.group(1)] = (sheets[f], float(m.group(1)), float(m.group(2)), svg)
    _schcache[board] = idx
    return idx

def sch_view(board, refs, out, margin=22.0, callouts=(), ppm=14, minw=70, minh=45, title=None):
    if board == 'carrier':
        return None
    idx = sch_index(board)
    vr = [r for r in refs if r in idx]
    if not vr:
        return None
    svg = idx[vr[0]][3]; sheet = idx[vr[0]][0]
    x0_, y0_ = idx[vr[0]][1], idx[vr[0]][2]
    keep = [r for r in vr if idx[r][3] == svg and abs(idx[r][1] - x0_) < 90 and abs(idx[r][2] - y0_) < 60]
    refs = keep
    pts = [(idx[r][1], idx[r][2]) for r in keep]
    callouts = [c for c in callouts if ('ref' not in c) or (c['ref'] in keep)]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    box = [min(xs) - margin, min(ys) - margin, max(xs) + margin, max(ys) + margin]
    w, h = box[2] - box[0], box[3] - box[1]
    if w < minw: box[0] -= (minw - w) / 2; box[2] += (minw - w) / 2
    if h < minh: box[1] -= (minh - h) / 2; box[3] += (minh - h) / 2
    img = _crop_svg_to_png(svg, box, ppm)
    bg = np.ones((img.shape[0], img.shape[1], 3)) * np.array([0xF5, 0xF4, 0xEF]) / 255.0
    a = img[..., 3:4] / 255.0
    rgb = bg * (1 - a) + img[..., :3] / 255.0 * a
    wmm, hmm = box[2] - box[0], box[3] - box[1]
    fig = plt.figure(figsize=(max(6, wmm / 7 + 5.5), max(3.8, hmm / 7 + 0.9)), facecolor='#0b1220')
    ax = fig.add_axes([0.2, 0.04, 0.6, 0.92])
    ax.imshow(rgb, extent=[box[0], box[2], box[3], box[1]], interpolation='lanczos')
    ax.set_xlim(box[0], box[2]); ax.set_ylim(box[3], box[1]); ax.axis('off')
    for r in refs:
        if r in idx and idx[r][3] == svg:
            x, y = idx[r][1], idx[r][2]
            ax.add_patch(Rectangle((x - 4.5, y - 4.5), 9, 9, fc='none', ec='#E5007A', lw=1.6, ls='--', zorder=7))
    cs = []
    for c in callouts:
        c = dict(c)
        if 'ref' in c and c['ref'] in idx:
            c['xy'] = (idx[c['ref']][1], idx[c['ref']][2]); c.pop('ref')
        elif 'ref' in c:
            continue
        cs.append(c)
    cs = _prep_callouts(cs, None, box)
    _place_callouts(ax, cs, box, None)
    fig.text(0.5, 0.995, title or ('%s schematic: %s' % (board, sheet)), color='#cfd8ea', fontsize=8.5, ha='center', va='top')
    return _finish(fig, out)

# ---------------------------------------------------------------- 3D crops
RENDERS = {}  # board -> list of (png, (x0,y0,x1,y1)_board_mm_framing, kind)  filled in by setup3d()
def render3d_view(png, px_box, out, callouts=(), title=None, scale=1.0):
    """png: existing render path; px_box=(l,t,r,b) pixels to crop; callouts use xy in *crop pixel* coords."""
    im = Image.open(png).convert('RGB').crop(px_box)
    w, h = im.size
    fig = plt.figure(figsize=(max(5.5, w / 120 * scale + 5.5), max(3.4, h / 120 * scale + 0.8)), facecolor='#0b1220')
    ax = fig.add_axes([0.2, 0.04, 0.6, 0.92])
    ax.imshow(im, extent=[0, w, h, 0]); ax.axis('off')
    cs = []
    for c in callouts:
        c = dict(c); c['xy'] = c['xy']; cs.append(c)
    cs = _prep_callouts(cs, None, [0, 0, w, h])
    _place_callouts(ax, cs, [0, 0, w, h], None)
    if title:
        fig.text(0.5, 0.995, title, color='#cfd8ea', fontsize=8.5, ha='center', va='top')
    return _finish(fig, out)

def mm2px(board_bbox, img_size, pad_frac=None, framing=None):
    """Map board mm -> pixels given the board bbox and the pixel box that bounds the board in the render."""
    (bx0, by0, bx1, by1) = board_bbox
    (px0, py0, px1, py1) = framing
    sx = (px1 - px0) / (bx1 - bx0); sy = (py1 - py0) / (by1 - by0)
    return lambda x, y: (px0 + (x - bx0) * sx, py0 + (y - by0) * sy)

# ---------------------------------------------------------------- 3D (existing renders)
R3D = {
 ('board1', 'F'): ('/home/claude/avionics-board/board1/fab/REV-B_r37/vtvl_board1_top.png', (554, 2, 1014, 871)),
 ('board1', 'B'): ('/home/claude/avionics-board/board1/fab/REV-B_r37/vtvl_board1_bottom.png', (554, 2, 1014, 871)),
 ('carrier', 'F'): ('/home/claude/static-test-rig/carrier_v3/release_UNAPPROVED/carrier_v3_top.png', (304, 202, 1463, 975)),
 ('carrier', 'B'): ('/home/claude/static-test-rig/carrier_v3/release_UNAPPROVED/carrier_v3_bottom.png', (304, 202, 1463, 975)),
}
def view3d(board, refs, out, margin=7.0, callouts=(), side='F', title=None, up=4):
    """Crop the repo's existing 3D render around refs (board mm -> pixels via the board outline); None if no render."""
    if (board, side) not in R3D:
        return None
    png, fr = R3D[(board, side)]
    d = db(board)
    bb = d['bbox']
    bx0, by0, bx1, by1 = bb
    sx = (fr[2] - fr[0]) / (bx1 - bx0); sy = (fr[3] - fr[1]) / (by1 - by0)
    def m(x, y):
        if side == 'B':   # bottom render is mirrored about the vertical axis
            return fr[0] + (bx1 - x) * sx, fr[1] + (y - by0) * sy
        return fr[0] + (x - bx0) * sx, fr[1] + (y - by0) * sy
    b = part_bbox(board, list(refs), margin)
    b[0] = max(b[0], bx0); b[1] = max(b[1], by0); b[2] = min(b[2], bx1); b[3] = min(b[3], by1)
    w, h = b[2] - b[0], b[3] - b[1]
    if w < 28: b[0] -= (28 - w) / 2; b[2] += (28 - w) / 2
    if h < 18: b[1] -= (18 - h) / 2; b[3] += (18 - h) / 2
    for lo, hi, L0, L1 in ((0, 2, bx0, bx1), (1, 3, by0, by1)):  # shift (not stretch) back inside the board
        if b[lo] < L0: b[hi] += L0 - b[lo]; b[lo] = L0
        if b[hi] > L1: b[lo] -= b[hi] - L1; b[hi] = L1
        b[lo] = max(b[lo], L0)
    p0 = m(b[0], b[1]); p1 = m(b[2], b[3])
    box = (int(min(p0[0], p1[0])), int(min(p0[1], p1[1])), int(max(p0[0], p1[0])), int(max(p0[1], p1[1])))
    box = (max(box[0], 0), max(box[1], 0), box[2], box[3])
    im = Image.open(png).convert('RGB').crop(box)
    im = im.resize((im.width * up, im.height * up), Image.LANCZOS)
    cs = []
    for c in callouts:
        c = dict(c)
        if 'ref' in c:
            p = d['parts'][c.pop('ref')]; px, py = m(p['x'], p['y'])
            c['xy'] = ((px - box[0]) * up, (py - box[1]) * up)
        cs.append(c)
    W_, H_ = im.size
    fig = plt.figure(figsize=(max(5.5, W_ / 140 + 5.0), max(3.4, H_ / 140 + 0.8)), facecolor='#0b1220')
    ax = fig.add_axes([0.2, 0.04, 0.6, 0.92])
    ax.imshow(im, extent=[0, W_, H_, 0]); ax.axis('off')
    for r in refs:
        pb = d['parts'][r]['bbox']; a = m(pb[0], pb[1]); z = m(pb[2], pb[3])
        x0, x1 = sorted([(a[0] - box[0]) * up, (z[0] - box[0]) * up]); y0, y1 = sorted([(a[1] - box[1]) * up, (z[1] - box[1]) * up])
        ax.add_patch(Rectangle((x0 - 6, y0 - 6), x1 - x0 + 12, y1 - y0 + 12, fc='none', ec='#FFD400', lw=1.4, ls='--'))
    cs = _prep_callouts(cs, None, [0, 0, W_, H_])
    _place_callouts(ax, cs, [0, 0, W_, H_], None)
    fig.text(0.5, 0.995, title or ('%s 3D render (%s)' % (board, 'top' if side == 'F' else 'bottom')), color='#cfd8ea', fontsize=8.5, ha='center', va='top')
    return _finish(fig, out)

def nets_of(board, ref):
    return [p['net'] for p in db(board)['parts'][ref]['pads'] if p['net']]
def find_parts(board, pat):
    import re as _re
    return [(r, p['val']) for r, p in db(board)['parts'].items() if _re.search(pat, p['val'] + ' ' + p['fp'] + ' ' + r, _re.I)]
