#!/usr/bin/env python3
"""Physics data (single source): papers, topics, lessons (catalog) and the PRINTED questions.
Each question part is stored as the HTML of the exam card exactly as printed: label, wording, marks in the right margin.
Used by tools/build_physics.py (writes assets/questions_physics.js and patches assets/catalog.js).
Solutions (lessons) come later: add them to LESSONS (folder, title, topic, [(paper, 'Qn(x)', marks)])."""

def fr(n, d): return '<span class="fr"><span>%s</span><span>%s</span></span>' % (n, d)
def cen(x): return '<div style="text-align:center;margin:2px 0">%s</div>' % x
def part(label, body, marks, subs=''):
    return '<div class="exr"><div class="exb"><b class="exl">%s</b>%s%s</div><span class="exm">(%s)</span></div>' % (label, body, subs, marks)
def sub(label, body, marks=None):
    m = '<span class="exm">(%s)</span>' % marks if marks else ''
    return '<div class="exs"><div><b class="exl">%s</b>%s</div>%s</div>' % (label, body, m)

PAPERS = [
 dict(id='oct2025', short='Oct 2025', label='October 2025',
      info='Section A (Old & New) \u00b7 dated 04/07/2026 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'abc', '2': 'abc', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': 'abc'}),
 dict(id='apr2025', short='Apr 2025', label='April 2025',
      info='Section A (Old & New) \u00b7 dated 18/11/2025 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'abc', '2': 'abc', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': 'abc'}),
 dict(id='oct2024', short='Oct 2024', label='October 2024',
      info='Section A (Old & New) \u00b7 dated 17/03/2025 \u00b7 full marks 100 \u00b7 3 hours \u00b7 answer any 5 of 7',
      parts={'1': 'abc', '2': 'abc', '3': 'abc', '4': 'abc', '5': 'abc', '6': 'abc', '7': 'abc'}),
]
TOPICS = ['Kinetic theory and thermodynamics', 'Optics', 'Oscillations and waves', 'Acoustics',
          'Electrostatics', 'Current electricity and magnetism']
