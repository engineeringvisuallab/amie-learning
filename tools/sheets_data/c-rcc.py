DATA = {
"title": "Reinforced Concrete Structures",
"intro": "Working stress and strength design of beams, slabs and columns. Formulas are in SI form (MPa, mm) in the ACI 318 style that BNBC follows. Always use the code values given in your question.",
"formulas": [
 ["Material properties", [
  ["Concrete modulus", "E_c = 4700 √f′c (MPa);  steel E_s = 200 000 MPa"],
  ["Modular ratio", "n = E_s / E_c"],
  ["Steel reinforcement ratio", "ρ = A_s / (b d)"],
  ["Area of bars", "A_s = n_bars × π d_b² / 4"],
  ["Load combination (strength)", "U = 1.2 D + 1.6 L"]]],
 ["Working stress design (WSD) of beams", [
  ["Neutral axis (singly reinforced)", "k = √(2ρn + (ρn)²) − ρn;  kd = depth of neutral axis"],
  ["Lever arm", "j = 1 − k/3;  jd = lever arm"],
  ["Moment capacity", "M = ½ f_c k j b d² (concrete);  M = A_s f_s j d (steel)"],
  ["Stress in steel", "f_s = M / (A_s j d)"]]],
 ["Strength design (USD) of beams", [
  ["Stress block depth", "a = A_s f_y / (0.85 f′c b)"],
  ["Design moment", "M_u = φ A_s f_y (d − a/2);  φ = 0.90 (tension controlled)"],
  ["Balanced steel ratio", "ρ_b = 0.85 β₁ (f′c/f_y) × 600/(600 + f_y)  (f_y in MPa)"],
  ["β₁", "0.85 for f′c ≤ 28 MPa; reduce 0.05 for each 7 MPa above 28; not less than 0.65"],
  ["Minimum steel", "ρ_min = larger of 0.25√f′c / f_y and 1.4 / f_y"],
  ["Doubly reinforced beam", "Add compression steel: M_u = φ[(A_s − A′_s) f_y (d − a/2) + A′_s f_y (d − d′)]"],
  ["T-beam flange width", "b_f ≤ L/4 and b_w + 16 h_f and centre-to-centre spacing (interior beam)"]]],
 ["Shear design", [
  ["Concrete shear strength", "V_c = 0.17 √f′c b_w d  (N, MPa, mm)"],
  ["Stirrup contribution", "V_s = A_v f_yt d / s"],
  ["Design condition", "V_u ≤ φ (V_c + V_s);  φ = 0.75"],
  ["Limits", "V_s ≤ 0.66 √f′c b_w d;  maximum spacing d/2 (or d/4 if V_s is large) and 600 mm"],
  ["Minimum shear steel", "A_v,min = larger of 0.062√f′c b_w s / f_yt and 0.35 b_w s / f_yt"]]],
 ["Columns", [
  ["Axial strength (tied)", "φ P_n,max = 0.80 φ [0.85 f′c (A_g − A_st) + f_y A_st];  φ = 0.65"],
  ["Axial strength (spiral)", "φ P_n,max = 0.85 φ [0.85 f′c (A_g − A_st) + f_y A_st];  φ = 0.75"],
  ["Longitudinal steel limits", "1 % ≤ A_st / A_g ≤ 8 %;  at least 4 bars (tied rectangular)"],
  ["Slenderness", "Short column: braced k l_u/r ≤ 34 − 12(M₁/M₂) (not more than 40);  unbraced k l_u/r ≤ 22;  r = 0.30 h for a rectangle"]]],
 ["Slabs and beams (serviceability)", [
  ["One-way or two-way slab", "Two-way if the long span ÷ short span ≤ 2"],
  ["Minimum thickness of one-way slabs", "Simply supported L/20;  one end continuous L/24;  both ends continuous L/28;  cantilever L/10"],
  ["Minimum thickness of beams", "Simply supported L/16;  one end continuous L/18.5;  both ends L/21;  cantilever L/8"],
  ["Shrinkage and temperature steel", "ρ = 0.0018 for Grade 420 deformed bars (slabs)"],
  ["Cover (typical)", "Beams and columns not exposed 40 mm;  slabs 20 mm;  against earth 75 mm"]]]
],
"abbr": [
 ["RCC", "reinforced cement concrete"], ["WSD", "working stress design"], ["USD / LSD", "ultimate strength / limit state design"], ["ACI", "American Concrete Institute"],
 ["BNBC", "Bangladesh National Building Code"], ["f′c", "specified compressive strength of concrete"], ["f_y", "yield strength of steel"], ["D, L", "dead load, live load"],
 ["Mu, Vu, Pu", "factored moment, shear, axial load"], ["φ", "strength reduction factor"], ["ρ", "steel ratio A_s/(bd)"], ["b, d, h", "width, effective depth, overall depth"],
 ["As, A′s", "tension, compression steel area"], ["T-beam", "beam with a slab acting as flange"], ["Ag, Ast", "gross area, steel area of a column"], ["Gr 60 / Gr 420", "reinforcement grade, f_y = 60 ksi = 420 MPa"]
],
"units": [
 ["Stress", "f", "MPa = N/mm²", "kg/(m·s²)", "MPa = 10⁶ Pa = N/mm²"],
 ["Moment", "M", "kN·m", "kg·m²/s²", "kN × m;  1 kN·m = 10⁶ N·mm"],
 ["Shear force", "V", "kN, N", "kg·m/s²", "force"],
 ["Steel area", "A_s", "mm², cm²", "m²", "1 cm² = 100 mm²"],
 ["Load per area (slab)", "q", "kN/m²", "kg/(m·s²)", "kN/m² = 10³ N/m² = kPa;  same base units as pressure"],
 ["Load per length (beam)", "w", "kN/m", "kg/s²", "force ÷ length"],
 ["Unit weight", "γ", "kN/m³", "kg/(m²·s²)", "γ = ρ g;  concrete about 24 kN/m³"],
 ["Strength (US)", "f′c", "psi, ksi", "lb/in²", "1 psi = 6.895 kPa"],
 ["Modular ratio", "n", "no unit", "—", "E_s / E_c, same unit on both"],
 ["Spacing, cover", "s", "mm", "m", "length"]
],
"conv": [["1 MPa", "145 psi"], ["Grade 60 steel", "420 MPa"], ["3000 psi concrete", "about 20.7 MPa"], ["1 kip", "4.448 kN"], ["1 ft", "304.8 mm"], ["#4 bar", "12.7 mm diameter"]]
}
