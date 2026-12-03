#!/usr/bin/env python3
"""Erzeugt die Landkarten für Zoomflug (maps/*.json) aus Natural Earth (gemeinfrei, naturalearthdata.com).

Aufruf:  python3 tools/build_maps.py <Ordner mit den Natural-Earth-GeoJSON-Dateien>
Benötigt: ne_50m_admin_0_countries, ne_10m_admin_0_countries, ne_50m_lakes, ne_10m_lakes,
          ne_50m_rivers_lake_centerlines, ne_10m_rivers_lake_centerlines,
          ne_50m_geography_regions_polys, ne_10m_geography_regions_polys  (jeweils .geojson)

Biblische Orte, Berge und die Landschaften zur Zeit Jesu sind von Hand eingetragen; ihre Grenzen sind ungefähr.
"""
import json, math, sys, os

SRC = sys.argv[1] if len(sys.argv) > 1 else '.'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'maps')

def load(name): return json.load(open(os.path.join(SRC, name + '.geojson'), encoding='utf-8'))['features']

# ---------- Geometrie ----------
def dp(pts, tol):
    """Douglas-Peucker (iterativ)."""
    if len(pts) < 3: return pts
    keep = [False] * len(pts); keep[0] = keep[-1] = True; stack = [(0, len(pts) - 1)]
    while stack:
        a, b = stack.pop(); ax, ay = pts[a]; bx, by = pts[b]; dx, dy = bx - ax, by - ay; L = math.hypot(dx, dy) or 1e-12
        best, bi = -1, -1
        for i in range(a + 1, b):
            px, py = pts[i]; d = abs(dy * px - dx * py + bx * ay - by * ax) / L if L > 1e-12 else math.hypot(px - ax, py - ay)
            if d > best: best, bi = d, i
        if best > tol: keep[bi] = True; stack += [(a, bi), (bi, b)]
    return [p for p, k in zip(pts, keep) if k]

def area(r): return abs(sum(r[i][0] * r[i - 1][1] - r[i - 1][0] * r[i][1] for i in range(len(r)))) / 2

def clip_poly(ring, x0, y0, x1, y1):
    """Sutherland-Hodgman an einem Rechteck (in Länge/Breite)."""
    def clip(pts, inside, inter):
        out = []
        for i in range(len(pts)):
            cur, prev = pts[i], pts[i - 1]
            if inside(cur):
                if not inside(prev): out.append(inter(prev, cur))
                out.append(cur)
            elif inside(prev): out.append(inter(prev, cur))
        return out
    def ix(x):
        return lambda p, q: (x, p[1] + (q[1] - p[1]) * (x - p[0]) / ((q[0] - p[0]) or 1e-12))
    def iy(y):
        return lambda p, q: (p[0] + (q[0] - p[0]) * (y - p[1]) / ((q[1] - p[1]) or 1e-12), y)
    pts = ring
    for inside, inter in [(lambda p: p[0] >= x0, ix(x0)), (lambda p: p[0] <= x1, ix(x1)), (lambda p: p[1] >= y0, iy(y0)), (lambda p: p[1] <= y1, iy(y1))]:
        if not pts: break
        pts = clip(pts, inside, inter)
    return pts

def clip_line(line, x0, y0, x1, y1):
    parts, cur = [], []
    for p in line:
        if x0 <= p[0] <= x1 and y0 <= p[1] <= y1: cur.append(p)
        else:
            if len(cur) > 1: parts.append(cur)
            cur = []
    if len(cur) > 1: parts.append(cur)
    return parts

def rings(geom):
    if not geom: return []
    if geom['type'] == 'Polygon': return [geom['coordinates']]
    if geom['type'] == 'MultiPolygon': return geom['coordinates']
    return []

def lines(geom):
    if not geom: return []
    if geom['type'] == 'LineString': return [geom['coordinates']]
    if geom['type'] == 'MultiLineString': return geom['coordinates']
    return []

def fmt(v): s = f'{v:.1f}'; return s[:-2] if s.endswith('.0') else s

