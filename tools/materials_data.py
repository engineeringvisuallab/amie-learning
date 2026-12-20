#!/usr/bin/env python3
"""Engineering Materials (subject id engmat) data (single source): papers, topics, lessons (catalog) and the PRINTED questions.
Each question part is the HTML of the exam card exactly as printed: label, wording, marks in the right margin.
Used by tools/build_materials.py (writes assets/questions_engmat.js and patches assets/catalog.js).
Solutions (lessons) come later: add them to LESSONS (folder, title, topic, [(paper, 'Qn(x)', marks)])."""

def part(label, body, marks, subs=''):
    return '<div class="exr"><div class="exb"><b class="exl">%s</b>%s%s</div><span class="exm">(%s)</span></div>' % (label, body, subs, marks)
def sub(label, body, marks=None):
    m = '<span class="exm">(%s)</span>' % marks if marks else ''
    return '<div class="exs"><div><b class="exl">%s</b>%s</div>%s</div>' % (label, body, m)
def tbl(head, rows, cap=''):
    th = ''.join('<th style="border:1px solid #444;padding:1px 10px;text-align:center">%s</th>' % h for h in head)
    tr = ''.join('<tr>' + ''.join('<td style="border:1px solid #444;padding:1px 10px;text-align:center">%s</td>' % c for c in r) + '</tr>' for r in rows)
    c = '<div style="text-align:center;font-weight:700;margin-top:6px">%s</div>' % cap if cap else ''
    return c + '<div style="overflow-x:auto"><table style="border-collapse:collapse;margin:4px auto;line-height:1.5;font-size:15px"><tr>%s</tr>%s</table></div>' % (th, tr)
def g(x): return x  # readability helper

PAPERS = [
 dict(id='oct2024', short='Oct 2024', label='October 2024',
      info='Section A (Old & New) \u00b7 dated 22/03/2025 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'ab', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': 'ab', '7': '-'}),
 dict(id='apr2023', short='Apr 2023', label='April 2023',
      info='Section A (Old & New) \u00b7 dated 24/06/2023 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'abc', '2': 'abc', '3': 'abc', '4': 'ab', '5': 'ab', '6': 'ab', '7': '-'}),
]
TOPICS = ['Cement, lime and hydration', 'Aggregates and gradation', 'Concrete: workability and strength',
          'Concrete mix design (ACI)', 'Corrosion and ferrocement', 'Timber', 'Bricks and kilns',
          'Plastics, rubber, paint and glass', 'Bituminous and other materials']
LESSONS = [   # (folder, title, topic, [(paper, 'Qn(x)', marks)])  -- extended as lessons are built
 ('corrosion-reinforcement', 'Corrosion: causes, factors and how steel rusts inside concrete', 'Corrosion and ferrocement', [('oct2024', 'Q1(a)', 10)]),
 ('timber-defects-preservation', 'Timber: shakes, knots, rind gall and methods of preservation', 'Timber', [('oct2024', 'Q1(b)', 10)]),
 ('ferrocement-slab-repair', 'Ferrocement: advantages and repair of a spalled slab', 'Corrosion and ferrocement', [('oct2024', 'Q2(a)', 10)]),
 ('concrete-strength-factors', 'Strength of concrete: effect of age, curing and water/cement ratio', 'Concrete: workability and strength', [('oct2024', 'Q2(b)', 10), ('apr2023', 'Q4(b)', 10)]),
 ('cement-compounds', 'Portland cement compounds C3S, C2S, C3A, C4AF: functions and hydration rate', 'Cement, lime and hydration', [('oct2024', 'Q3(a)', 10)]),
 ('cement-types-compared', 'Types of cement compared: PCC, OPC, rapid hardening, quick setting, high early strength, low heat', 'Cement, lime and hydration', [('oct2024', 'Q3(b)', 10), ('apr2023', 'Q1(b)', 8)]),
 ('blended-aggregate-fm-cc-cu', 'Blended aggregate 2:4:6: combined gradation, FM, Cc and Cu', 'Aggregates and gradation', [('oct2024', 'Q4(a)', 10)]),
 ('plastics-building-material', 'Plastics as a building material: properties, shortcomings, thermoplastics and thermosetting plastics', 'Plastics, rubber, paint and glass', [('oct2024', 'Q4(b)', 10), ('apr2023', 'Q2(b)', 8)]),
]

CONFIRM = [
 'Apr 2023 pages are a phone scan with a watermark: Q1(a) "cement", Q2(b) "thermoplastics and thermo-setting plastics", Q3(a) "common defects in painting", Q6(a) "15 in x 15 in column" and "ACI 211.1 Method" were partly hidden and are read from context',
 'Apr 2023 Q5(a): the Specification column has values only at 25 mm (98), 9.5 mm (45) and 2.36 mm (6); the mix ratio is to be found from these three',
 'Oct 2024 Q6(a): printed "Find Aggregate (OD)" (kept as printed; it means Fine Aggregate)',
 'Oct 2024 Q1(a): printed "process that leads of corrosion" (kept as printed)',
 'Apr 2023 Q4 sieve size column: 35 mm (Oct 2024 paper prints 38 mm)',
 'Repeated questions: Oct 2024 Q4(b) = Apr 2023 Q2(b); Oct 2024 Q5(a) = Apr 2023 Q4(a); Oct 2024 Q2(b) = Apr 2023 Q4(b); Oct 2024 Q5(b) (painting defects) and Q1(a) (corrosion) overlap Apr 2023 Q3(a) and Q2(a); Oct 2024 Q3(b)(i) overlaps Apr 2023 Q1(b)',
]

Q = {'oct2024': {}, 'apr2023': {}}  # more papers are added at the end of this file
def q(p, k, m, html): Q[p][k] = (m, html)

# ===== October 2024 (paper dated 22/03/2025)
P = 'oct2024'
q(P, 'Q1(a)', 10, part('1. (a)', 'What are the causes of corrosion? Why is corrosion prevention important? Briefly explain the factors that affect the corrosion process. Briefly describe the process that leads of corrosion of the reinforcement in concrete.', 10))
q(P, 'Q1(b)', 10, part('(b)', 'Briefly describe shakes, knots, and rind gall defects in timber. Describe the methods that are used for preservation of timber.', 10))
q(P, 'Q2(a)', 10, part('2. (a)', 'Write down the advantages of ferrocement. Explain the process of repairing a concrete slab with spalling using ferrocement. Show neat sketches.', 10))
q(P, 'Q2(b)', 10, part('(b)', 'Discuss the effects of age of concrete, curing, and water/cement ratio on strength of concrete.', 10))
q(P, 'Q3(a)', 10, part('3. (a)', 'Explain the functions of the mineral constituents (C<sub>3</sub>A, C<sub>3</sub>S, C<sub>2</sub>S, and C<sub>4</sub>AF) of Portland Cement. Show neat sketches to demonstrate hydration rate of these constituents.', 10))
q(P, 'Q3(b)', 10, part('(b)', 'Differentiate between the following:', 10,
    sub('(i)', 'Portland composite cement and ordinary Portland cement') + sub('(ii)', 'Rapid hardening cement and quick setting cement')))