LESSONS = [   # (folder, title, topic, [(paper, 'Qn(x)', marks)])  -- extended as lessons are built
 ('kinetic-theory-molecule-energy', 'Kinetic theory: assumptions, pressure of a gas and mean energy 3/2 kT', 'Kinetic theory and thermodynamics', [('oct2025', 'Q1(a)', 4), ('oct2025', 'Q1(b)', 12), ('oct2025', 'Q1(c)', 4)]),
 ('carnot-engine-efficiency', 'Laws of thermodynamics and the efficiency of a Carnot engine', 'Kinetic theory and thermodynamics', [('oct2025', 'Q2(a)', 4), ('oct2025', 'Q2(b)', 12), ('oct2025', 'Q2(c)', 4), ('apr2025', 'Q2(b)', 12), ('oct2024', 'Q2(b)', 12)]),
 ('vdw-equation', 'van der Waals equation, critical constants and Tc of CO₂', 'Kinetic theory and thermodynamics', [('apr2025', 'Q1(a)', 4), ('apr2025', 'Q1(b)', 12), ('apr2025', 'Q1(c)', 4)]),
 ('equipartition-specific-heats', 'Equipartition of energy, degrees of freedom and the ratio of specific heats', 'Kinetic theory and thermodynamics', [('oct2024', 'Q1(a)', 4), ('oct2024', 'Q1(b)', 12), ('oct2024', 'Q1(c)', 4)]),
 ('thermal-equilibrium-reversibility', 'Thermal equilibrium, reversible and irreversible processes, Carnot numericals', 'Kinetic theory and thermodynamics', [('apr2025', 'Q2(a)', 2), ('apr2025', 'Q2(c)', 6), ('oct2024', 'Q2(a)', 4), ('oct2024', 'Q2(c)', 4)]),
 ('lens-combination', 'Deviation by a thin lens and two thin lenses in combination', 'Optics', [('oct2025', 'Q3(a)', 4), ('oct2025', 'Q3(b)', 12), ('oct2025', 'Q3(c)', 4)]),
 ('single-slit-diffraction', 'Fresnel and Fraunhofer diffraction, single slit intensity', 'Optics', [('oct2025', 'Q4(a)', 4), ('oct2025', 'Q4(b)', 12), ('oct2025', 'Q4(c)', 4)]),
 ('youngs-double-slit', 'Coherent sources and Young’s double-slit experiment', 'Optics', [('apr2025', 'Q3(a)', 5), ('apr2025', 'Q3(b)', 11), ('apr2025', 'Q3(c)', 4)]),
 ('newtons-rings', 'Interference of light and Newton’s rings', 'Optics', [('oct2024', 'Q7(a)', 4), ('oct2024', 'Q7(b)', 12), ('oct2024', 'Q7(c)', 4)]),
 ('simple-harmonic-motion', 'Simple harmonic motion: equation, solution, period and amplitude', 'Oscillations and waves', [('oct2024', 'Q3(a)', 4), ('oct2024', 'Q3(b)', 12), ('oct2024', 'Q3(c)', 4)]),
 ('damped-vibrations', 'Free, damped and forced vibrations; damped motion', 'Oscillations and waves', [('oct2025', 'Q5(a)', 4), ('oct2025', 'Q5(b)', 12), ('oct2025', 'Q5(c)', 4)]),
 ('lissajous-figures', 'Lissajous figures: two perpendicular simple harmonic motions', 'Oscillations and waves', [('apr2025', 'Q4(a)', 2), ('apr2025', 'Q4(b)', 12), ('apr2025', 'Q4(c)', 6)]),
 ('wave-motion-energy', 'Particle and wave velocity, wave equation, energy density', 'Oscillations and waves', [('apr2025', 'Q5(a)', 4), ('apr2025', 'Q5(b)', 10), ('apr2025', 'Q5(c)', 6), ('oct2024', 'Q4(a)', 4), ('oct2024', 'Q4(b)', 12), ('oct2024', 'Q4(c)', 4)]),
 ('reverberation', 'Reverberation time and Sabine’s formula', 'Acoustics', [('oct2025', 'Q6(a)', 4), ('oct2025', 'Q6(b)', 12), ('oct2025', 'Q6(c)', 4)]),
 ('electric-field-line-charge', 'Electric field, potential and field of a line charge; the dipole', 'Electrostatics', [('oct2025', 'Q7(a)', 4), ('oct2025', 'Q7(b)', 12), ('oct2025', 'Q7(c)', 4), ('oct2024', 'Q5(a)', 4), ('oct2024', 'Q5(b)', 12), ('oct2024', 'Q5(c)', 4)]),
 ('gauss-law-sheets', 'Electric flux, Gauss’s law and the field of sheets of charge', 'Electrostatics', [('apr2025', 'Q6(a)', 4), ('apr2025', 'Q6(b)', 12), ('apr2025', 'Q6(c)', 4)]),
 ('ohms-law-current-density', 'Ohm’s law, current density and drift velocity', 'Current electricity and magnetism', [('apr2025', 'Q7(a)', 4), ('apr2025', 'Q7(b)', 10), ('apr2025', 'Q7(c)', 6)]),
 ('biot-savart-force-on-wire', 'Biot–Savart law and the force on a current-carrying wire', 'Current electricity and magnetism', [('oct2024', 'Q6(a)', 4), ('oct2024', 'Q6(b)', 12), ('oct2024', 'Q6(c)', 4)]),
]

