"""Convert an uncompressed .drawio file (first page) into a standalone SVG.
Covers the shapes used in this project: rectangles, ellipses, rhombus, text,
associative entities, draw.io tables, and edges with crow's foot / block ends."""
import sys, re, html, math
import xml.etree.ElementTree as ET
from xml.sax.saxutils import escape


def parse_style(s):
    d = {}
    for kv in (s or '').split(';'):
        if not kv:
            continue
        if '=' in kv:
            k, v = kv.split('=', 1)
            d[k] = v
        else:
            d['_' + kv] = '1'
    return d


def color(v, default):
    if v is None:
        return default
    m = re.match(r'light-dark\(([^,]+),', v)
    if m:
        v = m.group(1).strip()
    if v in ('none', ''):
        return 'none'
    if v == 'default':
        return default
    return v


def text_lines(value):
    """Return list of lines and whether html underline was used."""
    v = html.unescape(value or '')
    under = bool(re.search(r'<u>|text-decoration:\s*underline', v))
    bold = bool(re.search(r'<b>|<strong>|font-weight:\s*bold', v))
    v = re.sub(r'<br\s*/?>|</div>|</p>', '\n', v)
    v = re.sub(r'<[^>]+>', '', v)
    v = html.unescape(v)
    lines = [l.strip() for l in v.split('\n')]
    while lines and not lines[-1]:
        lines.pop()
    while lines and not lines[0]:
        lines.pop(0)
    return lines, under, bold