def path(polys, closed=True):
    out = []
    for r in polys:
        if len(r) < (3 if closed else 2): continue
        out.append('M' + ' '.join(fmt(x) + ' ' + fmt(y) for x, y in r) + ('Z' if closed else ''))
    return ''.join(out)

# ---------- Projektionen ----------
def equal_earth(W):
    A1, A2, A3, A4, M = 1.340264, -0.081106, 0.000893, 0.003796, math.sqrt(3) / 2
    def raw(lon, lat):
        l, p = math.radians(lon), math.radians(lat); t = math.asin(M * math.sin(p)); t2 = t * t; t6 = t2 * t2 * t2
        x = l * math.cos(t) / (M * (A1 + 3 * A2 * t2 + t6 * (7 * A3 + 9 * A4 * t2)))
        y = t * (A1 + A2 * t2 + t6 * (A3 + A4 * t2))
        return x, y
    xmax = raw(180, 0)[0]; ymax = raw(0, 90)[1]; k = W / (2 * xmax)
    H = 2 * ymax * k
    return (lambda lon, lat: ((raw(lon, lat)[0] + xmax) * k, (ymax - raw(lon, lat)[1]) * k)), H

def equirect(W, bbox):
    x0, y0, x1, y1 = bbox; c = math.cos(math.radians((y0 + y1) / 2)); k = W / ((x1 - x0) * c)
    return (lambda lon, lat: ((lon - x0) * c * k, (y1 - lat) * k)), (y1 - y0) * k

# ---------- Bausteine ----------
def proj_rings(geom, P, tol, bbox=None, min_area=0.0):
    out = []
    for poly in rings(geom):
        for i, r in enumerate(poly):
            if bbox: r = clip_poly(r, *bbox)
            if len(r) < 3: continue
            pr = dp([P(*p) for p in r], tol)
            if len(pr) >= 3 and area(pr) >= min_area: out.append(pr)
    return out

def centroid(rs):
    big = max(rs, key=area); a = 0; cx = cy = 0
    for i in range(len(big)):
        x0, y0 = big[i - 1]; x1, y1 = big[i]; f = x0 * y1 - x1 * y0; a += f; cx += (x0 + x1) * f; cy += (y0 + y1) * f
    if abs(a) < 1e-9: return big[0]
    return cx / (3 * a), cy / (3 * a)

def nm(p, *keys):
    de = next((p.get(k) for k in keys if p.get(k)), None) or p.get('NAME') or p.get('name') or ''
    en = p.get('NAME_EN') or p.get('name_en') or p.get('NAME') or p.get('name') or de
    return [de, en]

def countries(feats, P, tol, bbox=None, min_area=0.4, skip=()):
    out = []
    for f in feats:
        p = f['properties']; code = p.get('ADM0_A3') or p.get('ISO_A3')
        if code in skip: continue
        rs = proj_rings(f['geometry'], P, tol, bbox, min_area)
        if not rs: continue
        if bbox and p.get('LABEL_X') is not None and bbox[0] <= p['LABEL_X'] <= bbox[2] and bbox[1] <= p['LABEL_Y'] <= bbox[3]: c = P(p['LABEL_X'], p['LABEL_Y'])
        elif not bbox and p.get('LABEL_X') is not None: c = P(p['LABEL_X'], p['LABEL_Y'])
        else: c = centroid(rs)
        out.append({'id': code, 'n': nm(p, 'NAME_DE'), 'g': p.get('CONTINENT', ''), 'd': path(rs), 'c': [round(c[0], 1), round(c[1], 1)], 'a': round(sum(area(r) for r in rs))})
    return out

def lakes(feats, P, tol, bbox=None, min_area=0.5, maxrank=99):
    out = []
    for f in feats:
        p = f['properties']
        if (p.get('scalerank') or 0) > maxrank: continue
        rs = proj_rings(f['geometry'], P, tol, bbox, min_area)
        if rs:
            c = centroid(rs); out.append({'n': nm(p, 'name_de'), 'd': path(rs), 'c': [round(c[0], 1), round(c[1], 1)], 'a': round(sum(area(r) for r in rs))})
    return out