# Doubtful readings of the scans, to confirm with the owner
CONFIRM = [
 'Apr 2025 Q4(c): y = 12 sin(2\u03c0t/10 + \u03c0/4); the t is hard to see in the scan (the question asks the displacement at t = 1.25 s)',
 'Apr 2025 Q6(c): charge densities printed with a letter that looks like s; read as sigma',
 'Apr 2025 Q4(b): printed "having the same time"; kept as printed (probably "same time period")',
 'Oct 2025 Q6(c): volume in cm^3 and areas in cm^2 as printed (a real room would be m^3 and m^2)',
 'Oct 2025 Q7(c): field 2.5 x 10^-6 N/C as printed',
 'Oct 2025 Q4(c): screen 2.6 cm from the lens gives a wavelength of 8 x 10^-5 m (not visible light); answered as printed, with a note that 2.6 m would give 8 x 10^-7 m',
 'Oct 2024 / Apr 2025 wave question y = 0.1 sin 2pi(340t - 0.15): the printed equation has no x, so the wave velocity needs the second term read as 0.15x; assumption stated in the solution',
 'Oct 2024 Q1(c): kinetic energy of hydrogen per gram-molecule answered as translational 3/2 RT, with 5/2 RT (with rotation) shown as a note',
]

Q = {'oct2025': {}, 'apr2025': {}, 'oct2024': {}}
def q(p, k, m, html): Q[p][k] = (m, html)

# ===== October 2025 (paper dated 04/07/2026)
P = 'oct2025'
q(P, 'Q1(a)', 4, part('(a)', 'Write down the fundamental assumptions of the kinetic theory of gases.', 4))
q(P, 'Q1(b)', 12, part('(b)', 'Show using the kinetic theory that the mean kinetic energy of translation of one molecule of a perfect gas is ' + fr('3', '2') + '<i>kT</i>, where <i>k</i> is the Boltzmann&rsquo;s constant and <i>T</i> is the absolute temperature of the gas.', 12))
q(P, 'Q1(c)', 4, part('(c)', 'Calculate the average kinetic energy of molecule of a gas at a temperature of 305 K.', 4))
q(P, 'Q2(a)', 4, part('(a)', 'State the first and second laws of thermodynamics.', 4))
q(P, 'Q2(b)', 12, part('(b)', 'Show that the efficiency of a Carnot engine, using an ideal gas as the working substance, is &eta; = ' + fr('T<sub>1</sub> &minus; T<sub>2</sub>', 'T<sub>1</sub>') + ', where T<sub>1</sub> and T<sub>2</sub> are the temperatures of the source and the sink, respectively.', 12))
q(P, 'Q2(c)', 4, part('(c)', 'A Carnot engine is operated between two reservoirs of temperatures 420 K and 320 K. If the engine receives 1250 Cal form the reservoir at 420 K in each cycle, how many Calories does if reject to the reservoir at 320 K?', 4))
q(P, 'Q3(a)', 4, part('(a)', 'Explain that the deviation of the ray produced by the lens is independent of the direction of the ray.', 4))
q(P, 'Q3(b)', 12, part('(b)', 'Two thin convex lenses of focal lengths f<sub>1</sub>, and f<sub>2</sub> are placed coaxially in air a certain distance d apart. Show that their equivalent focal length f is given by <i>f</i> = ' + fr('f<sub>1</sub>f<sub>2</sub>', 'f<sub>1</sub> + f<sub>2</sub> &minus; d') + '.', 12))
q(P, 'Q3(c)', 4, part('(c)', 'Two thin convex lenses of focal lengths 22 cm and 6 cm are placed 12 cm apart. Find the positions of the principal points of the combination.', 4))
q(P, 'Q4(a)', 4, part('(a)', 'Distinguish between Fresnel and Fraunhofer classes of diffraction.', 4))
q(P, 'Q4(b)', 12, part('(b)', 'Derive the intensity equation of the single slit Fraunhofer diffraction of light as' + cen('<i>I</i> = R<sub>0</sub><sup>2</sup> ' + fr('sin<sup>2</sup> &beta;', '&beta;<sup>2</sup>') + ', where symbols have their usual meaning.'), 12))
q(P, 'Q4(c)', 4, part('(c)', 'In Fraunhofer diffraction due to a narrow slit a screen is placed 2.6 cm away from the lens to obtain the pattern. If the slit width is 0.26 mm and the first minima lie 8 mm on either side of the central maximum, calculate the wavelength of light.', 4))
q(P, 'Q5(a)', 4, part('(a)', 'What are free, damped and forced vibrations?', 4))
q(P, 'Q5(b)', 12, part('(b)', 'Establish the differential equation of damped motion. Derive the general solution of the damped vibration.', 12))
q(P, 'Q5(c)', 4, part('(c)', 'A particle of mass 4 g is subjected to an elastic force of 52 dyne cm<sup>&minus;1</sup> and a damping force of 14 dyne cm<sup>&minus;1</sup> s. Find whether the motion is oscillatory or not.', 4))
q(P, 'Q6(a)', 4, part('(a)', 'What are reverberation and reverberation time?', 4))
q(P, 'Q6(b)', 12, part('(b)', 'Find out the reverberation formula to express the rise and fall of sound in an auditorium.', 12))
q(P, 'Q6(c)', 4, part('(c)', 'The volume of a room is 600 cm<sup>3</sup>. The areas of wall, floor and ceiling are 220, 110 and 110 cm<sup>2</sup>, respectively. The average absorption coefficient for walls, ceiling and floor are 0.03, 0.80 and 0.06. Calculate the average sound absorption coefficient and the reverberation time.', 4))
q(P, 'Q7(a)', 4, part('(a)', 'What are electric field and electric field strength?', 4))
q(P, 'Q7(b)', 12, part('(b)', 'Show that the electric field due to an infinite line of charge at a point is given by ' + '<i>E</i> = ' + fr('&lambda;', '2&pi; &epsilon;<sub>o</sub> <i>y</i>') + ', where &lambda; is the linear charge density and <i>y</i> is the perpendicular distance of the point from the line.', 12))
q(P, 'Q7(c)', 4, part('(c)', 'An electric dipole consists of two opposite charges of magnitude 2.2 &times;10<sup>&minus;6</sup> C separated by a distance 1.2 cm. It is placed in an external electric field of 2.5 &times; 10<sup>&minus;6</sup> N/C. (i) What maximum torque does the field exert on the dipole? (ii) How much work must an external agent do to turn the dipole from its initial alignment given by <i>&theta;</i> = 0&deg; to final alignment <i>&theta;</i> = 90&deg;?', 4))

