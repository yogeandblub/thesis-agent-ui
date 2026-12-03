"""Robot agent avatars in true two-point perspective (electric sub-brand, Collins-style linework).

Each robot is designed flat on its face plane (u right, v down, in 1080-px artboard units),
extruded to a depth, turned YAW degrees about a vertical axis and projected through a level
camera above it. A level camera means verticals stay vertical and every receding edge meets one
of two vanishing points on the horizon: two-point perspective by construction.
No pupils anywhere. Six robots x three states.
"""
import math, random, sys
from vc import *

MAIN, OUT = sys.argv[1:3]
template = load(MAIN)
doc = Doc(template, 'robinhood_avatars1')
BG, GUIDE, AV, BADGE = ('Tint circles (delete layer to remove)', 'Perspective guides (non-printing)',
                       'Avatars', 'State badges')
doc.layer(BG, 2); doc.layer(GUIDE, 5); doc.layer(AV, 0); doc.layer(BADGE, 3)
doc.layers[GUIDE]['kind']['template'] = True
doc.layers[GUIDE]['kind']['printable'] = False

E = {50: '#F3F7FF', 100: '#E2ECFF', 200: '#C4D8FF', 300: '#9DBDFF', 400: '#76A2FF', 500: '#4E84FF',
     600: '#225FFF', 700: '#053DEB', 800: '#0027BC', 900: '#00198A', 950: '#000066'}
INK, BLACK, WHITE, GUIDE_C = '#151B26', '#000000', '#FFFFFF', '#FF2E93'
OUTLINE, DETAIL = 16, 10

def mix(a, b, t):
    a, b = hexrgb(a), hexrgb(b)
    return '#%02X%02X%02X' % tuple(round((x + (y - x) * t) * 255) for x, y in zip(a, b))

TINT = E[100]
INK_STYLE = dict(name='ink', body=E[600], side=E[800], line=INK, line_w=OUTLINE, detail_w=DETAIL,
                 visor=INK, scan='#1E2A44', part=E[800], part_side=E[900], foot=E[700], bolt=E[300], glass=False)
GLASS_STYLE = dict(name='glass', body=mix(TINT, WHITE, 0.5), side=mix(TINT, E[300], 0.55), line=mix(E[300], WHITE, 0.25),
                   line_w=6, detail_w=8, detail_c=E[400], visor=E[700], scan=mix(E[700], E[500], 0.35), part=mix(TINT, E[200], 0.6),
                   part_side=mix(TINT, E[400], 0.45), foot=mix(TINT, E[200], 0.6), bolt=WHITE, glass=True)
REVERSE_STYLE = dict(name='glass-reverse', body=E[600], side=E[700], line=E[800], line_w=6, detail_w=8,
                     detail_c=mix(E[600], E[200], 0.75), visor=mix(E[50], E[100], 0.5), scan=mix(E[100], E[300], 0.3),
                     part=E[700], part_side=E[800], foot=E[700], bolt=WHITE, glass=True,
                     eye=E[700], pixel=E[600], glow=E[300], ball=E[50], stem=E[700],
                     track=E[200], fill=E[600], body_track=E[800], body_fill=E[50], blob_eye=E[50], blob_glow=E[300],
                     edge_in=mix(E[600], E[300], 0.55), edge_lr=mix(E[600], E[900], 0.55), cheek=E[400], highlight=E[300])
ST = dict(INK_STYLE)

# ---------------- camera: one setup shared by every artboard
YAW = math.radians(20)        # face turned 20 deg: right side + top show
F = DIST = 2600.0             # focal length = subject distance, so the face plane keeps its size
CAM_H = 700.0                 # eye height above the head's centre: we look down onto the top
CX, CY = 540.0, 560.0         # where the head's centre lands on the artboard
HORIZON_Y = CY - F * CAM_H / DIST   # = -140: above the artboard
VP_LEFT = CX - F / math.tan(YAW)    # face-width edges converge here (far: face reads near-frontal)
VP_RIGHT = CX + F * math.tan(YAW)   # depth edges converge here
c, s = math.cos(YAW), math.sin(YAW)