# deutsche Namen wichtiger Flüsse (Natural Earth hat für Flüsse keine deutschen Namen)
RIV_DE = {'Nile': 'Nil', 'Rosetta Branch': 'Nil', 'Damietta Branch': 'Nil', 'Al Furat': 'Euphrat', 'Firat': 'Euphrat', 'Euphrates': 'Euphrat', 'Dicle': 'Tigris',
          'Danube': 'Donau', 'Rhine': 'Rhein', 'Rhein': 'Rhein', 'Volga': 'Wolga', 'Dnieper': 'Dnepr', 'Vistula': 'Weichsel', 'Elbe': 'Elbe', 'Oder': 'Oder',
          'Rhône': 'Rhone', 'Ganges': 'Ganges', 'Yangtze': 'Jangtse', 'Huang He': 'Gelber Fluss', 'Indus': 'Indus', 'Shatt al Arab': 'Schatt al-Arab',
          'Jordan': 'Jordan', 'Orontes': 'Orontes', 'Amazon': 'Amazonas', 'Congo': 'Kongo', 'Niger': 'Niger', 'Mississippi': 'Mississippi'}
def rivers(feats, P, tol, bbox=None, maxrank=99, minlen=8):
    out = []
    for f in feats:
        p = f['properties']
        if 'Canal' in (p.get('name') or ''): continue
        if p.get('featurecla') not in ('River', 'Lake Centerline', 'Lake Centerline (Intermittent)', 'River (Intermittent)'): continue
        if (p.get('scalerank') or 0) > maxrank: continue
        parts = []
        for ln in lines(f['geometry']):
            for seg in (clip_line(ln, *bbox) if bbox else [ln]):
                pr = dp([P(*q) for q in seg], tol)
                if len(pr) > 1 and sum(math.hypot(pr[i][0] - pr[i - 1][0], pr[i][1] - pr[i - 1][1]) for i in range(1, len(pr))) >= minlen: parts.append(pr)
        if parts:
            n = nm(p, 'name_de'); n[0] = RIV_DE.get(p.get('name_en') or '', RIV_DE.get(p.get('name') or '', n[0]))
            out.append({'n': n, 'd': path(parts, False), 'r': p.get('scalerank') or 0})
    return out

def mountains(feats, P, tol, bbox=None, min_area=2):
    out = []
    for f in feats:
        p = f['properties']
        if p.get('FEATURECLA') != 'Range/mtn': continue
        rs = proj_rings(f['geometry'], P, tol, bbox, min_area)
        if rs:
            c = centroid(rs); out.append({'n': nm(p, 'NAME_DE'), 'd': path(rs), 'c': [round(c[0], 1), round(c[1], 1)], 'a': round(sum(area(r) for r in rs))})
    return out

def pts(lst, P):
    return [{'n': [de, en], 'p': [round(c, 1) for c in P(lon, lat)]} for de, en, lat, lon in lst]

def save(name, obj):
    os.makedirs(OUT, exist_ok=True)
    s = json.dumps(obj, ensure_ascii=False, separators=(',', ':'))
    open(os.path.join(OUT, name + '.json'), 'w', encoding='utf-8').write(s)
    print(name, round(len(s.encode()) / 1024), 'KB')

# ---------- 1) Welt ----------
W = 2000; P, H = equal_earth(W)
c50 = load('ne_50m_admin_0_countries')
save('welt', {'id': 'welt', 'v': 1, 'n': ['Welt', 'World'], 'w': W, 'h': round(H, 1), 'kind': 'world',
    'land': countries(c50, P, 0.5, min_area=1.0, skip=('ATA',)),
    'lakes': lakes(load('ne_50m_lakes'), P, 0.5, min_area=4, maxrank=3),
    'rivers': rivers(load('ne_50m_rivers_lake_centerlines'), P, 0.5, maxrank=4, minlen=14),
    'mtns': mountains(load('ne_50m_geography_regions_polys'), P, 0.6, min_area=40),
    'seas': pts([('Atlantischer Ozean', 'Atlantic Ocean', 20, -40), ('Pazifischer Ozean', 'Pacific Ocean', 0, -140), ('Pazifischer Ozean', 'Pacific Ocean', 5, 165),
                 ('Indischer Ozean', 'Indian Ocean', -20, 80), ('Nordpolarmeer', 'Arctic Ocean', 80, 0), ('Südpolarmeer', 'Southern Ocean', -62, 30), ('Mittelmeer', 'Mediterranean Sea', 34.5, 18)], P)})

