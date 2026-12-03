"""Tiny VectorCraft writer: segment-based shapes -> native JSON nodes + PDF preview pages."""
import copy, json, math, time

# ---------------- geometry: a shape is a list of subpaths; a subpath is a list of cubic segments
def _pt(c, r, a): return (c[0] + r * math.cos(a), c[1] + r * math.sin(a))

def arc(c, r, a0, a1):
    n = max(1, math.ceil(abs(a1 - a0) / (math.pi / 2) - 1e-9))
    segs, step = [], (a1 - a0) / n
    for i in range(n):
        s, e = a0 + i * step, a0 + (i + 1) * step
        k = 4 / 3 * math.tan((e - s) / 4) * r
        p0, p1 = _pt(c, r, s), _pt(c, r, e)
        segs.append((p0, (p0[0] - k * math.sin(s), p0[1] + k * math.cos(s)),
                     (p1[0] + k * math.sin(e), p1[1] - k * math.cos(e)), p1))
    return segs

def line(p0, p1): return [(p0, p0, p1, p1)]

def circle(cx, cy, r): return [arc((cx, cy), r, -math.pi, math.pi)]

def ellipse(cx, cy, rx, ry):
    sub = arc((0, 0), 1, -math.pi, math.pi)
    f = lambda p: (cx + p[0] * rx, cy + p[1] * ry)
    return [[tuple(f(p) for p in s) for s in sub]]

def fillet_poly(pts, radii):
    n, out, corners = len(pts), [], []
    for i in range(n):
        p, r = pts[i], radii[i]
        a, b = pts[i - 1], pts[(i + 1) % n]
        v1 = (a[0] - p[0], a[1] - p[1]); l1 = math.hypot(*v1); v1 = (v1[0] / l1, v1[1] / l1)
        v2 = (b[0] - p[0], b[1] - p[1]); l2 = math.hypot(*v2); v2 = (v2[0] / l2, v2[1] / l2)
        if r <= 0:
            corners.append((p, p, None)); continue
        ang = math.acos(max(-1, min(1, v1[0] * v2[0] + v1[1] * v2[1])))
        t = min(r / math.tan(ang / 2), l1 / 2, l2 / 2)
        rr = t * math.tan(ang / 2)
        h = 4 / 3 * math.tan((math.pi - ang) / 4) * rr
        s = (p[0] + v1[0] * t, p[1] + v1[1] * t); e = (p[0] + v2[0] * t, p[1] + v2[1] * t)
        corners.append((s, e, ((s[0] - v1[0] * h, s[1] - v1[1] * h), (e[0] - v2[0] * h, e[1] - v2[1] * h))))
    for i in range(n):
        s, e, hd = corners[i]
        if hd: out.append((s, hd[0], hd[1], e))
        ns = corners[(i + 1) % n][0]
        if math.dist(e, ns) > 1e-6: out += line(e, ns)
    return [out]

def rrect(x0, y0, x1, y1, r): return fillet_poly([(x0, y0), (x1, y0), (x1, y1), (x0, y1)], [r] * 4)

def capsule(p0, p1, w):
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); h = w / 2
    return [arc(p1, h, a - math.pi / 2, a + math.pi / 2) + line(_pt(p1, h, a + math.pi / 2), _pt(p0, h, a + math.pi / 2))
            + arc(p0, h, a + math.pi / 2, a + 3 * math.pi / 2) + line(_pt(p0, h, a - math.pi / 2), _pt(p1, h, a - math.pi / 2))]

def arc_band(c, R, w, a0, a1):
    """A stroked arc with round caps, as a filled outline."""
    h = w / 2
    return [arc(c, R + h, a0, a1) + arc(_pt(c, R, a1), h, a1, a1 + math.pi)
            + arc(c, R - h, a1, a0) + arc(_pt(c, R, a0), h, a0 + math.pi, a0 + 2 * math.pi)]

def reverse(shape): return [[(s[3], s[2], s[1], s[0]) for s in reversed(sub)] for sub in shape]

def ring(outer, inner): return outer + reverse(inner)   # hole works under nonzero and even-odd

def translate(shape, dx, dy):
    return [[tuple((p[0] + dx, p[1] + dy) for p in s) for s in sub] for sub in shape]

def from_anchors(anchors):
    """Anchors in VectorCraft form -> segments (used to reuse the user's own drawn shapes)."""
    segs = []
    for i, a in enumerate(anchors):
        b = anchors[(i + 1) % len(anchors)]
        segs.append((tuple(a['p']), tuple(a.get('out', a['p'])), tuple(b.get('in', b['p'])), tuple(b['p'])))
    return [segs]

def bez(s, t):
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = s; u = 1 - t
    return (u**3*x0 + 3*u*u*t*x1 + 3*u*t*t*x2 + t**3*x3, u**3*y0 + 3*u*u*t*y1 + 3*u*t*t*y2 + t**3*y3)

def flatten(shape, n=12):
    return [[bez(s, k / n) for s in sub for k in range(n)] for sub in shape]

