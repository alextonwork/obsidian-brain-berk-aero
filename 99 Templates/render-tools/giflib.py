"""Explanatory GIF helpers (matplotlib + PillowWriter). Dark vault theme."""
import os, numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation, PillowWriter
from matplotlib.patches import Rectangle, FancyArrowPatch, Circle, Polygon
ASSETS = '/mnt/user-data/outputs/assets'
BG = '#0b1220'; FG = '#e6edf7'; GRID = '#2a3a58'
C = dict(a='#4FC3F7', b='#FF8A65', c='#81C784', d='#FFD54F', e='#BA68C8', f='#F06292', g='#90A4AE')
plt.rcParams.update({'figure.facecolor': BG, 'axes.facecolor': '#101a2e', 'axes.edgecolor': GRID, 'axes.labelcolor': FG,
                     'text.color': FG, 'xtick.color': FG, 'ytick.color': FG, 'grid.color': GRID, 'font.size': 9,
                     'axes.titlesize': 10, 'axes.titleweight': 'bold', 'savefig.facecolor': BG})

def fig_(w=6.4, h=3.6, **kw):
    return plt.subplots(figsize=(w, h), **kw)

def save(name, fig, update, n, fps=14, init=None):
    p = os.path.join(ASSETS, name)
    fig.tight_layout()
    anim = FuncAnimation(fig, update, frames=n, init_func=init, blit=False)
    anim.save(p, writer=PillowWriter(fps=fps), dpi=72)
    plt.close(fig)
    return p

def sweep(name, title, x, curves, xlabel, ylabel, marks=(), readout=None, logx=False, logy=False, n=40, hold=8,
          ylim=None, bands=(), fps=14, xlim=None, note=None):
    """Curves = [(y, label, colour)]. A cursor sweeps x; dots ride each curve; readout(i)->str shown in a box."""
    fig, ax = fig_()
    x = np.asarray(x)
    for y, lab, col in curves:
        ax.plot(x, y, color=col, lw=1, alpha=.25)
    lines = [ax.plot([], [], color=col, lw=2.2, label=lab)[0] for y, lab, col in curves]
    dots = [ax.plot([], [], 'o', color=col, ms=7)[0] for y, lab, col in curves]
    cur = ax.axvline(x[0], color=C['g'], lw=1, ls=':')
    for (a, b, lab, col) in bands:
        ax.axvspan(a, b, color=col, alpha=.12); ax.text((a + b) / 2 if not logx else np.sqrt(a * b), 0.97, lab, transform=ax.get_xaxis_transform(), ha='center', va='top', fontsize=7.5, color=col)
    for (mx, lab) in marks:
        ax.axvline(mx, color=C['d'], lw=1, ls='--', alpha=.7); ax.text(mx, 0.04, lab, transform=ax.get_xaxis_transform(), rotation=90, ha='right', va='bottom', fontsize=7.5, color=C['d'])
    if logx: ax.set_xscale('log')
    if logy: ax.set_yscale('log')
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.set_title(title); ax.grid(alpha=.4)
    if ylim: ax.set_ylim(*ylim)
    if xlim: ax.set_xlim(*xlim)
    if len(curves) > 1 or curves[0][1]: ax.legend(loc='best', fontsize=7.5, facecolor=BG, edgecolor=GRID)
    txt = ax.text(0.02, 0.04 if not note else 0.04, '', transform=ax.transAxes, fontsize=8.5, va='bottom', bbox=dict(fc='#1b2a44', ec=C['d'], boxstyle='round,pad=.35'))
    if note: ax.text(0.98, 0.02, note, transform=ax.transAxes, ha='right', va='bottom', fontsize=7, color=C['g'])
    N = len(x); idx = list(np.linspace(1, N - 1, n).astype(int)) + [N - 1] * hold
    def up(f):
        i = idx[f]
        for ln, dt, (y, lab, col) in zip(lines, dots, curves):
            ln.set_data(x[:i + 1], y[:i + 1]); dt.set_data([x[i]], [y[i]])
        cur.set_xdata([x[i], x[i]])
        if readout: txt.set_text(readout(i))
    return save(name, fig, up, len(idx), fps)

