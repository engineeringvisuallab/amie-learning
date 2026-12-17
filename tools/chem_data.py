#!/usr/bin/env python3
"""Chemistry data (single source): papers, topics, lessons (catalog), printed questions and quick solutions.
Used by tools/build_catalog.py (catalog), tools/build_chem_lessons.py (lessons) and tools/build_chem_questions.py (assets/questions_chem.js)."""
# ---------------------------------------------------------------- papers and catalog
_P3 = {str(i): 'abc' for i in range(1, 7)}; _P3['7'] = 'abcde'     # Oct/Apr 2024: Q1-Q6 have (a)(b)(c); Q7 = short notes (i)-(v), shown as a-e
_P4 = {str(i): 'abcd' for i in range(1, 7)}; _P4['7'] = 'abcde'    # Apr 2022: Q1-Q6 have (a)-(d); Q7 short notes (a)-(e)
PAPERS = [dict(id='oct2024', short='Oct 2024', label='October 2024', info='Section A (New) \u00b7 dated 10/03/2025 \u00b7 answer any 5 of 7', parts=_P3),
          dict(id='apr2024', short='Apr 2024', label='April 2024', info='Section A (New) \u00b7 dated 21/05/2024 \u00b7 answer any 5 of 7', parts=_P3),
          dict(id='apr2022', short='Apr 2022', label='April 2022', info='Section A (New) \u00b7 dated 14/05/2022 \u00b7 answer any 5 of 7', parts=_P4)]
