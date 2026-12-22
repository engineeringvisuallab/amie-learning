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
 ('workability-factors', 'Workability of concrete: water content, aggregate type and gradation, aggregate/cement ratio', 'Concrete: workability and strength', [('oct2024', 'Q5(a)', 10), ('apr2023', 'Q4(a)', 10)]),
 ('painting-defects-glass', 'Common defects in painting; functions of silica, sodium and lime in glass', 'Plastics, rubber, paint and glass', [('oct2024', 'Q5(b)', 10), ('apr2023', 'Q3(a)', 8)]),
 ('aci-field-mix-beam', 'ACI mix: volumetric mix ratio in loose condition and batch for a 25 ft beam with moisture correction', 'Concrete mix design (ACI)', [('oct2024', 'Q6(a)', 15)]),
 ('brick-kilns', 'Intermittent kiln and Hoffman kiln: advantages and disadvantages', 'Bricks and kilns', [('oct2024', 'Q6(b)', 5)]),
 ('short-notes-oct2024', 'Short notes: minimum void method, water seasoning, bleeding, bulking of sand, natural rubber', 'Bituminous and other materials', [('oct2024', 'Q7', 20)]),
 ('cement-setting-gypsum-hydration', 'False set and flash set, the role of gypsum, and hydration of cement', 'Cement, lime and hydration', [('apr2023', 'Q1(a)', 8), ('apr2023', 'Q1(c)', 4)]),
 ('corrosion-prevention-measures', 'Causes of corrosion and corrosion prevention measures', 'Corrosion and ferrocement', [('apr2023', 'Q2(a)', 8)]),
 ('lime-hydraulicity', 'Hydraulicity of lime: definition, classification and factors', 'Cement, lime and hydration', [('apr2023', 'Q2(c)', 4)]),
 ('rubber-properties-uses', 'Rubber: properties and uses in construction', 'Plastics, rubber, paint and glass', [('apr2023', 'Q3(c)', 4)]),
 ('ferrocement-damp-wall', 'Repairing a damp wall with ferrocement: steps and sketch', 'Corrosion and ferrocement', [('apr2023', 'Q3(b)', 8)]),
 ('brick-earth-oxides', 'Functions of silica, alumina, lime, iron oxides and magnesia in burnt clay bricks', 'Bricks and kilns', [('apr2023', 'Q5(b)', 10)]),
 ('graded-aggregates-curves', 'Open graded, uniform graded and gap graded aggregates: characteristics and gradation curves', 'Aggregates and gradation', [('apr2023', 'Q6(b)', 5)]),
 ('short-notes-apr2023', 'Short notes: bituminous materials, artificial seasoning, varnishes, ductile and brittle materials, plywood', 'Bituminous and other materials', [('apr2023', 'Q7', 20)]),
 ('aggregate-blend-specification', 'Blending aggregates A, B and C to meet a specification: mix ratio and fineness modulus', 'Aggregates and gradation', [('apr2023', 'Q5(a)', 10)]),
 ('aci-mix-design-column', 'ACI 211.1 mix design for a 32 MPa column with a water-reducing admixture', 'Concrete mix design (ACI)', [('apr2023', 'Q6(a)', 15)]),
]

CONFIRM = [
 'Apr 2023 pages are a phone scan with a watermark: Q1(a) "cement", Q2(b) "thermoplastics and thermo-setting plastics", Q3(a) "common defects in painting", Q6(a) "15 in x 15 in column" and "ACI 211.1 Method" were partly hidden and are read from context',
 'Apr 2023 Q5(a): the Specification column has values only at 25 mm (98), 9.5 mm (45) and 2.36 mm (6); the mix ratio is to be found from these three',
 'Oct 2024 Q6(a): printed "Find Aggregate (OD)" (kept as printed; it means Fine Aggregate)',
 'Oct 2024 Q1(a): printed "process that leads of corrosion" (kept as printed)',
 'Apr 2023 Q4 sieve size column: 35 mm (Oct 2024 paper prints 38 mm)',
 'Repeated questions: Oct 2024 Q4(b) = Apr 2023 Q2(b); Oct 2024 Q5(a) = Apr 2023 Q4(a); Oct 2024 Q2(b) = Apr 2023 Q4(b); Oct 2024 Q5(b) (painting defects) and Q1(a) (corrosion) overlap Apr 2023 Q3(a) and Q2(a); Oct 2024 Q3(b)(i) overlaps Apr 2023 Q1(b)',
]

Q = {'oct2024': {}, 'apr2023': {}}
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