SIEVE_O24 = [['50', '100', '-', '-'], ['38', '100', '-', '100'], ['25', '95', '100', '98'], ['19', '89', '55', '88'], ['9.5', '50', '15', '60'],
             ['4.76', '10', '5', '32'], ['2.36', '2', '2', '10'], ['1.18', '2', '0', '6'], ['0.6', '0', '0', '2'], ['0.3', '0', '0', '0']]
q(P, 'Q4(a)', 10, part('4. (a)', 'Aggregate A, B, and C are mixed at a ratio of 2:4:6 to obtain a blended aggregate to meet the specification. Estimate the Fineness Modulus (FM) of the combined aggregate. Also, determine the coefficient of curvature and coefficient of uniformity of the combined aggregate.', 10,
    tbl(['Sieve Size (mm)', 'Aggregate A', 'Aggregate B', 'Aggregate C'], SIEVE_O24, 'Percent passing')))
q(P, 'Q4(b)', 10, part('(b)', 'Describe properties and shortcomings of plastics as a building material. Compare thermoplastics and thermo-setting plastics.', 10))
q(P, 'Q5(a)', 10, part('5. (a)', 'Discuss the effects of water content, aggregate type and gradation, and aggregate/cement ratio on workability of concrete.', 10))
q(P, 'Q5(b)', 10, part('(b)', 'Briefly describe common defects in painting. Write down the functions of Silica, Sodium and Lime in glass.', 10))
q(P, 'Q6(a)', 15, part('6. (a)', 'The quantities of ingredients for specific aggregates characteristics and strength requirements of a non-air-entrained concrete are obtained using ACI Method of mix design without considering any admixture. The ingredients are water: 179 kg/m<sup>3</sup>, cement: 425 kg/m<sup>3</sup>, Find Aggregate (OD): 720 kg/m<sup>3</sup>, Coarse Aggregate (OD): 1050 kg/m<sup>3</sup>, and volume of entrapped air: 1.5%.', 15,
    tbl(['Fine Aggregate', 'Coarse Aggregate'], [['Moisture content: 4.5', 'Moisture content: 1.5'], ['Absorption capacity: 2.5', 'Absorption capacity: 2.0'],
        ['Dry-rodded unit weight: 1500 kg/m<sup>3</sup>', 'Dry-rodded unit weight: 1600 kg/m<sup>3</sup>'], ['Loose density: 1300 kg/m<sup>3</sup>', 'Loose density: 1400 kg/m<sup>3</sup>']])
    + sub('(i)', 'Find the volumetric mix ratio of the concrete in field condition (loose condition).')
    + sub('(ii)', 'Determine the amount of cement (in No. of bags), aggregates (in tonnes), and water (in liter) required to cast a 25 ft. long beam (15 &times; 24 in.) after adjusting for aggregate moisture.')))
q(P, 'Q6(b)', 5, part('(b)', 'Write down the relative advantages and disadvantages of the intermittent kiln and Hoffman kiln for brick manufacturing processes.', 5))
q(P, 'Q7', 20, part('7.', 'Write short notes on the following:', 20,
    sub('(i)', 'Minimum void method of concrete mix design') + sub('(ii)', 'Water seasoning of timber') + sub('(iii)', 'Bleeding of concrete')
    + sub('(iv)', 'Bulking of sand') + sub('(v)', 'Natural rubber')))

# ===== April 2023 (paper dated 24/06/2023)
P = 'apr2023'
q(P, 'Q1(a)', 8, part('1. (a)', 'Differentiate between false setting and flash setting of cement. Explain the reason for adding gypsum to OPC.', 8))
q(P, 'Q1(b)', 8, part('(b)', 'Differentiate between the following:', 8,
    sub('(i)', 'High early strength cement and ordinary Portland cement') + sub('(ii)', 'Low heat of hydration cement and ordinary Portland cement')))
q(P, 'Q1(c)', 4, part('(c)', 'Write short notes on hydration of cement', 4))
q(P, 'Q2(a)', 8, part('2. (a)', 'What are the causes of corrosion? Briefly explain corrosion prevention measures.', 8))
q(P, 'Q2(b)', 8, part('(b)', 'Describe properties and shortcomings of plastics as a building material. Compare thermoplastics and thermo-setting plastics.', 8))
q(P, 'Q2(c)', 4, part('(c)', 'Define hydraulicity. Describe the factors that affect the hydraulicity of lime.', 4))
q(P, 'Q3(a)', 8, part('3. (a)', 'Briefly describe common defects in painting.', 8))
q(P, 'Q3(b)', 8, part('(b)', 'Write down the steps of repairing a damp wall with ferrocement. Show neat sketches.', 8))
q(P, 'Q3(c)', 4, part('(c)', 'Describe the properties and uses of rubber.', 4))
q(P, 'Q4(a)', 10, part('4. (a)', 'Discuss the effects of water content, aggregate type and gradation, and aggregate/cement ratio on workability of concrete.', 10))
q(P, 'Q4(b)', 10, part('(b)', 'Discuss the effects of age of concrete, curing, and water/cement ratio on strength of concrete.', 10))
SIEVE_A23 = [['50', '100', '-', '-', ''], ['35', '100', '-', '100', '-'], ['25', '95', '100', '98', '98'], ['19', '89', '55', '88', '-'], ['9.5', '50', '15', '60', '45'],
             ['4.76', '10', '5', '32', '-'], ['2.36', '2', '2', '10', '6'], ['1.18', '2', '0', '6', '-'], ['0.6', '0', '0', '2', '-'], ['0.3', '0', '0', '0', '-']]
q(P, 'Q5(a)', 10, part('5. (a)', 'Determine the mix ratio of Aggregates A, B, and C to obtain the aggregate blend to meet the specification. Estimate the Fineness Modulus (FM) of the combined aggregate.', 10,
    tbl(['Sieve Size (mm)', 'Aggregate A', 'Aggregate B', 'Aggregate C', 'Specification'], SIEVE_A23, 'Percent passing')))
