#!/usr/bin/env python3
"""Writes assets/catalog.js (all subjects, papers and lessons shown on the home and subject pages).
To add a lesson: add a line to LESSONS (folder, short title, topic, [(paper_id, 'Qn(x)', marks)]). To add a subject: add it to SUBJECTS
and create subjects/<id>/index.html (copy subjects/math1/index.html and point it at the new subject's data). Run from the repo root."""
import json, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SUBJECTS = [
 dict(id='math1', name='Mathematics-I', status='live', href='subjects/math1/index.html', blurb='Calculus, vectors and 3D geometry, taught with motion, 3D and a voice teacher.'),
 dict(id='math2', name='Mathematics-II', status='soon', blurb='Differential equations, series and transforms.'),
 dict(id='physics', name='Physics', status='soon', blurb='Waves, optics, electricity and modern physics.'),
 dict(id='chem', name='Chemistry', status='soon', blurb='Reactions, bonding and materials.'),
 dict(id='mech', name='Engineering Mechanics', status='soon', blurb='Forces, equilibrium and motion.'),
]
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
 ('optimization-wire', 'A wire cut into a circle and a square', 'Maxima & minima', [('2026', 'Q3(c)', 6)]),
 ('tangent-normal-curve', 'Tangent and normal: direction and axle', 'Tangent & normal', [('2026', 'Q4(a)', 7)]),
 ('astroid-pedal', 'Pedal equation: the sliding ladder', 'Curvature & pedal equations', [('2026', 'Q4(b)', 7)]),
 ('asymptotes-cubic', 'Asymptotes of a cubic curve', 'Asymptotes', [('2026', 'Q4(c)', 6)]),
 ('midpoints-quadrilateral', 'Midpoints of a quadrilateral meet at one point', 'Vectors', [('2026', 'Q5(a)', 7)]),
 ('orthonormal-vectors', 'Orthogonal unit vectors: a tilted frame', 'Vectors', [('2026', 'Q5(b)', 7)]),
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
 subjects=SUBJECTS,
 math1=dict(
  papers=[dict(id=a, short=b, label=c, info=d) for a, b, c, d in PAPERS],
  topics=TOPICS,
  lessons=[dict(folder=f, title=t, topic=tp, qs=[list(q) for q in qs]) for f, t, tp, qs in LESSONS]))
for f, *_ in LESSONS:
    assert os.path.exists(os.path.join(ROOT, 'lessons', 'math1', f, 'lesson.html')), f
for l in LESSONS:
    assert l[2] in TOPICS, l
open(os.path.join(ROOT, 'assets', 'catalog.js'), 'w').write('/* generated by tools/build_catalog.py */\nwindow.AMIE = ' + json.dumps(data, ensure_ascii=False, indent=1) + ';\n')
print(len(LESSONS), 'lessons in catalog')
