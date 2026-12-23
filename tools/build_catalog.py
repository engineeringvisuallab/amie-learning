#!/usr/bin/env python3
"""Writes assets/catalog.js (all subjects, papers and lessons shown on the home and subject pages).
To add a lesson: add a line to LESSONS (folder, short title, topic, [(paper_id, 'Qn(x)', marks)]). To add a subject: add it to SUBJECTS
and create subjects/<id>/index.html (copy subjects/math1/index.html and point it at the new subject's data). Run from the repo root."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

DRAFT = True   # preliminary: compiled from IEB exam notices and a third-party copy of the New Syllabus; NOT yet checked against the official IEB syllabus (no subject codes yet)
S = {}          # subject id -> dict(name, status, href?)
def add(i, name, status='soon', href=None, blurb=''):
    S[i] = dict(name=name, status=status, blurb=blurb)
    if href: S[i]['href'] = href
# ---- Section A subjects
add('math1', 'Mathematics-I', 'live', 'subjects/math1/index.html', 'Calculus, vectors and 3D geometry, taught with motion, 3D and a voice teacher.')
for i, n in [('math2', 'Mathematics-II'), ('physics', 'Physics'), ('eng-econ', 'English and Economics'), ('chem', 'Chemistry'), ('mechanics', 'Engineering Mechanics'),
             ('bfm', 'Basic Fluid Mechanics'), ('som', 'Strength of Materials'), ('pmm', 'Properties & Mechanics of Materials'), ('surveying', 'Surveying'),
             ('engmat', 'Engineering Materials'), ('draw-civil', 'Engineering Drawing (Civil)'), ('draw-meec', 'Engineering Drawing (ME / EEE / Chemical)'),
             ('thermal', 'Thermal Engineering'), ('elem-elec', 'Elementary Electrical Engineering'), ('elem-electronics', 'Elementary Electronics'),
             ('basic-elec', 'Basic Electrical Engineering'), ('spl', 'Structured Programming Language'), ('oop', 'Object Oriented Programming Language'),
             ('dsa', 'Data Structure and Algorithms'), ('database', 'Database'), ('dld', 'Digital Logic Design')]:
    add(i, n)
# ---- Section B subjects (shared ids are reused across departments)
for i, n in [('c-struct', 'Structural Analysis'), ('c-rcc', 'Reinforced Concrete Structures'), ('c-design', 'Structural Design'), ('c-geo', 'Geotechnical and Foundation Engineering'),
             ('c-hydro', 'Hydrology, Irrigation and Flood Management'), ('c-transport', 'Transportation and Highway Engineering'), ('c-water', 'Water Supply and Sanitation Engineering'),
             ('c-pcm', 'Project Planning and Construction Management'), ('comp-fund', 'Computer Fundamentals'), ('c-steel', 'Design of Steel Structures'),
             ('c-rail', 'Railway and Airport Engineering'), ('c-channel', 'Open Channel Hydraulics and River Training'), ('c-soildyn', 'Soil Dynamics and Earth Retaining Structures'),
             ('c-waste', 'Solid and Hazardous Waste Management'), ('c-socio', 'Socio-economic Aspects of Development Projects'), ('c-prof', 'Professional Practices and Communications'),
             ('c-geology', 'Engineering Geology and Geomorphology'),
             ('ind-admin', 'Industrial Administration and Management'), ('m-heat', 'Heat and Mass Transfer'), ('m-design', 'Machine Design'), ('m-thermo', 'Engineering Thermodynamics'),
             ('m-control', 'Instrumentation and Control Engineering'), ('m-mfg', 'Manufacturing Process'), ('m-power', 'Power Plant Engineering'), ('m-refrig', 'Refrigeration and Air-conditioning'),
             ('m-auto', 'Automobile Engineering'), ('m-fluid', 'Fluid Mechanics and Machineries'), ('m-theory', 'Theory of Machines'), ('m-tools', 'Machine Tools'),
             ('e-energy', 'Energy Conversion and Electrical Machines'), ('e-trans', 'Electric Transmission and Distribution System'), ('e-circuit', 'Electronic Circuit Analysis'),
             ('e-network', 'Network Analysis'), ('e-measure', 'Measurement and Instrumentation'), ('e-protect', 'Power System Protection'), ('e-bio', 'Biomedical Instrumentation'),
             ('e-analysis', 'Power System Analysis'), ('e-digital', 'Digital Electronics'), ('e-station', 'Power Station'),
             ('ch-kinetics', 'Kinetics and Reactor Design'), ('ch-control', 'Process Control and Instrumentation')]:
    add(i, n)
add('bfm', 'Basic Fluid Mechanics', 'live', 'subjects/bfm/index.html', 'Pressure, flow, pipes and channels, taught with motion, graphs and a voice teacher.')
COMMON_A = ['math1', 'math2', 'physics', 'eng-econ', 'chem', 'mechanics', 'bfm', 'som', 'pmm']
MEEC_A = ['draw-meec', 'thermal', 'elem-elec', 'elem-electronics', 'basic-elec']
def B(ids, t=None): return [dict(id=i, type=t) if t else dict(id=i) for i in ids]
DEPARTMENTS = [
 dict(id='civil', name='Civil', note='', secA=COMMON_A + ['surveying', 'engmat', 'draw-civil'],
  secB=B(['c-struct', 'c-rcc', 'c-design', 'c-geo', 'c-hydro', 'c-transport', 'c-water', 'c-pcm', 'comp-fund'], 'Compulsory') +
       B(['c-steel', 'c-rail', 'c-channel', 'c-soildyn', 'c-waste', 'c-socio', 'c-prof', 'c-geology'], 'Optional (choose 2)')),
 dict(id='mech', name='Mechanical', note='Compulsory or optional status is not yet confirmed for these subjects.', secA=COMMON_A + MEEC_A,
  secB=B(['ind-admin', 'm-heat', 'm-design', 'm-thermo', 'm-control', 'm-mfg', 'comp-fund', 'm-power', 'm-refrig', 'm-auto', 'm-fluid', 'm-theory', 'm-tools'])),
 dict(id='eee', name='Electrical & Electronic (EEE)', note='Compulsory or optional status is not yet confirmed for these subjects.', secA=COMMON_A + MEEC_A,
  secB=B(['ind-admin', 'e-energy', 'e-trans', 'e-circuit', 'e-network', 'e-measure', 'comp-fund', 'e-protect', 'e-bio', 'e-analysis', 'e-digital', 'e-station'])),
 dict(id='chem', name='Chemical', note='Partial list: only some New-syllabus Section B subjects are confirmed so far.', secA=COMMON_A + MEEC_A,
  secB=B(['ch-kinetics', 'ch-control'])),
 dict(id='cse', name='Computer (CSE)', note='CSE has its own Section A. Its Section B list is not confirmed yet.', secA=['math1', 'math2', 'physics', 'eng-econ', 'spl', 'oop', 'dsa', 'database', 'dld'], secB=[]),
]
for d in DEPARTMENTS:
    for i in d['secA'] + [x['id'] for x in d['secB']]:
        assert i in S, i
for i in S:   # which departments use each subject (shown on the cards)
    S[i]['depts'] = [d['name'] for d in DEPARTMENTS if i in d['secA'] or i in [x['id'] for x in d['secB']]]
PAPERS = [  # newest first: id, short label, long label, details
 ('2026', '2026', '2026 paper', 'Section A (New & New_CSE) · October 2025 exam · dated 07/07/2026'),
 ('oct2024', 'Oct 2024', 'October 2024', 'Section B (New Civil) · dated 19/03/2025'),
 ('apr2024', 'Apr 2024', 'April 2024', 'Section A (New) · dated 22/06/2024'),
 ('oct2023', 'Oct 2023', 'October 2023', 'Section A (New) · dated 02/12/2023'),
 ('apr2023', 'Apr 2023', 'April 2023', 'Section A (New) · dated 14/06/2023'),
 ('oct2022', 'Oct 2022', 'October 2022', 'Section A · dated 28/11/2022'),
 ('nov2021', 'Nov 2021', 'November 2021', 'Section A (New) · dated 29/11/2021'),
]
TOPICS = ['Continuity & differentiability', 'Differentiation', 'Successive differentiation', 'Mean value theorems', 'Series', 'Limits',
          'Partial derivatives', 'Maxima & minima', 'Tangent & normal', 'Curvature & pedal equations', 'Asymptotes', 'Vectors', '3D geometry']
LESSONS = [
 ('continuity-sign', 'Continuity of |x|/x (a jump you cannot cross)', 'Continuity & differentiability', [('2026', 'Q1(a)', 7)]),
 ('derivative-atan-ratio', 'Chain rule: tan\u207b\u00b9 of a trig fraction', 'Differentiation', [('2026', 'Q1(c)', 6)]),
 ('leibnitz-atan', "Leibnitz's theorem for e^(tan\u207b\u00b9x)", 'Successive differentiation', [('2026', 'Q1(b)', 7)]),
 ('rolle-piecewise', "Rolle's theorem on a road with a corner", 'Mean value theorems', [('2026', 'Q2(a)', 7)]),
 ('taylor-series', 'Taylor series of sin x (a calculator\'s trick)', 'Series', [('apr2024', 'Q2(b)', 7)]),
 ('maclaurin-logistic', 'Maclaurin series of the S-curve', 'Series', [('2026', 'Q2(b)', 7)]),
 ('limit-lhopital', "L'H\u00f4pital's rule: the height of a hole", 'Limits', [('2026', 'Q2(c)', 6)]),
 ('partial-derivatives', 'Why three partial derivatives add to zero', 'Partial derivatives', [('2026', 'Q3(a)', 7), ('oct2024', 'Q3(a)', 7), ('oct2023', 'Q3(a)', 7)]),
 ('euler-homogeneous', "Euler's theorem: zooming everything", 'Partial derivatives', [('2026', 'Q3(b)', 7)]),
 ('o24-continuity-joint', 'Continuity and differentiability at x = 1', 'Continuity & differentiability', [('oct2024', 'Q1(a)', 7)]),
 ('o24-leibnitz-xcoslog', 'Leibnitz theorem: x cos(ln x)', 'Successive differentiation', [('oct2024', 'Q1(b)', 7)]),
 ('o24-log-derivative', 'dy/dx when x^y = e^(x-y)', 'Differentiation', [('oct2024', 'Q1(c)', 6)]),
 ('o24-rolle-exp', "Rolle's theorem: x(x+3)e^(-x/2)", 'Mean value theorems', [('oct2024', 'Q2(a)', 7)]),
 ('o24-series-sin', 'Expand sin(pi/4 + x)', 'Series', [('oct2024', 'Q2(b)', 7)]),
 ('o24-limit-xlnsin', 'Limit of x ln(sin x)', 'Limits', [('oct2024', 'Q2(c)', 6)]),
 ('o24-euler-atan', "Euler's theorem: tan\u207b\u00b9[(x\u00b3 + y\u00b3)/(x + y)]", 'Partial derivatives', [('oct2024', 'Q3(b)', 7)]),
 ('o24-max-min-cubic', 'Max, min, concavity and inflection of x\u00b3 \u2212 3x\u00b2 + x \u2212 2', 'Maxima & minima', [('oct2024', 'Q3(c)', 6)]),
 ('o24-orthogonal-conics', 'Orthogonal curves: ax\u00b2 + by\u00b2 = 1 and a\u2081x\u00b2 + b\u2081y\u00b2 = 1', 'Tangent & normal', [('oct2024', 'Q4(a)', 7), ('apr2024', 'Q4(a)', 7)]),
 ('o24-cardioid-curvature', 'Radius of curvature of the cardioid r = a(1 \u2212 cos \u03b8)', 'Curvature & pedal equations', [('oct2024', 'Q4(b)', 7)]),
 ('o24-asymptotes-cubic', 'Asymptotes of a cubic with a repeated slope', 'Asymptotes', [('oct2024', 'Q4(c)', 6)]),
 ('o24-altitudes-concurrent', 'Altitudes of a triangle meet at one point', 'Vectors', [('oct2024', 'Q5(a)', 7)]),
 ('o24-plane-unit-normal', 'Unit normal to a plane and the angle between two vectors', 'Vectors', [('oct2024', 'Q5(c)', 6)]),
 ('o24-tetrahedron-volume', 'Volume of a tetrahedron by the triple product', 'Vectors', [('oct2024', 'Q6(a)', 7)]),
 ('o24-moment-three-forces', 'Moment of three forces about a point', 'Vectors', [('oct2024', 'Q6(b)', 7)]),
 ('o24-work-force-path', 'Work done by a force along a straight path', 'Vectors', [('oct2024', 'Q6(c)', 6)]),
 ('o24-direction-cosines-right-angle', 'Two lines at right angles from two direction-cosine rules', '3D geometry', [('oct2024', 'Q7(a)', 7)]),
 ('o24-line-parallel-to-planes-intersection', 'Line parallel to the ridge of two planes', '3D geometry', [('oct2024', 'Q7(b)', 7)]),
 ('o24-plane-through-line-parallel-line', 'Plane through one line, parallel to another', '3D geometry', [('oct2024', 'Q7(c)', 6)]),
 ('a24-continuity-three-pieces', 'Continuity and differentiability of a three-piece function at x = 2', 'Continuity & differentiability', [('apr2024', 'Q1(a)', 7)]),
 ('a24-leibnitz-sin-arcsin', "Leibnitz's theorem for sin(m sin\u207b\u00b9x)", 'Successive differentiation', [('apr2024', 'Q1(b)', 7)]),
 ('a24-cycloid-derivative', 'Slope of a cycloid: dy/dx from parametric equations', 'Differentiation', [('apr2024', 'Q1(c)', 6)]),
 ('a24-cauchy-mvt', "Cauchy's mean value theorem: two changes at once", 'Mean value theorems', [('apr2024', 'Q2(a)', 7)]),
 ('a24-limit-power-infinity', 'Limit of (x + e^x)^(2/x) at infinity', 'Limits', [('apr2024', 'Q2(c)', 6)]),
 ('optimization-wire', 'A wire cut into a circle and a square', 'Maxima & minima', [('2026', 'Q3(c)', 6)]),
 ('tangent-normal-curve', 'Tangent and normal: direction and axle', 'Tangent & normal', [('2026', 'Q4(a)', 7)]),
 ('astroid-pedal', 'Pedal equation: the sliding ladder', 'Curvature & pedal equations', [('2026', 'Q4(b)', 7)]),
 ('asymptotes-cubic', 'Asymptotes of a cubic curve', 'Asymptotes', [('2026', 'Q4(c)', 6)]),
 ('midpoints-quadrilateral', 'Midpoints of a quadrilateral meet at one point', 'Vectors', [('2026', 'Q5(a)', 7)]),
 ('orthonormal-vectors', 'Orthogonal unit vectors: a tilted frame', 'Vectors', [('2026', 'Q5(b)', 7), ('oct2024', 'Q5(b)', 7)]),
 ('coplanar-unit-vector', 'A direction on the roof, across a rafter', 'Vectors', [('2026', 'Q5(c)', 6)]),
 ('triple-product', 'The vector triple product, expanded', 'Vectors', [('2026', 'Q6(a)', 7)]),
 ('vectors-moment', 'Moment of two forces about a point', 'Vectors', [('2026', 'Q6(b)', 7)]),
 ('vectors-torque-axis', 'Torque about a line: the door and its hinge', 'Vectors', [('2026', 'Q6(c)', 6)]),
 ('point-line-distance', 'A drone and a cable: point-to-line distance', '3D geometry', [('2026', 'Q7(a)', 7)]),
 ('plane-perpendicular', 'A wall across a roof: the perpendicular plane', '3D geometry', [('2026', 'Q7(b)', 7)]),
 ('skew-lines-planes', 'Shortest distance and its equations', '3D geometry', [('2026', 'Q7(c)', 6)]),
 ('planes-skew-lines', 'Two pipes that never touch', '3D geometry', [('apr2023', 'Q7(c)', 7)]),
]
data = dict(
 draft=DRAFT,
 subjects=S,
 departments=DEPARTMENTS,
 math1=dict(
  papers=[dict(id=a, short=b, label=c, info=d) for a, b, c, d in PAPERS],
  topics=TOPICS,
  lessons=[dict(folder=f, title=t, topic=tp, qs=[list(q) for q in qs]) for f, t, tp, qs in LESSONS]))
for f, *_ in LESSONS:
    assert os.path.exists(os.path.join(ROOT, 'lessons', 'math1', f, 'lesson.html')), f
for l in LESSONS:
    assert l[2] in TOPICS, l
# ---- Basic Fluid Mechanics (subject id bfm; lessons live in lessons/bfm/)
BFM_PAPERS = [('2026', '2026', '2026 paper', 'Section A (Old & New) \u00b7 October 2025 exam \u00b7 dated 29/06/2026')]
BFM_PARTS = {1: 'abc', 2: 'ab', 3: 'ab', 4: 'ab', 5: 'ab', 6: 'abc', 7: 'ab'}   # which sub-parts each question has (answer any 5 of 7)
BFM_TOPICS = ['Fluid properties & flow types', 'Pressure & manometers', 'Hydrostatic force on surfaces', 'Relative equilibrium', 'Orifice flow', 'Jets & impulse', 'Flow measurement',
              'Pipe flow & losses', 'Dimensional analysis', 'Open channel flow', 'Compressible flow']
BFM_LESSONS = [
 ('manometer-oil-mercury', 'U-tube manometer: oil above, mercury below', 'Pressure & manometers', [('2026', 'Q2(b)', 8)]),
 ('triangular-notch', 'Triangular notch: add up thin strips of flow', 'Flow measurement', [('2026', 'Q6(b)', 7)]),
 ('orifice-coefficient', 'Orifice under 12 m head: the coefficient of discharge', 'Orifice flow', [('2026', 'Q5(a)', 8)]),
 ('pascal-wedge', 'Pressure is the same in all directions: the tiny wedge', 'Fluid properties & flow types', [('2026', 'Q1(a)', 6)]),
 ('flow-types-definitions', 'Ideal, steady, uniform and turbulent flow', 'Fluid properties & flow types', [('2026', 'Q1(b)', 6)]),
 ('gas-holder-pressure', 'Gas holder: pressure under the piston and at B', 'Pressure & manometers', [('2026', 'Q1(c)', 8)]),
 ('pump-jet-power', 'Pump and free jet: power required', 'Pressure & manometers', [('2026', 'Q2(a)', 12)]),
 ('rotating-fluid-paraboloid', 'Spinning liquid: the surface is a paraboloid', 'Relative equilibrium', [('2026', 'Q3(a)', 10)]),
 ('rotating-closed-vessel', 'Closed spinning cylinder: air reaches the base centre', 'Relative equilibrium', [('2026', 'Q3(b)', 10)]),
 ('hinged-gate-weight', 'Hinged gate at 45 degrees held by a weight', 'Hydrostatic force on surfaces', [('2026', 'Q4(a)', 8)]),
 ('jet-moving-vane', 'Jet on a moving curved vane: force and efficiency', 'Jets & impulse', [('2026', 'Q4(b)', 12)]),
 ('pipe-loss-reservoir', 'Reservoir and long pipe: friction factor by iteration', 'Pipe flow & losses', [('2026', 'Q5(b)', 12)]),
 ('pitot-static-tube', 'Pitot-static tube: sketch and principle', 'Flow measurement', [('2026', 'Q6(a)', 3)]),
 ('dimensional-pump', 'Dimensionless groups of an axial flow pump', 'Dimensional analysis', [('2026', 'Q6(c)', 10)]),
 ('open-channel-economical', 'Most economical trapezoidal channel', 'Open channel flow', [('2026', 'Q7(a)', 10)]),
 ('compressible-nozzle-flow', 'Converging nozzle: mass flow and choking', 'Compressible flow', [('2026', 'Q7(b)', 10)]),
]
S['som'].update(status='live', href='subjects/som/index.html')
data['bfm'] = dict(papers=[dict(id=a, short=b, label=c, info=d) for a, b, c, d in BFM_PAPERS], parts={str(k): v for k, v in BFM_PARTS.items()}, topics=BFM_TOPICS,
                   lessons=[dict(folder=f, title=t, topic=tp, qs=[list(q) for q in qs]) for f, t, tp, qs in BFM_LESSONS])
for f, *_ in BFM_LESSONS:
    assert os.path.exists(os.path.join(ROOT, 'lessons', 'bfm', f, 'lesson.html')), f
for l in BFM_LESSONS:
    assert l[2] in BFM_TOPICS, l
# ---- Strength of Materials (subject id som)
data['som'] = dict(papers=[dict(id='2024', short='Oct 2024', label='Oct 2024 paper', info='Section A (Old & New) \u00b7 dated 16/03/2025 \u00b7 answer any 8 of 10')], parts={str(i): '-' for i in range(1, 11)}, topics=['Beam diagrams', 'Stress transformation', 'Deflection', 'Stresses in beams', 'Columns', 'Joints and pressure vessels', 'Springs', 'Welding', 'Material properties'],
    lessons=[dict(folder='beam-overhang-sfd-bmd', title='Overhanging beam: AFD, SFD and BMD', topic='Beam diagrams', qs=[['2024', 'Q1', 12.5]]),
             dict(folder='principal-stress', title='Principal stresses and maximum shear', topic='Stress transformation', qs=[['2024', 'Q2', 12.5]]),
             dict(folder='cantilever-elastic-curve', title='Cantilever: elastic curve, slope and deflection', topic='Deflection', qs=[['2024', 'Q3', 12.5]]),
             dict(folder='box-beam-bending', title='Box beam: bending stress at A and B', topic='Stresses in beams', qs=[['2024', 'Q4', 12.5]]),
             dict(folder='t-beam-glue-shear', title='T beam: shear stress in the glue', topic='Stresses in beams', qs=[['2024', 'Q5', 12.5]]),
             dict(folder='column-buckling', title='Fixed column: allowable load against buckling', topic='Columns', qs=[['2024', 'Q6', 12.5]]),
             dict(folder='boiler-riveted-joint', title='Boiler joint: hoop stress and rivet shear', topic='Joints and pressure vessels', qs=[['2024', 'Q7', 12.5]]),
             dict(folder='helical-spring', title='Helical spring: turns, stiffness and torque', topic='Springs', qs=[['2024', 'Q8', 12.5]]),
             dict(folder='weld-defects', title='Defects in welds', topic='Welding', qs=[['2024', 'Q9', 12.5]]),
             dict(folder='resilience-yield-rod', title='Steel rod: yield strength, elongation, diameter', topic='Material properties', qs=[['2024', 'Q10', 12.5]])])
data['som']['papers'].insert(0, dict(id='2025', short='Oct 2025', label='Oct 2025 paper', info='Section A (Old & New) · dated 01/07/2026 · answer any 8 of 10'))
data['som']['papers'].append(dict(id='book', short='Book', label='Text book problems', info='Pytel and Singer, Strength of Materials, 4th edition'))
data['som']['topics'].append('Simple stress')
data['som']['lessons'] += [dict(folder=f, title=t, topic='Simple stress', qs=[['book', q, 0]]) for f, t, q in [
    ('p101-stepped-bar', 'Bar of three metals', 'P101'), ('p102-truss-members', 'Truss member stresses', 'P102'), ('p103-hanging-block', 'Safe weight on two bars', 'P103')]]
data['bfm']['papers'] += [{'id': 'apr2024', 'short': 'Apr 2024', 'label': 'Apr 2024 paper', 'info': 'Section A (Old & New) · dated 05/06/2024 · answer any 5 of 7', 'parts': {'1': 'abc', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': 'abc', '7': 'abc'}}, {'id': 'oct2023', 'short': 'Oct 2023', 'label': 'Oct 2023 paper', 'info': 'Section A (Old & New) · dated 29/11/2023 · answer any 5 of 7', 'parts': {'1': 'abc', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'abc', '6': 'ab', '7': 'ab'}}, {'id': 'apr2023', 'short': 'Apr 2023', 'label': 'Apr 2023 paper', 'info': 'Section A (Old & New) · dated 12/06/2023 · answer any 5 of 7', 'parts': {'1': 'abc', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': 'abc', '7': 'ab'}}]
data['bfm']['papers'] += [{'id': 'oct2022', 'short': 'Oct 2022', 'label': 'Oct 2022 paper', 'info': 'Section A (Old & New) · dated 26/11/2022 · answer any 5 of 7', 'parts': {'1': 'abc', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'abc', '6': 'ab', '7': 'ab'}}, {'id': 'apr2022', 'short': 'Apr 2022', 'label': 'Apr 2022 paper', 'info': 'Section A (Old & New) · dated 21/05/2022 · answer any 5 of 7', 'parts': {'1': 'abc', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': 'abc', '7': 'ab'}}, {'id': 'nov2021', 'short': 'Nov 2021', 'label': 'Nov 2021 paper', 'info': 'Section A (Old & New) · dated 27/11/2021 · answer any 5 of 7', 'parts': {'1': 'ab', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': '-', '7': 'ab'}}, {'id': 'oct2019', 'short': 'Oct 2019', 'label': 'Oct 2019 paper', 'info': 'Section A (Old & New) · dated 19/10/2019 · answer any 5 of 7 · Q1 to Q3 only', 'parts': {'1': 'ab', '2': 'ab', '3': 'ab'}}]
open(os.path.join(ROOT, 'assets', 'catalog.js'), 'w').write('/* generated by tools/build_catalog.py */\nwindow.AMIE = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
print(len(LESSONS), 'math1 lessons and', len(BFM_LESSONS), 'bfm lessons in catalog')