class Doc:
    def __init__(self, path):
        root = ET.parse(path).getroot()
        diag = root.find('diagram')
        self.model = diag.find('mxGraphModel')
        if self.model is None:
            raise SystemExit('compressed diagram not supported: ' + path)
        self.cells = {}
        self.order = []
        for c in self.model.iter('mxCell'):
            self.cells[c.get('id')] = c
            self.order.append(c)
        self.out = []
        self.minx = self.miny = 1e9
        self.maxx = self.maxy = -1e9

    # ---------- geometry ----------
    def absbox(self, cid):
        c = self.cells.get(cid)
        if c is None:
            return None
        g = c.find('mxGeometry')
        if g is None:
            return (0, 0, 0, 0)
        x = float(g.get('x', 0)); y = float(g.get('y', 0))
        w = float(g.get('width', 0)); h = float(g.get('height', 0))
        p = c.get('parent')
        if p and p in self.cells and self.cells[p].get('vertex') == '1':
            px, py, _, _ = self.absbox(p)
            x += px; y += py
        return (x, y, w, h)

    def grow(self, x, y):
        self.minx = min(self.minx, x); self.miny = min(self.miny, y)
        self.maxx = max(self.maxx, x); self.maxy = max(self.maxy, y)

    # ---------- text ----------
    def draw_text(self, lines, box, st, under=False, bold=False, default_align='center'):
        if not lines:
            return
        x, y, w, h = box
        fs = float(st.get('fontSize', 12))
        fstyle = int(st.get('fontStyle', 0) or 0)
        b = bold or (fstyle & 1)
        it = fstyle & 2
        un = under or (fstyle & 4)
        fc = color(st.get('fontColor'), '#000000')
        align = st.get('align', default_align)
        valign = st.get('verticalAlign', 'middle')
        sp = float(st.get('spacingLeft', 0) or 0)
        # wrap long lines
        cw = fs * (0.6 if b else 0.55)
        maxw = max(w - 6, cw * 4)
        wrapped = []
        for l in lines:
            if st.get('whiteSpace') == 'wrap' and len(l) * cw > maxw and ' ' in l:
                cur = ''
                for word in l.split(' '):
                    t = (cur + ' ' + word).strip()
                    if len(t) * cw > maxw and cur:
                        wrapped.append(cur); cur = word
                    else:
                        cur = t
                wrapped.append(cur)
            else:
                wrapped.append(l)
        lh = fs * 1.2
        total = lh * len(wrapped)
        if valign == 'top':
            y0 = y + 2 + fs
        elif valign == 'bottom':
            y0 = y + h - total + fs - 2
        else:
            y0 = y + h / 2 - total / 2 + fs * 0.95
        if align == 'left':
            tx, anchor = x + 4 + sp, 'start'
        elif align == 'right':
            tx, anchor = x + w - 4, 'end'
        else:
            tx, anchor = x + w / 2, 'middle'
        attrs = f'font-family="Helvetica,Arial,sans-serif" font-size="{fs:g}" fill="{fc}" text-anchor="{anchor}"'
        if b:
            attrs += ' font-weight="bold"'
        if it:
            attrs += ' font-style="italic"'
        if un:
            attrs += ' text-decoration="underline"'
        for i, l in enumerate(wrapped):
            ly = y0 + i * lh
            self.out.append(f'<text x="{tx:.1f}" y="{ly:.1f}" {attrs}>{escape(l)}</text>')
            half = len(l) * cw / 2
            self.grow(tx - (half if anchor == 'middle' else 0), ly - fs)
            self.grow(tx + (half if anchor == 'middle' else len(l) * cw), ly + 4)

    # ---------- vertices ----------
    def draw_vertex(self, c):
        st = parse_style(c.get('style'))
        x, y, w, h = self.absbox(c.get('id'))
        lines, under, bold = text_lines(c.get('value'))
        is_text = '_text' in st or st.get('shape') == 'text'
        shape = st.get('shape') or ('ellipse' if '_ellipse' in st else 'rhombus' if '_rhombus' in st else
                                    'text' if is_text else 'rect')
        if shape == 'partialRectangle' and st.get('_text'):
            shape = 'text'
        fill = color(st.get('fillColor'), 'none' if shape in ('text', 'tableRow', 'partialRectangle') else '#ffffff')
        stroke = color(st.get('strokeColor'), 'none' if shape in ('text', 'tableRow') else '#000000')
        sw = float(st.get('strokeWidth', 1))
        dash = ' stroke-dasharray="6 4"' if st.get('dashed') == '1' else ''
        common = f'fill="{fill}" stroke="{stroke}" stroke-width="{sw:g}"{dash}'
        if w and h:
            self.grow(x, y); self.grow(x + w, y + h)
        if shape == 'ellipse':
            self.out.append(f'<ellipse cx="{x + w / 2:.1f}" cy="{y + h / 2:.1f}" rx="{w / 2:.1f}" ry="{h / 2:.1f}" {common}/>')
        elif shape == 'rhombus':
            pts = f'{x + w / 2},{y} {x + w},{y + h / 2} {x + w / 2},{y + h} {x},{y + h / 2}'
            self.out.append(f'<polygon points="{pts}" {common}/>')
        elif shape == 'associativeEntity':
            self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {common}/>')
            pts = f'{x + w / 2},{y} {x + w},{y + h / 2} {x + w / 2},{y + h} {x},{y + h / 2}'
            self.out.append(f'<polygon points="{pts}" fill="none" stroke="{stroke}" stroke-width="{sw:g}"/>')
        elif shape == 'table':
            head = float(st.get('startSize', 26))
            sfill = color(st.get('swimlaneFillColor'), fill if fill != 'none' else 'none')
            self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{sfill}" stroke="none"/>')
            self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{head}" fill="{fill}" stroke="none"/>')
            self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{stroke}" stroke-width="{sw:g}"{dash}/>')
            if st.get('swimlaneHead', '1') != '0':
                self.out.append(f'<line x1="{x}" y1="{y + head}" x2="{x + w}" y2="{y + head}" stroke="{stroke}" stroke-width="{sw:g}"/>')
            self.draw_text(lines, (x, y, w, head), st, under, bold)
            return
        elif shape == 'tableRow':
            if fill != 'none' or stroke != 'none':
                self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" {common}/>')
        elif shape == 'partialRectangle':
            if fill != 'none':
                self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="none"/>')
            if stroke != 'none':
                sides = {'top': (x, y, x + w, y), 'bottom': (x, y + h, x + w, y + h),
                         'left': (x, y, x, y + h), 'right': (x + w, y, x + w, y + h)}
                for k, (a, b2, cc, d) in sides.items():
                    if st.get(k, '1') != '0':
                        self.out.append(f'<line x1="{a}" y1="{b2}" x2="{cc}" y2="{d}" stroke="{stroke}" stroke-width="{sw:g}"/>')
        elif shape == 'text':
            pass
        else:
            rx = ' rx="8"' if st.get('rounded') == '1' else ''
            self.out.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}"{rx} {common}/>')
        self.draw_text(lines, (x, y, w, h), st, under, bold,
                       default_align='left' if shape == 'partialRectangle' and st.get('align') is None and False else 'center')

    # ---------- edges ----------
    def shape_of(self, cid):
        st = parse_style(self.cells[cid].get('style'))
        if '_ellipse' in st or st.get('shape') == 'ellipse':
            return 'ellipse'
        if '_rhombus' in st or st.get('shape') == 'rhombus':
            return 'rhombus'
        return 'rect'

    def clip(self, cid, toward):
        x, y, w, h = self.absbox(cid)
        cx, cy = x + w / 2, y + h / 2
        dx, dy = toward[0] - cx, toward[1] - cy
        if abs(dx) < 1e-6 and abs(dy) < 1e-6:
            return (cx, cy)
        sh = self.shape_of(cid)
        if sh == 'ellipse':
            t = 1 / math.sqrt((dx / (w / 2)) ** 2 + (dy / (h / 2)) ** 2)
        elif sh == 'rhombus':
            t = 1 / (abs(dx) / (w / 2) + abs(dy) / (h / 2))
        else:
            tx = (w / 2) / abs(dx) if dx else 1e9
            ty = (h / 2) / abs(dy) if dy else 1e9
            t = min(tx, ty)
        return (cx + dx * t, cy + dy * t)

    def port(self, cid, st, which, toward, ortho):
        """Point where the edge leaves/enters the shape."""
        x, y, w, h = self.absbox(cid)
        kx, ky = st.get(which + 'X'), st.get(which + 'Y')
        if kx is not None and ky is not None:
            px = x + w * float(kx) + float(st.get(which + 'Dx', 0) or 0)
            py = y + h * float(ky) + float(st.get(which + 'Dy', 0) or 0)
            side = 'v' if float(ky) in (0.0, 1.0) and float(kx) not in (0.0, 1.0) else 'h'
            return (px, py), side
        if ortho and toward is not None:
            tx, ty = toward
            if x <= tx <= x + w:
                return (tx, y if ty < y else y + h), 'v'
            if y <= ty <= y + h:
                return (x if tx < x else x + w, ty), 'h'
        if toward is None:
            return (x + w / 2, y + h / 2), 'h'
        return self.clip(cid, toward), None

    def draw_edge(self, c):
        st = parse_style(c.get('style'))
        g = c.find('mxGeometry')
        pts = []
        sp = tp = None
        offset = (0, 0)
        if g is not None:
            arr = g.find('Array')
            if arr is not None:
                pts = [(float(p.get('x', 0)), float(p.get('y', 0))) for p in arr.findall('mxPoint')]
            for p in g.findall('mxPoint'):
                if p.get('as') == 'sourcePoint':
                    sp = (float(p.get('x', 0)), float(p.get('y', 0)))
                elif p.get('as') == 'targetPoint':
                    tp = (float(p.get('x', 0)), float(p.get('y', 0)))
                elif p.get('as') == 'offset':
                    offset = (float(p.get('x', 0)), float(p.get('y', 0)))
        src, tgt = c.get('source'), c.get('target')
        src = src if src in self.cells else None
        tgt = tgt if tgt in self.cells else None
        ortho = st.get('edgeStyle') == 'orthogonalEdgeStyle'

        def center(cid):
            x, y, w, h = self.absbox(cid)
            return (x + w / 2, y + h / 2)

        # first guess of the far ends to aim the ports
        s_aim = pts[0] if pts else (center(tgt) if tgt else tp)
        t_aim = pts[-1] if pts else (center(src) if src else sp)
        if src:
            s, sside = self.port(src, st, 'exit', s_aim, ortho)
        else:
            s, sside = sp, None
        if tgt:
            t, tside = self.port(tgt, st, 'entry', t_aim if pts or not src else s, ortho)
        else:
            t, tside = tp, None
        if s is None or t is None:
            return
        route = [s] + pts + [t]
        if ortho:
            # straight line when two boxes overlap on one axis and no waypoints
            if not pts and src and tgt and 'exitX' not in st and 'entryX' not in st:
                ax, ay, aw, ah = self.absbox(src); bx, by, bw, bh = self.absbox(tgt)
                lo, hi = max(ax, bx), min(ax + aw, bx + bw)
                if hi - lo > 4:
                    mx = (lo + hi) / 2
                    route = [(mx, ay + ah if by > ay else ay), (mx, by if by > ay else by + bh)]
                else:
                    lo, hi = max(ay, by), min(ay + ah, by + bh)
                    if hi - lo > 4:
                        my = (lo + hi) / 2
                        route = [(ax + aw if bx > ax else ax, my), (bx if bx > ax else bx + bw, my)]
                    else:
                        s = (ax + aw if bx > ax else ax, ay + ah / 2)
                        t = (bx + bw / 2, by if by > ay else by + bh)
                        route = [s, (t[0], s[1]), t]
            else:
                fixed = [route[0]]
                vertical = (sside == 'v')
                for p in route[1:]:
                    q = fixed[-1]
                    if abs(p[0] - q[0]) > 0.5 and abs(p[1] - q[1]) > 0.5:
                        corner = (q[0], p[1]) if vertical else (p[0], q[1])
                        fixed.append(corner)
                        vertical = not vertical
                    else:
                        vertical = abs(p[0] - q[0]) <= 0.5
                    fixed.append(p)
                # make last segment respect entry side
                route = fixed
        else:
            # straight style: re-clip ends toward neighbouring points
            if src and 'exitX' not in st:
                route[0] = self.clip(src, route[1])
            if tgt and 'entryX' not in st:
                route[-1] = self.clip(tgt, route[-2])
        stroke = color(st.get('strokeColor'), '#000000')
        sw = float(st.get('strokeWidth', 1))
        dash = ' stroke-dasharray="6 4"' if st.get('dashed') == '1' else ''
        d = ' '.join(f'{x:.1f},{y:.1f}' for x, y in route)
        self.out.append(f'<polyline points="{d}" fill="none" stroke="{stroke}" stroke-width="{sw:g}"{dash}/>')
        for p in route:
            self.grow(*p)
        bg = self.bg
        self.marker(st.get('startArrow', 'none'), route[0], route[1], stroke, sw, float(st.get('startSize', 10) or 10), bg)
        self.marker(st.get('endArrow', 'classic'), route[-1], route[-2], stroke, sw, float(st.get('endSize', 10) or 10), bg)
        lines, under, bold = text_lines(c.get('value'))
        if lines:
            # label at relative position along the path
            pos = float(g.get('x', 0)) if g is not None and g.get('x') else 0.0
            lx, ly = self.along(route, (pos + 1) / 2)
            lx += offset[0]; ly += offset[1]
            fs = float(st.get('fontSize', 11))
            wlab = max(len(l) for l in lines) * fs * 0.6 + 6
            hlab = len(lines) * fs * 1.2 + 2
            lbg = color(st.get('labelBackgroundColor'), bg)
            if lbg != 'none':
                self.out.append(f'<rect x="{lx - wlab / 2:.1f}" y="{ly - hlab / 2:.1f}" width="{wlab:.1f}" height="{hlab:.1f}" fill="{lbg}"/>')
            st2 = dict(st); st2.setdefault('fontSize', '11'); st2.pop('align', None); st2.pop('verticalAlign', None)
            self.draw_text(lines, (lx - wlab / 2, ly - hlab / 2, wlab, hlab), st2, under, bold)

    @staticmethod
    def along(route, frac):
        segs = [(route[i], route[i + 1]) for i in range(len(route) - 1)]
        total = sum(math.dist(a, b) for a, b in segs) or 1
        target = total * frac
        for a, b in segs:
            L = math.dist(a, b)
            if target <= L and L:
                t = target / L
                return (a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t)
            target -= L
        return route[-1]

    def marker(self, kind, p, q, stroke, sw, size, bg):
        if kind in (None, 'none', ''):
            return
        dx, dy = q[0] - p[0], q[1] - p[1]
        L = math.hypot(dx, dy) or 1
        ux, uy = dx / L, dy / L          # pointing from the shape into the line
        nx, ny = -uy, ux
        s = max(size, 10)
        P = lambda a, b: (p[0] + ux * a + nx * b, p[1] + uy * a + ny * b)
        line = lambda a, b: self.out.append(
            f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="{stroke}" stroke-width="{sw:g}"/>')
        circle = lambda at: self.out.append(
            f'<circle cx="{at[0]:.1f}" cy="{at[1]:.1f}" r="{s * 0.3:.1f}" fill="{bg}" stroke="{stroke}" stroke-width="{sw:g}"/>')
        bar = lambda at: line(P(at, -s * 0.5), P(at, s * 0.5))

        def crow():
            tip = P(s * 0.9, 0)
            for off in (-s * 0.55, 0, s * 0.55):
                line(tip, P(0, off))
        if kind == 'ERmandOne':
            bar(s * 0.5); bar(s * 0.85)
        elif kind == 'ERone':
            bar(s * 0.6)
        elif kind == 'ERzeroToOne':
            bar(s * 0.5); circle(P(s * 1.15, 0))
        elif kind == 'ERzeroToMany':
            crow(); circle(P(s * 1.25, 0))
        elif kind == 'ERoneToMany':
            crow(); bar(s * 1.15)
        elif kind == 'ERmany':
            crow()
        else:  # block / classic arrow
            a, b, cc = p, P(s * 0.9, -s * 0.35), P(s * 0.9, s * 0.35)
            self.out.append(f'<polygon points="{a[0]:.1f},{a[1]:.1f} {b[0]:.1f},{b[1]:.1f} {cc[0]:.1f},{cc[1]:.1f}" fill="{stroke}" stroke="{stroke}"/>')

    def render(self):
        self.bg = color(self.model.get('background'), '#ffffff')
        if self.bg == 'none':
            self.bg = '#ffffff'
        verts = [c for c in self.order if c.get('vertex') == '1']
        edges = [c for c in self.order if c.get('edge') == '1']
        # edges first so shapes sit on top of line ends (like draw.io default order is document order;
        # draw shapes after edges to keep text readable)
        for c in edges:
            self.draw_edge(c)
        for c in verts:
            self.draw_vertex(c)
        m = 30
        x0, y0 = self.minx - m, self.miny - m
        W, H = self.maxx - self.minx + 2 * m, self.maxy - self.miny + 2 * m
        head = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x0:.0f} {y0:.0f} {W:.0f} {H:.0f}" '
                f'width="{W:.0f}" height="{H:.0f}">\n'
                f'<rect x="{x0:.0f}" y="{y0:.0f}" width="{W:.0f}" height="{H:.0f}" fill="{self.bg}"/>\n')
        return head + '\n'.join(self.out) + '\n</svg>\n'


if __name__ == '__main__':
    src, dst = sys.argv[1], sys.argv[2]
    open(dst, 'w').write(Doc(src).render())