# ===== April 2025 (paper dated 18/11/2025)
P = 'apr2025'
q(P, 'Q1(a)', 4, part('(a)', 'Explain van der Waal&rsquo;s equation for a real gas.', 4))
q(P, 'Q1(b)', 12, part('(b)', 'Briefly describe the considerations which led van der Waals&rsquo; to his gas equation' + cen('( <i>P</i> + ' + fr('a', '<i>V</i><sup>2</sup>') + ' )( <i>V</i> &minus; <i>b</i> ) = <i>RT</i>.') + 'Discuss how far this equation is in keeping with experimental facts.', 12))
q(P, 'Q1(c)', 4, part('(c)', 'For carbon dioxide it is found that if unit pressure be taken as the standard barometric pressure and unit volume as the volume at N.T.P. then a = 0.00874 and b = 0.0023. Calculate T<sub>c</sub> for carbon dioxide gas.', 4))
q(P, 'Q2(a)', 2, part('(a)', 'Explain the thermal equilibrium.', 2))
q(P, 'Q2(b)', 12, part('(b)', 'What is efficiency of an engine? Derive an expression for the efficiency of a Carnot engine in terms of the temperature of the source and the sink.', 12))
q(P, 'Q2(c)', 6, part('(c)', 'A Carnot engine is operated between two reservoirs at temperatures of 450 K and 350 K. If the engine receives 1 kcal of heat from the source in each cycle, calculate (i) amount of heat rejected to the sink in each cycle, and (ii) efficiency of the engine.', 6))
q(P, 'Q3(a)', 5, part('(a)', 'What are coherent sources? Discuss why two independent sources of light of the same wavelength cannot produce interference fringes.', 5))
q(P, 'Q3(b)', 11, part('(b)', 'Describe Young&rsquo;s double-slit experiment and drive an expression for (i) intensity at a point on the screen and (ii) fringe-width.', 11))
q(P, 'Q3(c)', 4, part('(c)', 'In a double-slit experiment the separation between the slits is 2.5 mm and the distance of the screen from the slits is 50 cm. If the arrangement is illuminated with sodium light of wavelength 5890 &Aring;, calculate (i) the angular position of the first maxima, and (ii) the linear separation between two adjacent minima.', 4))
q(P, 'Q4(a)', 2, part('(a)', 'Define the lissajous figures.', 2))
q(P, 'Q4(b)', 12, part('(b)', 'Derive a general expression for the resultant vibration of a particle simultaneously acted upon two initially perpendicular simple harmonic vibrations, having the same time but different amplitudes and phase angles. What happens if the phase difference is (i) 0, (ii) &pi;/4 and (iii) &pi; radians?', 12))
q(P, 'Q4(c)', 6, part('(c)', 'A particle executes simple harmonic motion given by the equation,' + cen('<i>y</i> = 12 sin( ' + fr('2&pi;<i>t</i>', '10') + ' + &pi;/4 )') + 'Calculate (i) amplitude, (ii) frequency, and (iii) displacement at <i>t</i> = 1.25 sec.', 6))
q(P, 'Q5(a)', 4, part('(a)', 'Distinguish between the particle velocity and wave velocity.', 4))
q(P, 'Q5(b)', 10, part('(b)', 'Derive the differential equation of one dimensional wave equation.', 10))
q(P, 'Q5(c)', 6, part('(c)', 'The displacement (in metres) of a particle executing simple harmonic motion at any instant of time is given by,' + cen('<i>y</i> = 0.1 sin 2&pi;(340<i>t</i> &minus; 0.15)') + 'Calculate', 6,
   sub('(i)', 'wave velocity,') + sub('(ii)', 'wave length, and') + sub('(iii)', 'frequency.')))
