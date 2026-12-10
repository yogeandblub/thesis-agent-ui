"""Robot agent avatars in true two-point perspective (electric sub-brand, Collins-style linework).

Each robot is designed flat on its face plane (u right, v down, in 1080-px artboard units),
extruded to a depth, turned YAW degrees about a vertical axis and projected through a level
camera above it. A level camera means verticals stay vertical and every receding edge meets one
of two vanishing points on the horizon: two-point perspective by construction.
No pupils anywhere. Six robots x three states.
"""
import math, os, random, re, sys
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
    if st != 'Working':
        glow(pg, 540, 518, 30, 64, seed=5); face_fill(pg, capsule((474, 518), (606, 518), 34), ST.get('eye', E[50]))
    elif st == 'Working':                                           # scanner slides right
        glow(pg, 600, 518, 24, 56, seed=5); face_fill(pg, capsule((572, 518), (640, 518), 30), ST.get('eye', E[50]))
    for gy in (672, 708, 744): face_line(pg, polyline([(482, gy), (598, gy)]))
    grain(pg, front, lambda x, y: clamp((x - 360) / 360) ** 2.4 * 0.8 + clamp((y - 700) / 130) * 0.25,
          exclude=[visor], seed=23)
    return (360, 270, 720, 830), 140

def monitor(pg, st):
    cam.pivot_z = 60
    prism(pg, rrect(392, 778, 690, 818, 20), 150, ST['foot'], ST['part_side'], z0=-15)         # foot
    part(pg, rrect(498, 712, 582, 792, 8), 40, 50)             # neck
    front = rrect(263, 300, 817, 728, 40)
    prism(pg, front, 120, main=True)
    screen = rrect(305, 340, 775, 688, 26)
    face_fill(pg, screen, ST['visor'])
    for sy in range(364, 676, 22): face_line(pg, polyline([(323, sy), (757, sy)]), 4, ST['scan'])
    px, gap = 34, 6
    if st == 'Working':
        for ex in (433, 601):                               # centred pair, glancing right
            glow(pg, ex + 37, 473, 30, 70, seed=ex)
            face_fill(pg, rrect(ex, 456, ex + 2 * px + gap, 456 + px, 5), ST.get('pixel', E[300]))
        face_fill(pg, rrect(450, 590, 630, 606, 8), ST.get('pixel', E[300]))
    else:
        n = 2
        for ex in ((396, 572) if n == 3 else (420, 588)):
            span = n * px + (n - 1) * gap
            glow(pg, ex + span / 2, 440 + span / 2, span / 2, span / 2 + 44, seed=ex)
            for i in range(n):
                for j in range(n):
                    x0, y0 = ex + i * (px + gap), 440 + j * (px + gap) - (20 if n == 3 else 0)
                    face_fill(pg, rrect(x0, y0, x0 + px, y0 + px, 5), ST.get('pixel', E[300]))
        face_fill(pg, rrect(450, 590, 630, 606, 8), ST.get('pixel', E[300]))
    face_fill(pg, circle(757, 710, 9), E[400], ST['line'], ST['detail_w'])
    return (263, 300, 817, 728), 120

def blob_bot(pg, st):
    cam.pivot_z = 85
    front = fillet_poly([(282, 800), (282, 340), (798, 340), (798, 800)], [90, 150, 150, 90])
    prism(pg, front, 170, main=True)
    antenna(pg, (540, 340), (540, 208), 85, 38, st != 'Idle')
    if st == 'Working':
        for ex in (436, 644):
            if ST['glass']: glow(pg, ex + 6, 540, 24, 52, base=ST['body'], color=ST.get('blob_glow', E[400]))
            face_fill(pg, capsule((ex - 22, 540), (ex + 34, 540), 34), *((ST.get('blob_eye', E[600]),) if ST['glass'] else (E[50], ST['line'], ST['detail_w'])))
    else:
        r = 46
        for ex in (436, 644):
            if ST['glass']: glow(pg, ex, 540, r * 0.7, r + 26, base=ST['body'], color=ST.get('blob_glow', E[400]))
            face_fill(pg, circle(ex, 540, r * (0.78 if ST['glass'] else 1)), *((ST.get('blob_eye', E[600]),) if ST['glass'] else (E[50], ST['line'], ST['detail_w'])))
    face_line(pg, [arc((540, 640), 44, math.radians(25), math.radians(155))])
    for cx in (372, 708): face_fill(pg, ellipse(cx, 640, 30, 16), ST.get('cheek', E[400]))
    grain(pg, front, lit(282, 340, 798, 800), exclude=[circle(436, 540, 62), circle(644, 540, 62)], seed=25)
    return (282, 340, 798, 800), 170