# ---------- 2) Israel zur Zeit Jesu ----------
BB = (34.15, 30.75, 36.55, 33.65); W = 1200; P, H = equirect(W, BB)
c10 = load('ne_10m_admin_0_countries')
# Landschaften zur Zeit Jesu (ungefähre Grenzen, Länge/Breite)
REG = [
    ('galilaea', 'Galiläa', 'Galilee', [(35.08, 32.62), (35.30, 32.56), (35.52, 32.60), (35.57, 32.70), (35.52, 32.80), (35.55, 32.90), (35.62, 33.05), (35.60, 33.25), (35.35, 33.20), (35.18, 33.08), (35.10, 32.85)]),
    ('samarien', 'Samarien', 'Samaria', [(34.85, 32.55), (35.08, 32.62), (35.30, 32.56), (35.55, 32.50), (35.55, 32.25), (35.45, 32.08), (35.25, 31.98), (34.95, 32.05), (34.80, 32.20)]),
    ('judaea', 'Judäa', 'Judea', [(34.80, 32.20), (34.95, 32.05), (35.25, 31.98), (35.45, 32.08), (35.55, 31.85), (35.48, 31.55), (35.40, 31.35), (35.05, 31.38), (34.80, 31.55), (34.55, 31.70), (34.70, 32.05)]),
    ('idumaea', 'Idumäa', 'Idumea', [(34.55, 31.70), (34.80, 31.55), (35.05, 31.38), (35.40, 31.35), (35.40, 31.05), (35.05, 30.95), (34.65, 31.10), (34.45, 31.40)]),
    ('peraea', 'Peräa', 'Perea', [(35.55, 32.40), (35.80, 32.38), (35.85, 32.05), (35.78, 31.70), (35.62, 31.45), (35.52, 31.55), (35.55, 31.85), (35.55, 32.25)]),
    ('dekapolis', 'Dekapolis', 'Decapolis', [(35.57, 32.70), (35.62, 32.55), (35.55, 32.40), (35.80, 32.38), (35.95, 32.10), (36.20, 32.20), (36.40, 32.55), (36.10, 32.80), (35.70, 32.85)]),
    ('gaulanitis', 'Gaulanitis', 'Gaulanitis', [(35.62, 32.85), (35.70, 32.85), (36.10, 32.80), (36.05, 33.10), (35.85, 33.30), (35.62, 33.25), (35.62, 33.05)]),
    ('phoenizien', 'Phönizien', 'Phoenicia', [(35.05, 32.75), (35.10, 32.85), (35.18, 33.08), (35.35, 33.20), (35.45, 33.60), (35.20, 33.65), (35.00, 33.10)]),
    ('nabataea', 'Nabatäa', 'Nabataea', [(35.62, 31.45), (35.78, 31.70), (36.30, 31.60), (36.50, 31.00), (35.60, 30.80), (35.40, 31.05), (35.48, 31.30)]),
]
regs = []
for rid, de, en, poly in REG:
    pr = [P(lon, lat) for lon, lat in poly]; c = centroid([pr])
    regs.append({'id': rid, 'n': [de, en], 'd': path([pr]), 'c': [round(c[0], 1), round(c[1], 1)], 'a': round(area(pr))})
