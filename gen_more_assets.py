import math
import os

OUT = os.path.join(os.path.dirname(__file__), 'assets')
os.makedirs(OUT, exist_ok=True)

# ---------- fifth roots of unity ----------
W = H = 420
cx = cy = 210
R = 132
lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
lines.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
# grid / axes
lines.append(f'<line x1="40" y1="{cy}" x2="{W-40}" y2="{cy}" stroke="#E3E9EF" stroke-width="1"/>')
lines.append(f'<line x1="{cx}" y1="40" x2="{cx}" y2="{H-40}" stroke="#E3E9EF" stroke-width="1"/>')
# circle
lines.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#C8D3DE" stroke-width="1.2"/>')
# pentagon
pts = []
for k in range(5):
    a = -2 * math.pi * k / 5
    pts.append((cx + R * math.cos(a), cy + R * math.sin(a)))
poly = ' '.join(f'{x:.1f},{y:.1f}' for x, y in pts)
lines.append(f'<polygon points="{poly}" fill="#2F6F62" fill-opacity="0.04" stroke="#2F6F62" stroke-width="1" stroke-dasharray="4 4" opacity="0.55"/>')
# axes arrows labels
lines.append(f'<text x="{W-46}" y="{cy-10}" font-family="Georgia,serif" font-size="13" fill="#8792A0">Re</text>')
lines.append(f'<text x="{cx+8}" y="52" font-family="Georgia,serif" font-size="13" fill="#8792A0">Im</text>')
# points
labels = ['1', 'ω', 'ω²', 'ω³', 'ω⁴']
for k, (x, y) in enumerate(pts):
    color = '#A63D40' if k == 0 else '#1F4E79'
    lines.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.2" fill="#FFFFFF" stroke="{color}" stroke-width="2"/>')
    lx = cx + (R + 34) * math.cos(-2 * math.pi * k / 5)
    ly = cy + (R + 34) * math.sin(-2 * math.pi * k / 5)
    anchor = 'middle'
    lines.append(f'<text x="{lx:.1f}" y="{ly+5:.1f}" text-anchor="{anchor}" font-family="Georgia,serif" font-size="17" fill="{color}">{labels[k]}</text>')
# origin
lines.append(f'<circle cx="{cx}" cy="{cy}" r="2.4" fill="#1F4E79" opacity="0.5"/>')
lines.append(f'<text x="{cx-14}" y="{cy+18}" font-family="Georgia,serif" font-size="11" fill="#A9B3BD">0</text>')
lines.append(f'<text x="{W-24}" y="{H-18}" text-anchor="end" font-family="Georgia,serif" font-size="11" fill="#A9B3BD">z⁵ = 1</text>')
lines.append('</svg>')
open(os.path.join(OUT, 'roots-of-unity.svg'), 'w', encoding='utf-8').write('\n'.join(lines))

# ---------- prime spectrum ----------
W, H = 760, 300
pad_l, pad_r, pad_t, pad_b = 58, 30, 44, 52
fmax = math.log(10.5)
def X(w):
    return pad_l + (W - pad_l - pad_r) * w / fmax
def Y(h):
    return H - pad_b - (H - pad_t - pad_b) * h
vals = [(2, 1.0, '2'), (3, 0.88, '3'), (4, 0.62, '4'), (5, 0.55, '5'), (7, 0.44, '7'), (8, 0.36, '8'), (9, 0.32, '9')]
lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
lines.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
# baseline
lines.append(f'<line x1="{pad_l-8}" y1="{Y(0)}" x2="{W-pad_r}" y2="{Y(0)}" stroke="#1F4E79" stroke-width="1.1" opacity="0.55"/>')
# minor ticks for composite frequencies? faint
for n in range(2, 11):
    x = X(math.log(n))
    lines.append(f'<line x1="{x:.1f}" y1="{Y(0)}" x2="{x:.1f}" y2="{Y(0)+5}" stroke="#C8D3DE" stroke-width="0.8"/>')
# stems
for n, h, lab in vals:
    x = X(math.log(n))
    color = '#A63D40'
    lines.append(f'<line x1="{x:.1f}" y1="{Y(0)}" x2="{x:.1f}" y2="{Y(h)}" stroke="{color}" stroke-width="1.5" opacity="0.85"/>')
    lines.append(f'<circle cx="{x:.1f}" cy="{Y(h)}" r="3.2" fill="{color}"/>')
    lines.append(f'<text x="{x:.1f}" y="{Y(h)-9:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="{color}">{lab}</text>')
# axis labels
lines.append(f'<text x="{W-pad_r}" y="{Y(0)+32}" text-anchor="end" font-family="Georgia,serif" font-size="12" fill="#737D88">frequency ω = ln n</text>')
lines.append(f'<text x="{pad_l-10}" y="{pad_t-18}" text-anchor="start" font-family="Georgia,serif" font-size="11" fill="#A9B3BD">spectral amplitude</text>')
# axis arrow
lines.append(f'<defs><marker id="a2" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1F4E79" opacity="0.55"/></marker></defs>')
lines.append(f'<line x1="{pad_l-8}" y1="{Y(0)}" x2="{W-pad_r+10}" y2="{Y(0)}" stroke="#1F4E79" stroke-width="1.1" opacity="0.55" marker-end="url(#a2)"/>')
lines.append('</svg>')
open(os.path.join(OUT, 'prime-spectrum.svg'), 'w', encoding='utf-8').write('\n'.join(lines))
print('ok')
