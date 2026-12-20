# -*- coding: utf-8 -*-
"""Turn a flat 'a / b' formula text into stacked-fraction markers for the sheet page.
Marker form: \u27e6numerator\u00a6denominator\u27e7  (sheet.js draws it as a fraction with a horizontal bar).
Only used on formula text and on the 'in base units' column. Data files keep plain slashes.
"""
import re, unicodedata
OPEN, CLOSE = '([', ')]'
PAIR = {')': '(', ']': '['}
SUP = '\u00b2\u00b3\u00b9\u2070\u2074\u2075\u2076\u2077\u2078\u2079\u207f\u207a\u207b\u1d43\u1d47\u1d9c\u1d48\u1d49\u1da0\u1d4d\u02b0\u2071\u02b2\u1d4f\u02e1\u1d50\u1d52\u1d56\u02b3\u02e2\u1d57\u1d58\u1d5b\u02b7\u02e3\u02b8\u1dbb'
SUB = '\u2080\u2081\u2082\u2083\u2084\u2085\u2086\u2087\u2088\u2089\u2090\u2091\u2095\u1d62\u2c7c\u2096\u2097\u2098\u2099\u2092\u209a\u1d63\u209b\u209c\u1d64\u1d65\u2093'
EXTRA = "._\u2032'\u00b0\u221a\u221e\u2207!" + SUP + SUB
WORDS = {'and', 'or', 'of', 'the', 'for', 'in', 'at', 'to', 'is', 'by', 'with', 'per', 'if', 'on', 'as', 'from', 'than'}
UNITS = set('kg g mg ug m cm mm km um nm s ms us ns h hr min day days year yr L mL mol kmol K N kN MN Pa kPa MPa GPa J kJ MJ W kW MW V kV A mA C F H Hz kHz MHz GHz rad deg cal kcal atm bar psi ksi kip lb lbf in ft yd ha cumec cusec veh PCU MLD lpcd Tk person cycle cycles rev bit byte B Wb T S eV dB ppm NTU kgf tf Mbps bps t tonne'.split())
SKIP_PAIRS = {('w', 'c'), ('I', 'O'), ('S', 'N'), ('s', 'es')}
FUNCS = {'cos', 'sin', 'tan', 'cot', 'sec', 'cosec', 'ln', 'log', 'exp'}

def tchar(c):
    return c.isalnum() or c in EXTRA or unicodedata.category(c).startswith('M')

def match_back(s, j):           # s[j] is a closer, return index of its opener or -1
    d = 0
    for k in range(j, -1, -1):
        if s[k] in CLOSE: d += 1
        elif s[k] in OPEN:
            d -= 1
            if d == 0: return k
    return -1

def match_fwd(s, j):            # s[j] is an opener
    d = 0
    for k in range(j, len(s)):
        if s[k] in OPEN: d += 1
        elif s[k] in CLOSE:
            d -= 1
            if d == 0: return k
    return -1

def in_exponent(s, i):
    d = 0
    for k in range(i - 1, -1, -1):
        if s[k] in CLOSE: d += 1
        elif s[k] in OPEN:
            if d == 0:
                if s[k] == '(' and k > 0 and s[k - 1] == '^': return True
            else: d -= 1
    return False

def strip_unit(tok):
    return re.sub('[%s%s0-9\u207b\u2212^()+-]' % (SUP, SUB), '', tok)

def is_unit_tok(tok):
    parts = [p for p in re.split('[\u00b7* ]', strip_unit(tok)) if p]
    return bool(parts) and all(p in UNITS for p in parts)

def prose(tok):
    t = tok.strip()
    return (t.isascii() and t.isalpha() and len(t) >= 4 and t.islower()) or t.lower() in WORDS

def left_span(s, i, units_mode):
    """index where the numerator starts, or -1"""
    spaced = i >= 2 and s[i - 1] == ' '
    pos = i - 1
    if spaced:
        while pos >= 0 and s[pos] == ' ': pos -= 1
    start = -1
    while pos >= 0:
        c = s[pos]
        if c in CLOSE:
            j = match_back(s, pos)
            if j < 0: break
            st = j
            while st > 0 and (tchar(s[st - 1]) or s[st - 1] == '^'): st -= 1
            tok_start = st
        elif tchar(c):
            st = pos
            while st > 0 and (tchar(s[st - 1]) or (units_mode and s[st - 1] == '\u00b7')): st -= 1
            tok = s[st:pos + 1]
            if not units_mode and prose(tok): break
            tok_start = st
        else:
            break
        start = tok_start
        pos = tok_start - 1
        if not spaced and not units_mode: break
        if units_mode and not spaced:
            if pos >= 0 and s[pos] == '\u00b7': pos -= 1; continue
            break
        # spaced: look at what is before
        p2 = pos
        while p2 >= 0 and s[p2] == ' ': p2 -= 1
        if p2 < 0: break
        if p2 == pos:            # no space: joined by something like a dot or times, or an adjacent group
            if s[pos] in '\u00b7\u00d7': pos -= 1; continue
            if s[pos] in CLOSE: continue
            break
        c2 = s[p2]
        if c2 in '\u00d7\u00b7': pos = p2 - 1; start = start; continue_flag = True
        elif c2 in CLOSE or tchar(c2): pos = p2
        else: break
        if c2 in '\u00d7\u00b7':
            while pos >= 0 and s[pos] == ' ': pos -= 1
    return start