def inside(polys, x, y):
    c = False
    for poly in polys:
        for i in range(len(poly)):
            (x1, y1), (x2, y2) = poly[i - 1], poly[i]
            if (y1 > y) != (y2 > y) and x < x1 + (y - y1) * (x2 - x1) / (y2 - y1): c = not c
    return c

def hull(points):
    pts = sorted(set((round(x, 3), round(y, 3)) for x, y in points))
    def cross(o, a, b): return (a[0]-o[0])*(b[1]-o[1]) - (a[1]-o[1])*(b[0]-o[0])
    lo, up = [], []
    for p in pts:
        while len(lo) >= 2 and cross(lo[-2], lo[-1], p) <= 0: lo.pop()
        lo.append(p)
    for p in reversed(pts):
        while len(up) >= 2 and cross(up[-2], up[-1], p) <= 0: up.pop()
        up.append(p)
    return lo[:-1] + up[:-1]

def polygon(pts): return [[(pts[i - 1], pts[i - 1], pts[i], pts[i]) for i in range(1, len(pts))] + [(pts[-1], pts[-1], pts[0], pts[0])]]

def polyline(pts): return [[(pts[i], pts[i], pts[i + 1], pts[i + 1]) for i in range(len(pts) - 1)]]

# ---------------- output
def hexrgb(h):
    h = h.lstrip('#'); return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def _close(a, b): return abs(a[0] - b[0]) < 1e-6 and abs(a[1] - b[1]) < 1e-6

def to_subpaths(shape, ox, oy, closed=True):
    ox, oy = ox, oy
    subs = []
    for sub in shape:
        anchors = []
        for i, s in enumerate(sub):
            a = {'p': [s[0][0] + ox, s[0][1] + oy]}
            if closed or i > 0:
                prev = sub[i - 1]
                if not _close(prev[2], s[0]): a['in'] = [prev[2][0] + ox, prev[2][1] + oy]
            if not _close(s[1], s[0]): a['out'] = [s[1][0] + ox, s[1][1] + oy]
            anchors.append(a)
        if not closed:
            last = sub[-1]
            a = {'p': [last[3][0] + ox, last[3][1] + oy]}
            if not _close(last[2], last[3]): a['in'] = [last[2][0] + ox, last[2][1] + oy]
            anchors.append(a)
        for a in anchors:
            for k in ('p', 'in', 'out'):
                if k in a: a[k] = [round(a[k][0], 3), round(a[k][1], 3)]
        subs.append({'anchors': anchors, 'closed': closed})
    return subs

def f(v): return f'{v:.4f}'.rstrip('0').rstrip('.')

def pdf_ops(shape, hx, stroke=None, width=0, closed=True):
    ops = []
    if hx: r, g, b = hexrgb(hx); ops.append(f'{f(r)} {f(g)} {f(b)} rg')
    if stroke: r, g, b = hexrgb(stroke); ops.append(f'{f(r)} {f(g)} {f(b)} RG {f(width)} w 1 J 1 j')
    for sub in shape:
        ops.append(f'{f(sub[0][0][0])} {f(sub[0][0][1])} m')
        for s in sub:
            if _close(s[0], s[1]) and _close(s[2], s[3]): ops.append(f'{f(s[3][0])} {f(s[3][1])} l')
            else: ops.append(' '.join(f(v) for p in s[1:] for v in p) + ' c')
        if closed: ops.append('h')
    ops.append(('B' if stroke else 'f') if hx else 'S')
    return ' '.join(ops)

def svg_el(shape, hx, stroke=None, width=0, closed=True):
    d = []
    for sub in shape:
        d.append(f'M{f(sub[0][0][0])} {f(sub[0][0][1])}')
        for s in sub:
            if _close(s[0], s[1]) and _close(s[2], s[3]): d.append(f'L{f(s[3][0])} {f(s[3][1])}')
            else: d.append('C' + ' '.join(f(v) for p in s[1:] for v in p))
        if closed: d.append('Z')
    attrs = [f'd="{"".join(d)}"', f'fill="{hx}"' if hx else 'fill="none"']
    if stroke:
        attrs += [f'stroke="{stroke}"', f'stroke-width="{f(width)}"', 'stroke-linecap="round"', 'stroke-linejoin="round"']
    return '<path ' + ' '.join(attrs) + '/>'