class Cam:
    pivot_z = 0.0
    flat = False          # front-on 2D: no camera, no extruded sides
cam = Cam()

def P(u, v, z=0.0):
    """Face-plane point (u, v) at depth z -> artboard point."""
    if cam.flat: return (u, v)
    X, Y, Z = u - CX, -(v - CY), z - cam.pivot_z
    Xr, Zr = c * X + s * Z, -s * X + c * Z
    Zw = DIST + Zr + cam.pivot_z
    return (CX + F * Xr / Zw, HORIZON_Y + F * (CAM_H - Y) / Zw)

def _split(seg):
    p0, p1, p2, p3 = seg
    m = lambda a, b: ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
    a, b, cc = m(p0, p1), m(p1, p2), m(p2, p3); d, e = m(a, b), m(b, cc); f = m(d, e)
    return [(p0, a, d, f), (f, e, cc, p3)]

def proj(shape, z=0.0):
    return [[tuple(P(*p, z) for p in h) for seg in sub for h in _split(seg)] for sub in shape]

def proj_pts(pts, z=0.0): return [P(u, v, z) for u, v in pts]

# ---------------- drawing primitives
def prism(pg, face, depth, fill=None, side=None, z0=0.0, layer=AV, main=False):
    """Extruded solid: silhouette = hull(front ∪ back) in the side tone, front face on top."""
    fill, side = fill or ST['body'], side or ST['side']
    front, back = proj(face, z0), proj(face, z0 + depth)
    pts = [p for sub in front + back for seg in sub for p in (seg[0], seg[3])] + \
          [p for poly in flatten(front, 6) + flatten(back, 6) for p in poly]
    if not cam.flat:
        doc.add(pg, layer, polygon(hull(pts)), side, ST['line'], ST['line_w'])
    doc.add(pg, layer, front, fill, ST['line'], ST['line_w'])
    if ST['glass'] and main: dress(pg, face)
    return front

def part(pg, face, depth, z0):
    return prism(pg, face, depth, ST['part'], ST['part_side'], z0=z0)

def shadow(pg, sil):
    """Soft contact shadow under a glass body: stepped ellipses over the tint."""
    xs = [p[0] for p in flatten(sil, 4)[0]]; ys = [p[1] for p in flatten(sil, 4)[0]]
    cx, w, y = (min(xs) + max(xs)) / 2 + 10, (max(xs) - min(xs)) / 2, max(ys) + 10
    for k, t in enumerate((0.18, 0.32, 0.48)):
        doc.add(pg, AV, ellipse(cx, y, w * (1 - k * 0.12), 34 - k * 9), mix(TINT, E[400], t))