def right_span(s, i, units_mode):
    n = len(s)
    spaced = i + 2 < n and s[i + 1] == ' '
    pos = i + 1
    if spaced:
        while pos < n and s[pos] == ' ': pos += 1
    if pos >= n: return -1
    c = s[pos]
    if c in OPEN:
        e = match_fwd(s, pos)
        if e < 0: return -1
        end = e + 1
        while end < n and (tchar(s[end]) and (s[end] in SUP or s[end] in SUB)): end += 1
        return end
    if c == '\u221a' or tchar(c):
        end = pos
        while end < n and (tchar(s[end]) or (units_mode and s[end] == '\u00b7')): end += 1
        if end < n and s[end] == '(' and not units_mode:   # function call like sin(x)
            e = match_fwd(s, end)
            if e > 0: end = e + 1
        tok = s[pos:end]
        if not units_mode and prose(tok): return -1
        if not units_mode and tok in FUNCS and not (end < n and s[end] == '('): return -1
        if tok in ('\u03a3', '\u03a0', '\u222b'):      # sum, product, integral: take the next factors too
            for _ in range(3):
                m = re.match(r' ([^\s()\[\]=+\u2212;,:<>\u2264\u2265\u2248/]+)', s[end:])
                if not m or prose(m.group(1)): break
                end += m.end()
        return end
    return -1

def unwrap(t):
    t = t.strip()
    if len(t) > 1 and t[0] in OPEN and match_fwd(t, 0) == len(t) - 1: return t[1:-1].strip()
    return t

def last_tok(t):
    m = re.search(r'([^\s()\[\]=+\u2212;,:<>\u2264\u2265\u2248]+)\s*$', t)
    return m.group(1) if m else ''

def first_tok(t):
    t = t.lstrip('([ ')
    m = re.match(r'([^\s()\[\]=+\u2212;,:<>\u2264\u2265\u2248]+)', t)
    return m.group(1) if m else ''

def convert(s, units_mode=False):
    i = 0
    while True:
        i = s.find('/', i)
        if i < 0: break
        if in_exponent(s, i) or i == 0 or i == len(s) - 1: i += 1; continue
        ls = left_span(s, i, units_mode); re_ = right_span(s, i, units_mode)
        if ls < 0 or re_ < 0: i += 1; continue
        L = s[ls:i].strip(); R = s[i + 1:re_].strip()
        if not L or not R: i += 1; continue
        if not units_mode:
            lt, rt = last_tok(L), first_tok(R)
            if (strip_unit(lt), strip_unit(rt)) in SKIP_PAIRS: i += 1; continue
            rgroup_units = R[0] in OPEN and all(is_unit_tok(x) for x in re.findall(r'[A-Za-z\u00b5\u03a9\u00b0]+[%s%s0-9]*' % (SUP, SUB), R) if x)
            ru = is_unit_tok(rt) or rgroup_units
            lnum = re.fullmatch(r'[0-9.]+', strip_unit(lt) or '') is not None
            lu = is_unit_tok(lt) or lnum
            both_single_upper = len(strip_unit(lt)) == 1 and strip_unit(lt).isupper() and len(strip_unit(rt)) == 1 and strip_unit(rt).isupper()
            before = s[:ls].rstrip()
            after_number = bool(before) and (before[-1].isdigit() or before[-1] in SUP)
            if ru and lu and not both_single_upper: i += 1; continue
            if ru and is_unit_tok(lt) and after_number: i += 1; continue
            if ru and rgroup_units and after_number: i += 1; continue
        num = convert(unwrap(L), units_mode); den = convert(unwrap(R), units_mode)
        mark = '\u27e6' + num + '\u00a6' + den + '\u27e7'
        s = s[:ls] + mark + s[re_:]
        i = ls + len(mark)
    s = re.sub(r'\(\s*(\u27e6[^\u27e6\u27e7]*\u27e7)\s*\)', r'\1', s)
    return s

def plain(s):
    return s.replace('\u27e6', '').replace('\u27e7', '').replace('\u00a6', '/')
