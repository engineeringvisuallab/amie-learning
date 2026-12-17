"""Quick exam-style solutions (list of lines) for chemistry questions that have no voice lesson. Shown on the subject page under 'Show solution'."""
B = lambda t: '<b>%s</b>' % t
LMA = ["<b>Law of mass action</b> (Guldberg and Waage): at constant temperature the rate of a chemical reaction is directly proportional to the product of the active masses (molar concentrations) of the reactants, each raised to the power of its stoichiometric coefficient.",
       "For aA + bB &#8652; cC + dD: forward rate = k<sub>f</sub>[A]<sup>a</sup>[B]<sup>b</sup>, backward rate = k<sub>b</sub>[C]<sup>c</sup>[D]<sup>d</sup>. At equilibrium the two rates are equal, so <b>K<sub>c</sub> = k<sub>f</sub>/k<sub>b</sub> = [C]<sup>c</sup>[D]<sup>d</sup> / ([A]<sup>a</sup>[B]<sup>b</sup>)</b>."]
DYN = ["<b>Dynamic equilibrium:</b> the state of a reversible reaction in which the forward and backward reactions go on at the same rate, so the concentrations stay constant. The reactions do not stop; that is why it is dynamic and not static."]
HET = ["<b>Heterogeneous equilibrium:</b> an equilibrium in which the substances are in different phases. The concentration of a pure solid or pure liquid is constant, so it is left out of the constant.",
       "Example: CaCO<sub>3</sub>(s) &#8652; CaO(s) + CO<sub>2</sub>(g); K<sub>c</sub> = [CO<sub>2</sub>] and K<sub>p</sub> = p<sub>CO2</sub>."]
THERMO = ["<b>Thermodynamic equilibrium constant:</b> K = &Pi;a<sub>i</sub><sup>&nu;<sub>i</sub></sup>, written with activities (a = &gamma;c; fugacity for gases) instead of concentrations. It has no unit, depends only on temperature, and is linked to free energy by &Delta;G&deg; = &minus;RT ln K."]
H2O = ["Balanced equation: 2H<sub>2</sub>O(g) &#8652; 2H<sub>2</sub>(g) + O<sub>2</sub>(g). &alpha; = 1.18/100 = 0.0118, P = 1 atm.",
       "Start with 1 mol H<sub>2</sub>O. At equilibrium: H<sub>2</sub>O = 1 &minus; &alpha;, H<sub>2</sub> = &alpha;, O<sub>2</sub> = &alpha;/2, total = 1 + &alpha;/2.",
       "K<sub>p</sub> = (p<sub>H2</sub>)&sup2; p<sub>O2</sub> / (p<sub>H2O</sub>)&sup2; = &alpha;&sup3;P / [2(1 &minus; &alpha;)&sup2;(1 + &alpha;/2)]",
       "= (0.0118)&sup3; &times; 1 / [2 &times; (0.9882)&sup2; &times; 1.0059] = 1.643 &times; 10<sup>&minus;6</sup> / 1.964",
       "<b>K<sub>p</sub> = 8.4 &times; 10<sup>&minus;7</sup> atm</b>"]
HENRY = ["<b>Henry&rsquo;s law:</b> at constant temperature, the solubility of a gas in a liquid is directly proportional to the pressure (partial pressure) of the gas above the liquid. &nbsp; <b>p = K<sub>H</sub> x</b> &nbsp; or &nbsp; <b>m = kP</b>.",
         "Explanation: more pressure forces more gas molecules into the liquid. When the pressure is released (a soda bottle opened), the dissolved gas escapes as bubbles.",
         "<b>Limitations:</b> (1) the temperature must be constant; (2) it fails at high pressure; (3) the gas must not react with the solvent (NH<sub>3</sub>, HCl in water do not obey); (4) the gas must not associate or dissociate in solution; (5) the solution must be dilute."]