class Doc:
    def __init__(self, template_doc, title):
        self.d = copy.deepcopy(template_doc)
        D = self.d['document']
        D.update(title=title, artboards=[], layers=[], guides=[])
        now = int(time.time())
        D['metadata'].update(created=now, modified=now)
        self.next_id = 1
        self.layers = {}
        self.pages = []     # (artboard rect, [ops])
        self.svg = {}

    def nid(self):
        self.next_id += 1; return self.next_id - 1

    def artboard(self, name, x0, y0, w=1080, h=1080):
        ab = {'id': len(self.d['document']['artboards']) + 1, 'name': name,
              'rect': {'x0': x0, 'y0': y0, 'x1': x0 + w, 'y1': y0 + h},
              'show_center_mark': False, 'show_cross_hairs': False}
        self.d['document']['artboards'].append(ab)
        self.pages.append(((x0, y0), {}))
        return len(self.pages) - 1

    def layer(self, name, preset):
        if name not in self.layers:
            L = {'id': self.nid(), 'name': name, 'kind': {'type': 'layer', 'color': {'Preset': preset},
                 'template': False, 'printable': True, 'children': []}}
            self.layers[name] = L; self.d['document']['layers'].append(L)
        return self.layers[name]

    def add(self, page, layer, shape, hx, stroke=None, width=0.0, closed=True):
        (ox, oy), ops = self.pages[page]
        def paint(h):
            if not h: return {'type': 'none'}
            r, g, b = hexrgb(h); return {'type': 'solid', 'color': {'model': 'rgb', 'r': r, 'g': g, 'b': b}}
        self.layers[layer]['kind']['children'].append({
            'id': self.nid(),
            'appearance': {'items': [
                {'kind': 'fill', 'paint': paint(hx)},
                {'kind': 'stroke', 'paint': paint(stroke), 'width': float(width if stroke else 0.0)}]},
            'kind': {'type': 'path', 'path': {'subpaths': to_subpaths(shape, ox, oy, closed)}}})
        ops.setdefault(layer, []).append(pdf_ops(shape, hx, stroke, width, closed))
        self.svg.setdefault(page, {}).setdefault(layer, []).append(svg_el(shape, hx, stroke, width, closed))

    def save(self, path, swatch_group=None):
        D = self.d['document']
        if swatch_group:
            D['swatch_groups'] = [g for g in D['swatch_groups'] if g['name'] != swatch_group[0]] + [{
                'name': swatch_group[0], 'swatches': [
                    {'name': n, 'paint': {'type': 'solid', 'color': dict(zip(('model', 'r', 'g', 'b'), ('rgb', *hexrgb(h))))},
                     'global': False, 'spot': False} for n, h in swatch_group[1]]}]
        D['next_id'] = self.next_id
        order = [L['name'] for L in D['layers'] if L['kind']['printable'] or getattr(self, 'show_nonprinting', False)]
        # PDF: one page per artboard, layers painted bottom to top
        objs = {}
        n = len(self.pages)
        kids = []
        for i, (_, ops) in enumerate(self.pages):
            body = ('q 1 0 0 -1 0 1080 cm\n' + '\n'.join(o for L in order for o in ops.get(L, [])) + '\nQ').encode()
            pid, cid = 10 + 2 * i, 11 + 2 * i
            objs[cid] = b'<</Length %d>>\nstream\n' % len(body) + body + b'\nendstream'
            objs[pid] = (b'<</Type/Page/Resources 3 0 R/MediaBox[0 0 1080 1080]/TrimBox[0 0 1080 1080]'
                         b'/Parent 2 0 R/Contents %d 0 R>>' % cid)
            kids.append(b'%d 0 R' % pid)
        objs[1] = b'<</Type/Catalog/Pages 2 0 R>>'
        objs[2] = b'<</Type/Pages/Count %d/Kids[%s]>>' % (n, b' '.join(kids))
        objs[3] = b'<</ProcSet[/PDF]>>'
        out = bytearray(b'%PDF-1.7\n%\x80\x80\x80\x80\n')
        offs = {}
        for oid in sorted(objs):
            offs[oid] = len(out); out += b'%d 0 obj\n' % oid + objs[oid] + b'\nendobj\n'
        mx = max(objs); xref = len(out)
        out += b'xref\n0 %d\n0000000000 65535 f \n' % (mx + 1)
        for i in range(1, mx + 1):
            out += (b'%010d 00000 n \n' % offs[i]) if i in offs else b'0000000000 65535 f \n'
        out += b'trailer\n<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF' % (mx + 1, xref)
        pdf = bytes(out)
        self.d['pdf']['blob'] = [0, len(pdf)]
        js = json.dumps(self.d, indent=2, ensure_ascii=False).encode('utf-8')
        open(path, 'wb').write(js + b'\n\x00VCBLOBS\x00' + pdf)
        return pdf

def export_svg(doc, page, path, title, slug=lambda n: n):
    import re as _re
    order = [L['name'] for L in doc.d['document']['layers'] if L['kind']['printable']]
    groups = []
    for L in order:
        els = doc.svg.get(page, {}).get(L)
        if els:
            gid = _re.sub(r'[^a-z0-9]+', '-', L.lower().split('(')[0]).strip('-')
            groups.append(f'  <g id="{gid}">\n    ' + '\n    '.join(els) + '\n  </g>')
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">\n'
           f'  <title>{title}</title>\n' + '\n'.join(groups) + '\n</svg>\n')
    open(path, 'w').write(svg)

def load(path):
    b = open(path, 'rb').read(); m = b.find(b'VCBLOBS\x00')
    return json.loads(b[:m].rstrip(b'\x00\n').decode('utf-8'))