def timeseries(name, title, t, series, xlabel='time', ylabel='', readout=None, n=45, hold=8, fps=14, ylim=None,
               hlines=(), vlines=(), logy=False, panels=None):
    """Progressively draw series [(y,label,colour)] over time with a moving head."""
    fig, ax = fig_()
    t = np.asarray(t)
    for y, lab, col in series: ax.plot(t, y, color=col, lw=1, alpha=.2)
    L = [ax.plot([], [], color=col, lw=2.2, label=lab)[0] for y, lab, col in series]
    D = [ax.plot([], [], 'o', color=col, ms=6)[0] for y, lab, col in series]
    for (v, lab, col) in hlines:
        ax.axhline(v, color=col, ls='--', lw=1); ax.text(t[-1], v, ' ' + lab, color=col, fontsize=7.5, va='bottom', ha='right')
    for (v, lab, col) in vlines:
        ax.axvline(v, color=col, ls=':', lw=1); ax.text(v, ax.get_ylim()[1], lab, color=col, fontsize=7.5, va='top', ha='left', rotation=90)
    ax.set_xlabel(xlabel); ax.set_ylabel(ylabel); ax.set_title(title); ax.grid(alpha=.4)
    if ylim: ax.set_ylim(*ylim)
    if logy: ax.set_yscale('log')
    ax.legend(loc='best', fontsize=7.5, facecolor=BG, edgecolor=GRID)
    txt = ax.text(0.02, 0.95, '', transform=ax.transAxes, fontsize=8.5, va='top', bbox=dict(fc='#1b2a44', ec=C['d'], boxstyle='round,pad=.35'))
    N = len(t); idx = list(np.linspace(1, N - 1, n).astype(int)) + [N - 1] * hold
    def up(f):
        i = idx[f]
        for l, d, (y, _, _) in zip(L, D, series):
            l.set_data(t[:i + 1], y[:i + 1]); d.set_data([t[i]], [y[i]])
        if readout: txt.set_text(readout(i))
    return save(name, fig, up, len(idx), fps)

def bars(name, title, labels, frames_vals, frame_text, ylabel='', colors=None, ylim=None, fps=3, refline=None, fmt='{:.2f}'):
    """frames_vals: list of lists (one list per frame); animated bar chart."""
    fig, ax = fig_()
    colors = colors or [C['a'], C['b'], C['c'], C['d'], C['e'], C['f']]
    bs = ax.bar(labels, frames_vals[0], color=colors[:len(labels)])
    mx = max(max(v) for v in frames_vals)
    ax.set_ylim(*(ylim or (0, mx * 1.25))); ax.set_ylabel(ylabel); ax.set_title(title); ax.grid(axis='y', alpha=.4)
    if refline: ax.axhline(refline[0], color=C['d'], ls='--'); ax.text(len(labels) - .5, refline[0], refline[1], color=C['d'], ha='right', va='bottom', fontsize=8)
    tx = [ax.text(i, 0, '', ha='center', va='bottom', fontsize=8.5) for i in range(len(labels))]
    cap = ax.text(0.5, 0.97, '', transform=ax.transAxes, ha='center', va='top', fontsize=9, bbox=dict(fc='#1b2a44', ec=C['d'], boxstyle='round,pad=.3'))
    def up(f):
        for b, t_, v in zip(bs, tx, frames_vals[f]):
            b.set_height(v); t_.set_y(v); t_.set_text(fmt.format(v))
        cap.set_text(frame_text[f])
    return save(name, fig, up, len(frames_vals), fps)

def scene(name, title, draw, n=36, fps=12, w=6.4, h=3.6, xlim=(0, 10), ylim=(0, 6)):
    """Free-form scene: draw(ax, f, n) is called each frame after ax.cla() (schematic-style animations)."""
    fig, ax = fig_(w, h)
    def up(f):
        ax.cla(); ax.set_xlim(*xlim); ax.set_ylim(*ylim); ax.set_aspect('equal'); ax.axis('off')
        ax.set_title(title)
        draw(ax, f, n)
    return save(name, fig, up, n, fps)

# --- drawing primitives for scenes
def wire(ax, pts, col=FG, lw=2): ax.plot([p[0] for p in pts], [p[1] for p in pts], color=col, lw=lw, solid_capstyle='round')
def box(ax, x, y, w, h, label, col=C['a'], fs=8.5):
    ax.add_patch(Rectangle((x, y), w, h, fc='#16233b', ec=col, lw=1.8)); ax.text(x + w / 2, y + h / 2, label, ha='center', va='center', fontsize=fs, color=FG)
def res(ax, x, y, w=1.2, h=.5, label='', col=C['d'], vert=False):
    if vert: w, h = h, w
    ax.add_patch(Rectangle((x - w / 2, y - h / 2), w, h, fc='#16233b', ec=col, lw=1.8))
    ax.text(x + (w / 2 + .15 if vert else 0), y + (0 if vert else h / 2 + .15), label, ha='left' if vert else 'center', va='center' if vert else 'bottom', fontsize=8, color=col)
def dots_along(ax, path, f, n, k=6, col=C['c'], size=5):
    """k electrons moving along polyline path (list of (x,y)), phase from f."""
    P = np.array(path, float); seg = np.hypot(*np.diff(P, axis=0).T); cum = np.r_[0, np.cumsum(seg)]; L = cum[-1]
    for j in range(k):
        s = ((f / n + j / k) % 1) * L
        i = np.searchsorted(cum, s, side='right') - 1; i = min(i, len(seg) - 1)
        u = (s - cum[i]) / seg[i]; p = P[i] + u * (P[i + 1] - P[i])
        ax.plot([p[0]], [p[1]], 'o', color=col, ms=size)
def label(ax, x, y, s, col=FG, fs=8.5, ha='center', box_=True):
    ax.text(x, y, s, color=col, fontsize=fs, ha=ha, va='center', bbox=dict(fc='#1b2a44', ec=col, boxstyle='round,pad=.3') if box_ else None)