q(P, 'Q6(a)', 4, part('(a)', 'Define electric flux. Give an expression for the flux in an electric field.', 4))
q(P, 'Q6(b)', 12, part('(b)', 'State and prove Gauss&rsquo;s law of electrostatics. Using this theorem, derive an expression for the electric field at a point due to a plane sheet of charge.', 12))
q(P, 'Q6(c)', 4, part('(c)', 'Portions of two large sheets of charge with uniform surface charge densities &sigma;<sub>+</sub> = +6.8 mC/m<sup>2</sup> and &sigma;<sub>&minus;</sub> = &minus;4.3 mC/m<sup>2</sup>. Find the electric field <i>E</i> of two sheets.', 4))
q(P, 'Q7(a)', 4, part('(a)', 'State and explain Ohm&rsquo;s law.', 4))
q(P, 'Q7(b)', 10, part('(b)', 'Explain the terms &lsquo;current density&rsquo; and &lsquo;drift velocity&rsquo; of electrons inside a conductor. Show that the current density, <i>j</i> = &minus;<i>ne</i> <i>V</i><sub>d</sub>.', 10))
q(P, 'Q7(c)', 6, part('(c)', 'A current of 3.0 A flows down a straight metal rod that has a 0.20 cm diameter. The rod is 1.5 m long and the potential difference between its ends is 40 V. Find (i) current density, (ii) field in the rod, and (iii) resistivity of the material of the rod.', 6))

