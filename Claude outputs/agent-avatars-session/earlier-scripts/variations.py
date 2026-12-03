"""Variations: 6 robots (C), 6 abstract marks (D), 6 blob-bots (Agent 04 family). Idle state."""
import math, sys
from vc import *

MAIN, OUT = sys.argv[1:3]
doc = Doc(load(MAIN), 'Agent avatars - variations')
BG, AV = 'Tint circles (delete layer to remove)', 'Avatars'
doc.layer(BG, 2); doc.layer(AV, 0)

# Palettes from the design-system doc's illustration/chart colours (no neon, no up-green/down-red).
# tint = background circle, light, base, dark, deep, eye
P = {
    'Blue':   dict(tint='#E2ECFF', light='#9DBDFF', base='#225FFF', dark='#0027BC', deep='#000066', eye='#F3F7FF'),
    'Violet': dict(tint='#EEE9FC', light='#C9B9F6', base='#997AEC', dark='#5B3FC4', deep='#2E1C5B', eye='#F7F4FF'),
    'Teal':   dict(tint='#E3F2F4', light='#A9D6DC', base='#68B3BE', dark='#2F7C87', deep='#123E44', eye='#F2FAFB'),
    'Sky':    dict(tint='#E6F3FF', light='#89C6FF', base='#007FF5', dark='#0050A8', deep='#002A5C', eye='#F2F9FF'),
    'Butter': dict(tint='#FFF4DA', light='#FFE2A5', base='#FFC657', dark='#D26E00', deep='#5A3000', eye='#FFFBF0'),
    'Ink':    dict(tint='#ECEFF2', light='#B8C2CA', base='#1F2428', dark='#0D0B08', deep='#000000', eye='#F5F8FA',
                   accent='#225FFF', accent_light='#9DBDFF'),
}
D2R = math.radians

def wedge(c, r, a0, a1):
    s, e = (c[0] + r * math.cos(a0), c[1] + r * math.sin(a0)), (c[0] + r * math.cos(a1), c[1] + r * math.sin(a1))
    return [line(c, s) + arc(c, r, a0, a1) + line(e, c)]

def eye_pupil(pg, x, y, c, r=46, pr=18, dx=0, dy=0, pupil=None):
    doc.add(pg, AV, circle(x, y, r), c['eye'])
    doc.add(pg, AV, circle(x + dx, y + dy, pr), pupil or c['deep'])

# ---------------- C. Robots
def r_square(pg, c):       # classic block head, screen face
    doc.add(pg, AV, rrect(262, 470, 318, 610, 22), c['dark']); doc.add(pg, AV, rrect(762, 470, 818, 610, 22), c['dark'])
    doc.add(pg, AV, rrect(526, 214, 554, 330, 14), c['dark']); doc.add(pg, AV, circle(540, 204, 38), c['light'])
    doc.add(pg, AV, rrect(296, 310, 784, 790, 120), c['base'])
    doc.add(pg, AV, rrect(350, 410, 730, 650, 76), c['deep'])
    for ex in (460, 620): doc.add(pg, AV, capsule((ex, 500), (ex, 556), 52), c['light'])

def r_round(pg, c):        # round head, offset antenna, ear pucks
    doc.add(pg, AV, circle(292, 560, 44), c['dark']); doc.add(pg, AV, circle(788, 560, 44), c['dark'])
    doc.add(pg, AV, capsule((630, 340), (700, 236), 22), c['dark']); doc.add(pg, AV, circle(708, 226, 34), c['light'])
    doc.add(pg, AV, circle(540, 560, 252), c['base'])
    doc.add(pg, AV, rrect(370, 466, 710, 640, 87), c['deep'])
    for ex in (466, 614): doc.add(pg, AV, circle(ex, 553, 32), c['eye'])

def r_capsule(pg, c):      # tall capsule, twin antennae, cyclops scanner visor, grille
    for sx, ex in ((440, 400), (640, 680)):
        doc.add(pg, AV, capsule((sx, 300), (ex, 196), 18), c['dark']); doc.add(pg, AV, circle(ex, 186, 26), c['light'])
    doc.add(pg, AV, rrect(360, 260, 720, 830, 180), c['base'])
    doc.add(pg, AV, rrect(384, 466, 696, 566, 50), c['deep'])
    doc.add(pg, AV, capsule((470, 516), (600, 516), 40), c['light'])
    for gy in (676, 716): doc.add(pg, AV, capsule((480, gy), (600, gy), 16), c['dark'])

def r_monitor(pg, c):      # desk monitor: screen face with pixel eyes
    doc.add(pg, AV, rrect(500, 700, 580, 790, 10), c['dark']); doc.add(pg, AV, rrect(400, 770, 680, 812, 21), c['dark'])
    doc.add(pg, AV, rrect(250, 290, 830, 724, 70), c['base'])
    doc.add(pg, AV, rrect(292, 332, 788, 682, 40), c.get('accent', c['deep']))
    px = 34
    for ex in (420, 592):
        for i in range(2):
            for j in range(2):
                doc.add(pg, AV, rrect(ex + i * (px + 6), 440 + j * (px + 6), ex + i * (px + 6) + px, 440 + j * (px + 6) + px, 6),
                        c.get('accent_light', c['eye']))
    doc.add(pg, AV, rrect(440, 590, 640, 606, 8), c.get('accent_light', c['eye']))

