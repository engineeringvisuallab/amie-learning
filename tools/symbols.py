# -*- coding: utf-8 -*-
"""Symbol meanings for the formula sheets ("F = force (N), m = mass (kg), ...").
Dictionary files: tools/sheets_data/sym/<name>.txt  (one per subject or family)
    @include other-name         inherit another file (later lines override)
    key = meaning (unit)        subject level meaning
    ## Group title              following lines apply only to that formula group (exact title)
build_where(formula_text, group_title, dict) -> list of [symbol, meaning] in order of appearance.
Only symbols that are defined are shown; coverage() lists the ones that are missing.
"""
import os, re, unicodedata
from fraction import UNITS as _U
HERE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sheets_data', 'sym')
UNIT_MULTI = {u for u in _U if len(u) > 1} | set('Pa kPa MPa GPa kN MN kW MW kHz MHz GHz kV mA nm um mm cm km mL mol kmol kg mg tf rad deg atm bar psi ksi kip lb lbf ft yd ha Hz Wb eV dB ppm kJ MJ kcal cal hr day days year yr min Tk gpm rpm cumec cusec PCU MLD lpcd NTU kgf cc veh'.split())
UNIT_ALL = set(_U) | UNIT_MULTI | set('m s g h L K N J W V A C F H T S B t'.split())
FUNCS = set('sin cos tan cot sec cosec ln log exp lim max min det tanh sinh cosh arg mod sgn sup inf'.split())
STOP = set('up so it we us me my he she his her our you your do no yes be am an hmm and or of the for in at to is by with per if on as from than not all any each one two per its has are can may use used when then also but that this these those into over under per via'.split())
TOK = re.compile(r"[A-Za-z\u0391-\u03a9\u03b1-\u03c9\u2202\u2113][A-Za-z\u0391-\u03a9\u03b1-\u03c90-9_\u2032\u0300-\u036f\u2080-\u2089\u2090-\u209c\u1d62\u2c7c\u1d63\u1d64\u1d65]*")
SUBCH = set('\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089\u2090\u2091\u2095\u1d62\u2c7c\u2096\u2097\u2098\u2099\u2092\u209a\u1d63\u209b\u209c\u1d64\u1d65\u2093')

def load(name, _seen=None):
    """-> (base dict, {group: dict})"""
    _seen = _seen or set()
    if name in _seen: return {}, {}
    _seen.add(name)
    path = os.path.join(HERE, name + '.txt')
    base, groups = {}, {}
    if not os.path.exists(path): return base, groups
    cur = None
    for raw in open(path, encoding='utf-8'):
        line = raw.strip()
        if not line or line.startswith('#!'): continue
        if line.startswith('@include'):
            b, g = load(line.split(None, 1)[1].strip(), _seen)
            base.update(b)
            for k, v in g.items(): groups.setdefault(k, {}).update(v)
            continue
        if line == '## *':
            cur = None; continue
        if line.startswith('## '):
            cur = line[3:].strip(); groups.setdefault(cur, {}); continue
        if '=' not in line: continue
        k, v = line.split('=', 1)
        k, v = k.strip(), v.strip()
        for kk in [x.strip() for x in k.split(',')] if ',' in k and ' ' not in k.replace(', ', ',') else [k]:
            (groups[cur] if cur else base)[kk] = v
    return base, groups

def mask_units(s):
    m = [False] * len(s)
    def mark(a, b):
        for i in range(a, b): m[i] = True
    def toks_ok(expr):
        ts = [t for t in re.split(r'[/\u00b7()\s^\u2212\-]+', re.sub(r'[\u00b2\u00b3\u00b9\u2070-\u2079\u207b]', '', expr)) if t and not t.isdigit()]
        return bool(ts) and all(t in UNIT_ALL or t in ('10',) for t in ts)
    for mm in re.finditer(r'(?<![\w_])(?:\d[\d.,]*(?:\s*\u00d7\s*10[\u207b\u2070-\u2079]*)?|10[\u207b\u2070-\u2079]+)\s*([A-Za-z\u00b5\u03a9\u00b0]+[\u00b2\u00b3\u207b\u00b9]*(?:[/\u00b7](?:\([^)]*\)|[A-Za-z\u00b5\u03a9\u00b0]+[\u00b2\u00b3\u207b\u00b9]*))*)', s):
        if toks_ok(mm.group(1)): mark(mm.start(1), mm.end(1))
    for mm in re.finditer(r'[A-Za-z\u00b5\u03a9\u00b0]+[\u00b2\u00b3]*(?:[/\u00b7](?:\([^)]*\)|[A-Za-z\u00b5\u03a9\u00b0]+[\u00b2\u00b3]*))+', s):
        e = mm.group(0)
        ts = [t for t in re.split(r'[/\u00b7()\s]+', re.sub(r'[\u00b2\u00b3]', '', e)) if t]
        if all(t in UNIT_ALL for t in ts) and (any(t in UNIT_MULTI for t in ts) or e in ('m/s', 'm/s\u00b2', 'N\u00b7m', 'J/K', 'N/C', 'V/m', 'N/m', 'm\u00b3/s', 'J/kg', 'm\u00b2/s', 'N\u00b7s', 'W/m\u00b2')):
            mark(mm.start(), mm.end())
    for mm in re.finditer(r'\bin\s+([A-Za-z\u00b5\u03a9\u00b0][A-Za-z\u00b7/\u00b2\u00b3\u00b5\u03a9\u00b0]*)', s):
        if toks_ok(mm.group(1)): mark(mm.start(1), mm.end(1))
    return m