q(P, 'Q5(b)', 10, part('(b)', 'Describe the functions of silica, alumina, lime, iron oxides and magnesia in burnt clay bricks.', 10))
T6 = (
 tbl(['Specified compressive strength, f&prime;<sub>c</sub>, MPa', 'Required average compressive strength, f&prime;<sub>cr</sub>, MPa'],
     [['Less than 21', 'f&prime;<sub>c</sub> + 7.0'], ['21 to 35', 'f&prime;<sub>c</sub> + 8.5'], ['Over 35', '1.10 f&prime;<sub>c</sub> + 5.0']],
     'Table 1: Required average compressive strength when data are not available to establish a standard deviation')
 + tbl(['Compressive strength at 28 days, MPa', 'Non-air-entrained concrete', 'Air-entrained concrete'],
     [['45', '0.38', '0.30'], ['40', '0.42', '0.34'], ['35', '0.47', '0.39'], ['30', '0.54', '0.45'], ['25', '0.61', '0.52'], ['20', '0.69', '0.60'], ['15', '0.79', '0.70']],
     'Table 2: Relationship between water to cement ratio and compressive strength of concrete (water-cementitious materials ratio by mass)')
 + tbl(['Concrete construction', 'Slump, mm (in.) Maximum', 'Slump, mm (in.) Minimum'],
     [['Reinforced foundation walls and footings', '75 (3)', '25 (1)'], ['Plain footings, caissons, and substructure walls', '75 (3)', '25 (1)'],
      ['Beams and reinforced walls', '100 (4)', '25 (1)'], ['Building columns', '100 (4)', '25 (1)'], ['Pavements and slabs', '75 (3)', '25 (1)'], ['Mass concrete', '75 (3)', '25 (1)']],
     'Table 3: Recommended slumps for various types of construction')
 + tbl(['Slump, mm', '9.5 mm', '12.5 mm', '19 mm', '25 mm', '37.5 mm', '50 mm', '75 mm', '150 mm'],
     [['25 to 50', '207', '199', '190', '179', '166', '154', '130', '113'], ['75 to 100', '228', '216', '205', '193', '181', '169', '145', '124'],
      ['150 to 175', '243', '228', '216', '202', '190', '178', '160', '-'], ['Approx. entrapped air, %', '3', '2.5', '2', '1.5', '1', '0.5', '0.3', '0.2']],
     'Table 4 (non-air-entrained part): Approximate mixing water, kg per m<sup>3</sup> of concrete, for indicated nominal maximum sizes of aggregate')
 + tbl(['Nominal max. size of aggregate, mm (in.)', 'FM 2.40', 'FM 2.60', 'FM 2.80', 'FM 3.00'],
     [['9.5 (3/8)', '0.50', '0.48', '0.46', '0.44'], ['12.5 (1/2)', '0.59', '0.57', '0.55', '0.53'], ['19 (3/4)', '0.66', '0.64', '0.62', '0.60'], ['25 (1)', '0.71', '0.69', '0.67', '0.65'],
      ['37.5 (1 1/2)', '0.75', '0.73', '0.71', '0.69'], ['50 (2)', '0.78', '0.76', '0.74', '0.72'], ['75 (3)', '0.82', '0.80', '0.78', '0.76'], ['150 (6)', '0.87', '0.85', '0.83', '0.81']],
     'Table 5: Bulk volume of dry-rodded coarse aggregate per unit volume of concrete, for different fineness moduli of fine aggregate'))
q(P, 'Q6(a)', 15, part('6. (a)', 'Amount of ingredients for a non-air-entrained concrete mix is to be designed for a 15&Prime; &times; 15&Prime; column with characteristic strength 32 MPa at 28 days. Maximum allowable slump is 38 mm and Maximum allowable w/c ratio is 0.4. Also, use a water reducing admixture, which can reduce 10% of water demand at a dose of 5 ml/kg cement. Use ACI 211.1 Method and Tables 1-5 with the following data:', 15,
    '<div style="margin:4px 0 0 2.4em"><b>Cement:</b> Portland Composite Cement with specific gravity 2.90<br><b>Coarse Aggregate:</b> Maximum Size: 25 mm; Bulk Specific Gravity (oven-dry): 2.62; Dry-rodded Unit Weight: 1650 kg/m<sup>3</sup><br><b>Fine Aggregate:</b> Fineness Modulus: 2.70; Bulk Specific Gravity (oven-dry): 2.68; Dry-rodded Unit Weight: 1580 kg/m<sup>3</sup></div>'
    '<div style="margin-top:6px">Determine the following:</div>'
    + sub('(i)', 'Required average strength') + sub('(ii)', 'Mass of oven-dry aggregates in kg/m<sup>3</sup>.') + sub('(iii)', 'Amount of water, cement, and admixture for 1 m<sup>3</sup> of concrete.')
    + sub('(iv)', 'Mix ratio on oven-dry weight basis and w/c ratio.')
    + '<details style="margin-top:8px"><summary>Tables 1-5 for Question 6(a) (as printed on the paper)</summary>' + T6 + '</details>'))
q(P, 'Q6(b)', 5, part('(b)', 'State the characteristics of open graded, uniform graded, and gap graded aggregates. Also draw their typical gradation curves.', 5))
q(P, 'Q7', 20, part('7.', 'Write short notes on the following:', 20,
    sub('(i)', 'Bituminous materials') + sub('(ii)', 'Artificial seasoning methods.') + sub('(iii)', 'Varnishes')
    + sub('(iv)', 'Ductile and brittle materials') + sub('(v)', 'Plywood')))

# =====================================================================
# More papers added from Materials_Board_Questions_from_book.pdf (owner's book scan).
# Rule: question first, exactly as printed. Where the scan cuts the marks off, the card shows NO marks
# (show=False); the number kept in the data is only an estimate so each paper still adds up to 140.
# =====================================================================
def pt(label, body, marks, subs='', show=True, disp=None):
    if show:
        return part(label, body, disp or marks, subs)
    return '<div class="exr"><div class="exb"><b class="exl">%s</b>%s%s</div></div>' % (label, body, subs)
def qa(P, k, marks, label, body, subs='', show=True, disp=None):
    Q[P][k] = (marks, pt(label, body, marks, subs, show, disp))
def I(label, body): return sub(label, body)
def PCT(rows, head):
    return tbl(head, rows, 'Percent passing')
def DATE(s): return 'Section A \u00b7 dated %s \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7' % s

