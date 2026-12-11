import math
import os

OUT = os.path.join(os.path.dirname(__file__), 'assets')
os.makedirs(OUT, exist_ok=True)

W, H = 760, 500
xmin, xmax = -4.2, 3.0
ymin, ymax = -3.0, 44.0
pad = 42


def X(x):
    return pad + (W - 2 * pad) * (x - xmin) / (xmax - xmin)


def Y(y):
    return H - pad - (H - 2 * pad) * (y - ymin) / (ymax - ymin)


lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
lines.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
# strip
lines.append(f'<rect x="{X(0):.1f}" y="{Y(ymax):.1f}" width="{X(1)-X(0):.1f}" height="{Y(ymin)-Y(ymax):.1f}" fill="#F1F6FA"/>')
# faint horizontal grid
for yy in (10, 20, 30, 40):
    lines.append(f'<line x1="{pad}" y1="{Y(yy):.1f}" x2="{W-pad}" y2="{Y(yy):.1f}" stroke="#F0F3F7" stroke-width="1"/>')
# axes with arrowheads
lines.append(f'<defs><marker id="arr" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 z" fill="#1F4E79" opacity="0.6"/></marker></defs>')
lines.append(f'<line x1="{X(xmin):.1f}" y1="{Y(0):.1f}" x2="{X(xmax)+12:.1f}" y2="{Y(0):.1f}" stroke="#1F4E79" stroke-width="1.3" opacity="0.62" marker-end="url(#arr)"/>')
lines.append(f'<line x1="{X(0):.1f}" y1="{Y(ymin):.1f}" x2="{X(0):.1f}" y2="{Y(ymax)-10:.1f}" stroke="#1F4E79" stroke-width="1.3" opacity="0.62" marker-end="url(#arr)"/>')
# axis names
lines.append(f'<text x="{X(xmax)+8:.1f}" y="{Y(0)+24:.1f}" text-anchor="end" font-family="Georgia,serif" font-size="15" fill="#1F4E79">Re(s)</text>')
lines.append(f'<text x="{X(0)+10:.1f}" y="{Y(ymax)-6:.1f}" font-family="Georgia,serif" font-size="15" fill="#1F4E79">Im(s)</text>')
# strip boundaries
for xx in (0, 1):
    lines.append(f'<line x1="{X(xx):.1f}" y1="{Y(0):.1f}" x2="{X(xx):.1f}" y2="{Y(ymax):.1f}" stroke="#C8D3DE" stroke-width="1" stroke-dasharray="3 5"/>')
# critical line
lines.append(f'<line x1="{X(0.5):.1f}" y1="{Y(0):.1f}" x2="{X(0.5):.1f}" y2="{Y(ymax):.1f}" stroke="#A63D40" stroke-width="1.9"/>')
lines.append(f'<text x="{X(0.5)+14:.1f}" y="{Y(22):.1f}" font-family="Georgia,serif" font-size="12.5" fill="#A63D40" transform="rotate(-90 {X(0.5)+14:.1f} {Y(22):.1f})">Re(s) = 1/2</text>')
# pole
lines.append(f'<circle cx="{X(1):.1f}" cy="{Y(0):.1f}" r="6" fill="#FFFFFF" stroke="#A63D40" stroke-width="1.5"/>')
lines.append(f'<text x="{X(1)+10:.1f}" y="{Y(0)-10:.1f}" font-family="Georgia,serif" font-size="12" fill="#A63D40">1</text>')
# trivial zeros
for k in range(1, 4):
    lines.append(f'<circle cx="{X(-2*k):.1f}" cy="{Y(0):.1f}" r="3.4" fill="#1F4E79" opacity="0.72"/>')
    lines.append(f'<text x="{X(-2*k):.1f}" y="{Y(0)-11:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="11" fill="#1F4E79">-{2*k}</text>')
lines.append(f'<text x="{X(-4):.1f}" y="{Y(0)+24:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="10.5" fill="#8792A0">trivial zeros</text>')
# nontrivial zeros
zeros = [14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92]
for z in zeros:
    lines.append(f'<circle cx="{X(0.5):.1f}" cy="{Y(z):.1f}" r="3.6" fill="#A63D40"/>')
lines.append(f'<line x1="{X(0.5)+8:.1f}" y1="{Y(14.13):.1f}" x2="{X(0.5)+30:.1f}" y2="{Y(14.13)-8:.1f}" stroke="#A63D40" stroke-width="0.7" opacity="0.6"/>')
lines.append(f'<text x="{X(0.5)+34:.1f}" y="{Y(14.13)-8:.1f}" font-family="Georgia,serif" font-size="11.5" fill="#A63D40">1/2 + 14.13i</text>')
# strip label
lines.append(f'<text x="{X(0.5):.1f}" y="{Y(ymin)+22:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#737D88">critical strip</text>')
lines.append(f'<text x="{W-pad:.1f}" y="{H-12:.1f}" text-anchor="end" font-family="Georgia,serif" font-size="9.5" fill="#C0C9D2">schematic, not to scale</text>')
lines.append('</svg>')
open(os.path.join(OUT, 'critical-strip.svg'), 'w', encoding='utf-8').write('\n'.join(lines))
print('strip saved')