ELCELL = ["Electrochemical (galvanic) cell: chemical energy &rarr; electrical energy; the cell reaction is spontaneous. Electrolytic cell: electrical energy &rarr; chemical energy; the reaction is non-spontaneous and needs an external source.",
          "Electrodes: in the galvanic cell the anode is negative and the cathode is positive; in the electrolytic cell the anode is positive and the cathode is negative. Oxidation is always at the anode, reduction at the cathode.",
          "Two half-cells joined by a salt bridge in a galvanic cell; one vessel, no salt bridge, in an electrolytic cell.",
          "Examples: Daniell cell (galvanic); electrolysis of molten NaCl, electroplating (electrolytic).",
          "The electrolytic reaction can be reversed to give the galvanic reaction, and the galvanic cell is the source of current, the electrolytic cell is the consumer."]
SHE_DEF = ["<b>Standard hydrogen electrode (SHE):</b> a reference electrode, Pt, H<sub>2</sub>(1 atm) | H<sup>+</sup>(1 M), whose potential is arbitrarily taken as 0.000 V at all temperatures. Half reaction: H<sup>+</sup> + e<sup>&minus;</sup> &#8652; &frac12;H<sub>2</sub>."]
SHE_PREP = ["<b>Preparation:</b> a platinum foil coated with platinum black is dipped in a solution of 1 M H<sup>+</sup> (1 M HCl). Pure hydrogen gas at 1 atm pressure is bubbled over the foil at 25&deg;C. The platinum black adsorbs the hydrogen, so the foil behaves as a hydrogen electrode."]
SHE_WHY = ["<b>Why it is not used in routine work:</b> (1) pure hydrogen at exactly 1 atm and 1 M H<sup>+</sup> (unit activity) are hard to maintain; (2) the platinum black is poisoned by traces of As, S, CO and Hg compounds; (3) it cannot be used with oxidising agents (Fe<sup>3+</sup>, MnO<sub>4</sub><sup>&minus;</sup>) that react with the hydrogen; (4) it is bulky and inconvenient. Secondary electrodes (calomel, Ag/AgCl) are used instead."]
ELNEG = ["<b>Electronegativity:</b> the power of an atom to attract the shared electron pair towards itself in a bond.",
         "Down the halogen group the order is <b>F (4.0) &gt; Cl (3.0) &gt; Br (2.8) &gt; I (2.5)</b>.",
         "Reason: going down the group, an extra shell is added at each step, so the atomic size increases, the bonding pair is farther from the nucleus and is more screened by the inner shells. The nuclear attraction on the bonding pair decreases, so the electronegativity decreases."]
TM = ["<b>Transition metals:</b> d-block elements whose atoms or ions have a partially filled d-orbital. General configuration (n&minus;1)d<sup>1&ndash;10</sup> ns<sup>1&ndash;2</sup> (Sc to Zn, Fe, Cu, Ni...).",
      "<b>Properties:</b> (1) variable oxidation states (Mn: +2 to +7); (2) coloured ions by d&ndash;d transitions (Cu<sup>2+</sup> blue); (3) paramagnetism from unpaired electrons; (4) catalytic activity (Fe in the Haber process, V<sub>2</sub>O<sub>5</sub> in the contact process, Ni, Pt); (5) formation of complex ions; (6) high melting point, hardness, good conductivity; (7) formation of alloys."]
HNEUT = ["<b>Heat of neutralization:</b> the heat released when one gram-equivalent of an acid is neutralized by one gram-equivalent of a base in dilute solution (forming one mole of water).",
         "For a strong acid and a strong base, H<sup>+</sup> + OH<sup>&minus;</sup> &rarr; H<sub>2</sub>O, &Delta;H = <b>&minus;57.3 kJ mol<sup>&minus;1</sup></b> (&minus;13.7 kcal). It is constant because both are completely ionised, so only this one reaction takes place.",
         "For a weak acid or weak base the value is lower (CH<sub>3</sub>COOH + NaOH = &minus;55.2 kJ) because some heat is used up in ionising the weak electrolyte completely."]
OSM = ["<b>Osmosis:</b> the flow of solvent through a semipermeable membrane from the dilute solution (or pure solvent) to the concentrated solution. <b>Osmotic pressure (&pi;):</b> the extra pressure that must be applied to the solution to stop the osmosis.",
       "<b>van&rsquo;t Hoff equation</b> for dilute solutions: <b>&pi;V = nRT</b>, or &pi; = CRT. (&pi; &prop; C at constant T; &pi; &prop; T at constant C; equal &pi; = isotonic solutions.)",
       "Molar mass: M = wRT/(&pi;V). Uses: finding molar mass, reverse osmosis for desalination, water balance in cells."]