def _inset_run(face, inset, keep):
    """Points of an inset copy of the face outline whose direction from centre satisfies keep()."""
    pts = flatten(face, 10)[0]
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    cx, cy = (min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2
    sx, sy = 1 - 2 * inset / (max(xs) - min(xs)), 1 - 2 * inset / (max(ys) - min(ys))
    ins = [(cx + (x - cx) * sx, cy + (y - cy) * sy) for x, y in pts]
    flags = [keep((x - cx) / (max(xs) - cx), (y - cy) / (max(ys) - cy)) for x, y in pts]
    best, cur = [], []
    for i in range(2 * len(pts)):                      # longest run, allowing wrap-around
        j = i % len(pts)
        if flags[j]:
            cur.append(ins[j])
            if len(cur) > len(best): best = list(cur)
            if len(cur) >= len(pts): break
        else: cur = []
    return best, (cx, cy, max(xs) - min(xs), max(ys) - min(ys))

def dress(pg, face):
    """iOS-style glass on the face plane: refracted core, rim light, edge density, specular streak."""
    _, (cx, cy, w, h) = _inset_run(face, 1, lambda a, b: True)
    if cam.flat:                                         # full inner edge: the glass thickness, front-on
        ring_pts, _ = _inset_run(face, 14, lambda a, b: True)
        if len(ring_pts) > 2: face_line(pg, polygon(ring_pts), 10, ST.get('edge_in', mix(ST['body'], E[300], 0.4)))
    run, _ = _inset_run(face, 26, lambda a, b: (a * 0.55 + b * 0.84) > 0.45)      # lower-right: thicker glass
    if len(run) > 2: face_line(pg, polyline(run), 14, ST.get('edge_lr', mix(ST['body'], E[300], 0.55)))
    run, _ = _inset_run(face, 18, lambda a, b: (-a * 0.5 - b * 0.87) > 0.35)      # upper-left rim light
    if len(run) > 2: face_line(pg, polyline(run), 12, WHITE)
    x0, y0 = cx - w / 2, cy - h / 2                     # specular streak + glint
    face_fill(pg, capsule((x0 + w * 0.11, y0 + h * 0.18), (x0 + w * 0.21, y0 + h * 0.075), 22), WHITE)
    face_fill(pg, circle(x0 + w * 0.27, y0 + h * 0.06, 9), WHITE)

def face_fill(pg, shape, fill, stroke=None, w=0, layer=AV):
    doc.add(pg, layer, proj(shape), fill, stroke, w)

def face_line(pg, shape, w=None, color=None, z=0.0):
    doc.add(pg, AV, proj(shape, z), None, color or ST.get('detail_c', ST['line']), w or ST['detail_w'], closed=False)

def stipple(region, density, sp=13, seed=1, exclude=()):
    rnd = random.Random(seed)
    reg = flatten(region, 10); exc = [flatten(e, 10) for e in exclude]
    xs = [p[0] for poly in reg for p in poly]; ys = [p[1] for poly in reg for p in poly]
    out, y = [], min(ys)
    while y < max(ys):
        x = min(xs)
        while x < max(xs):
            px, py = x + rnd.uniform(-.45, .45) * sp, y + rnd.uniform(-.45, .45) * sp
            if inside(reg, px, py) and not any(inside(e, px, py) for e in exc) and rnd.random() < density(px, py):
                r, a = rnd.uniform(2.6, 4.4), rnd.uniform(0, math.pi / 2)
                out.append([(px + r * math.cos(a + k * math.pi / 2), py + r * math.sin(a + k * math.pi / 2)) for k in range(4)])
            x += sp
        y += sp
    return out

def grain(*a, **k):
    """Grain is retired: kept as a no-op so the robot recipes stay readable."""
    return None

def clamp(v): return max(0.0, min(1.0, v))

def glow(pg, cx, cy, r0, r1, seed=7, z=0.0, base=None, color=None):
    """Soft halo as stepped rings blended over what it sits on (no grain, no transparency needed)."""
    base, color = base or ST['visor'], color or ST.get('glow', E[400] if not ST['glass'] else E[300])
    for k, t in enumerate((0.22, 0.42, 0.65)):
        r = r1 - (r1 - r0) * k / 3
        doc.add(pg, AV, proj(circle(cx, cy, r), z), mix(base, color, t))

def antenna(pg, base, tip, z, r, live):
    b, t = P(*base, z), P(*tip, z)
    doc.add(pg, AV, polyline([b, t]), None, ST['line'] if not ST['glass'] else ST.get('stem', ST['side']), OUTLINE, closed=False)
    rr = r if cam.flat else r * F / (DIST + (z - cam.pivot_z) * c)   # sphere: a circle, scaled for its depth
    if live:
        for k, tt in enumerate((0.25, 0.5, 0.75)):
            doc.add(pg, AV, circle(*t, rr + 46 - k * 15), mix(TINT, E[400], tt))
    doc.add(pg, AV, circle(*t, rr), ST.get('ball', E[400]), ST['line'], ST['line_w'])
    doc.add(pg, AV, [arc(t, rr * 0.62, math.radians(200), math.radians(260))], None, E[50], DETAIL, closed=False)

def lit(x0, y0, x1, y1, k=0.75):
    return lambda x, y: clamp(((x - x0) / (x1 - x0)) ** 2.2 * 0.45 + ((y - y0) / (y1 - y0)) ** 2.6 * 0.6) * k

# ---------------- eyes (no pupils) and state cues, all on the face plane
def eyes(pg, kind, xs, y, state, seed=0):
    for i, ex in enumerate(xs):
        if state == 'Working':                                      # glance right: focused dashes
            glow(pg, ex + 14, y - 10, 22, 58, seed=seed + i)
            face_fill(pg, capsule((ex - 10, y - 10), (ex + 38, y - 10), 30), ST.get('eye', E[50]))
        elif state == 'Needs approval':                             # wide, round, looking at you
            glow(pg, ex, y, 40, 80, seed=seed + i)
            face_fill(pg, circle(ex, y, 42), ST.get('eye', E[50]))
        elif kind == 'pill':
            glow(pg, ex, y, 30, 70, seed=seed + i)
            face_fill(pg, capsule((ex, y - 26), (ex, y + 26), 50), ST.get('eye', E[50]))
        elif kind == 'round':
            glow(pg, ex, y, 30, 66, seed=seed + i)
            face_fill(pg, circle(ex, y, 32), ST.get('eye', E[50]))

def progress(pg, x0, x1, y, frac=0.55, seed=3, base=None, on_body=False):
    face_fill(pg, capsule((x0, y), (x1, y), 20), ST.get('body_track' if on_body else 'track', E[900] if not ST['glass'] else E[800]))
    glow(pg, x0 + (x1 - x0) * frac * 0.6, y, 12, 40, seed=seed, base=base)
    face_fill(pg, capsule((x0, y), (x0 + (x1 - x0) * frac, y), 20), ST.get('body_fill' if on_body else 'fill', E[400] if not ST['glass'] else E[50]))

# ---------------- the six robots: (draw fn, face bbox for guides, depth)
def block(pg, st):
    cam.pivot_z = 85
    part(pg, rrect(256, 476, 304, 620, 20), 70, 50)          # left ear (behind)
    if cam.flat: part(pg, rrect(776, 476, 824, 620, 20), 70, 50)
    front = rrect(296, 330, 784, 790, 64)
    prism(pg, front, 170, main=True)
    antenna(pg, (540, 330), (540, 214), 85, 32, st != 'Idle')
    if not cam.flat: part(pg, rrect(784, 476, 830, 620, 20), 70, 50)   # right ear (on visible side)
    visor = rrect(350, 420, 730, 650, 56)
    face_fill(pg, visor, ST['visor'])
    for bx in (340, 740): face_fill(pg, circle(bx, 372, 11), ST['bolt'], ST['line'], ST['detail_w'])
    for gx in (470, 540, 610): face_line(pg, polyline([(gx, 702), (gx, 748)]))
    eyes(pg, 'pill', (460, 620), 530, st, seed=40)
    if st == 'Working': progress(pg, 420, 660, 604)
    grain(pg, front, lit(296, 330, 784, 790), exclude=[visor], seed=21)
    return (296, 330, 784, 790), 170

def dome(pg, st):
    cam.pivot_z = 75
    part(pg, ellipse(296, 566, 30, 58), 60, 45)
    if cam.flat: part(pg, ellipse(784, 566, 30, 58), 60, 45)
    front = circle(540, 566, 250)
    prism(pg, front, 150, main=True)
    antenna(pg, (630, 360), (700, 236), 75, 30, st != 'Idle')
    visor = rrect(372, 478, 708, 644, 83)
    face_fill(pg, visor, ST['visor'])
    eyes(pg, 'round', (466, 614), 556, st, seed=50)
    if st == 'Working': progress(pg, 440, 640, 612)
    face_line(pg, [arc((540, 566), 206, math.radians(205), math.radians(250))], 14, ST.get('highlight', E[300]))
    face_line(pg, [arc((540, 700), 48, math.radians(30), math.radians(150))])
    grain(pg, front, lambda x, y: clamp(((x - 540) * 0.55 + (y - 566) * 0.83) / 250 - 0.05) ** 1.4 * 0.85,
          exclude=[visor], seed=22)
    return (290, 316, 790, 816), 150

def capsule_bot(pg, st):
    cam.pivot_z = 70
    front = rrect(360, 270, 720, 830, 180)
    for b, t in (((444, 300), (404, 192)), ((636, 300), (676, 192))):
        bb, tt = P(*b, 70), P(*t, 70)
        doc.add(pg, AV, polyline([bb, tt]), None, ST['line'] if not ST['glass'] else ST.get('stem', ST['side']), OUTLINE, closed=False)
    prism(pg, front, 140, main=True)
    for t in ((404, 192), (676, 192)):
        tt = P(*t, 70); rr = 24 * F / DIST
        if st != 'Idle':
            for k, t2 in enumerate((0.25, 0.5, 0.75)):
                doc.add(pg, AV, circle(*tt, rr + 40 - k * 13), mix(TINT, E[400], t2))
        doc.add(pg, AV, circle(*tt, rr), ST.get('ball', E[400]), ST['line'], ST['line_w'])
    visor = rrect(382, 470, 698, 566, 48)
    face_fill(pg, visor, ST['visor'])
    if st == 'Idle':
        glow(pg, 540, 518, 30, 64, seed=5); face_fill(pg, capsule((474, 518), (606, 518), 34), ST.get('eye', E[50]))
    elif st == 'Working':                                           # scanner slides right
        glow(pg, 600, 518, 24, 56, seed=5); face_fill(pg, capsule((572, 518), (640, 518), 30), ST.get('eye', E[50]))
        progress(pg, 482, 598, 672)
    else:
        for ex in (480, 600): glow(pg, ex, 518, 30, 62, seed=ex); face_fill(pg, circle(ex, 518, 34), ST.get('eye', E[50]))
    for gy in ((708, 744) if st == 'Working' else (672, 708, 744)): face_line(pg, polyline([(482, gy), (598, gy)]))
    grain(pg, front, lambda x, y: clamp((x - 360) / 360) ** 2.4 * 0.8 + clamp((y - 700) / 130) * 0.25,
          exclude=[visor], seed=23)
    return (360, 270, 720, 830), 140

def monitor(pg, st):
    cam.pivot_z = 60
    prism(pg, rrect(392, 778, 690, 818, 20), 150, ST['foot'], ST['part_side'], z0=-15)         # foot
    part(pg, rrect(498, 712, 582, 792, 8), 40, 50)             # neck
    front = rrect(246, 300, 800, 728, 40)
    prism(pg, front, 120, main=True)
    screen = rrect(288, 340, 758, 688, 26)
    face_fill(pg, screen, ST['visor'])
    for sy in range(364, 676, 22): face_line(pg, polyline([(306, sy), (740, sy)]), 4, ST['scan'])
    px, gap = 34, 6
    if st == 'Working':
        for ex in (436, 604):
            glow(pg, ex + 40, 470, 30, 70, seed=ex)
            face_fill(pg, rrect(ex, 456, ex + 2 * px + gap, 456 + px, 5), ST.get('pixel', E[300]))
        progress(pg, 450, 630, 598)
    else:
        n = 3 if st == 'Needs approval' else 2
        for ex in ((396, 572) if n == 3 else (420, 588)):
            span = n * px + (n - 1) * gap
            glow(pg, ex + span / 2, 440 + span / 2, span / 2, span / 2 + 44, seed=ex)
            for i in range(n):
                for j in range(n):
                    x0, y0 = ex + i * (px + gap), 440 + j * (px + gap) - (20 if n == 3 else 0)
                    face_fill(pg, rrect(x0, y0, x0 + px, y0 + px, 5), ST.get('pixel', E[300]))
        face_fill(pg, rrect(450, 590, 630, 606, 8), ST.get('pixel', E[300]))
    face_fill(pg, circle(740, 710, 9), E[400], ST['line'], ST['detail_w'])
    grain(pg, front, lit(246, 300, 800, 728), exclude=[screen], seed=24)
    return (246, 300, 800, 728), 120

def blob_bot(pg, st):
    cam.pivot_z = 85
    front = fillet_poly([(282, 800), (282, 340), (798, 340), (798, 800)], [90, 150, 150, 90])
    prism(pg, front, 170, main=True)
    antenna(pg, (540, 340), (540, 208), 85, 38, st != 'Idle')
    if st == 'Working':
        for ex in (436, 644):
            if ST['glass']: glow(pg, ex + 6, 540, 24, 52, base=ST['body'], color=ST.get('blob_glow', E[400]))
            face_fill(pg, capsule((ex - 22, 540), (ex + 34, 540), 34), *((ST.get('blob_eye', E[600]),) if ST['glass'] else (E[50], ST['line'], ST['detail_w'])))
        progress(pg, 440, 640, 724, base=ST['body'], on_body=True)
    else:
        r = 56 if st == 'Needs approval' else 46
        for ex in (436, 644):
            if ST['glass']: glow(pg, ex, 540, r * 0.7, r + 26, base=ST['body'], color=ST.get('blob_glow', E[400]))
            face_fill(pg, circle(ex, 540, r * (0.78 if ST['glass'] else 1)), *((ST.get('blob_eye', E[600]),) if ST['glass'] else (E[50], ST['line'], ST['detail_w'])))
    face_line(pg, [arc((540, 640), 44, math.radians(25), math.radians(155))])
    for cx in (372, 708): face_fill(pg, ellipse(cx, 640, 30, 16), ST.get('cheek', E[400]))
    grain(pg, front, lit(282, 340, 798, 800), exclude=[circle(436, 540, 62), circle(644, 540, 62)], seed=25)
    return (282, 340, 798, 800), 170

def headset(pg, st):
    cam.pivot_z = 75
    part(pg, rrect(210, 470, 280, 650, 32), 80, 35)           # left cup (behind)
    front = fillet_poly([(290, 330), (790, 330), (742, 806), (338, 806)], [96, 96, 80, 80])
    prism(pg, front, 150, main=True)
    bx = 540 if cam.flat else 556
    band = [P(bx + 300 * math.cos(a), 560 + 300 * math.sin(a), 75)
            for a in [math.radians(196 + k * (338 - 196) / 24) for k in range(25)]]
    doc.add(pg, AV, polyline(band), None, ST['line'] if not ST['glass'] else ST['part_side'], 46, closed=False)
    doc.add(pg, AV, polyline(band), None, ST['part'] if ST['glass'] else E[800], 26, closed=False)
    part(pg, rrect(800, 470, 870, 650, 32) if cam.flat else rrect(820, 470, 890, 650, 32), 80, 35)   # right cup
    doc.add(pg, AV, polyline(proj_pts([(250, 650), (282, 728), (392, 752)], -10)), None, ST['line'] if not ST['glass'] else ST['part_side'], OUTLINE, closed=False)
    face_fill(pg, circle(404, 752, 18), E[400], ST['line'], ST['detail_w'])
    visor = rrect(352, 450, 728, 604, 77)
    face_fill(pg, visor, ST['visor'])
    if st == 'Working':
        eyes(pg, 'pill', (466, 614), 520, st, seed=60); progress(pg, 430, 650, 568)
    else:
        eyes(pg, 'pill', (466, 614), 527, st, seed=60)
    grain(pg, front, lit(290, 330, 790, 806), exclude=[visor], seed=26)
    return (290, 330, 790, 806), 150

def badge(pg):
    cx, cy = 872, 208
    doc.add(pg, BADGE, circle(cx, cy, 124), WHITE)
    doc.add(pg, BADGE, circle(cx, cy, 102), BLACK, INK, DETAIL)
    doc.add(pg, BADGE, capsule((cx, cy - 50), (cx, cy + 12), 30), WHITE)
    doc.add(pg, BADGE, circle(cx, cy + 50, 16), WHITE)

def clip(p, q):
    """Liang-Barsky clip of the infinite line through p, q to the artboard."""
    dx, dy = q[0] - p[0], q[1] - p[1]; t0, t1 = -1e9, 1e9
    for pk, qk in ((-dx, p[0]), (dx, 1080 - p[0]), (-dy, p[1]), (dy, 1080 - p[1])):
        if abs(pk) < 1e-12:
            if qk < 0: return None
            continue
        t = qk / pk
        if pk < 0: t0 = max(t0, t)
        else: t1 = min(t1, t)
    if t0 > t1: return None
    return [(p[0] + t0 * dx, p[1] + t0 * dy), (p[0] + t1 * dx, p[1] + t1 * dy)]

def guides(pg, bbox, depth):
    """The box each robot is built in, with its edges run out toward the two vanishing points."""
    u0, v0, u1, v1 = bbox
    for v in (v0, v1):                                   # face-width edges -> left VP
        seg = clip(P(u0, v, 0), P(u1, v, 0))
        if seg: doc.add(pg, GUIDE, polyline(seg), None, GUIDE_C, 3, closed=False)
    for u, v in ((u0, v0), (u1, v0), (u1, v1)):          # depth edges -> right VP
        seg = clip(P(u, v, 0), P(u, v, depth))
        if seg: doc.add(pg, GUIDE, polyline(seg), None, GUIDE_C, 3, closed=False)
    for u in (u0, u1):                                   # verticals stay vertical
        doc.add(pg, GUIDE, polyline([(P(u, v0, 0)[0], 0), (P(u, v0, 0)[0], 1080)]), None, GUIDE_C, 2, closed=False)

ROBOTS = [('Block', block), ('Dome', dome), ('Capsule', capsule_bot), ('Monitor', monitor),
          ('Blob-bot', blob_bot), ('Headset', headset)]
STATES = ['Idle', 'Working', 'Needs approval']
def place(label, fn, st, x, y):
    pg = doc.artboard(label, x, y)
    doc.add(pg, BG, circle(540, 540, 500), TINT)
    bbox, depth = fn(pg, st)
    if not cam.flat: guides(pg, bbox, depth)
    if st == 'Needs approval': badge(pg)

for row, (name, fn) in enumerate(ROBOTS):
    for col, st in enumerate(STATES):
        place(f'Robot {row + 1:02d} {name} - {st}', fn, st, col * 1180, row * 1180)

ST.clear(); ST.update(GLASS_STYLE)
GY = 6 * 1180 + 400                                   # glass section starts below the ink set
for col, (name, fn) in enumerate(ROBOTS):
    place(f'Glass {col + 1:02d} {name} - Idle', fn, 'Idle', col * 1180, GY)
for col, st in enumerate(STATES):
    place(f'Glass States - Block - {st}', block, st, col * 1180, GY + 1180)

cam.flat = True                                       # front-on glass, all robots, all states
FY = GY + 2 * 1180 + 400
for row, (name, fn) in enumerate(ROBOTS):
    for col, st in enumerate(STATES):
        place(f'Glass 2D {row + 1:02d} {name} - {st}', fn, st, col * 1180, FY + row * 1180)

ST.clear(); ST.update(REVERSE_STYLE)                  # reversed glass: electric body, frosted visor
RY = FY + 6 * 1180 + 400
for row, (name, fn) in enumerate(ROBOTS):
    for col, st in enumerate(STATES):
        place(f'Electric Glass {row + 1:02d} {name} - {st}', fn, st, col * 1180, RY + row * 1180)

# Document perspective grid set to the same two-point setup (aligns with artboard 1 at the origin).
g = doc.d['document']['unknown'].setdefault('perspectiveGrid', {})
g.update(kind=2, name='[2P-Agent avatars]', angle=round(math.degrees(YAW), 3), distance=F,
         vpLeft=round(VP_LEFT, 3), vpRight=round(VP_RIGHT, 3),
         origin=[CX, 842.4], horizon=round(842.4 - HORIZON_Y, 3), visible=False)
import os
doc.show_nonprinting = bool(os.environ.get('GUIDES'))
pdf = doc.save(OUT, ('Agents electric (Option B)', [(f'electric/{k}', v) for k, v in E.items()] + [('ink', INK)]))
open(OUT + '.pdf', 'wb').write(pdf)
print(f'artboards {len(doc.pages)} objects {doc.next_id}  horizon y={HORIZON_Y:.1f}  VP left x={VP_LEFT:.1f}  VP right x={VP_RIGHT:.1f}')