def hex_bot(pg, st):
    cam.pivot_z = 75
    pts = [(330, 330), (750, 330), (840, 560), (750, 790), (330, 790), (240, 560)]
    front = fillet_poly(pts, [44, 44, 56, 44, 44, 56])
    prism(pg, front, 150, main=True)
    antenna(pg, (540, 330), (540, 214), 75, 32, st != 'Idle')
    visor = rrect(352, 450, 728, 604, 77)
    face_fill(pg, visor, ST['visor'])
    eyes(pg, 'pill', (466, 614), 527, st, seed=60)
    for bx in (300, 780): face_fill(pg, circle(bx, 560, 13), ST['bolt'], ST['line'], ST['detail_w'])
    face_line(pg, [arc((540, 662), 46, math.radians(25), math.radians(155))])
    return (240, 330, 840, 790), 150

# ---------------- more robots (07-18): same glass recipe, new silhouettes. Front-on only.
def _upper_meet(c1, r1, c2, r2):
    """Upper intersection point of two circles (y down)."""
    d = math.dist(c1, c2); a = (r1 * r1 - r2 * r2 + d * d) / (2 * d); h = math.sqrt(r1 * r1 - a * a)
    mx, my = c1[0] + a * (c2[0] - c1[0]) / d, c1[1] + a * (c2[1] - c1[1]) / d
    p, q = (mx + h * (c2[1] - c1[1]) / d, my - h * (c2[0] - c1[0]) / d), (mx - h * (c2[1] - c1[1]) / d, my + h * (c2[0] - c1[0]) / d)
    return p if p[1] < q[1] else q

def _ang(c, p):
    a = math.atan2(p[1] - c[1], p[0] - c[0])
    return a + 2 * math.pi if a < 0 else a          # (pi, 2pi) = the upper half, y down

def cloud_shape(x0=250, x1=830, y1=800, r=110):
    """Three lobes over a rounded base, built from true arcs: crisp dips, few anchors."""
    L, rl = (x0 + 140, 500), 140
    Mc, rm = (550, 420), 170
    R, rr = (x1 - 130, 510), 130
    lm, mr = _upper_meet(L, rl, Mc, rm), _upper_meet(Mc, rm, R, rr)
    segs = line((x0, y1 - r), (x0, L[1]))
    segs += arc(L, rl, math.pi, _ang(L, lm))
    segs += arc(Mc, rm, _ang(Mc, lm), _ang(Mc, mr))
    segs += arc(R, rr, _ang(R, mr), 2 * math.pi)
    segs += line((x1, R[1]), (x1, y1 - r))
    segs += arc((x1 - r, y1 - r), r, 0, math.pi / 2)
    segs += line((x1 - r, y1), (x0 + r, y1))
    segs += arc((x0 + r, y1 - r), r, math.pi / 2, math.pi)
    return [segs]

def eyes2(pg, kind, xs, y, st, seed=0, size=1.0, base=None):
    """Eye kinds beyond pill/round. Working = the same slit glancing right, for every kind."""
    if st == 'Working' or kind in ('pill', 'round'):
        if st == 'Working' and size != 1.0:
            for i, ex in enumerate(xs):
                glow(pg, ex + 14 * size, y - 10, 22 * size, 58 * size, seed=seed + i, base=base)
                face_fill(pg, capsule((ex - 10 * size, y - 10), (ex + 38 * size, y - 10), 30 * size), ST.get('eye', E[50]))
            return
        return eyes(pg, kind, xs, y, st, seed)
    for i, ex in enumerate(xs):
        if kind == 'square':
            h = 27 * size
            glow(pg, ex, y, h, h + 38, seed=seed + i, base=base)
            face_fill(pg, rrect(ex - h, y - h, ex + h, y + h, 12 * size), ST.get('eye', E[50]))
        elif kind == 'big':
            glow(pg, ex, y, 44 * size, 92 * size, seed=seed + i, base=base)
            face_fill(pg, circle(ex, y, 46 * size), ST.get('eye', E[50]))
        elif kind == 'tall':
            glow(pg, ex, y, 26, 62, seed=seed + i, base=base)
            face_fill(pg, capsule((ex, y - 34), (ex, y + 34), 40), ST.get('eye', E[50]))

def bolts(pg, pts):
    for p in pts: face_fill(pg, circle(*p, 12), ST['bolt'], ST['line'], ST['detail_w'])

def smile(pg, cx, cy, r=44):
    face_line(pg, [arc((cx, cy), r, math.radians(25), math.radians(155))])

