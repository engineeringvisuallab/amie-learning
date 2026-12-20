DATA = {
"title": "Power System Analysis",
"intro": "Per unit system, symmetrical components, fault analysis, bus admittance matrix, load flow methods, stability and economic dispatch.",
"formulas": [
 ["Per unit system", [
  ["Base values", "Z_base = kV_base² / MVA_base;  I_base = MVA_base / (√3 kV_base)"],
  ["Per unit quantity", "Quantity_pu = actual value / base value"],
  ["Change of base", "Z_pu,new = Z_pu,old × (kV_old / kV_new)² × (MVA_new / MVA_old)"],
  ["Transformer", "Z_pu is the same on either side when the bases follow the turns ratio"]]],
 ["Symmetrical components", [
  ["Operator", "a = 1∠120°;  1 + a + a² = 0"],
  ["Resolution", "V_a = V_a0 + V_a1 + V_a2;  V_b = V_a0 + a² V_a1 + a V_a2;  V_c = V_a0 + a V_a1 + a² V_a2"],
  ["Sequence components", "V_a0 = (V_a + V_b + V_c) / 3;  V_a1 = (V_a + a V_b + a² V_c) / 3;  V_a2 = (V_a + a² V_b + a V_c) / 3"],
  ["Sequence networks", "Positive, negative and zero sequence networks;  Z₁ = Z₂ for static equipment"],
  ["Power in sequence terms", "S = 3 (V_a0 I_a0* + V_a1 I_a1* + V_a2 I_a2*)"]]],
 ["Fault analysis", [
  ["Three-phase fault", "I_f = E / Z₁;  MVA_sc = MVA_base / Z_pu"],
  ["Single line to ground", "I_a = 3E / (Z₁ + Z₂ + Z₀ + 3 Z_f)"],
  ["Line to line", "I_f = √3 E / (Z₁ + Z₂)  (I₀ = 0)"],
  ["Double line to ground", "I_a1 = E / [Z₁ + Z₂ (Z₀ + 3 Z_f) / (Z₂ + Z₀ + 3 Z_f)]"],
  ["Zero sequence", "Z₀ includes 3 Z_n for a grounded neutral impedance"]]],
 ["Network matrices and load flow", [
  ["Y-bus", "Y_ii = Σ y_ik (sum of admittances at bus i);  Y_ik = − y_ik"],
  ["Bus power", "S_i = P_i + j Q_i = V_i I_i*;  P_i = Σ |V_i||V_k||Y_ik| cos(θ_ik + δ_k − δ_i)"],
  ["Gauss–Seidel", "V_i^(k+1) = (1 / Y_ii) [(P_i − j Q_i) / V_i^(k)* − Σ Y_ik V_k]"],
  ["Newton–Raphson", "[ΔP; ΔQ] = [J] [Δδ; Δ|V|];  fast convergence, Jacobian J"],
  ["Bus types", "Slack (V and δ known), PV generator (P and |V| known), PQ load (P and Q known)"],
  ["Line flow", "P_ik = V_i V_k sin δ / X  for a lossless line"]]],
 ["Stability", [
  ["Swing equation", "M d²δ/dt² = P_m − P_e;  M = 2 H S_base / ω_s"],
  ["Inertia constant", "H = kinetic energy at rated speed / MVA rating  (MJ/MVA)"],
  ["Power angle", "P_e = (E V / X) sin δ;  P_max = E V / X"],
  ["Equal area criterion", "A_accelerating = A_decelerating for the critical clearing angle"],
  ["Steady-state limit", "dP / dδ > 0 for stability"]]],
 ["Economic dispatch", [
  ["Cost curve", "C_i = a_i + b_i P_i + c_i P_i²;  incremental cost dC_i / dP_i = b_i + 2 c_i P_i"],
  ["Equal incremental cost", "dC₁/dP₁ = dC₂/dP₂ = … = λ  (neglecting losses);  Σ P_i = P_D"],
  ["With losses", "dC_i / dP_i × L_i = λ;  penalty factor L_i = 1 / (1 − ∂P_L / ∂P_i)"],
  ["Loss formula", "P_L = Σ Σ P_i B_ij P_j"]]]
],
"abbr": [
 ["pu", "per unit"], ["MVA_base, kV_base", "base values"], ["Y-bus / Z-bus", "bus admittance / impedance matrix"], ["SLG / LL / DLG / 3φ", "single line to ground / line to line / double line to ground / three phase"],
 ["GS / NR / FDLF", "Gauss–Seidel / Newton–Raphson / fast decoupled load flow"], ["PV / PQ", "generator / load bus"], ["H", "inertia constant"], ["M", "angular momentum"], ["EAC", "equal area criterion"],
 ["CCT", "critical clearing time"], ["ED / UC", "economic dispatch / unit commitment"], ["λ", "incremental cost (system lambda)"], ["Z₁ Z₂ Z₀", "positive, negative, zero sequence impedance"], ["AVR / PSS", "automatic voltage regulator / power system stabiliser"], ["FACTS", "flexible AC transmission system"]
],
"units": [
 ["Voltage", "V", "kV, pu", "kg·m²/(s³·A)", "pu = actual ÷ base"],
 ["Apparent power", "S", "MVA", "kg·m²/s³", "√3 V I"],
 ["Impedance", "Z", "ohm (Ω), pu", "kg·m²/(s³·A²)", "Z_base = kV² ÷ MVA"],
 ["Current", "I", "A, kA, pu", "A", "I_base = MVA ÷ (√3 kV)"],
 ["Inertia constant", "H", "MJ/MVA = s", "s", "(J) ÷ (VA) = s"],
 ["Power angle", "δ", "degree, rad", "—", "angle between E and V"],
 ["Cost", "C", "Tk/h, $/h", "—", "money ÷ time"],
 ["Incremental cost", "λ", "Tk/MWh", "—", "dC/dP"],
 ["Speed", "ω_s", "rad/s", "1/s", "2π f"],
 ["Admittance", "Y", "siemens (S), pu", "s³·A²/(kg·m²)", "1 ÷ Z"]
],
"conv": [["1 pu", "100 %"], ["1 MVA", "1000 kVA"], ["Z_base at 11 kV, 100 MVA", "1.21 Ω"], ["50 Hz", "314.16 rad/s"], ["1 s of H", "1 MJ per MVA"]]
}