def r_chamfer(pg, c):      # chamfered (octagon) plate head with corner bolts
    doc.add(pg, AV, rrect(530, 214, 550, 300, 10), c['dark']); doc.add(pg, AV, circle(540, 204, 30), c['dark'])
    pts = [(370, 290), (710, 290), (800, 380), (800, 720), (710, 810), (370, 810), (280, 720), (280, 380)]
    doc.add(pg, AV, fillet_poly(pts, [28] * 8), c['base'])
    for bx, by in ((360, 360), (720, 360), (360, 740), (720, 740)): doc.add(pg, AV, circle(bx, by, 14), c['dark'])
    doc.add(pg, AV, rrect(350, 430, 730, 650, 44), c['deep'])
    for ex in (460, 620): doc.add(pg, AV, rrect(ex - 38, 502, ex + 38, 578, 22), c['light'])

def r_helmet(pg, c):       # flared helmet with headphones
    doc.add(pg, AV, arc_band((540, 560), 300, 40, D2R(196), D2R(344)), c['dark'])
    doc.add(pg, AV, rrect(212, 470, 282, 650, 32), c['dark']); doc.add(pg, AV, rrect(798, 470, 868, 650, 32), c['dark'])
    doc.add(pg, AV, fillet_poly([(290, 330), (790, 330), (742, 806), (338, 806)], [96, 96, 80, 80]), c['base'])
    doc.add(pg, AV, rrect(352, 450, 728, 604, 77), c['deep'])
    for ex in (466, 614): doc.add(pg, AV, capsule((ex, 506), (ex, 548), 46), c['eye'])

# ---------------- D. Abstract marks
def a_semis(pg, c):        # two offset half-discs
    doc.add(pg, AV, wedge((516, 520), 230, D2R(180), D2R(360)), c['base'])
    doc.add(pg, AV, wedge((566, 560), 230, D2R(0), D2R(180)), c['light'])
    doc.add(pg, AV, circle(400, 668, 48), c['deep'])

def a_rings(pg, c):        # thick ring, offset core, satellite
    doc.add(pg, AV, ring(circle(520, 566, 252), reverse(circle(520, 566, 166))), c['base'])
    doc.add(pg, AV, circle(612, 476, 96), c['deep'])
    doc.add(pg, AV, circle(352, 760, 34), c['light'])

def a_bars(pg, c):         # three rising pills and a point
    for x, top, col in ((376, 620, 'light'), (540, 486, 'base'), (704, 352, 'dark')):
        doc.add(pg, AV, capsule((x, top), (x, 760), 124), c[col])
    doc.add(pg, AV, circle(704, 210, 46), c['deep'])

def a_tiles(pg, c):        # 2x2 Bauhaus tiles (butter + blue)
    blue = P['Blue']
    doc.add(pg, AV, wedge((530, 550), 220, D2R(180), D2R(270)), c['base'])
    doc.add(pg, AV, wedge((550, 550), 220, D2R(270), D2R(360)), blue['base'])
    doc.add(pg, AV, rrect(310, 570, 530, 790, 0), blue['deep'])
    doc.add(pg, AV, circle(420, 680, 72), c['light'])
    doc.add(pg, AV, wedge((550, 570), 220, D2R(0), D2R(90)), c['dark'])

def a_pill(pg, c):         # tilted pill with a resting ball
    doc.add(pg, AV, capsule((420, 690), (660, 410), 220), c['base'])
    doc.add(pg, AV, circle(704, 690, 116), c['light'])
    doc.add(pg, AV, circle(704, 690, 40), c['deep'])

def a_orbit(pg, c):        # core with two orbit arcs
    doc.add(pg, AV, circle(540, 560, 150), c['base'])
    doc.add(pg, AV, arc_band((540, 560), 248, 24, D2R(196), D2R(330)), c['accent'])
    doc.add(pg, AV, arc_band((540, 560), 322, 24, D2R(20), D2R(140)), c['light'])
    doc.add(pg, AV, circle(540 + 322 * math.cos(D2R(140)), 560 + 322 * math.sin(D2R(140)), 36), c['accent'])

# ---------------- F. Blob-bots (Agent 04 family: soft block body, antenna, round eyes with pupils)
def b_original(pg, c):     # Agent 04 as drawn, now with your rounded-bottom corners
    doc.add(pg, AV, rrect(526, 196, 554, 340, 14), c['dark']); doc.add(pg, AV, circle(540, 190, 42), c['base'])
    doc.add(pg, AV, fillet_poly([(282, 790), (282, 340), (798, 340), (798, 790)], [90, 150, 150, 90]), c['base'])
    for ex in (436, 644): eye_pupil(pg, ex, 540, c, pupil=c['dark'])