TOPICS = ['Chemical equilibrium', 'Chemical kinetics', 'Solutions', 'Electrochemistry', 'Thermochemistry', 'Phase rule', 'Atomic structure & bonding', 'Acids, bases & buffers', 'Short notes']
LESSONS = [   # (folder, title, topic, [(paper, 'Qn(x)', marks)])  -- extended as lessons are built
 ('pcl5-kp-derivation', 'PCl\u2085 \u21cc PCl\u2083 + Cl\u2082: Kp and the effect of pressure', 'Chemical equilibrium', [('oct2024', 'Q1(b)', 9), ('apr2022', 'Q2(b)', 6), ('apr2022', 'Q2(c)', 4)]),
 ('n2o4-kp-numerical', 'N\u2082O\u2084 \u21cc 2NO\u2082: Kp, inert gas and the 50% numerical', 'Chemical equilibrium', [('apr2024', 'Q2(b)', 9), ('apr2024', 'Q2(c)', 5), ('apr2022', 'Q2(d)', 4)]),
 ('first-order-kinetics', 'First order reaction: k, half-life and two numericals', 'Chemical kinetics', [('apr2024', 'Q1(a)', 6), ('apr2024', 'Q1(b)', 9), ('apr2024', 'Q1(c)', 5), ('apr2022', 'Q1(a)', 6), ('apr2022', 'Q1(b)', 6), ('apr2022', 'Q1(c)', 4), ('apr2022', 'Q1(d)', 4)]),
 ('raoult-vapour-pressure', 'Lowering of vapour pressure, Raoult law and molar mass', 'Solutions', [('oct2024', 'Q3(b)', 9), ('oct2024', 'Q3(c)', 5), ('apr2022', 'Q3(a)', 6), ('apr2022', 'Q3(b)', 6), ('apr2022', 'Q3(c)', 4)]),
 ('second-order-kinetics', 'Second order reaction: k, half-life and the 25% to 75% numerical', 'Chemical kinetics', [('oct2024', 'Q2(a)', 6), ('oct2024', 'Q2(b)', 9), ('oct2024', 'Q2(c)', 5)]),
 ('cell-potential-nernst', 'Cell potential: dG = -nFE, Nernst equation and feasibility', 'Electrochemistry', [('oct2024', 'Q5(c)', 5), ('apr2024', 'Q4(b)', 9), ('apr2024', 'Q4(c)', 5), ('apr2022', 'Q4(b)', 6), ('apr2022', 'Q4(d)', 4)]),
 ('buffer-henderson', 'Buffer solution, Henderson equation and the pH numerical', 'Acids, bases & buffers', [('apr2022', 'Q5(b)', 6), ('apr2022', 'Q5(c)', 4), ('apr2022', 'Q5(d)', 4), ('oct2024', 'Q7(c)', 5)]),
 ('phase-rule-diagram', 'Phase rule, water phase diagram and the reduced phase rule', 'Phase rule', [('oct2024', 'Q4(a)', 6), ('oct2024', 'Q4(b)', 9), ('oct2024', 'Q4(c)', 5), ('apr2024', 'Q7(e)', 5)]),
 ('boiling-point-elevation', 'Elevation of boiling point, delta Tb = Kb m, and molar mass', 'Solutions', [('apr2024', 'Q3(a)', 6), ('apr2024', 'Q3(b)', 9), ('apr2024', 'Q3(c)', 5)]),
 ('vsepr-hydrogen-bond', 'VSEPR shapes of CH4, NH3, H2O, PCl5 and the hydrogen bond', 'Atomic structure & bonding', [('oct2024', 'Q6(a)', 6), ('oct2024', 'Q6(b)', 9), ('apr2024', 'Q6(c)', 5), ('apr2022', 'Q6(c)', 4)]),
 ('bohr-radius', 'Bohr atom model: radius of the Bohr orbit, energy levels and limitations', 'Atomic structure & bonding', [('apr2024', 'Q6(b)', 9), ('oct2024', 'Q7(e)', 5), ('apr2022', 'Q7(b)', 5)]),
 ('heat-of-reaction-kirchhoff', 'Heat of reaction, Qp and Qv, Kirchhoff equation and the methane numerical', 'Thermochemistry', [('apr2024', 'Q5(a)', 6), ('apr2024', 'Q5(b)', 9), ('apr2024', 'Q5(c)', 5)]),
]
# ---------------------------------------------------------------- printed questions (marks, html)
Q = {'oct2024': {}, 'apr2024': {}, 'apr2022': {}}
def q(p, k, m, t): Q[p][k] = (m, t)
q('oct2024','Q1(a)',6,"Explain the following terms: (i) law of mass action, (ii) heterogeneous equilibrium, and (iii) dynamic equilibrium.")
q('oct2024','Q1(b)',9,"PCl<sub>5</sub> dissociates in accordance with the reaction: PCl<sub>5</sub>(g) &#8652; PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g). Deduce an expression for the equilibrium constant in term of pressure for the process.")
q('oct2024','Q1(c)',5,"At 2155&deg;C and 1 atm pressure H<sub>2</sub>O(g) is 1.18% dissociated into H<sub>2</sub>(g) and O<sub>2</sub>(g) in accordance with the equation: H<sub>2</sub>O(g) &#8652; H<sub>2</sub>(g) + O<sub>2</sub>(g). Calculate K<sub>p</sub> for the process.<br><em>Note: the printed equation is not balanced; it is solved as 2H<sub>2</sub>O &#8652; 2H<sub>2</sub> + O<sub>2</sub>.</em>")
q('oct2024','Q2(a)',6,"Define the terms: (i) rate of reaction, (ii) half life, and (iii) activation energy.")
q('oct2024','Q2(b)',9,"Derive an expression for the rate constant of a second order reaction. Show that the half life of such a reaction is inversely proportional to the initial concentration of the reactant.")
q('oct2024','Q2(c)',5,"A second order reaction in which the initial concentrations of both the reactants are the same is 25% complete in 600 s. How long will it take for the reaction to go to 75% completion?")
q('oct2024','Q3(a)',6,"State and explain Henry&rsquo;s law. What are its limitations?")
q('oct2024','Q3(b)',9,"Explain the terms: &lsquo;lowering of vapor pressure&rsquo; and &lsquo;relative lowering of vapor pressure&rsquo;. Derive a relation between the relative lowering of vapor pressure and the molar mass of the solute.")
q('oct2024','Q3(c)',5,"At 298 K, the vapor pressure of water is 23.75 mm of Hg. Calculate the vapor pressure at the same temperature for 5% aqueous solution of urea.")
q('oct2024','Q4(a)',6,"Deduce the phase rule and discuss its significance.")
q('oct2024','Q4(b)',9,"Draw and explain the phase diagram of a one-component three-phase system.")
q('oct2024','Q4(c)',5,"Why is reduced phase rule used for condensed system?")
q('oct2024','Q5(a)',6,"Point out the differences between electrochemical cell and electrolytic cell.")
q('oct2024','Q5(b)',9,"What is the standard hydrogen electrode? How is it prepared? Why the standard hydrogen electrode is not usually employed for routine laboratory use?")
q('oct2024','Q5(c)',5,"What is the potential of a half-cell consisting of zinc electrode in 0.01 M ZnSO<sub>4</sub> solution at 25&deg;C? (Given: E&deg;<sub>Zn|Zn2+</sub> = 0.763 V)")
q('oct2024','Q6(a)',6,"Describe the shape of the following molecules based on the &lsquo;valence shell electron pair repulsion&rsquo; (VSEPR) theory. (i) NH<sub>3</sub> (ii) H<sub>2</sub>O and (iii) CH<sub>4</sub>")
q('oct2024','Q6(b)',9,"What is hydrogen bond? H<sub>2</sub>O is a liquid, but H<sub>2</sub>S is a gas at room temperature &mdash; explain.")
q('oct2024','Q6(c)',5,"Explain how the electronegativity of halogens varies down the group.")
for k,t in zip('abcde',["Transition metals","Heat of neutralization","Buffer solution","Osmotic pressure","Bohr atom model"]):
    q('oct2024','Q7(%s)'%k,5,"Short note (write any four of the five): (%s) %s"%(['i','ii','iii','iv','v']['abcde'.index(k)],t))