def _segment(tok, d):
    """split a glued token such as 'nRT' into dictionary keys; None if impossible"""
    keys = sorted((k for k in d if d[k] != '-'), key=len, reverse=True)
    def go(i):
        if i == len(tok): return []
        for k in keys:
            if tok.startswith(k, i):
                r = go(i + len(k))
                if r is not None: return [k] + r
        return None
    return go(0)

def _prose_neighbour(s, a, b):
    l = re.search(r'([a-z]{3,})\s*$', s[:a]); r = re.match(r'\s*([a-z]{3,})', s[b:])
    return bool(l and r)

_NUM = {'\u2080': 'initial or reference value', '\u2081': 'value 1', '\u2082': 'value 2', '\u2083': 'value 3', '\u2084': 'value 4'}

def expand(d):
    """add V\u2081, V\u2082 ... for every single-symbol key"""
    out = dict(d)
    for k, v in d.items():
        if v != '-' and re.fullmatch(r"[A-Za-z\u0391-\u03a9\u03b1-\u03c9][\u2032\u0304]?", k):
            unit = re.search(r'\(([^()]*)\)\s*$', v)
            name = re.sub(r'\s*\([^()]*\)\s*$', '', v)
            for sub, txt in _NUM.items():
                key = k + sub
                if key not in out: out[key] = name + ', ' + txt + (' (' + unit.group(1) + ')' if unit else '')
    return out

def scan(formula, group, base, groups):
    """-> (found list of (key, meaning), uncovered list of tokens)"""
    d = dict(base); d.update(groups.get(group, {})); d = expand(d)
    mask = mask_units(formula)
    found, miss, seen = [], [], set()
    def add(k, v):
        if k not in seen: seen.add(k); found.append((k, v))
    for m in TOK.finditer(formula):
        tok = m.group(0); a, b = m.start(), m.end()
        if any(mask[a:b]): continue
        if tok == 's' and a and formula[a - 1] in "'\u2019": continue             # 1's, Armstrong's
        if a and formula[a - 1] == '\u00b0': continue                        # °C, °F are units
        if b < len(formula) and formula[b] in SUBCH and tok[-1] not in SUBCH: pass
        if tok in FUNCS or tok in STOP or re.match(r'(log|ln|sin|cos|tan)[\u2080-\u2089]*$', tok): continue
        if tok in UNIT_MULTI and tok not in d: continue
        nxt = formula[b:b + 1]
        if tok == 'e' and nxt in ('^', '\u02e3'):
            add('e', "Euler's number (2.718)"); continue
        if tok == '\u03c0': add('\u03c0', d.get('\u03c0', 'pi (3.1416)')); continue
        if nxt == '.' and formula[b + 1:b + 2].isalpha(): continue        # e.g. i.e.
        if len(tok) == 1 and tok.isalpha() and _prose_neighbour(formula, a, b): continue
        if tok == 'a' and re.search(r'[a-z]{2,}\s*$', formula[:a]) and re.match(r'\s*[a-z]{2,}', formula[b:]): continue
        if tok == 'd' and nxt in ('(', '/') and (nxt == '(' or formula[b + 1:b + 3] in ('/d', '/∂')):
            add('d', 'differential (small change)'); continue
        if d.get(tok) == '-': continue                                       # '-' in a dictionary: no legend here
        if tok in d: add(tok, d[tok]); continue
        if re.fullmatch(r'[A-Z]{3,}', tok): continue                         # a keyword or abbreviation (explained in the abbreviation list)
        base_tok = tok
        # differentials and changes: dy, dT, \u0394x, \u2202f
        if len(tok) >= 2 and tok[0] in 'd\u0394\u2202' and tok[1:] in d:
            kind = {'d': 'small change in ', '\u0394': 'change in ', '\u2202': 'partial change in '}[tok[0]]
            add(tok, kind + re.sub(r'\s*\(.*$', '', d[tok[1:]])); continue
        if tok[0] == '\u0394' and len(tok) == 1: add('\u0394', 'change in (final \u2212 initial)'); continue
        if tok.islower() and tok.isascii() and len(tok) >= 3: continue         # an English word
        if re.fullmatch(r'[A-Z][a-z]{1,}', tok) and (len(tok) > 2 or tok.lower() in STOP): continue                       # a capitalised English word
        seg = _segment(tok, d)
        if seg:
            for k in seg: add(k, d[k])
            continue
        miss.append(tok)
    return found, miss

def build_where(formula, group, base, groups):
    f, _ = scan(formula, group, base, groups)
    out = []
    for k, v in f:
        if out and out[-1][1] == v: out[-1][0] += ', ' + k
        else: out.append([k, v])
    return out