_NEW = [
 dict(id='oct2023', short='Oct 2023', label='October 2023', info=DATE('10/12/2023'),
      parts={'1': 'ab', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': 'ab', '7': '-'}),
 dict(id='oct2022', short='Oct 2022', label='October 2022', info=DATE('07/12/2022'),
      parts={'1': 'abc', '2': 'abc', '3': 'ab', '4': 'abc', '5': 'abc', '6': 'abc', '7': '-'}),
 dict(id='apr2022', short='Apr 2022', label='April 2022', info=DATE('01/06/2022'),
      parts={'1': 'ab', '2': 'ab', '3': 'ab', '4': 'abc', '5': 'ab', '6': 'ab', '7': '-'}),
 dict(id='nov2021', short='Nov 2021', label='November 2021', info=DATE('08/12/2021'),
      parts={'1': 'ab', '2': 'ab', '3': 'ab', '4': 'ab', '5': 'ab', '6': 'ab', '7': '-'}),
 dict(id='oct2019', short='Oct 2019', label='October 2019', info=DATE('06/11/2019'),
      parts={'1': 'abc', '2': 'ab', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': '-'}),
 dict(id='apr2019', short='Apr 2019', label='April 2019', info=DATE('15/05/2019'),
      parts={'1': 'abc', '2': 'ab', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': '-'}),
 dict(id='oct2018', short='Oct 2018', label='October 2018', info=DATE('19/11/2018'),
      parts={'1': 'ab', '2': 'abc', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': '-'}),
 dict(id='apr2018', short='Apr 2018', label='April 2018', info=DATE('05/05/2018'),
      parts={'1': 'ab', '2': 'abc', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': '-'}),
]
_ORDER = ['oct2024', 'oct2023', 'apr2023', 'oct2022', 'apr2022', 'nov2021', 'oct2019', 'apr2019', 'oct2018', 'apr2018']
_by = dict((p['id'], p) for p in PAPERS)
for _p in _NEW: _by[_p['id']] = _p
PAPERS = [_by[i] for i in _ORDER]
for _p in _NEW: Q[_p['id']] = {}

CRS = 'Size of the coarse aggregate = 3/4 to 1 inch'
FNS = 'Size of the fine aggregate = 3/16 to 1/4 inch'
def VOIDS(vc, vf, extra_c, extra_f, cap_c='Voids in the coarse aggregate', cap_f='Voids in the fine aggregate'):
    return ('<div style="margin:4px 0 0 2.4em">%s = %s<br>%s = %s<br>%s<br>%s</div>' % (cap_c, vc, cap_f, vf, CRS, FNS)
            + '<div style="margin-top:4px">Allow an excess of %s for cement and %s for fine aggregate. Ordinary Portland cement is to be used.</div>' % (extra_c, extra_f))
SIEVE_RET = [['25.0 mm (1 in)', '0'], ['19.0 mm (3/4 in)', '5'], ['12.5 mm (1/2 in)', '40'], ['9.5 mm (3/8 in)', '70'], ['4.75 mm (No. 4)', '95'], ['2.36 mm (No. 8)', '100']]

# ===== October 2023 (paper dated 10/12/2023)
P = 'oct2023'
qa(P, 'Q1(a)', 10, '1. (a)', 'Explain the functions of the mineral constituents (C<sub>3</sub>A, C<sub>3</sub>S, C<sub>2</sub>S, and C<sub>4</sub>AF) of Portland Cement. Show neat sketches to demonstrate hydration rate of these constituents.')
qa(P, 'Q1(b)', 10, '(b)', 'Differentiate between the following:', I('(i)', 'Portland composite cement and ordinary Portland cement') + I('(ii)', 'Rapid hardening cement and quick setting cement'))
qa(P, 'Q2(a)', 10, '2. (a)', 'What are the causes of corrosion? Briefly describe the process that leads to corrosion of the reinforcement in concrete. In designing a pile section, size of the main reinforcement is found to be 25 mm. It is suggested to add sacrificial thickness to avoid corrosion in the reinforcement. Find the diameter of the reinforcement to be provided if the design life is (i) 10 years, and (ii) 50 years. Comment on the obtained results. Consider the rate of corrosion to be 0.025 mm/yrs.')
qa(P, 'Q2(b)', 10, '(b)', 'Briefly describe shakes, knots and rind gall defects in timber. Describe the methods that are used for preservation of timber.')
qa(P, 'Q3(a)', 10, '3. (a)', 'Write down the advantages of ferrocement. Explain the process of repairing a concrete slab with spalling using ferrocement. Show neat sketches.')
qa(P, 'Q3(b)', 10, '(b)', 'Briefly describe common defects in painting. Write down the functions of Silica, Sodium and Lime in glass.')
qa(P, 'Q4(a)', 10, '4. (a)', 'Discuss the effects of water content, aggregate type and gradation, and aggregate/cement ratio on workability of concrete.')
qa(P, 'Q4(b)', 10, '(b)', 'Discuss the effects of age of concrete, curing and water/cement ratio on the strength of concrete.')
qa(P, 'Q5(a)', 10, '5. (a)', 'Aggregate A, B, and C are mixed at a ratio of 2:4:6 to obtain a blended aggregate, blend to meet the specification. Estimate the Fineness Modulus (FM) of the combined aggregate. Also, determine the coefficient of curvature and coefficient of uniformity of the combined aggregate.',
   PCT(SIEVE_O24, ['Sieve Size (mm)', 'Aggregate A', 'Aggregate B', 'Aggregate C']))
qa(P, 'Q5(b)', 10, '(b)', 'Describe properties and shortcomings of plastic as a building material. Compare thermoplastics and thermo-setting plastics.')
qa(P, 'Q6(a)', 15, '6. (a)', 'Quantities of ingredients for specific aggregates characteristics and strength requirements of a concrete mix are obtained using ACI Method of mix design. The ingredients are: water: 185 kg/m<sup>3</sup>, cement: 425 kg/m<sup>3</sup>, Find Aggregate (OD): 785 kg/m<sup>3</sup>, and Coarse Aggregate (OD): 1050 kg/m<sup>3</sup>. Upon testing the aggregates available for casting a 100 ft &times; 80 ft basement slab (12-inch thick), the following data were obtained.',
   tbl(['Coarse Aggregate', 'Fine Aggregate'], [['Absorption Capacity: 1.5%', 'Absorption Capacity: 4.5%'], ['Moisture Content: 2.2%', 'Moisture Content: 3.0%'],
        ['OD Unit Weight: 1600 kg/m<sup>3</sup>', 'OD Unit Weight: 1550 kg/m<sup>3</sup>']])
   + '<div style="margin-top:6px">Determine the amount of cement (in no. of bags), aggregates (in tonnes), and water (in liter) that will be required to cast the basement slab.</div>')
qa(P, 'Q6(b)', 5, '(b)', 'Describe various types of defects in bricks.')
qa(P, 'Q7', 20, '7.', 'Write short notes on the following:',
   I('(a)', 'Qualities required for bitumen to be used in road construction of Bangladesh,') + I('(b)', 'Water seasoning of timber,') + I('(c)', 'Bleeding of concrete,')
   + I('(d)', 'Bulking of sand and') + I('(e)', 'Natural rubber.'), disp='4&times;5=20')

# ===== October 2022 (paper dated 07/12/2022)
P = 'oct2022'
qa(P, 'Q1(a)', 4, '1. (a)', 'With neat sketches, show common types of steel meshes used in ferrocement.')
qa(P, 'Q1(b)', 8, '(b)', 'Explain the process of repairing a concrete slab with spalling using ferrocement. Show neat sketches.')
qa(P, 'Q1(c)', 8, '(c)', 'Write down the properties of rubber. Differentiate between natural rubber and synthetic rubber.')
qa(P, 'Q2(a)', 8, '2. (a)', 'Write down the function of C<sub>3</sub>A, C<sub>3</sub>S, C<sub>2</sub>S, and C<sub>4</sub>AF in hydration of cement.')
qa(P, 'Q2(b)', 8, '(b)', 'Write down relative advantages and disadvantages of intermittent kiln and Hoffman kiln for brick manufacturing process.')
qa(P, 'Q2(c)', 4, '(c)', 'What is &ldquo;Frog Mark&rdquo; in bricks? What are the purpose of frog marks?')
qa(P, 'Q3(a)', 8, '3. (a)', 'Why corrosion prevention is important? Briefly explain the factors that affect the corrosion process.')
qa(P, 'Q3(b)', 12, '(b)', 'The quantities of ingredients for a concrete mix is determined as follows:',
   '<div style="margin:4px 0 0 2.4em">Water = 179 kg/m<sup>3</sup>; Cement = 425 kg/m<sup>3</sup><br>Fine Aggregate (OD) = 720 kg/m<sup>3</sup><br>Coarse Aggregate (OD) = 1050 kg/m<sup>3</sup></div>'
   '<div style="margin-top:6px">Properties of aggregates are as follows:</div>'
   + tbl(['Fine Aggregate', 'Coarse Aggregate'], [['Moisture Cement: 4.5%', 'Moisture Cement: 1.5%'], ['Absorption Capacity: 2.5%', 'Absorption Capacity: 2%'],
        ['Dry-rodded unit weight: 1500 kg/m<sup>3</sup>', 'Dry-rodded unit weight: 1600 kg/m<sup>3</sup>'], ['Loose density: 1300 kg/m<sup>3</sup>', 'Loose density: 1400 kg/m<sup>3</sup>']])
   + I('(i)', 'Determine the amount of ingredients required (in kg) to cast a 100&prime; &times; 80&prime; material with thickness 1&prime;, after adjusting for aggregate moisture.')
   + I('(ii)', 'Find the volumetric mix ratio of the ingredients in field (loose) condition.'))
qa(P, 'Q4(a)', 12, '4. (a)', 'Aggregate A and B have the following grain size distribution. They are mixed at a ratio of 3:4 to get a combined aggregate.',
   PCT([['50', '100', '---'], ['38', '95', '---'], ['25', '89', '---'], ['19', '50', '100'], ['9.5', '10', '98'], ['4.76', '2', '88'], ['2.36', '2', '60'], ['1.18', '0', '16'], ['0.6', '0', '0']],
       ['Sieve Size (mm)', 'Aggregate A', 'Aggregate B'])
   + I('(i)', 'Determine the coefficient of curvature and coefficient of uniformity of the combined aggregate.') + I('(ii)', 'Determine the fineness modulus of the combined aggregate.'))
qa(P, 'Q4(b)', 4, '(b)', 'Briefly discuss Brad&rsquo;s test and acid test methods for determining durability of stone.')
qa(P, 'Q4(c)', 4, '(c)', 'How does bulking of sand occur? What is the importance of bulking in concrete mix design?')
qa(P, 'Q5(a)', 10, '5. (a)', 'Write down the principles and steps of minimum void method of concrete mix design.')
qa(P, 'Q5(b)', 5, '(b)', 'Explain the effect of aggregate grading and curing on the strength of concrete.')
qa(P, 'Q5(c)', 5, '(c)', 'Briefly describe the causes, effects, and remedial measures of bleeding in concrete.')
qa(P, 'Q6(a)', 10, '6. (a)', 'What are the objectives timber seasoning? Write down the advantages and disadvantages of air drying seasoning and water seasoning of timber.')
qa(P, 'Q6(b)', 6, '(b)', 'Write short notes on calcination and slaking of lime.')
qa(P, 'Q6(c)', 4, '(c)', 'What are the special qualities required for bitumen to be used in road construction in Bangladesh?')
qa(P, 'Q7', 20, '7. (a)', 'Distinguish between the followings:',
   I('(i)', 'thermoplastics and thermosetting plastics.') + I('(ii)', 'Rapid hardening cement and quick setting cement.') + I('(iii)', 'Oil point and enamel paint.')
   + I('(iv)', 'ductile material and brittle material.') + I('(v)', 'modulus of resilience and modulus of toughness.'), disp='4&times;5=20')

# ===== April 2022 (paper dated 01/06/2022)  marks of Q1-Q5 are cut off in the scan (estimates, not shown)
P = 'apr2022'
qa(P, 'Q1(a)', 10, '1. (a)', 'Explain the effects of the following factors on the strength of concrete.', I('(i)', 'Age') + I('(ii)', 'Water-Cement (w/c) ratio') + I('(iii)', 'Curing'), show=False)
qa(P, 'Q1(b)', 10, '(b)', 'Find the mix ratio to produce a concrete with strength of 3500 psi after 28 days using 3/4 inch aggregate for normal machine-mixed hand-compacted concrete. Given, Voids in Coarse Aggregate is = 45%, Voids in fine aggregate is = 29%. Allow 12% excess for cement and 10% excess for fine aggregate. Use the Minimum Voids method.', show=False)
qa(P, 'Q2(a)', 10, '2. (a)', 'Describe the following:', I('(i)', 'Setting and Hardening of Cement') + I('(ii)', 'High Early Strength Cement') + I('(iii)', 'Reasons for Unsoundness of Cement'), show=False)
qa(P, 'Q2(b)', 10, '(b)', 'Define &lsquo;Efflorescence&rsquo;. Write down the &lsquo;Field Tests&rsquo; of Bricks.', show=False)
qa(P, 'Q3(a)', 10, '3. (a)', 'What is ferrocement? Illustrate with neat sketches how a damp wall can be repaired with ferrocement.', show=False)
qa(P, 'Q3(b)', 10, '(b)', 'What is spalling of concrete? What measures are to be taken to prevent corrosion in Reinforced Concrete (RC) elements?', show=False)
qa(P, 'Q4(a)', 8, '4. (a)', 'What is Slaking of Lime? Write five uses of Lime.', show=False)
qa(P, 'Q4(b)', 8, '(b)', 'What is &lsquo;Plywood&rsquo;? Define Seasoning of Timber. Write the objectives of seasoning.', show=False)
qa(P, 'Q4(c)', 4, '(c)', 'Write down some uses of Rubber.', show=False)
qa(P, 'Q5(a)', 10, '5. (a)', 'Draw a typical stress-strain curve of mild steel and label all components in it. Differentiate between', I('(i)', 'Ductile and Brittle Material.') + I('(ii)', 'Elastic and Plastic Material.'), show=False)
qa(P, 'Q5(b)', 10, '(b)', 'A cylindrical concrete specimen of 4-inch diameter and 8-inch height was tested for compressive strength. The specimen fails at a maximum load of 60,000 pounds. What is the compressive strength of the concrete cylinder?', show=False)
qa(P, 'Q6(a)', 14, '6. (a)', 'From the table below, find the mix ratio of Aggregates A and B to meet the specification. Also, determine the Fineness Modulus of the Blended Aggregate.',
   tbl(['Sieve', 'Aggregate A (% passing)', 'Aggregate B (% passing)', 'Target Specification (% passing)'],
       [['1.5 inch', '100', '100', ''], ['3/4 inch', '100', '26', ''], ['3/8 inch', '100', '15', ''], ['No. 4', '96', '10', '35 %'], ['No. 8', '76', '7', ''],
        ['No. 16', '50', '0', ''], ['No. 30', '15', '0', ''], ['No. 50', '0', '0', '']]))
qa(P, 'Q6(b)', 6, '(b)', 'Differentiate between &lsquo;Wall Graded&rsquo; and &lsquo;Open Graded&rsquo; aggregate.')
qa(P, 'Q7', 20, '7. (a)', 'Write short notes on the following:',
   I('(i)', 'Bituminous materials') + I('(ii)', 'Slump Test of Concrete') + I('(iii)', 'Functions of Sand in mortar/concrete') + I('(iv)', 'Distemper and Varnish'))

# ===== November 2021 (paper dated 08/12/2021)
P = 'nov2021'
qa(P, 'Q1(a)', 15, '1. (a)', 'A sieve analysis of coarse aggregate is given in the following table:', tbl(['Sieve Size', 'Total % retained'], SIEVE_RET)
   + '<div style="margin-top:6px">Draw the gradation curve and determine fineness modulus for the given sieve analysis.</div>', show=False)
qa(P, 'Q1(b)', 5, '(b)', 'Prove that minimum FM of fine aggregate is 0.', show=False)
qa(P, 'Q2(a)', 10, '2. (a)', 'Design a concrete mix by the minimum voids method from the following data:', VOIDS('30%', '40%', '10%', '9%', 'Voids in the fine aggregate', 'Voids in the coarse aggregate'))
qa(P, 'Q2(b)', 10, '(b)', 'What is curing? What are the methods of curing? Briefly describe the importance of curing.')
qa(P, 'Q3(a)', 10, '3. (a)', 'What is ferrocement? What are the component materials in ferrocement? Draw a cross-section of ferrocement showing its constituent materials.')
qa(P, 'Q3(b)', 10, '(b)', 'What are the methods used in seasoning of timbers? Briefly describe the advantages of seasoning of timbers.')
qa(P, 'Q4(a)', 10, '4. (a)', 'Briefly describe the desirable properties of first-class bricks. Mention the names of laboratory tests for quality assessment of bricks.')
qa(P, 'Q4(b)', 10, '(b)', 'Classify cement as per ASTM standards. Explain the standard procedures for cement storage.')
qa(P, 'Q5(a)', 10, '5. (a)', 'Describe the process of slaking with relevant chemical reaction equations. What is quick lime?')
qa(P, 'Q5(b)', 10, '(b)', 'Briefly describe the properties of lime. Can lime be used as a binder material with mild steel?')
qa(P, 'Q6(a)', 10, '6. (a)', 'Differentiate between wood and timber. What are the methods used in preservation of timber?')
qa(P, 'Q6(b)', 10, '(b)', 'What are the preventive measures useful to tackle corrosion in RCC elements? Explain the phenomenon &ldquo;spalling of concrete&rdquo;.')
qa(P, 'Q7', 20, '7.', 'Write short notes on the following:',
   I('(i)', 'Stress-strain curve of mild steel') + I('(ii)', 'Bulking of sand') + I('(iii)', 'Bleeding of concrete') + I('(iv)', 'Initial and Final setting time of cement.'))

# ===== October 2019 (paper dated 06/11/2019)  marks of Q5-Q6 cut off (estimates, not shown)
P = 'oct2019'
qa(P, 'Q1(a)', 6, '1. (a)', 'Briefly describe different types of brick.')
qa(P, 'Q1(b)', 4, '(b)', 'Write down the names of the laboratory tests for quality assessment of bricks.')
qa(P, 'Q1(c)', 10, '(c)', 'Design a concrete mix by the minimum voids method from the following data:', VOIDS('30%', '40%', '10%', '9%', 'Voids in the fine aggregate', 'Voids in the coarse aggregate'))
qa(P, 'Q2(a)', 15, '2. (a)', 'A sieve analysis of coarse aggregate is given in the following table:', tbl(['Sieve Size', 'Total % retained'], SIEVE_RET)
   + '<div style="margin-top:6px">Draw the gradation curve and determine fineness modulus for the given sieve analysis.</div>')
qa(P, 'Q2(b)', 5, '(b)', 'Prove that minimum FM of fine aggregates is 0.')
qa(P, 'Q3(a)', 8, '3. (a)', 'Briefly describe the desirable properties of sand.')
qa(P, 'Q3(b)', 6, '(b)', 'What is bulking of sand?')
qa(P, 'Q3(c)', 6, '(c)', 'Explain the standard procedures for cement storage.')
qa(P, 'Q4(a)', 8, '4. (a)', 'Briefly describe the properties of lime.')
qa(P, 'Q4(b)', 6, '(b)', 'Describe the process of slaking with relevant chemical reaction equations.')
qa(P, 'Q4(c)', 6, '(c)', 'Explain the process of obtaining quick lime.')
qa(P, 'Q5(a)', 6, '5. (a)', 'What is curing? Briefly describe the importance of curing.', show=False)
qa(P, 'Q5(b)', 8, '(b)', 'What is ferrocement? What are the component materials of ferrocement?', show=False)
qa(P, 'Q5(c)', 6, '(c)', 'Briefly describe the advantages of seasoning of timbers.', show=False)
qa(P, 'Q6(a)', 8, '6. (a)', 'Mention some preventive measures for tackling corrosion in RCC elements that can be taken during and after construction.', show=False)
qa(P, 'Q6(b)', 6, '(b)', 'Differentiate between wood and timber.', show=False)
qa(P, 'Q6(c)', 6, '(c)', 'Explain the phenomenon &ldquo;Spalling of Concrete.&rdquo;', show=False)
qa(P, 'Q7', 20, '7.', 'Write short notes on the following:',
   I('(i)', 'Stress-strain curve of mild steel.') + I('(ii)', 'Bleeding of concrete.') + I('(iii)', 'Open-graded and gap-graded aggregate.') + I('(iv)', 'Initial and Final setting time of cement.'))

# ===== April 2019 (paper dated 15/05/2019)  page 2 (Q5-Q7) has no date or title in the scan; marks of Q5-Q7 cut off
P = 'apr2019'
qa(P, 'Q1(a)', 6, '1. (a)', 'Briefly explain bulking of sand.')
qa(P, 'Q1(b)', 4, '(b)', 'Describe the phenomenon of slaking.')
qa(P, 'Q1(c)', 10, '(c)', 'Design a concrete mix by the minimum voids method from the following data:', VOIDS('40%', '30%', '10%', '9%'))
qa(P, 'Q2(a)', 15, '2. (a)', 'A sieve analysis of coarse aggregate is given in the following table:', tbl(['Sieve Size', 'Total % retained'], SIEVE_RET)
   + '<div style="margin-top:6px">Draw the gradation curve and determine fineness modulus for the given sieve analysis.</div>')
qa(P, 'Q2(b)', 5, '(b)', 'Prove that maximum FM is 5.00.')
qa(P, 'Q3(a)', 8, '3. (a)', 'Classify bricks that are commonly being used in Bangladesh.')
qa(P, 'Q3(b)', 6, '(b)', 'Briefly describe the properties of lime.')
qa(P, 'Q3(c)', 6, '(c)', 'Mention some laboratory tests for quality assessment of bricks.')
qa(P, 'Q4(a)', 8, '4. (a)', 'What is ferrocement? What are the component materials of ferrocement?')
qa(P, 'Q4(b)', 6, '(b)', 'Briefly describe the important properties of sand.')
qa(P, 'Q4(c)', 6, '(c)', 'Explain different processes used for seasoning of timber.')
qa(P, 'Q5(a)', 8, '5. (a)', 'Draw stress-strain curve of mild of mild steel and show important elements of this curve.', show=False)
qa(P, 'Q5(b)', 6, '(b)', 'Briefly describe the phenomenon &ldquo;Bleeding of concrete&rdquo;.', show=False)
qa(P, 'Q5(c)', 6, '(c)', 'Differentiate between open-graded and tap-graded aggregate.', show=False)
qa(P, 'Q6(a)', 8, '6. (a)', 'Considering the socio-economic context of Bangladesh, how cement should be stored for any construction project.', show=False)
qa(P, 'Q6(b)', 6, '(b)', 'Explain the process of obtaining quick lime.', show=False)
qa(P, 'Q6(c)', 6, '(c)', 'Differentiate between wood and timber.', show=False)
qa(P, 'Q7', 20, '7.', 'Write short notes on the followings:',
   I('(a)', 'Spalling of concrete.') + I('(b)', 'Corrosion.') + I('(c)', 'Modulus of resilience.') + I('(d)', 'Setting time of cement.'), show=False)

# ===== October 2018 (paper dated 19/11/2018)  page 2 (Q2(c)-Q7) marks cut off
P = 'oct2018'
OCT18 = [['2&Prime; (50)', '100', '100', '100'], ['1&frac12;&Prime; (37.5)', '100', '100', '95'], ['1&Prime; (25)', '100', '100', '51'], ['3/4&Prime; (19)', '100', '100', '25'],
         ['1/2&Prime; (12.5)', '100', '99', '8'], ['3/8&Prime; (9.5)', '100', '89', '2'], ['No. 4 (4.75)', '99', '24', '0'], ['No. 8 (2.36)', '85', '3', '-'],
         ['No. 16 (1.18)', '65', '0', '-'], ['No. 30 (0.60)', '38', '-', '-'], ['No. 50 (0.30)', '15', '-', '-'], ['No. 100 (0.15)', '4', '-', '-'], ['No. 200 (0.075)', '1', '-', '-']]
qa(P, 'Q1(a)', 15, '1. (a)', 'The following is the sieve analysis data of three types of aggregate. Calculate the combined grading of aggregate mixture if the ratio of the aggregate 1, 2 &amp; 3 in the final mixture is as follows: Agg 1 : Agg 2 : Agg 3 = 3.5 : 2.5 : 4 (by mass). Also find the combined fineness modulus.',
   PCT(OCT18, ['Sieve No. (size in mm)', 'Agg-1', 'Agg-2', 'Agg-3']))
qa(P, 'Q1(b)', 5, '(b)', 'Prove that minimum FM of sand is 0.00 and maximum FM = 5.00.')
qa(P, 'Q2(a)', 10, '2. (a)', 'Design a concrete mix by the minimum voids method from the following data:', VOIDS('45%', '35%', '10%', '8%'))
qa(P, 'Q2(b)', 6, '(b)', 'Briefly describe different types of bricks that are commonly used in Bangladesh.')
qa(P, 'Q2(c)', 4, '(c)', 'Explain the process of obtaining quick lime.', show=False)
qa(P, 'Q3(a)', 8, '3. (a)', 'Briefly describe the properties of lime.', show=False)
qa(P, 'Q3(b)', 6, '(b)', 'Describe the process of slaking.', show=False)
qa(P, 'Q3(c)', 6, '(c)', 'Write down the names of the laboratory tests for quality assessment of bricks.', show=False)
qa(P, 'Q4(a)', 8, '4. (a)', 'Briefly describe the desirable properties of sand.', show=False)
qa(P, 'Q4(b)', 6, '(b)', 'What is bulking of sand?', show=False)
qa(P, 'Q4(c)', 6, '(c)', 'Briefly describe the process of cement storage.', show=False)
qa(P, 'Q5(a)', 8, '5. (a)', 'Mention some prevention measures for tackling corrosion in RCC elements that can be taken during construction and after construction.', show=False)
qa(P, 'Q5(b)', 6, '(b)', 'Give some practical examples concerning corrosion of steel members. What steps can be taken to prevent corrosion of steel members.', show=False)
qa(P, 'Q5(c)', 6, '(c)', 'Explain the phenomenon &ldquo;Spalling of concrete.&rdquo;', show=False)
qa(P, 'Q6(a)', 8, '6. (a)', 'What is curing? Briefly describe the importance of curing.', show=False)
qa(P, 'Q6(b)', 6, '(b)', 'What is ferrocement? What are the component materials of ferrocement?', show=False)
qa(P, 'Q6(c)', 6, '(c)', 'Briefly describe the advantages of seasoning of timber.', show=False)
qa(P, 'Q7', 20, '7. (a)', 'Write short notes on the following:',
   I('(i)', 'Modulus of resilience.') + I('(ii)', 'Bleeding of concrete.') + I('(iii)', 'Initial and Final Setting Time of cement.') + I('(iv)', 'Stress-strain curve of mild steel.')
   + I('(v)', 'Open-graded and Gap-graded aggregate.'), show=False)

# ===== April 2018 (paper dated 05/05/2018)  marks of Q1 cut off
P = 'apr2018'
qa(P, 'Q1(a)', 10, '1. (a)', 'The following is the result of the sieve analysis of two samples of sand (1250 gm each). Calculate the combined fineness modulus.',
   tbl(['Sieve', 'Sample-1 Cumulative amount retained (gm)', 'Sample-2 Cumulative amount retained (gm)'],
       [['3/4&Prime;', '0', '0'], ['3/8&Prime;', '0', '0'], ['No. 4', '50', '0'], ['No. 8', '200', '50'], ['No. 16', '300', '250'], ['No. 30', '650', '400'], ['No. 50', '1120', '625'], ['No. 100', '1250', '1250']]), show=False)
qa(P, 'Q1(b)', 10, '(b)', 'The chemical analysis of a sample of limestone gave the following results.',
   '<div style="margin:4px 0 0 2.4em">Calcium oxide = 70%<br>Silica = 20%<br>Alumina = 6%<br>Magnesia = 1.5%<br>Iron oxides = 2.5%</div>'
   '<div style="margin-top:4px">Determine the hydraulic index and cementation index and also write what type of hydraulic lime it is?</div>', show=False)
qa(P, 'Q2(a)', 10, '2. (a)', 'Design a concrete mix by the minimum Voids method from the following data:',
   '<div style="margin:4px 0 0 2.4em">Voids in the coarse aggregate = 40 percent<br>Voids in the fine aggregate = 30 percent<br>%s<br>%s</div>' % (CRS, FNS)
   + '<div style="margin-top:4px">Allow an excess volume of 10 percent for cement and 7 percent for fine aggregate. Ordinary Portland cement is to be used.</div>')
qa(P, 'Q2(b)', 6, '(b)', 'Briefly describe different types of lime.')
qa(P, 'Q2(c)', 4, '(c)', 'Write down the factors responsible for hydraulicity of lime.')
qa(P, 'Q3(a)', 6, '3. (a)', 'Define ductile and brittle material and give two examples for each of them. Also draw typical stress-strain curves for both ductile and brittle material.')
qa(P, 'Q3(b)', 7, '(b)', 'Briefly describe the principal mechanical properties of timber.')
qa(P, 'Q3(c)', 7, '(c)', 'Write down the characteristics of a good timber.')
qa(P, 'Q4(a)', 6, '4. (a)', 'Critically examine the effects of the grading of the aggregates in a good concrete.')
qa(P, 'Q4(b)', 7, '(b)', 'What is meant by curing of concrete? Discuss its importance and the various methods adopted for curing with special reference to Bangladesh. State the influence of curing temperature on the strength of concrete.')
qa(P, 'Q4(c)', 7, '(c)', 'What is meant by workability of concrete? Name and discuss the factors affecting workability of a concrete.')
qa(P, 'Q5(a)', 6, '5. (a)', 'Discuss the importance of sand in engineering construction.')
qa(P, 'Q5(b)', 7, '(b)', 'What do you mean by bulking of sand? Do you think this phenomenon is important in designing a concrete mix? Justify your answer.')
qa(P, 'Q5(c)', 7, '(c)', 'Distinguish between mortar and plaster. What are the different types of plasters? Give specifications of a good plaster.')
qa(P, 'Q6(a)', 7, '6. (a)', 'What are the harmful constituents of brick-clay? Explain why they are termed harmful?')
qa(P, 'Q6(b)', 7, '(b)', 'Briefly discuss the causes of corrosion in reinforced concrete elements. Also write down the prevention technique for corrosion.')
qa(P, 'Q6(c)', 6, '(c)', 'Discuss the properties of a good building stone.')
qa(P, 'Q7', 20, '7. (a)', 'Write explanatory notes on the following:',
   I('(i)', 'Efflorescence of brick') + I('(ii)', 'Segregation of concrete') + I('(iii)', 'Over burnt and under burnt bricks') + I('(iv)', 'Ferro cement') + I('(v)', 'Rapid Hardening cement'))

CONFIRM += [
 'NEW PAPERS (from Materials_Board_Questions_from_book.pdf, a phone scan of the AEC book): Oct 2023, Oct 2022, Apr 2022, Nov 2021, Oct 2019, Apr 2019, Oct 2018, Apr 2018. Apr 2023 and Oct 2024 were NOT touched.',
 'MARKS CUT OFF in the scan (the card shows no marks; the number kept in the data is only an estimate so each paper adds up to 140): Apr 2018 Q1; Oct 2018 Q2(c) and Q3-Q7; Apr 2019 Q5-Q7; Oct 2019 Q5-Q6; Apr 2022 Q1-Q5; Nov 2021 Q1 (15 + 5 inferred). Send the missing margin and they can be filled in',
 'Page order: Oct 2018 page 2 (Q2(c) to Q7) and Apr 2019 page 2 (Q5 to Q7, scan header says Sub: Strength of Materials, no date) carry no paper title. They were assigned using the book cross-references (e.g. Oct 2018 Q2(c) quick lime, Apr 2019 Q6(b) quick lime). Please confirm',
 'Printed typos kept as printed: Apr 2019 Q5(a) &quot;mild of mild steel&quot;, Q5(c) &quot;tap-graded&quot; (means gap-graded); Oct 2022 Q3(b) &quot;Moisture Cement&quot; (means content) and &quot;100 x 80 material&quot;; Oct 2022 Q4(b) &quot;Brad\'s test&quot; (Brard); Oct 2022 Q6(a) &quot;objectives timber seasoning&quot;; Oct 2022 Q7 &quot;Oil point&quot;; Oct 2023 Q6(a) &quot;Find Aggregate (OD)&quot; (means Fine)',
 'Oct 2022 Q2(a): the scan is unclear on the second compound; read as C3A, C3S, C2S, C4AF',
 'Watermark/stamp hid parts of: Oct 2023 Q3(b) (read as painting defects + glass, same as Oct 2024 Q5(b)); Apr 2018 Q1(a) No. 4 Sample-2 (read as 0 from the book solution); Apr 2022 Q6(a) table: Aggregate A at No. 30 (15) and No. 50 (0), Aggregate B at No. 4 (10) and No. 8 (7)',
 'Oct 2023 Q5(a) uses the same A, B, C table as Oct 2024 Q4(a); Oct 2023 Q1(a), Q1(b), Q4(a), Q4(b), Q5(b), Q7 repeat questions of Oct 2024 / Apr 2023',
]
CONFIRM += [
 'Oct 2023 Q2(a): wording set from the owner\'s photo of the paper (\"size of the main reinforcement is found to be 25 mm\"; \"Comment on the obtained results\" comes before \"Consider the rate of corrosion\")',
 'Oct 2022 Q2(a): the owner\'s photo of page 1 prints \"C3A, C2A, C2S, and C4AF\"; the card keeps C3S (book scan) - please confirm which is right',
 'Oct 2022 Q4 to Q7: the owner\'s photo of this page has no date or heading; it is placed under Oct 2022 because it follows Q3(b) (Contd P/2) - please confirm',
]
