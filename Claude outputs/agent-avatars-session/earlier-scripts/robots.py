"""Robot agent avatars in the Collins/Robinhood illustration language, electric sub-brand palette.

Ink linework over flat fills, extruded 3/4 depth, stipple grain for shade, grainy glow for the
live agent signal. Row 1: six robots (idle). Row 2: the Block robot in all three states.
"""
import math, random, sys
from vc import *

MAIN, OUT = sys.argv[1:3]
doc = Doc(load(MAIN), 'Agent avatars - robots (electric)')
BG, AV, GR, BADGE = 'Tint circles (delete layer to remove)', 'Avatars', 'Grain texture (hide to remove)', 'State badges'
doc.layer(BG, 2); doc.layer(AV, 0); doc.layer(GR, 4); doc.layer(BADGE, 3)

# Option B · Electric, from the Agent UI Figma file ("Comparing slides - Main brand and sub-brand").
E = {50: '#F3F7FF', 100: '#E2ECFF', 200: '#C4D8FF', 300: '#9DBDFF', 400: '#76A2FF', 500: '#4E84FF',
     600: '#225FFF', 700: '#053DEB', 800: '#0027BC', 900: '#00198A', 950: '#000066'}
INK, BLACK, WHITE = '#151B26', '#000000', '#FFFFFF'
OUTLINE, DETAIL = 16, 10          # line weights at 1080 px; ~0.7 pt / 0.45 pt at a 48 pt avatar
EXT = (46, -28)                   # extrusion: the head's thickness, seen from upper right

def body(pg, front, fill=E[600], side=E[800]):
    """Extruded solid: hull(front ∪ front+EXT) in the side tone, then the front face on top."""
    pts = [p for poly in flatten(front, 8) for p in poly]
    back = hull(pts + [(x + EXT[0], y + EXT[1]) for x, y in pts])
    doc.add(pg, AV, polygon(back), side, INK, OUTLINE)
    doc.add(pg, AV, front, fill, INK, OUTLINE)

def stroke(pg, shape, w=DETAIL, color=INK, closed=False):
    doc.add(pg, AV, shape, None, color, w, closed=closed)

def outlined(pg, shape, fill, w=OUTLINE):
    doc.add(pg, AV, shape, fill, INK, w)

def grain(pg, region, density, color=E[800], exclude=(), sp=13, seed=1, layer=GR):
    """Stipple: jittered grid of tiny rotated quads, kept where density(x, y) wins a coin toss."""
    rnd = random.Random(seed)
    reg = flatten(region, 10); exc = [flatten(s, 10) for s in exclude]
    xs = [p[0] for poly in reg for p in poly]; ys = [p[1] for poly in reg for p in poly]
    quads = []
    y = min(ys)
    while y < max(ys):
        x = min(xs)
        while x < max(xs):
            px, py = x + rnd.uniform(-.45, .45) * sp, y + rnd.uniform(-.45, .45) * sp
            if inside(reg, px, py) and not any(inside(e, px, py) for e in exc) and rnd.random() < density(px, py):
                r, a = rnd.uniform(2.6, 4.4), rnd.uniform(0, math.pi / 2)
                quads += polygon([(px + r * math.cos(a + k * math.pi / 2), py + r * math.sin(a + k * math.pi / 2)) for k in range(4)])
            x += sp
        y += sp
    if quads: doc.add(pg, layer, quads, color)

def clamp(v): return max(0.0, min(1.0, v))

def glow(pg, cx, cy, r0, r1, seed=7, color=E[400]):
    """Grainy halo for the live-agent signal (agent/active #76A2FF)."""
    region = circle(cx, cy, r1)
    grain(pg, region, lambda x, y: clamp(1 - (math.hypot(x - cx, y - cy) - r0) / (r1 - r0)) * 0.9,
          color=color, sp=10, seed=seed, layer=AV)

def antenna(pg, base, tip, r=32, live=True):
    doc.add(pg, AV, polyline([base, tip]), None, INK, OUTLINE, closed=False)
    if live: glow(pg, *tip, r, r + 46, seed=11)
    outlined(pg, circle(*tip, r), E[400])
    stroke(pg, [arc(tip, r * 0.62, math.radians(200), math.radians(260))], DETAIL, E[50])