q('apr2024','Q1(a)',6,"Explain the following terms: (i) rate of reaction and (ii) order of reaction. How can you determine the order of reaction by differential method?")
q('apr2024','Q1(b)',9,"Deduce an expression for the rate constant of a first order reaction. Show that the half life of such a reaction is independent of initial concentration.")
q('apr2024','Q1(c)',5,"A first order reaction is 40% complete in 50 minutes. Calculate the value of the rate constant.")
q('apr2024','Q2(a)',6,"Define the following terms: (i) law of mass action and (ii) dynamic equilibrium.")
q('apr2024','Q2(b)',9,"N<sub>2</sub>O<sub>4</sub>(g) decomposes in accordance with the reaction: N<sub>2</sub>O<sub>4</sub>(g) &#8652; 2NO<sub>2</sub>(g). Deduce an expression for the equilibrium constant of the reaction in terms of pressure. What will be the effect of addition of an inert gas on the equilibrium of the reaction?")
q('apr2024','Q2(c)',5,"At 60&deg;C and a total pressure of 1 atm N<sub>2</sub>O<sub>4</sub>(g) is 50% dissociated into NO<sub>2</sub>(g) in accordance with the equation N<sub>2</sub>O<sub>4</sub>(g) &#8652; 2NO<sub>2</sub>(g). Calculate K<sub>p</sub> for the process at this temperature.")
q('apr2024','Q3(a)',6,"Explain why the boiling point of a pure liquid increases due to the addition of non-volatile solute in it.")
q('apr2024','Q3(b)',9,"Derive an expression for the elevation of boiling point of a solution with its molality.")
q('apr2024','Q3(c)',5,"A solution of a certain non-volatile solute weighing 12.5 g in 170 g of water gave a boiling point elevation of 0.63 K. Calculate the molar mass of the substance (K<sub>b</sub> = 0.52 K kg mol<sup>&minus;1</sup>).")
q('apr2024','Q4(a)',6,"Define reversible and irreversible cells with suitable examples.")
q('apr2024','Q4(b)',9,"How is the free energy obtainable from a cell reaction related to the cell potential? Utilize the relation to evaluate enthalpy and entropy changes of a chemical reaction occurring in the cell.")
q('apr2024','Q4(c)',5,"What is the potential of a half cell consisting of zinc electrode in 0.01 M ZnSO<sub>4</sub> at 25&deg;C? (Given that E&deg;<sub>Zn|Zn2+</sub> = 0.763 V).")
q('apr2024','Q5(a)',6,"What is heat of reaction? How is the heat of reaction at constant volume related to the heat of reaction at constant pressure?")
q('apr2024','Q5(b)',9,"Deduce an expression for the variation of heat of reaction with temperature.")
q('apr2024','Q5(c)',5,"The heat of formation of methane at 298 K at constant pressure is &minus;17.89 kcal. Calculate the heat of formation at constant volume.")
q('apr2024','Q6(a)',6,"Define quantum number. Why are four quantum numbers necessary to describe all the attributes of an electron in an atom?")
q('apr2024','Q6(b)',9,"Derive an expression for the radius of Bohr orbit of hydrogen atom.")
q('apr2024','Q6(c)',5,"Show the Lewis structure and predict the geometry of H<sub>2</sub>O and NH<sub>3</sub>.")
for k,t in zip('abcde',["Henry&rsquo;s law","Salt-bridge","Osmotic pressure","Transition metals","Phase rule"]):
    q('apr2024','Q7(%s)'%k,5,"Write short notes (any four of the five): (%s) %s"%(['i','ii','iii','iv','v']['abcde'.index(k)],t))
