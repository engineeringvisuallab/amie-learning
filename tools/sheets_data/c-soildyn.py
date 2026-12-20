DATA = {
"title": "Soil Dynamics and Earth Retaining Structures",
"intro": "Vibration theory, wave velocities in soil, liquefaction, machine foundations, earth pressure theories and design of retaining walls, sheet piles and reinforced earth.",
"formulas": [
 ["Free vibration", [
  ["Natural frequency", "ω_n = √(k / m);  f_n = ω_n / (2π);  T = 1 / f_n"],
  ["Damping ratio", "ξ = c / c_cr;  c_cr = 2 √(k m) = 2 m ω_n"],
  ["Damped frequency", "ω_d = ω_n √(1 − ξ²)"],
  ["Logarithmic decrement", "δ = ln(x₁ / x₂) = 2π ξ / √(1 − ξ²) ≈ 2π ξ"],
  ["Equation of motion", "m ẍ + c ẋ + k x = F(t)"]]],
 ["Forced vibration", [
  ["Frequency ratio", "r = ω / ω_n"],
  ["Magnification factor", "M = 1 / √[(1 − r²)² + (2 ξ r)²];  resonance at r ≈ 1"],
  ["Transmissibility", "TR = √(1 + (2 ξ r)²) / √[(1 − r²)² + (2 ξ r)²]"],
  ["Isolation", "Vibration isolation works only when r > √2"]]],
 ["Waves in soil", [
  ["Shear wave velocity", "V_s = √(G / ρ);  G_max = ρ V_s²"],
  ["Compression wave velocity", "V_p = √[(K + 4G/3) / ρ] = √[E (1 − ν) / (ρ (1 + ν)(1 − 2ν))]"],
  ["Rayleigh wave", "V_R ≈ 0.9 V_s (about 0.92 V_s for ν = 0.4)"],
  ["Relations of elastic constants", "E = 2G (1 + ν);  K = E / [3 (1 − 2ν)]"]]],
 ["Liquefaction", [
  ["Cyclic stress ratio (Seed–Idriss)", "CSR = 0.65 (a_max / g) (σ_v / σ′_v) r_d"],
  ["Factor of safety", "FS = CRR / CSR  (liquefaction if FS < 1)"],
  ["Susceptible soils", "Loose saturated clean sands and silty sands under strong shaking"]]],
 ["Earth pressure theories", [
  ["Rankine coefficients", "K_a = (1 − sin φ)/(1 + sin φ) = tan²(45° − φ/2);  K_p = 1 / K_a"],
  ["Active force", "P_a = ½ K_a γ H²;  with surcharge q: add K_a q H;  with cohesion: σ_a = K_a γ z − 2c √K_a"],
  ["Coulomb active coefficient (vertical wall, level fill)", "K_a = cos²φ / [1 + √(sin(φ + δ) sin φ / cos δ)]²"],
  ["Passive force", "P_p = ½ K_p γ H² + 2 c H √K_p"],
  ["Seismic (Mononobe–Okabe)", "P_AE = ½ K_AE γ H² (1 − k_v);  horizontal coefficient k_h = a_h / g"],
  ["At-rest", "K₀ = 1 − sin φ;  P₀ = ½ K₀ γ H²"]]],
 ["Retaining structures", [
  ["Overturning", "FS = Σ M_resisting / Σ M_overturning ≥ 2.0"],
  ["Sliding", "FS = (Σ V tan δ + c_a B + P_p) / P_a ≥ 1.5"],
  ["Bearing pressure", "q_max,min = (ΣV / B)(1 ± 6e / B);  e = B/2 − (ΣM_R − ΣM_O) / ΣV"],
  ["Sheet pile (cantilever)", "Depth of embedment D found from moment equilibrium about the toe; add 20–40 % for safety"],
  ["Reinforced earth tie force", "T = K_a γ z S_v S_h  (vertical and horizontal spacing)"],
  ["Anchored bulkhead", "Anchor force from ΣM = 0 about the lowest support (free earth support)"]]]
],
"abbr": [
 ["ω_n / f_n", "natural circular frequency / frequency"], ["ξ", "damping ratio"], ["TR", "transmissibility"], ["r", "frequency ratio ω/ω_n"], ["CSR / CRR", "cyclic stress / resistance ratio"],
 ["SPT", "standard penetration test"], ["V_s30", "average shear wave velocity in the top 30 m"], ["PGA", "peak ground acceleration"], ["MO", "Mononobe–Okabe method"],
 ["K_a, K_p, K₀", "active, passive, at-rest earth pressure coefficients"], ["RE wall", "reinforced earth wall"], ["MSE", "mechanically stabilised earth"], ["G, E, K, ν", "shear, Young's, bulk modulus, Poisson's ratio"],
 ["BNBC", "Bangladesh National Building Code"], ["SDOF", "single degree of freedom"], ["FS", "factor of safety"]
],
"units": [
 ["Stiffness", "k", "kN/m", "kg/s²", "force ÷ displacement"],
 ["Damping coefficient", "c", "kN·s/m", "kg/s", "force ÷ velocity = N ÷ (m/s)"],
 ["Frequency", "f", "Hz", "1/s", "cycles per second"],
 ["Circular frequency", "ω", "rad/s", "1/s", "ω = 2π f"],
 ["Wave velocity", "V_s, V_p", "m/s", "m/s", "√(G/ρ) = √(Pa ÷ (kg/m³))"],
 ["Shear modulus", "G", "kPa, MPa", "kg/(m·s²)", "same as stress"],
 ["Acceleration", "a", "m/s², g", "m/s²", "1 g = 9.81 m/s²"],
 ["Earth pressure force", "P_a", "kN/m", "kg/s²", "force per metre length of wall"],
 ["Unit weight", "γ", "kN/m³", "kg/(m²·s²)", "γ = ρ g"],
 ["Damping ratio, ratios", "ξ, r, M", "no unit", "—", "ratio of like quantities"]
],
"conv": [["1 g", "9.81 m/s²"], ["1 Hz", "2π rad/s = 6.283 rad/s"], ["1 kPa", "1 kN/m²"], ["1 tsf", "95.76 kPa"], ["1 ft/s", "0.3048 m/s"]]
}
