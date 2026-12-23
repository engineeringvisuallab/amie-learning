DATA = {
"title": "Chemistry",
"intro": "Gases, equilibrium, kinetics, solutions, electrochemistry, thermochemistry and atomic structure, with the units chemists use (atm, mol, kcal, eV).",
"formulas": [
 ["Gases and the mole", [
  ["Ideal gas equation", "PV = nRT;  R = 0.0821 L·atm/(mol·K) = 8.314 J/(mol·K) = 1.987 cal/(mol·K)"],
  ["Moles", "n = mass/molar mass = N/N_A"],
  ["Dalton's law", "P_total = P₁ + P₂ + …;  partial pressure Pᵢ = xᵢ P_total"],
  ["Graham's law", "r₁/r₂ = √(M₂/M₁)"],
  ["Concentration", "Molarity M = moles of solute / litres of solution;  molality m = moles / kg of solvent;  mole fraction x = nᵢ/Σn"]]],
 ["Chemical equilibrium", [
  ["Kc and Kp", "For aA + bB ⇌ cC + dD: Kc = [C]ᶜ[D]ᵈ/([A]ᵃ[B]ᵇ);  Kp = (P_C)ᶜ(P_D)ᵈ/((P_A)ᵃ(P_B)ᵇ)"],
  ["Relation of Kp and Kc", "Kp = Kc (RT)^Δn,  Δn = moles of gaseous products − moles of gaseous reactants"],
  ["Dissociation, PCl₅ ⇌ PCl₃ + Cl₂", "Kp = α² P/(1 − α²)  (α = degree of dissociation, P = total pressure)"],
  ["Dissociation, N₂O₄ ⇌ 2NO₂", "Kp = 4α² P/(1 − α²)"],
  ["Free energy and K", "ΔG° = −RT ln K = −2.303 RT log K"],
  ["Van't Hoff equation", "ln(K₂/K₁) = (ΔH°/R)(1/T₁ − 1/T₂)"],
  ["Le Chatelier's principle", "The system at equilibrium shifts to oppose any change of concentration, pressure or temperature"]]],
 ["Chemical kinetics", [
  ["Zero order", "[A] = [A]₀ − kt;  t½ = [A]₀/(2k)"],
  ["First order", "ln[A] = ln[A]₀ − kt;  k = (2.303/t) log([A]₀/[A]);  t½ = 0.693/k"],
  ["Second order (one reactant)", "1/[A] = 1/[A]₀ + kt;  t½ = 1/(k[A]₀)"],
  ["Arrhenius equation", "k = A e^(−Ea/RT);  ln(k₂/k₁) = (Ea/R)(1/T₁ − 1/T₂)"],
  ["Rate law", "rate = k [A]ᵐ [B]ⁿ;  overall order = m + n"]]],
 ["Solutions", [
  ["Raoult's law", "P_A = x_A P°_A;  relative lowering (P° − P)/P° = x_solute"],
  ["Boiling-point elevation", "ΔT_b = K_b m;  M₂ = 1000 K_b w₂ / (ΔT_b w₁)  (w₁ solvent in g)"],
  ["Freezing-point depression", "ΔT_f = K_f m"],
  ["Osmotic pressure", "π = C R T"],
  ["Van't Hoff factor", "i = observed colligative property / calculated;  use ΔT = i K m for electrolytes"],
  ["Phase rule", "F = C − P + 2"]]],
 ["Ionic equilibrium", [
  ["Water", "K_w = [H⁺][OH⁻] = 10⁻¹⁴ at 25 °C;  pH + pOH = 14"],
  ["pH", "pH = −log[H⁺];  pOH = −log[OH⁻]"],
  ["Acid and base constants", "K_a K_b = K_w;  pK = −log K"],
  ["Henderson equation (buffer)", "pH = pK_a + log([salt]/[acid]);  pOH = pK_b + log([salt]/[base])"],
  ["Solubility product", "K_sp = product of ion concentrations raised to their coefficients"]]],
 ["Electrochemistry", [
  ["Cell EMF", "E°cell = E°cathode − E°anode (reduction potentials)"],
  ["Nernst equation", "E = E° − (RT/nF) ln Q = E° − (0.0592/n) log Q at 25 °C"],
  ["Free energy of a cell", "ΔG = −nFE;  ΔG° = −nFE°"],
  ["Faraday's laws", "m = Z I t = (M/nF) I t;  F = 96485 C/mol"],
  ["Conductance", "κ = G (l/A);  Λm = κ/C"]]],
 ["Thermochemistry", [
  ["ΔH and ΔU", "ΔH = ΔU + Δn RT"],
  ["Enthalpy of reaction", "ΔH° = Σ ΔHf°(products) − Σ ΔHf°(reactants)"],
  ["Kirchhoff's equation", "ΔH₂ − ΔH₁ = ΔCp (T₂ − T₁)"],
  ["Gibbs equation", "ΔG = ΔH − TΔS;  spontaneous if ΔG < 0"],
  ["Hess's law", "Total ΔH depends only on initial and final states, not on the path"]]],
 ["Atomic structure", [
  ["Bohr radius", "rₙ = n² a₀/Z;  a₀ = 0.529 Å"],
  ["Bohr energy", "Eₙ = −13.6 Z²/n² eV = −2.18 × 10⁻¹⁸ Z²/n² J"],
  ["Rydberg formula", "1/λ = R_H Z² (1/n₁² − 1/n₂²);  R_H = 1.097 × 10⁷ m⁻¹"],
  ["Photon energy", "E = hν = hc/λ"],
  ["de Broglie", "λ = h/(m v)"],
  ["Heisenberg", "Δx · Δp ≥ h/(4π)"]]]
],
"abbr": [
 ["STP / NTP", "standard / normal temperature and pressure"], ["SATP", "standard ambient temperature and pressure (25 °C, 1 bar)"],
 ["Kp, Kc", "equilibrium constant in pressure / concentration"], ["Ksp", "solubility product"], ["Ka, Kb, Kw", "acid, base, water ionisation constants"],
 ["EMF", "electromotive force"], ["SHE", "standard hydrogen electrode"], ["ΔH, ΔU, ΔG, ΔS", "change in enthalpy, internal energy, Gibbs energy, entropy"],
 ["VSEPR", "valence shell electron pair repulsion"], ["IUPAC", "International Union of Pure and Applied Chemistry"], ["MO / LCAO", "molecular orbital / linear combination of atomic orbitals"],
 ["(s) (l) (g) (aq)", "solid, liquid, gas, aqueous"], ["α", "degree of dissociation"], ["Ea", "activation energy"], ["t½", "half-life"],
 ["N_A", "Avogadro number 6.022 × 10²³ per mol"], ["Z", "atomic number or electrochemical equivalent (read the context)"], ["i", "Van't Hoff factor"]
],
"units": [
 ["Amount of substance", "n", "mole (mol)", "mol", "SI base unit"],
 ["Molar mass", "M", "g/mol", "g/mol", "mass ÷ amount = g ÷ mol"],
 ["Molarity", "M", "mol/L", "mol/dm³", "mol ÷ L; 1 L = 1 dm³"],
 ["Pressure", "P", "atm, Pa", "kg/(m·s²)", "Pa = N/m²; 1 atm = 101325 Pa = 760 mm Hg"],
 ["Gas constant", "R", "J/(mol·K)", "kg·m²/(s²·mol·K)", "R = PV/(nT); (Pa·m³)/(mol·K) = J/(mol·K); also 0.0821 L·atm/(mol·K)"],
 ["Energy", "E, ΔH", "joule (J), kcal", "kg·m²/s²", "J = N·m;  1 kcal = 4184 J"],
 ["First-order rate constant", "k", "per second (s⁻¹)", "1/s", "rate (M/s) = k × [A] (M) so k = 1/s"],
 ["Second-order rate constant", "k", "L/(mol·s)", "L·mol⁻¹·s⁻¹", "rate = k[A]² so k = (M/s) ÷ M² = 1/(M·s)"],
 ["Zero-order rate constant", "k", "mol/(L·s)", "M/s", "rate = k, so k has the unit of rate"],
 ["Kp unit", "Kp", "atm^Δn", "—", "Kp = (pressure)^Δn; no unit when Δn = 0"],
 ["Electric charge", "Q", "coulomb (C)", "A·s", "Q = I t = A × s;  F = 96485 C/mol"],
 ["Cell potential", "E", "volt (V)", "kg·m²/(s³·A)", "V = J/C"],
 ["Electron energy", "E", "electron volt (eV)", "1.602 × 10⁻¹⁹ J", "work to move one electron through 1 V = e × 1 V"],
 ["Wavelength", "λ", "nm, Å", "m", "1 nm = 10⁻⁹ m;  1 Å = 10⁻¹⁰ m"],
 ["Wavenumber", "ν̄", "per metre (m⁻¹)", "1/m", "ν̄ = 1/λ"],
 ["Conductivity", "κ", "S/m", "A²·s³/(kg·m³)", "κ = 1/ρ; ohm⁻¹ = siemens (S)"]
],
"conv": [
 ["1 atm", "760 mm Hg = 1.01325 bar = 101325 Pa"], ["1 cal", "4.184 J"], ["1 L", "1 dm³ = 10⁻³ m³"], ["1 eV", "96.485 kJ/mol"],
 ["T(K)", "t(°C) + 273.15"], ["Molar volume at STP", "22.4 L/mol (0 °C, 1 atm)"], ["2.303 RT at 25 °C", "1.364 kcal/mol (= 5.708 kJ/mol)"]
]
}