# ===== October 2024 (paper dated 17/03/2025)
P = 'oct2024'
q(P, 'Q1(a)', 4, part('(a)', 'State the law of equipartition of energy in Thermodynamics.', 4))
q(P, 'Q1(b)', 12, part('(b)', 'Using the principle of equipartition of energy and degrees of freedom calculate theoretically the ratio of two specific heats for monoatomic and diatomic gases.', 12))
q(P, 'Q1(c)', 4, part('(c)', 'Calculate the kinetic energy of hydrogen per gram-molecule at 0&deg;C. [R = 8.3 &times; 10<sup>7</sup> ergs/mol-K]', 4))
q(P, 'Q2(a)', 4, part('(a)', 'Distinguish between reversible and irreversible processes in thermodynamics.', 4))
q(P, 'Q2(b)', 12, part('(b)', 'Define the efficiency of a heat engine and hence show that the efficiency of a carnot engine using an ideal gas is,' + cen('&eta; = ' + fr('T<sub>1</sub> &minus; T<sub>2</sub>', 'T<sub>1</sub>')) + 'where T<sub>1</sub> and T<sub>2</sub> are the temperatures of the source and the sink respectively.', 12))
q(P, 'Q2(c)', 4, part('(c)', 'Find the efficiency of a Carnot engine working between the steam point and the ice point.', 4))
q(P, 'Q3(a)', 4, part('(a)', 'Define Simple harmonic motion (SHM) with examples.', 4))
q(P, 'Q3(b)', 12, part('(b)', 'Obtain the differential equation of a SHM and hence find its solution.', 12))
q(P, 'Q3(c)', 4, part('(c)', 'A body describe SHM has a maximum acceleration of 8&pi; ms<sup>&minus;2</sup> and maximum speed of 1.6 ms<sup>&minus;1</sup>. Find the period T and amplitude a.', 4))
q(P, 'Q4(a)', 4, part('(a)', 'Define particle velocity and wave velocity.', 4))
q(P, 'Q4(b)', 12, part('(b)', 'Show that the energy density of a plane progressive wave is given by,' + cen('<i>E</i> = 2&pi;<sup>2</sup><i>n</i><sup>2</sup><i>a</i><sup>2</sup>&rho;') + 'where the symbols have their usual meanings.', 12))
q(P, 'Q4(c)', 4, part('(c)', 'The displacement (in meters) of a particle executing SHM at any instant of time is given by,' + cen('<i>y</i> = 0.1 sin 2&pi;(340<i>t</i> &minus; 0.15)') + 'Calculate (i) the amplitude, (ii) the wave velocity, (iii) Frequency and (iv) time period.', 4))
q(P, 'Q5(a)', 4, part('(a)', 'Define electric field and electric potential.', 4))
q(P, 'Q5(b)', 12, part('(b)', 'State Gauss&rsquo;s theorem in electrostatics. Using this theorem, derive an expression for the electric field intensity due to an infinitely long, straight wire of linear charge density &lambda;.', 12))
q(P, 'Q5(c)', 4, part('(c)', 'An infinite line charge produces a field of 9 &times; 10<sup>4</sup> NC<sup>&minus;1</sup> at a distance of 2 cm. Calculate the linear charge density.', 4))
q(P, 'Q6(a)', 4, part('(a)', 'State and explain Biot-savart law.', 4))
q(P, 'Q6(b)', 12, part('(b)', 'If a straight metal wire of length &lsquo;<i>l</i>&rsquo; carrying a current &lsquo;<i>i</i>&rsquo; is placed at right angles to a uniform magnetic field <b>B</b> then show that the sideways deflecting force on it is given by, <b>F</b> = <i>i</i><b>l</b> &times; <b>B</b>.', 12))
q(P, 'Q6(c)', 4, part('(c)', 'A wire of length 0.800 m carrying a current of 2.75 A, placed perpendicular to a uniform magnetic field, experiences a force of 2.85 N. What is the magnitude of the magnetic field where the wire is located?', 4))
q(P, 'Q7(a)', 4, part('(a)', 'What is the interference of light? Write down the conditions of interference.', 4))
q(P, 'Q7(b)', 12, part('(b)', 'Describe the theory of Newton&rsquo;s rings to determine the radius of curvature of a plano- convex lens.', 12))
q(P, 'Q7(c)', 4, part('(c)', 'The diameters of two consecutive Newton&rsquo;s rings in reflected light of &lambda; = 5890&Aring; are 2.00 cm and 2.02 cm. Find the radius of plano - convex lens used.', 4))