ORTE = [  # (Deutsch, Englisch, Breite, Länge)
    ('Jerusalem', 'Jerusalem', 31.778, 35.235), ('Bethlehem', 'Bethlehem', 31.705, 35.200), ('Nazareth', 'Nazareth', 32.700, 35.297),
    ('Kapernaum', 'Capernaum', 32.881, 35.575), ('Kana', 'Cana', 32.747, 35.339), ('Nain', 'Nain', 32.632, 35.348), ('Betsaida', 'Bethsaida', 32.910, 35.630),
    ('Magdala', 'Magdala', 32.825, 35.516), ('Tiberias', 'Tiberias', 32.794, 35.531), ('Jericho', 'Jericho', 31.871, 35.444), ('Bethanien', 'Bethany', 31.771, 35.261),
    ('Emmaus', 'Emmaus', 31.839, 34.989), ('Hebron', 'Hebron', 31.532, 35.095), ('Beerscheba', 'Beersheba', 31.245, 34.791), ('Samaria', 'Samaria', 32.276, 35.193),
    ('Sychar', 'Sychar', 32.213, 35.284), ('Bethel', 'Bethel', 31.932, 35.222), ('Joppe', 'Joppa', 32.054, 34.752), ('Cäsarea', 'Caesarea', 32.500, 34.892),
    ('Cäsarea Philippi', 'Caesarea Philippi', 33.248, 35.694), ('Dan', 'Dan', 33.249, 35.652), ('Tyrus', 'Tyre', 33.271, 35.196), ('Sidon', 'Sidon', 33.563, 35.371),
    ('Gaza', 'Gaza', 31.502, 34.467), ('Askalon', 'Ashkelon', 31.665, 34.555), ('Lydda', 'Lydda', 31.951, 34.888), ('Gadara', 'Gadara', 32.655, 35.678),
    ('Gerasa', 'Gerasa', 32.281, 35.891), ('Pella', 'Pella', 32.450, 35.615), ('Machärus', 'Machaerus', 31.560, 35.627), ('Qumran', 'Qumran', 31.741, 35.459),
    ('Masada', 'Masada', 31.316, 35.354), ('Damaskus', 'Damascus', 33.513, 36.292), ('Philadelphia', 'Philadelphia (Amman)', 31.954, 35.934), ('Ptolemais', 'Ptolemais (Acre)', 32.923, 35.069)]
BERGE = [('Hermon', 'Mount Hermon', 33.416, 35.857), ('Karmel', 'Mount Carmel', 32.730, 35.050), ('Tabor', 'Mount Tabor', 32.687, 35.390), ('Ölberg', 'Mount of Olives', 31.778, 35.244),
         ('Garizim', 'Mount Gerizim', 32.200, 35.272), ('Ebal', 'Mount Ebal', 32.233, 35.273), ('Nebo', 'Mount Nebo', 31.768, 35.725), ('Gilboa', 'Mount Gilboa', 32.450, 35.410)]
lk = lakes(load('ne_10m_lakes'), P, 0.25, BB, 1)
for l in lk:
    if 'Galil' in l['n'][1] or 'Tiberias' in l['n'][1] or 'Kinneret' in l['n'][0]: l['n'] = ['See Genezareth', 'Sea of Galilee']
    if 'Dead' in l['n'][1] or 'Tote' in l['n'][0]: l['n'] = ['Totes Meer', 'Dead Sea']
rv = rivers(load('ne_10m_rivers_lake_centerlines'), P, 0.25, BB, minlen=6)
for r in rv:
    if r['n'][1].startswith('Jordan'): r['n'] = ['Jordan', 'Jordan']
save('israel', {'id': 'israel', 'v': 1, 'n': ['Israel zur Zeit Jesu', 'Israel in the time of Jesus'], 'w': W, 'h': round(H, 1), 'kind': 'bible',
    'land': countries(c10, P, 0.25, BB, 1), 'regions': regs, 'lakes': lk, 'rivers': rv,
    'mtns': mountains(load('ne_10m_geography_regions_polys'), P, 0.4, BB, 30),
    'peaks': pts(BERGE, P), 'places': pts(ORTE, P),
    'seas': pts([('Mittelmeer', 'Mediterranean Sea', 32.30, 34.45)], P)})

