import math, os
import mpmath as mp

OUT = os.path.join(os.path.dirname(__file__), 'assets')
os.makedirs(OUT, exist_ok=True)


def fmt(x):
    return f'{x:.2f}'


def zeta_curve():
    mp.mp.dps = 30
    ts = [i * 0.02 for i in range(0, 3001)]  # 0..60
    pts = []
    for t in ts:
        z = mp.zeta(mp.mpf('0.5') + 1j * t)
        pts.append((float(z.real), float(z.imag), t))
    xs = [p[0] for p in pts]
    ys = [p[1] for p in pts]
    minx, maxx = min(xs), max(xs)
    miny, maxy = min(ys), max(ys)
    print('range', minx, maxx, miny, maxy)
    W, H = 700, 700
    pad = 58
    sx = (W - 2 * pad) / (maxx - minx)
    sy = (H - 2 * pad) / (maxy - miny)
    s = min(sx, sy) * 0.92
    cx = (minx + maxx) / 2
    cy = (miny + maxy) / 2

    def px(x):
        return W / 2 + (x - cx) * s

    def py(y):
        return H / 2 - (y - cy) * s

    # path
    d = []
    for i, (x, y, t) in enumerate(pts):
        d.append(('M' if i == 0 else 'L') + f'{px(x):.2f},{py(y):.2f}')
    path = ' '.join(d)

    # zeros (imaginary parts), from known values; compute where |zeta| smallest
    zero_ts = [14.134725, 21.022040, 25.010858, 30.424876, 32.935062, 37.586178, 40.918719, 43.327073, 48.005151, 49.773832]
    zeros = []
    for zt in zero_ts:
        z = mp.zeta(mp.mpf('0.5') + 1j * zt)
        zeros.append((px(float(z.real)), py(float(z.imag)), zt))

    lines = []
    lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
    lines.append('<defs>')
    lines.append('<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="3.2"/></filter>')
    lines.append('<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2F6F62" stop-opacity="0.28"/><stop offset="0.55" stop-color="#2F6F62" stop-opacity="0.62"/><stop offset="1" stop-color="#2F6F62" stop-opacity="0.30"/></linearGradient>')
    lines.append('</defs>')
    # grid
    for gx in range(0, W + 1, 80):
        lines.append(f'<line x1="{gx}" y1="0" x2="{gx}" y2="{H}" stroke="#EDF2F6" stroke-width="1"/>')
    for gy in range(0, H + 1, 80):
        lines.append(f'<line x1="0" y1="{gy}" x2="{W}" y2="{gy}" stroke="#EDF2F6" stroke-width="1"/>')
    # origin axes
    ox, oy = px(0), py(0)
    lines.append(f'<line x1="{ox}" y1="{pad-10}" x2="{ox}" y2="{H-pad+10}" stroke="#1F4E79" stroke-width="1" stroke-dasharray="2 6" opacity="0.38"/>')
    lines.append(f'<line x1="{pad-10}" y1="{oy}" x2="{W-pad+10}" y2="{oy}" stroke="#1F4E79" stroke-width="1" stroke-dasharray="2 6" opacity="0.38"/>')
    # curve glow + main
    lines.append(f'<path d="{path}" fill="none" stroke="#2F6F62" stroke-width="7" opacity="0.10" filter="url(#glow)" stroke-linecap="round"/>')
    lines.append(f'<path d="{path}" fill="none" stroke="url(#fade)" stroke-width="1.55" stroke-linejoin="round" stroke-linecap="round"/>')
    # zeros
    for x, y, zt in zeros:
        lines.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="7.2" fill="#FFFFFF" opacity="0.92"/>')
        lines.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4.1" fill="#A63D40"/>')
        lines.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="1.4" fill="#FFFFFF"/>')
    # origin mark
    lines.append(f'<circle cx="{ox:.2f}" cy="{oy:.2f}" r="12" fill="none" stroke="#1F4E79" stroke-width="1.1" opacity="0.45"/>')
    lines.append(f'<circle cx="{ox:.2f}" cy="{oy:.2f}" r="2" fill="#1F4E79" opacity="0.6"/>')
    # small legend ticks
    lines.append(f'<text x="{W-18}" y="{H-16}" text-anchor="end" font-family="Georgia,serif" font-size="17" fill="#9AA6B2">&#950;(1/2 + it)</text>')
    lines.append('</svg>')
    open(os.path.join(OUT, 'zeta-path.svg'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('zeta path saved', len(path))


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    i = 3
    while i * i <= n:
        if n % i == 0:
            return False
        i += 2
    return True


def prime_spiral():
    N = 61  # grid size
    total = N * N
    coords = {}
    x = y = 0
    num = 1
    coords[num] = (0, 0)
    step = 1
    dirs = [(1, 0), (0, 1), (-1, 0), (0, -1)]
    di = 0
    while num < total:
        for _ in range(2):
            for _ in range(step):
                if num >= total:
                    break
                dx, dy = dirs[di]
                x += dx; y += dy
                num += 1
                coords[num] = (x, y)
            di = (di + 1) % 4
        step += 1
    cell = 9
    size = (N + 2) * cell
    off = size / 2
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {size} {size}" width="{size}" height="{size}">']
    lines.append(f'<rect width="{size}" height="{size}" fill="#FFFFFF"/>')
    for n, (xx, yy) in coords.items():
        px = off + xx * cell
        py = off - yy * cell
        if is_prime(n):
            r = 2.15
            lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="#A63D40" opacity="0.86"/>')
        else:
            r = 0.85
            lines.append(f'<circle cx="{px:.1f}" cy="{py:.1f}" r="{r}" fill="#CBD6E0" opacity="0.55"/>')
    lines.append('</svg>')
    open(os.path.join(OUT, 'prime-spiral.svg'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('prime spiral saved', size)


def fourier_wave():
    W, H = 900, 300
    pad = 26
    n_pts = 1400
    xmax = 4 * math.pi
    def X(x):
        return pad + (W - 2 * pad) * x / xmax
    def Y(y):
        return H / 2 - (H - 2 * pad) * y / 2.4
    def series(x, N):
        s = 0.0
        for k in range(1, N + 1, 2):
            s += math.sin(k * x) / k
        return 4 / math.pi * s
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    lines.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
    # ideal square wave
    segments = []
    for i in range(n_pts):
        x = xmax * i / (n_pts - 1)
        v = 1 if (x % (2 * math.pi)) < math.pi else -1
        segments.append(('M' if i == 0 else 'L') + f'{X(x):.2f},{Y(v):.2f}')
    lines.append(f'<path d="{" ".join(segments)}" fill="none" stroke="#CFD8E2" stroke-width="1.1" stroke-dasharray="5 5"/>')
    # partial sums
    for N, color, width, opacity in [(1, '#8FB8AC', 1.3, 0.9), (5, '#2F6F62', 1.5, 0.95), (25, '#A63D40', 1.6, 0.98)]:
        seg = []
        for i in range(n_pts):
            x = xmax * i / (n_pts - 1)
            seg.append(('M' if i == 0 else 'L') + f'{X(x):.2f},{Y(series(x, N)):.2f}')
        lines.append(f'<path d="{" ".join(seg)}" fill="none" stroke="{color}" stroke-width="{width}" opacity="{opacity}" stroke-linejoin="round"/>')
    lines.append('</svg>')
    open(os.path.join(OUT, 'fourier-wave.svg'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('fourier saved')


def critical_strip():
    W, H = 760, 620
    # schematic, not to scale
    xmin, xmax = -3.2, 2.4
    ymin, ymax = -2, 42
    pad = 44
    def X(x):
        return pad + (W - 2 * pad) * (x - xmin) / (xmax - xmin)
    def Y(y):
        return H - pad - (H - 2 * pad) * (y - ymin) / (ymax - ymin)
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">']
    lines.append(f'<rect width="{W}" height="{H}" fill="#FFFFFF"/>')
    # critical strip 0 < Re < 1
    lines.append(f'<rect x="{X(0):.1f}" y="{Y(ymax):.1f}" width="{X(1)-X(0):.1f}" height="{Y(ymin)-Y(ymax):.1f}" fill="#F1F6FA"/>')
    # grid horizontal
    for yy in range(0, 41, 10):
        lines.append(f'<line x1="{pad}" y1="{Y(yy):.1f}" x2="{W-pad}" y2="{Y(yy):.1f}" stroke="#EDF2F6" stroke-width="1"/>')
        lines.append(f'<text x="{pad-8}" y="{Y(yy)+4:.1f}" text-anchor="end" font-family="Georgia,serif" font-size="11" fill="#A9B3BD">{yy}</text>')
    # axes
    lines.append(f'<line x1="{X(xmin):.1f}" y1="{Y(0):.1f}" x2="{X(xmax):.1f}" y2="{Y(0):.1f}" stroke="#1F4E79" stroke-width="1.2" opacity="0.65"/>')
    lines.append(f'<line x1="{X(0):.1f}" y1="{Y(ymin):.1f}" x2="{X(0):.1f}" y2="{Y(ymax):.1f}" stroke="#1F4E79" stroke-width="1.2" opacity="0.65"/>')
    # axis labels
    lines.append(f'<text x="{X(xmax)-2:.1f}" y="{Y(0)+20:.1f}" text-anchor="end" font-family="Georgia,serif" font-size="14" fill="#1F4E79">Re(s)</text>')
    lines.append(f'<text x="{X(0)+8:.1f}" y="{Y(ymax)+12:.1f}" font-family="Georgia,serif" font-size="14" fill="#1F4E79">Im(s)</text>')
    # boundaries of strip
    for xx in (0, 1):
        lines.append(f'<line x1="{X(xx):.1f}" y1="{Y(0):.1f}" x2="{X(xx):.1f}" y2="{Y(ymax):.1f}" stroke="#C8D3DE" stroke-width="1" stroke-dasharray="3 4"/>')
    # critical line
    lines.append(f'<line x1="{X(0.5):.1f}" y1="{Y(0):.1f}" x2="{X(0.5):.1f}" y2="{Y(ymax):.1f}" stroke="#A63D40" stroke-width="1.8"/>')
    lines.append(f'<rect x="{X(0.5)+6:.1f}" y="{Y(39.2)-13:.1f}" width="70" height="20" fill="#FFFFFF" opacity="0.92"/>')
    lines.append(f'<text x="{X(0.5)+9:.1f}" y="{Y(39.2)+1:.1f}" font-family="Georgia,serif" font-size="12" fill="#A63D40">Re(s)=1/2</text>')
    # pole at 1
    lines.append(f'<circle cx="{X(1):.1f}" cy="{Y(0):.1f}" r="6" fill="#FFFFFF" stroke="#A63D40" stroke-width="1.5"/>')
    lines.append(f'<text x="{X(1)-2:.1f}" y="{Y(0)-14:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#A63D40">pole</text>')
    # trivial zeros
    for k in range(1, 4):
        lines.append(f'<circle cx="{X(-2*k):.1f}" cy="{Y(0):.1f}" r="3.4" fill="#1F4E79" opacity="0.72"/>')
        lines.append(f'<text x="{X(-2*k):.1f}" y="{Y(0)+20:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="11" fill="#1F4E79">-{2*k}</text>')
    # nontrivial zeros
    zeros = [14.13, 21.02, 25.01, 30.42, 32.94, 37.59, 40.92]
    for z in zeros:
        lines.append(f'<circle cx="{X(0.5):.1f}" cy="{Y(z):.1f}" r="3.5" fill="#A63D40"/>')
    lines.append(f'<text x="{X(0.5)+9:.1f}" y="{Y(14.13)+4:.1f}" font-family="Georgia,serif" font-size="11" fill="#A63D40">1/2 + 14.13i</text>')
    # strip label
    lines.append(f'<text x="{X(0.5):.1f}" y="{Y(ymin)+42:.1f}" text-anchor="middle" font-family="Georgia,serif" font-size="12" fill="#737D88">critical strip</text>')
    lines.append(f'<text x="{W-pad:.1f}" y="{Y(ymin)+42:.1f}" text-anchor="end" font-family="Georgia,serif" font-size="10" fill="#C0C9D2">schematic, not to scale</text>')
    lines.append('</svg>')
    open(os.path.join(OUT, 'critical-strip.svg'), 'w', encoding='utf-8').write('\n'.join(lines))
    print('strip saved')


if __name__ == '__main__':
    zeta_curve()
    prime_spiral()
    fourier_wave()
    critical_strip()