def b_twin(pg, c):         # wide body, two splayed antennae, eyes looking up
    for sx, ex in ((400, 350), (680, 730)):
        doc.add(pg, AV, capsule((sx, 380), (ex, 250), 22), c['dark']); doc.add(pg, AV, circle(ex, 238, 34), c['light'])
    doc.add(pg, AV, fillet_poly([(262, 800), (262, 360), (818, 360), (818, 800)], [90, 170, 170, 90]), c['base'])
    for ex in (440, 640): eye_pupil(pg, ex, 560, c, dy=-12)

def b_dome(pg, c):         # dome body, bent antenna, oval eyes
    doc.add(pg, AV, capsule((630, 320), (690, 226), 22), c['dark'])
    doc.add(pg, AV, capsule((690, 226), (760, 196), 22), c['dark']); doc.add(pg, AV, circle(772, 192, 30), c['light'])
    doc.add(pg, AV, fillet_poly([(300, 810), (300, 290), (780, 290), (780, 810)], [90, 240, 240, 90]), c['base'])
    for ex in (452, 628):
        doc.add(pg, AV, ellipse(ex, 540, 42, 54), c['eye']); doc.add(pg, AV, circle(ex + 6, 552, 20), c['deep'])

def b_visor(pg, c):        # block body with a full-width visor band
    doc.add(pg, AV, rrect(528, 210, 552, 340, 12), c['dark']); doc.add(pg, AV, circle(540, 204, 38), c['light'])
    doc.add(pg, AV, fillet_poly([(290, 800), (290, 330), (790, 330), (790, 800)], [90, 150, 150, 90]), c['base'])
    doc.add(pg, AV, rrect(290, 452, 790, 604, 0), c['deep'])
    for ex in (452, 628): eye_pupil(pg, ex, 528, c, r=40, pr=16, pupil=c['base'])

def b_tall(pg, c):         # tall body, ear knobs, rosy cheeks
    doc.add(pg, AV, rrect(312, 480, 360, 590, 18), c['dark']); doc.add(pg, AV, rrect(720, 480, 768, 590, 18), c['dark'])
    doc.add(pg, AV, rrect(528, 190, 552, 300, 12), c['dark']); doc.add(pg, AV, circle(540, 180, 34), c['light'])
    doc.add(pg, AV, fillet_poly([(346, 820), (346, 280), (734, 280), (734, 820)], [90, 190, 190, 90]), c['base'])
    for ex in (462, 618): eye_pupil(pg, ex, 520, c, r=42, pr=17)
    for ex in (420, 660): doc.add(pg, AV, ellipse(ex, 616, 28, 18), c['light'])

def b_headset(pg, c):      # squat ink body with a blue headset (no antenna)
    doc.add(pg, AV, arc_band((540, 560), 300, 32, D2R(200), D2R(340)), c['accent'])
    doc.add(pg, AV, fillet_poly([(270, 800), (270, 400), (810, 400), (810, 800)], [90, 140, 140, 90]), c['base'])
    doc.add(pg, AV, rrect(226, 500, 290, 650, 30), c['accent']); doc.add(pg, AV, rrect(790, 500, 854, 650, 30), c['accent'])
    for ex in (444, 636): eye_pupil(pg, ex, 590, c, r=44, pr=18, pupil=c['accent'])

ROWS = [
    ('C Robot', [('Square', 'Violet', r_square), ('Round', 'Teal', r_round), ('Capsule', 'Sky', r_capsule),
                 ('Monitor', 'Ink', r_monitor), ('Chamfer', 'Butter', r_chamfer), ('Helmet', 'Blue', r_helmet)]),
    ('D Abstract', [('Half-discs', 'Violet', a_semis), ('Rings', 'Teal', a_rings), ('Bars', 'Sky', a_bars),
                    ('Tiles', 'Butter', a_tiles), ('Pill', 'Blue', a_pill), ('Orbit', 'Ink', a_orbit)]),
    ('F Blob-bot', [('Original', 'Butter', b_original), ('Twin antenna', 'Violet', b_twin), ('Dome', 'Teal', b_dome),
                    ('Visor', 'Sky', b_visor), ('Tall', 'Blue', b_tall), ('Headset', 'Ink', b_headset)]),
]
for row, (fam, items) in enumerate(ROWS):
    for col, (shape, pal, fn) in enumerate(items):
        pg = doc.artboard(f'{fam} {col + 1:02d} - {shape} - {pal}', col * 1180, row * 1180)
        doc.add(pg, BG, circle(540, 540, 500), P[pal]['tint'])
        fn(pg, P[pal])

swatches = [(f'{n} {k}', v) for n, p in P.items() for k, v in p.items()]
pdf = doc.save(OUT, ('Agents variation palettes', swatches))
open(OUT + '.pdf', 'wb').write(pdf)
print('artboards', len(doc.pages), 'objects', doc.next_id)