REV = ["<b>Reversible cell:</b> a cell whose reaction can be reversed by applying an opposing external EMF slightly greater than the cell EMF, the cell then working in the reverse direction with the opposite reaction. Example: Daniell cell Zn | ZnSO<sub>4</sub> || CuSO<sub>4</sub> | Cu (Zn dissolves, Cu deposits; on reversal Cu dissolves, Zn deposits).",
       "<b>Irreversible cell:</b> a cell whose reaction on passing current in the opposite direction is not the reverse reaction. Example: Zn | H<sub>2</sub>SO<sub>4</sub> | Ag. The cell reaction is Zn + 2H<sup>+</sup> &rarr; Zn<sup>2+</sup> + H<sub>2</sub>; on reversal Ag dissolves and O<sub>2</sub> or Ag<sup>+</sup> forms, not the original substances."]
QN_DEF = ["<b>Quantum numbers:</b> a set of numbers which describe the state (energy, shape, orientation, spin) of an electron in an atom. They are <b>n</b> (principal: shell, size, energy; 1, 2, 3 ...), <b>l</b> (azimuthal: subshell, shape; 0 to n&minus;1), <b>m</b> (magnetic: orientation; &minus;l to +l) and <b>s</b> (spin: +&frac12; or &minus;&frac12;).",
          "<b>Why four are necessary:</b> n, l and m together fix one orbital (its energy, shape and direction in space). But one orbital can hold two electrons, and they must be told apart. The fourth number, spin, distinguishes them. By Pauli&rsquo;s principle no two electrons of an atom can have all four numbers equal, so four numbers are needed to describe an electron completely."]
QN_N2 = ["<b>Quantum numbers:</b> n (principal, shell and energy), l (azimuthal, shape of subshell), m (magnetic, orientation of orbital), s (spin).",
         "<b>For n = 2:</b> l = 0 and 1.",
         "l = 0 (2s): m = 0; s = +&frac12; or &minus;&frac12; (1 orbital, 2 electrons).",
         "l = 1 (2p): m = &minus;1, 0, +1; s = +&frac12; or &minus;&frac12; for each (3 orbitals, 6 electrons)."]
PAULI = ["<b>Pauli&rsquo;s exclusion principle:</b> no two electrons in an atom can have the same set of all four quantum numbers. So one orbital (same n, l, m) holds at most two electrons, with opposite spins (s = +&frac12; and &minus;&frac12;).",
         "For n = 2: l = 0 gives m = 0, that is 1 orbital (2s); l = 1 gives m = &minus;1, 0, +1, that is 3 orbitals (2p). Total orbitals = 4 = n&sup2;.",
         "Each orbital has 2 electrons, so the maximum number of electrons = 4 &times; 2 = <b>8</b>. In general the maximum is 2n&sup2; = 2(2)&sup2; = 8."]
SALT = ["<b>Salt bridge:</b> a U-tube filled with a gel (agar) containing a concentrated inert electrolyte such as KCl or KNO<sub>3</sub>, joining the two half-cells of a galvanic cell.",
        "<b>Functions:</b> (1) it completes the electrical circuit by letting ions flow between the half-cells; (2) it keeps the two solutions electrically neutral; (3) it removes the liquid junction potential, because K<sup>+</sup> and Cl<sup>&minus;</sup> have nearly equal ionic mobilities."]
MOLC = ["<b>Specific conductance</b> &kappa;: the conductance of 1 cm<sup>3</sup> of the solution. <b>Molar conductance</b> &Lambda;<sub>m</sub> = the conductance of the solution containing 1 mole of the electrolyte placed between two parallel electrodes 1 cm apart.",
        "<b>&Lambda;<sub>m</sub> = &kappa; &times; 1000 / C</b> (S cm&sup2; mol<sup>&minus;1</sup>, C in mol L<sup>&minus;1</sup>).",
        "On dilution &Lambda;<sub>m</sub> increases (more ionisation for weak electrolytes, less interionic attraction for strong ones) and reaches the limiting value &Lambda;&deg; at infinite dilution. <b>Kohlrausch&rsquo;s law:</b> &Lambda;&deg; = &lambda;&deg;<sub>+</sub> + &lambda;&deg;<sub>&minus;</sub>."]