q('apr2022','Q1(a)',6,"Define the following terms: (i) rate of reaction (ii) order of reaction and (iii) half life of reaction.")
q('apr2022','Q1(b)',6,"Derive an expression for the rate constant of a first order reaction.")
q('apr2022','Q1(c)',4,"Show that for a first order reaction the half-life is independent of the initial concentration.")
q('apr2022','Q1(d)',4,"Compound A decomposes to form B and C (A &rarr; B + C). At 25&deg;C the rate constant for the reaction is 0.450 s<sup>&minus;1</sup>. Calculate the half-life of the reaction.")
q('apr2022','Q2(a)',6,"Explain the following terms: (i) law of mass action (ii) Dynamic equilibrium (iii) Thermodynamic equilibrium constant.")
q('apr2022','Q2(b)',6,"PCl<sub>5</sub> decomposes in accordance with the following reaction. PCl<sub>5</sub>(g) &#8652; PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g). Deduce an expression for the equilibrium constant in terms of pressure for the reaction.")
q('apr2022','Q2(c)',4,"Explain the effect of pressure on equilibrium for the reaction.")
q('apr2022','Q2(d)',4,"At 60&deg;C and at a total pressure of 1 atm, N<sub>2</sub>O<sub>4</sub> is 50% dissociated into NO<sub>2</sub> according to the reaction: N<sub>2</sub>O<sub>4</sub>(g) &#8652; 2NO<sub>2</sub>(g). Calculate K<sub>p</sub> for the reaction at this temperature.")
q('apr2022','Q3(a)',6,"Explain why vapor pressure of liquid lowers due to the addition of a non-volatile solute in it.")
q('apr2022','Q3(b)',6,"State and explain Raoult&rsquo;s law of lowering of vapor pressure.")
q('apr2022','Q3(c)',4,"How can you determine the molar mass of a solute from the measuring of lowering of vapor pressure?")
q('apr2022','Q3(d)',4,"2.82 g of glucose (molar mass 180) are dissolved in 30 g of water. Calculate the molality of the solution.")
q('apr2022','Q4(a)',6,"With suitable examples explain the terms reversible and irreversible cells.")
q('apr2022','Q4(b)',6,"Establish a relation between electrical energy and chemical energy available from a cell reaction.")
q('apr2022','Q4(c)',4,"What is the standard hydrogen electrode? How is it prepared?")
q('apr2022','Q4(d)',4,"Predict whether the reaction: 2Ag(s) + Zn<sup>2+</sup>(aq) &rarr; 2Ag<sup>+</sup>(aq) + Zn(s) is feasible or not. (given: E&deg;<sub>Ag|Ag+</sub> = 0.80 V and E&deg;<sub>Zn|Zn2+</sub> = 0.76 V).<br><em>Scan note: the ion is printed as &lsquo;2n++&rsquo;; read as Zn<sup>2+</sup>.</em>")
q('apr2022','Q5(a)',6,"Compare the Lewis theory of acids and bases with the Bronsted-Lowry concept.")
q('apr2022','Q5(b)',6,"Explain how a buffer solution resists the change in pH due to the additions of small quantities of strong acids and bases.")
q('apr2022','Q5(c)',4,"Derive Henderson equation for the determination of pH of a buffer solution.")
q('apr2022','Q5(d)',4,"Calculate the pH of a buffer solution that contains 0.025 M formic acid and 0.01 M in sodium formate. (given: Ka for formic acid = 1.80 &times; 10<sup>&minus;4</sup>).")
q('apr2022','Q6(a)',6,"What are quantum numbers? Mention all the values of different quantum numbers for n = 2.")
q('apr2022','Q6(b)',6,"With the help of Pauli&rsquo;s exclusion principle show that the maximum number of electrons that can be accommodated in an orbit is 8 when n = 2.")
q('apr2022','Q6(c)',4,"Draw the Lewis structures and predict the geometry of NH<sub>3</sub> and PCl<sub>5</sub>.")
q('apr2022','Q6(d)',4,"Explain how the electronegativity changes along a group in the periodic table.")
for k,t in zip('abcde',["Molar conductance","Bohr&rsquo;s atom model","Osmotic pressure","Activation energy","Transition metals"]):
    q('apr2022','Q7(%s)'%k,5,"Write short notes on the following (any four): (%s) %s"%(k,t))