def octo_bot(pg, st):
    pts = [(540 + 280 * math.cos(math.radians(22.5 + 45 * k)), 560 + 280 * math.sin(math.radians(22.5 + 45 * k))) for k in range(8)]
    prism(pg, fillet_poly(pts, [40] * 8), 150, main=True)
    antenna(pg, (470, 302), (420, 196), 75, 30, st != 'Idle')
    visor = rrect(345, 455, 735, 615, 80); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'round', (465, 615), 535, st, seed=70)
    smile(pg, 540, 668)
    return None, 150

def shield_bot(pg, st):
    front = fillet_poly([(300, 330), (780, 330), (780, 600), (540, 830), (300, 600)], [64, 64, 150, 70, 150])
    prism(pg, front, 150, main=True)
    antenna(pg, (540, 330), (540, 214), 75, 32, st != 'Idle')
    visor = rrect(350, 430, 730, 590, 72); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'pill', (462, 618), 510, st, seed=80)
    face_line(pg, polyline([(540, 640), (540, 740)]))
    bolts(pg, [(352, 382), (728, 382)])
    return None, 150

def arch_bot(pg, st):
    front = fillet_poly([(290, 815), (290, 300), (790, 300), (790, 815)], [70, 250, 250, 70])
    prism(pg, front, 160, main=True)
    visor = rrect(345, 470, 735, 640, 60); face_fill(pg, visor, ST['visor'])
    eyes2(pg, 'square', (460, 620), 555, st, seed=90)
    for gx in (470, 540, 610): face_line(pg, polyline([(gx, 700), (gx, 752)]))
    face_fill(pg, circle(540, 365, 18), ST['bolt'], ST['line'], ST['detail_w'])
    return None, 160

def cloud_bot(pg, st):
    front = cloud_shape()
    prism(pg, front, 150, main=True)
    visor = rrect(340, 520, 740, 680, 80); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'round', (465, 615), 600, st, seed=100)
    for cx in (300, 780): face_fill(pg, ellipse(cx, 720, 26, 14), ST.get('cheek', E[400]))
    return None, 150

def goggle_bot(pg, st):
    front = rrect(240, 370, 840, 770, 150)
    prism(pg, front, 150, main=True)
    for lx in (415, 665):
        face_fill(pg, circle(lx, 560, 122), ST['part'], ST['line'], ST['line_w'])
        face_fill(pg, circle(lx, 560, 96), ST['visor'])
    eyes2(pg, 'big' if st != 'Working' else 'pill', (415, 665), 560, st, seed=110, size=0.75)
    face_fill(pg, rrect(510, 545, 570, 575, 14), ST['part'], ST['line'], ST['detail_w'])
    return None, 150

def cyclops_bot(pg, st):
    front = rrect(290, 320, 790, 800, 170)
    prism(pg, front, 160, main=True)
    b, m, t = (600, 320), (600, 250), (690, 200)
    doc.add(pg, AV, polyline([P(*b), P(*m)]), None, ST.get('stem', ST['side']), OUTLINE, closed=False)
    antenna(pg, m, t, 80, 30, st != 'Idle')
    visor = circle(540, 545, 140); face_fill(pg, visor, ST['part'], ST['line'], ST['line_w'])
    face_fill(pg, circle(540, 545, 112), ST['visor'])
    if st == 'Working':
        glow(pg, 560, 545, 30, 80, seed=120)
        face_fill(pg, capsule((505, 545), (615, 545), 40), ST.get('eye', E[50]))
    else:
        glow(pg, 540, 545, 50, 100, seed=120)
        face_fill(pg, circle(540, 545, 52), ST.get('eye', E[50]))
    smile(pg, 540, 690, 40)
    return None, 160

def bunny_bot(pg, st):
    for ex, tilt in ((430, -18), (650, 18)):
        ear = capsule((ex, 420), (ex + tilt, 170), 96)
        prism(pg, ear, 60, ST['body'], ST['side'])
        face_fill(pg, capsule((ex, 390), (ex + tilt * 0.9, 210), 40), ST.get('edge_in', ST['side']))
    front = rrect(290, 390, 790, 830, 160)
    prism(pg, front, 160, main=True)
    visor = rrect(355, 520, 725, 680, 80); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'round', (465, 615), 600, st, seed=130)
    for cx in (330, 750): face_fill(pg, ellipse(cx, 740, 26, 14), ST.get('cheek', E[400]))
    smile(pg, 540, 718, 34)
    return None, 160

def tri_bot(pg, st):
    front = fillet_poly([(540, 250), (850, 810), (230, 810)], [110, 90, 90])
    prism(pg, front, 150, main=True)
    antenna(pg, (540, 300), (540, 178), 75, 30, st != 'Idle')
    visor = rrect(372, 560, 708, 710, 70); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'pill', (470, 610), 635, st, seed=140)
    face_fill(pg, circle(540, 470, 16), ST['bolt'], ST['line'], ST['detail_w'])
    return None, 150