ACTE = ["<b>Activation energy (E<sub>a</sub>):</b> the minimum extra energy that reacting molecules must have, above the average energy, to be able to react: E<sub>a</sub> = threshold energy &minus; average energy of the reactants.",
        "<b>Arrhenius equation:</b> k = A e<sup>&minus;E<sub>a</sub>/RT</sup>, or log k = log A &minus; E<sub>a</sub>/(2.303RT). A graph of log k against 1/T is a straight line of slope &minus;E<sub>a</sub>/(2.303R).",
        "A reaction with a lower E<sub>a</sub> is faster; a catalyst speeds up a reaction by giving it a path of lower E<sub>a</sub>. Using k<sub>1</sub>, k<sub>2</sub> at T<sub>1</sub>, T<sub>2</sub>: log(k<sub>2</sub>/k<sub>1</sub>) = (E<sub>a</sub>/2.303R)(1/T<sub>1</sub> &minus; 1/T<sub>2</sub>)."]
GLUC = ["Moles of glucose = mass / molar mass = 2.82 / 180 = 0.01567 mol.",
        "Mass of solvent = 30 g = 0.030 kg.",
        "Molality m = moles of solute / kg of solvent = 0.01567 / 0.030 = <b>0.522 mol kg<sup>&minus;1</sup></b>."]
LEWISBL = ["<b>Bronsted&ndash;Lowry:</b> an acid is a proton (H<sup>+</sup>) donor and a base is a proton acceptor. It needs a proton and works mainly in protic solvents. Example: HCl + NH<sub>3</sub> &rarr; NH<sub>4</sub><sup>+</sup> + Cl<sup>&minus;</sup> (conjugate pairs HCl/Cl<sup>&minus;</sup>, NH<sub>4</sub><sup>+</sup>/NH<sub>3</sub>).",
           "<b>Lewis:</b> an acid is an electron-pair acceptor and a base is an electron-pair donor. Example: BF<sub>3</sub> + :NH<sub>3</sub> &rarr; F<sub>3</sub>B&larr;NH<sub>3</sub>. No proton is needed, so substances like BF<sub>3</sub>, AlCl<sub>3</sub> and metal ions (Ag<sup>+</sup>) are acids.",
           "<b>Comparison:</b> the Lewis concept is more general. Every Bronsted base is also a Lewis base (it has a lone pair) but not every Lewis acid is a Bronsted acid. Lewis acid&ndash;base reactions form coordinate bonds, while Bronsted reactions are proton transfers."]
LEWIS_ELNEG = ELNEG
SOL = {}
def put(p, k, v): SOL[(p, k)] = v
put('oct2024','Q1(a)', LMA + HET + DYN)
put('oct2024','Q1(c)', H2O)
put('oct2024','Q3(a)', HENRY)
put('oct2024','Q5(a)', ELCELL)
put('oct2024','Q5(b)', SHE_DEF + SHE_PREP + SHE_WHY)
put('oct2024','Q6(c)', ELNEG)
put('oct2024','Q7(a)', TM)
put('oct2024','Q7(b)', HNEUT)
put('oct2024','Q7(d)', OSM)
put('apr2024','Q2(a)', LMA + DYN)
put('apr2024','Q4(a)', REV)
put('apr2024','Q6(a)', QN_DEF)
put('apr2024','Q7(a)', HENRY)
put('apr2024','Q7(b)', SALT)
put('apr2024','Q7(c)', OSM)
put('apr2024','Q7(d)', TM)
put('apr2022','Q2(a)', LMA + DYN + THERMO)
put('apr2022','Q3(d)', GLUC)
put('apr2022','Q4(a)', REV)
put('apr2022','Q4(c)', SHE_DEF + SHE_PREP)
put('apr2022','Q5(a)', LEWISBL)
put('apr2022','Q6(a)', QN_N2)
put('apr2022','Q6(b)', PAULI)
put('apr2022','Q6(d)', ELNEG)
put('apr2022','Q7(a)', MOLC)
put('apr2022','Q7(c)', OSM)
put('apr2022','Q7(d)', ACTE)
put('apr2022','Q7(e)', TM)