def lit_from_upper_left(x0, y0, x1, y1, k=0.75):
    """Shade density rising toward the lower right of a box."""
    return lambda x, y: clamp(((x - x0) / (x1 - x0)) ** 2.2 * 0.45 + ((y - y0) / (y1 - y0)) ** 2.6 * 0.6) * k

# ---------------- the six robots
def block(pg, state='Idle'):
    outlined(pg, rrect(256, 476, 304, 620, 20), E[800])                     # left ear
    outlined(pg, rrect(800, 450, 846, 594, 20), E[800])                     # right ear (behind depth)
    antenna(pg, (540, 330), (540, 214), live=(state != 'Idle'))
    front = rrect(296, 330, 784, 790, 64)
    body(pg, front)
    visor = rrect(350, 420, 730, 650, 56)
    doc.add(pg, AV, visor, INK)
    for bx in (340, 740): outlined(pg, circle(bx, 372, 11), E[300], DETAIL)
    for gx in (470, 540, 610): stroke(pg, polyline([(gx, 702), (gx, 748)]))
    if state == 'Idle':
        for ex in (460, 620):
            glow(pg, ex, 530, 30, 70, seed=ex)
            doc.add(pg, AV, capsule((ex, 504), (ex, 556), 50), E[50])
    elif state == 'Working':
        for ex in (460, 620):
            glow(pg, ex + 14, 508, 22, 58, seed=ex)
            doc.add(pg, AV, capsule((ex - 10, 508), (ex + 38, 508), 30), E[50])
        doc.add(pg, AV, capsule((420, 596), (660, 596), 20), E[900])
        glow(pg, 500, 596, 12, 40, seed=3)
        doc.add(pg, AV, capsule((420, 596), (560, 596), 20), E[400])
    else:
        for ex in (460, 620):
            glow(pg, ex, 530, 40, 78, seed=ex)
            doc.add(pg, AV, circle(ex, 530, 44), E[50])
            doc.add(pg, AV, circle(ex, 538, 19), E[600])
    grain(pg, front, lit_from_upper_left(296, 330, 784, 790), exclude=[visor], seed=21)

def dome(pg):
    outlined(pg, ellipse(292, 566, 34, 60), E[800])
    antenna(pg, (640, 350), (712, 224), r=30, live=False)
    front = circle(540, 566, 250)
    body(pg, front)
    visor = rrect(372, 478, 708, 644, 83)
    doc.add(pg, AV, visor, INK)
    for ex in (466, 614):
        glow(pg, ex, 560, 30, 66, seed=ex)
        doc.add(pg, AV, circle(ex, 560, 32), E[50])
    stroke(pg, [arc((540, 566), 206, math.radians(205), math.radians(250))], 14, E[300])
    stroke(pg, [arc((540, 700), 48, math.radians(30), math.radians(150))])
    grain(pg, front, lambda x, y: clamp(((x - 540) * 0.55 + (y - 566) * 0.83) / 250 - 0.05) ** 1.4 * 0.85,
          exclude=[visor], seed=22)

def capsule_bot(pg):
    for b, t in (((444, 300), (404, 192)), ((636, 300), (676, 192))):
        doc.add(pg, AV, polyline([b, t]), None, INK, OUTLINE, closed=False)
        outlined(pg, circle(*t, 24), E[400])
    front = rrect(360, 270, 720, 830, 180)
    body(pg, front)
    visor = rrect(382, 470, 698, 566, 48)
    doc.add(pg, AV, visor, INK)
    glow(pg, 540, 518, 30, 64, seed=5)
    doc.add(pg, AV, capsule((474, 518), (606, 518), 34), E[50])
    for gy in (672, 708, 744): stroke(pg, polyline([(482, gy), (598, gy)]))
    grain(pg, front, lambda x, y: clamp((x - 360) / 360) ** 2.4 * 0.8 + clamp((y - 700) / 130) * 0.25,
          exclude=[visor], seed=23)