# ---------- 3) Biblische Welt ----------
BB = (8.0, 22.0, 54.0, 44.5); W = 2000; P, H = equirect(W, BB)
ORTE = [('Jerusalem', 'Jerusalem', 31.778, 35.235), ('Rom', 'Rome', 41.902, 12.496), ('Athen', 'Athens', 37.984, 23.728), ('Korinth', 'Corinth', 37.906, 22.879),
    ('Thessalonich', 'Thessalonica', 40.640, 22.944), ('Philippi', 'Philippi', 41.013, 24.286), ('Beröa', 'Berea', 40.523, 22.203), ('Troas', 'Troas', 39.751, 26.159),
    ('Ephesus', 'Ephesus', 37.941, 27.342), ('Smyrna', 'Smyrna', 38.419, 27.139), ('Pergamon', 'Pergamum', 39.132, 27.184), ('Sardes', 'Sardis', 38.488, 28.040),
    ('Laodizea', 'Laodicea', 37.836, 29.108), ('Antiochia', 'Antioch', 36.202, 36.160), ('Tarsus', 'Tarsus', 36.917, 34.892), ('Ikonion', 'Iconium', 37.871, 32.485),
    ('Lystra', 'Lystra', 37.578, 32.452), ('Derbe', 'Derbe', 37.350, 33.360), ('Damaskus', 'Damascus', 33.513, 36.292), ('Alexandria', 'Alexandria', 31.200, 29.918),
    ('Memphis', 'Memphis', 29.845, 31.250), ('Babylon', 'Babylon', 32.536, 44.421), ('Ur', 'Ur', 30.963, 46.103), ('Ninive', 'Nineveh', 36.359, 43.152),
    ('Haran', 'Harran', 36.867, 39.033), ('Susa', 'Susa', 32.189, 48.258), ('Salamis', 'Salamis (Cyprus)', 35.180, 33.900), ('Paphos', 'Paphos', 34.757, 32.414),
    ('Malta', 'Malta', 35.900, 14.450), ('Patmos', 'Patmos', 37.310, 26.546), ('Kreta', 'Crete', 35.240, 24.810), ('Syrakus', 'Syracuse', 37.075, 15.287),
    ('Puteoli', 'Puteoli', 40.823, 14.122), ('Tyrus', 'Tyre', 33.271, 35.196), ('Sidon', 'Sidon', 33.563, 35.371), ('Gaza', 'Gaza', 31.502, 34.467), ('Petra', 'Petra', 30.329, 35.444)]
c50b = countries(c50, P, 0.35, BB, 0.6)
save('bibelwelt', {'id': 'bibelwelt', 'v': 1, 'n': ['Biblische Welt', 'The biblical world'], 'w': W, 'h': round(H, 1), 'kind': 'bible',
    'land': c50b, 'lakes': lakes(load('ne_50m_lakes'), P, 0.35, BB, 2), 'rivers': rivers(load('ne_50m_rivers_lake_centerlines'), P, 0.4, BB, maxrank=6, minlen=10),
    'mtns': mountains(load('ne_50m_geography_regions_polys'), P, 0.6, BB, 30),
    'peaks': pts([('Sinai', 'Mount Sinai', 28.539, 33.975), ('Ararat', 'Mount Ararat', 39.702, 44.298), ('Hermon', 'Mount Hermon', 33.416, 35.857)], P),
    'places': pts(ORTE, P),
    'areas': pts([('Ägypten', 'Egypt', 27.5, 30.5), ('Kanaan', 'Canaan', 31.2, 35.0), ('Mesopotamien', 'Mesopotamia', 34.0, 42.5), ('Assyrien', 'Assyria', 36.5, 43.8),
                  ('Persien', 'Persia', 31.0, 51.0), ('Arabien', 'Arabia', 26.5, 42.0), ('Kleinasien', 'Asia Minor', 39.0, 32.0), ('Griechenland', 'Greece', 39.3, 21.8), ('Italien', 'Italy', 42.8, 12.6)], P),
    'seas': pts([('Mittelmeer', 'Mediterranean Sea', 34.0, 20.0), ('Rotes Meer', 'Red Sea', 23.5, 37.0), ('Persischer Golf', 'Persian Gulf', 27.2, 51.5),
                 ('Schwarzes Meer', 'Black Sea', 43.3, 34.0), ('Ägäis', 'Aegean Sea', 38.6, 25.2), ('Kaspisches Meer', 'Caspian Sea', 41.0, 51.0)], P)})
