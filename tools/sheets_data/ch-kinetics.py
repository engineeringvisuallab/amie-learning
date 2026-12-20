DATA = {
"title": "Kinetics and Reactor Design",
"intro": "Rate laws, integrated rate equations, ideal batch, CSTR and PFR design equations, reactor networks, residence time distribution and catalyst effectiveness.",
"formulas": [
 ["Rate laws and conversion", [
  ["Rate of reaction", "−r_A = − (1/V) dN_A/dt = k C_Aⁿ;  rate constant units depend on the order n"],
  ["Conversion", "X_A = (N_A0 − N_A) / N_A0;  N_A = N_A0 (1 − X_A)"],
  ["Concentration (constant volume)", "C_A = C_A0 (1 − X_A)"],
  ["Concentration (variable volume)", "C_A = C_A0 (1 − X_A) / (1 + ε_A X_A);  ε_A = (V₁ − V₀) / V₀  (V₁, V₀ = volume at X = 1 and at X = 0)"],
  ["Arrhenius", "k = A e^(−E_a / R T);  ln (k₂/k₁) = (E_a / R)(1/T₁ − 1/T₂)"],
  ["Stoichiometric table", "C_i = C_A0 (Θ_i + ν_i X_A) / (1 + ε_A X_A)"]]],
 ["Integrated rate equations (batch, constant volume)", [
  ["Zero order", "C_A = C_A0 − k t;  t½ = C_A0 / (2k)"],
  ["First order", "ln (C_A0 / C_A) = k t;  C_A = C_A0 e^(−kt);  t½ = 0.693 / k"],
  ["Second order (A → products)", "1/C_A − 1/C_A0 = k t;  t½ = 1 / (k C_A0)"],
  ["Order n", "t½ ∝ C_A0^(1−n)"],
  ["Reversible first order", "ln [(X_e) / (X_e − X)] = k₁ t / X_e  (X_e equilibrium conversion)"]]],
 ["Ideal reactor design equations", [
  ["Batch", "t = N_A0 ∫₀^X dX / [(−r_A) V]  (constant volume: t = C_A0 ∫ dX / (−r_A))"],
  ["CSTR", "V = F_A0 X / (−r_A)  (rate at exit conditions)"],
  ["PFR", "V = F_A0 ∫₀^X dX / (−r_A);  dX / dV = −r_A / F_A0"],
  ["Space time and space velocity", "τ = V / v₀ = C_A0 V / F_A0;  space velocity = 1 / τ"],
  ["Molar flow", "F_A0 = C_A0 v₀"],
  ["PBR (packed bed)", "W = F_A0 ∫₀^X dX / (−r_A′)  (catalyst weight)"]]],
 ["First-order reactor results", [
  ["CSTR", "X = k τ / (1 + k τ)"],
  ["PFR", "X = 1 − e^(−k τ)"],
  ["N equal CSTRs in series", "1 − X_N = 1 / (1 + k τ_i)ᴺ;  τ_total = N τ_i"],
  ["Comparison", "For positive order PFR volume < CSTR volume for the same conversion"],
  ["Recycle reactor", "Recycle ratio R = recycle flow / product flow;  R → 0 is PFR, R → ∞ is CSTR"]]],
 ["Multiple reactions", [
  ["Selectivity", "S_DU = rate of desired product / rate of undesired product"],
  ["Yield", "Y_D = moles of D formed / moles of A reacted"],
  ["Parallel reactions", "A → D (k₁, order α₁);  A → U (k₂, order α₂):  S = (k₁/k₂) C_A^(α₁ − α₂)"],
  ["Series reactions", "A → B → C:  C_B,max at t = ln (k₂/k₁) / (k₂ − k₁)"]]],
 ["Non-ideal flow and catalysis", [
  ["Residence time distribution", "E(t) with ∫₀^∞ E dt = 1;  mean t̄ = ∫ t E dt;  variance σ² = ∫ (t − t̄)² E dt"],
  ["Ideal flow", "PFR: all elements stay t̄ = τ;  CSTR: E(t) = (1/τ) e^(−t/τ)"],
  ["Thiele modulus (first order, slab)", "φ = L √(k / D_e);  effectiveness η = tanh φ / φ"],
  ["Michaelis–Menten", "v = V_max S / (K_m + S)"],
  ["Adiabatic reactor", "T = T₀ + (−ΔH_R) X / (Σ Θ_i C_p,i)  (energy balance)"]]]
],
"abbr": [
 ["CSTR / MFR", "continuous stirred tank (mixed flow) reactor"], ["PFR", "plug flow reactor"], ["PBR", "packed bed reactor"], ["BR", "batch reactor"], ["RTD", "residence time distribution"], ["X_A", "conversion of A"],
 ["τ", "space time"], ["ε_A", "volume change factor"], ["Θ_i", "initial molar ratio of i to A"], ["E_a", "activation energy"], ["A", "frequency (pre-exponential) factor"], ["Da", "Damköhler number k τ C_A0^(n−1)"],
 ["−r_A", "rate of disappearance of A"], ["LH / MM", "Langmuir–Hinshelwood / Michaelis–Menten kinetics"], ["F_A0", "molar feed rate of A"]
],
"units": [
 ["Rate of reaction", "−r_A", "mol/(L·s), mol/(m³·s)", "mol/(m³·s)", "moles ÷ (volume × time)"],
 ["First-order rate constant", "k", "s⁻¹", "1/s", "(mol/(L·s)) ÷ (mol/L)"],
 ["Second-order rate constant", "k", "L/(mol·s)", "m³/(mol·s)", "(mol/(L·s)) ÷ (mol/L)²"],
 ["Order n rate constant", "k", "(mol/L)^(1−n)/s", "—", "k = rate ÷ C_Aⁿ"],
 ["Concentration", "C", "mol/L, mol/m³", "mol/m³", "moles ÷ volume"],
 ["Molar flow rate", "F", "mol/s", "mol/s", "moles ÷ time"],
 ["Volumetric flow rate", "v₀", "m³/s, L/min", "m³/s", "volume ÷ time"],
 ["Space time", "τ", "s, min, h", "s", "V ÷ v₀ = (m³) ÷ (m³/s)"],
 ["Activation energy", "E_a", "J/mol, kJ/mol", "kg·m²/(s²·mol)", "energy ÷ amount"],
 ["Conversion", "X", "no unit (0 to 1)", "—", "fraction reacted"]
],
"conv": [["R", "8.314 J/(mol·K) = 1.987 cal/(mol·K)"], ["1 L", "10⁻³ m³"], ["1 cal", "4.184 J"], ["ln x", "2.303 log₁₀ x"], ["1 kmol", "1000 mol"]]
}