def monitor(pg):
    outlined(pg, rrect(498, 712, 582, 792, 8), E[800])
    outlined(pg, rrect(392, 778, 690, 818, 20), E[700])
    front = rrect(246, 300, 800, 728, 40)
    body(pg, front)
    screen = rrect(288, 340, 758, 688, 26)
    doc.add(pg, AV, screen, INK)
    for sy in range(364, 676, 22): stroke(pg, polyline([(306, sy), (740, sy)]), 4, '#1E2A44')
    px, gap = 34, 6
    for ex in (420, 588):
        glow(pg, ex + 37, 477, 40, 84, seed=ex)
        for i in range(2):
            for j in range(2):
                x0, y0 = ex + i * (px + gap), 440 + j * (px + gap)
                doc.add(pg, AV, rrect(x0, y0, x0 + px, y0 + px, 5), E[300])
    doc.add(pg, AV, rrect(450, 590, 630, 606, 8), E[300])
    outlined(pg, circle(740, 710, 9), E[400], DETAIL)
    grain(pg, front, lit_from_upper_left(246, 300, 800, 728), exclude=[screen], seed=24)

def blob_bot(pg):
    antenna(pg, (540, 340), (540, 208), r=38, live=True)
    front = fillet_poly([(282, 800), (282, 340), (798, 340), (798, 800)], [90, 150, 150, 90])
    body(pg, front)
    for ex in (436, 644):
        outlined(pg, circle(ex, 540, 48), E[50], DETAIL)
        doc.add(pg, AV, circle(ex + 4, 548, 19), INK)
        doc.add(pg, AV, circle(ex - 2, 541, 6), E[50])
    stroke(pg, [arc((540, 640), 44, math.radians(25), math.radians(155))])
    for cx in (372, 708): doc.add(pg, AV, ellipse(cx, 640, 30, 16), E[400])
    grain(pg, front, lit_from_upper_left(282, 340, 798, 800),
          exclude=[circle(436, 540, 54), circle(644, 540, 54)], seed=25)

def headset(pg):
    front = fillet_poly([(290, 330), (790, 330), (742, 806), (338, 806)], [96, 96, 80, 80])
    body(pg, front)
    outlined(pg, arc_band((556, 560), 304, 30, math.radians(196), math.radians(338)), E[800])
    for x0 in (210, 820): outlined(pg, rrect(x0, 470, x0 + 70, 650, 32), E[800])
    stroke(pg, polyline([(250, 650), (282, 728), (392, 752)]), OUTLINE)
    outlined(pg, circle(404, 752, 18), E[400], DETAIL)
    visor = rrect(352, 450, 728, 604, 77)
    doc.add(pg, AV, visor, INK)
    for ex in (466, 614):
        glow(pg, ex, 527, 26, 64, seed=ex)
        doc.add(pg, AV, capsule((ex, 506), (ex, 548), 44), E[50])
    grain(pg, front, lit_from_upper_left(290, 330, 790, 806), exclude=[visor], seed=26)

def badge(pg):
    cx, cy = 872, 208
    doc.add(pg, BADGE, circle(cx, cy, 124), WHITE)
    doc.add(pg, BADGE, circle(cx, cy, 102), BLACK, INK, DETAIL)
    doc.add(pg, BADGE, capsule((cx, cy - 50), (cx, cy + 12), 30), WHITE)
    doc.add(pg, BADGE, circle(cx, cy + 50, 16), WHITE)

ROW1 = [('Block', block), ('Dome', dome), ('Capsule', capsule_bot), ('Monitor', monitor),
        ('Blob-bot', blob_bot), ('Headset', headset)]
for col, (name, fn) in enumerate(ROW1):
    pg = doc.artboard(f'Robot {col + 1:02d} - {name} - Idle', col * 1180, 0)
    doc.add(pg, BG, circle(540, 540, 500), E[100])
    fn(pg)
for col, st in enumerate(['Idle', 'Working', 'Needs approval']):
    pg = doc.artboard(f'States - Block - {st}', col * 1180, 1180)
    doc.add(pg, BG, circle(540, 540, 500), E[100])
    block(pg, st)
    if st == 'Needs approval': badge(pg)

pdf = doc.save(OUT, ('Agents electric (Option B)', [(f'electric/{k}', v) for k, v in E.items()] + [('ink', INK)]))
open(OUT + '.pdf', 'wb').write(pdf)
print('artboards', len(doc.pages), 'objects', doc.next_id)