def wide_bot(pg, st):
    for b, t in (((420, 410), (360, 280)), ((660, 410), (720, 280))):
        antenna(pg, b, t, 75, 26, st != 'Idle')
    front = rrect(200, 410, 880, 730, 160)
    prism(pg, front, 150, main=True)
    visor = rrect(285, 480, 795, 660, 90); face_fill(pg, visor, ST['visor'])
    eyes2(pg, 'tall', (430, 650), 570, st, seed=150)
    bolts(pg, [(240, 570), (840, 570)])
    return None, 150

def bulb_bot(pg, st):
    prism(pg, rrect(450, 760, 630, 820, 22), 80, ST['foot'], ST['part_side'])
    prism(pg, rrect(420, 700, 660, 768, 26), 80, ST['part'], ST['part_side'])
    front = circle(540, 480, 250)
    prism(pg, front, 150, main=True)
    visor = rrect(360, 410, 720, 570, 80); face_fill(pg, visor, ST['visor'])
    eyes2(pg, 'square', (465, 615), 490, st, seed=160, size=0.9)
    for gx in (480, 600): face_line(pg, polyline([(gx, 712), (gx, 756)]))
    return None, 150

def diamond_bot(pg, st):
    front = fillet_poly([(540, 250), (840, 560), (540, 870), (240, 560)], [90, 90, 90, 90])
    prism(pg, front, 150, main=True)
    antenna(pg, (540, 300), (540, 176), 75, 28, st != 'Idle')
    visor = rrect(360, 490, 720, 630, 70); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'pill', (466, 614), 560, st, seed=170)
    smile(pg, 540, 680, 34)
    return None, 150

def stack_bot(pg, st):
    body = rrect(370, 640, 710, 830, 60)
    prism(pg, body, 120, ST['part'], ST['part_side'])
    for gy in (705, 745, 785): face_line(pg, polyline([(450, gy), (630, gy)]))
    front = rrect(290, 290, 790, 660, 110)
    prism(pg, front, 160, main=True)
    antenna(pg, (540, 290), (540, 186), 80, 30, st != 'Idle')
    visor = rrect(345, 375, 735, 575, 76); face_fill(pg, visor, ST['visor'])
    eyes(pg, 'pill', (462, 618), 475, st, seed=180)
    return None, 160

MORE = [('Octo', octo_bot), ('Shield', shield_bot), ('Arch', arch_bot), ('Cloud', cloud_bot),
        ('Goggles', goggle_bot), ('Cyclops', cyclops_bot), ('Bunny', bunny_bot), ('Tri', tri_bot),
        ('Wide', wide_bot), ('Bulb', bulb_bot), ('Diamond', diamond_bot), ('Stack', stack_bot)]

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
          ('Blob-bot', blob_bot), ('Hex', hex_bot)]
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

MY = RY + 6 * 1180 + 400                              # more electric glass robots (07-18), artboards 64+
for row, (name, fn) in enumerate(MORE):
    for col, st in enumerate(STATES):
        place(f'Electric Glass {row + 7:02d} {name} - {st}', fn, st, col * 1180, MY + row * 1180)

# Document perspective grid set to the same two-point setup (aligns with artboard 1 at the origin).
g = doc.d['document']['unknown'].setdefault('perspectiveGrid', {})
g.update(kind=2, name='[2P-Agent avatars]', angle=round(math.degrees(YAW), 3), distance=F,
         vpLeft=round(VP_LEFT, 3), vpRight=round(VP_RIGHT, 3),
         origin=[CX, 842.4], horizon=round(842.4 - HORIZON_Y, 3), visible=False)
import os
doc.show_nonprinting = bool(os.environ.get('GUIDES'))
pdf = doc.save(OUT, ('Agents electric (Option B)', [(f'electric/{k}', v) for k, v in E.items()] + [('ink', INK)]))
open(OUT + '.pdf', 'wb').write(pdf)
if os.environ.get('SVG_DIR'):                         # export a range of artboards (1-based, inclusive)
    lo, hi = map(int, os.environ['SVG_RANGE'].split('-'))
    os.makedirs(os.environ['SVG_DIR'], exist_ok=True)
    for i in range(lo - 1, hi):
        name = doc.d['document']['artboards'][i]['name']
        fn = re.sub(r'[^a-z0-9]+', '-', name.lower()).strip('-')
        export_svg(doc, i, os.path.join(os.environ['SVG_DIR'], f'{i + 1:02d}-{fn}.svg'), name)
print(f'artboards {len(doc.pages)} objects {doc.next_id}  horizon y={HORIZON_Y:.1f}  VP left x={VP_LEFT:.1f}  VP right x={VP_RIGHT:.1f}')
