DATA = {
"title": "Design of Steel Structures",
"intro": "Steel properties, tension and compression members, bolted and welded connections, beams and section classification in the AISC 360 (ASD and LRFD) style that BNBC uses.",
"formulas": [
 ["Material properties", [
  ["Modulus and Poisson's ratio", "E = 200 000 MPa;  G = 77 200 MPa;  ν = 0.3;  steel density 7850 kg/m³ (78.5 kN/m³)"],
  ["Common grades", "A36: F_y = 250 MPa, F_u = 400 MPa;  Grade 50: F_y = 345 MPa, F_u = 450 MPa"],
  ["Load combination (LRFD)", "1.2 D + 1.6 L;  1.2 D + 1.0 W + L;  0.9 D + 1.0 W"],
  ["ASD and LRFD", "ASD: R_n / Ω ≥ R_a;  LRFD: φ R_n ≥ R_u"]]],
 ["Tension members", [
  ["Gross and net area", "A_n = A_g − n d_h t;  staggered holes add s² t / (4g) per diagonal"],
  ["Effective net area", "A_e = U A_n  (U = shear lag factor)"],
  ["Yielding of gross section", "P_n = F_y A_g;  φ_t = 0.90 (ASD: Ω = 1.67)"],
  ["Rupture of net section", "P_n = F_u A_e;  φ_t = 0.75 (ASD: Ω = 2.00)"],
  ["Slenderness limit", "L / r ≤ 300 (preferred for tension members)"]]],
 ["Compression members", [
  ["Elastic buckling stress", "F_e = π² E / (K L / r)²"],
  ["Critical stress, inelastic", "F_cr = [0.658^(F_y / F_e)] F_y  when K L / r ≤ 4.71 √(E / F_y)"],
  ["Critical stress, elastic", "F_cr = 0.877 F_e  when K L / r > 4.71 √(E / F_y)"],
  ["Design strength", "φ_c P_n = 0.90 F_cr A_g  (ASD: Ω = 1.67)"],
  ["Slenderness limit", "K L / r ≤ 200;  r = √(I / A)"],
  ["Effective length factor K", "Pinned–pinned 1.0;  fixed–free 2.1;  fixed–fixed 0.65;  fixed–pinned 0.8"]]],
 ["Bolted connections", [
  ["Bolt shear", "R_n = F_nv A_b n_s;  φ = 0.75 (ASD: Ω = 2.00)"],
  ["Bolt bearing", "R_n = 1.2 L_c t F_u ≤ 2.4 d t F_u"],
  ["Bolt tension", "R_n = F_nt A_b"],
  ["Spacing and edge", "Minimum pitch 2.67 d (3 d preferred);  minimum edge distance 1.25 d to 1.75 d"],
  ["Block shear", "R_n = 0.6 F_u A_nv + U_bs F_u A_nt ≤ 0.6 F_y A_gv + U_bs F_u A_nt"]]],
 ["Welded connections", [
  ["Effective throat of fillet weld", "t_e = 0.707 w  (w = leg size)"],
  ["Fillet weld strength", "R_n = 0.60 F_EXX (0.707 w) L;  φ = 0.75 (ASD: Ω = 2.00)"],
  ["Minimum length", "L ≥ 4 w"],
  ["Weld stress", "τ = P / (0.707 w L)"]]],
 ["Beams", [
  ["Plastic moment", "M_p = F_y Z_x;  shape factor = Z_x / S_x"],
  ["Flexural strength (compact, braced)", "φ_b M_n = 0.90 F_y Z_x  (ASD: Ω_b = 1.67)"],
  ["Limiting unbraced length", "L_p = 1.76 r_y √(E / F_y)"],
  ["Shear strength", "V_n = 0.6 F_y A_w C_v;  A_w = d t_w;  φ_v = 1.00 (rolled I shapes), Ω_v = 1.50"],
  ["Compact limits", "Flange b_f / (2 t_f) ≤ 0.38 √(E / F_y);  web h / t_w ≤ 3.76 √(E / F_y)"],
  ["Deflection limits", "Floor beams L/360;  roof beams L/240"],
  ["Bending stress", "σ = M y / I;  M / S ≤ F_b"]]]
],
"abbr": [
 ["AISC", "American Institute of Steel Construction"], ["ASD / LRFD", "allowable strength design / load and resistance factor design"], ["BNBC", "Bangladesh National Building Code"],
 ["F_y / F_u", "yield / ultimate tensile stress"], ["A_g / A_n / A_e", "gross / net / effective net area"], ["Z_x / S_x", "plastic / elastic section modulus about the x-axis"],
 ["r_x, r_y", "radius of gyration about x and y"], ["K L / r", "slenderness ratio"], ["φ, Ω", "resistance factor (LRFD), safety factor (ASD)"], ["HSFG", "high strength friction grip (bolt)"],
 ["A325 / A490", "ASTM structural bolt grades"], ["E70XX", "weld electrode, 70 ksi tensile strength"], ["ISMB / W / UB", "I-section designations (Indian / US / British)"], ["L_b", "unbraced length of a beam"],
 ["C_v", "web shear coefficient"], ["LTB", "lateral torsional buckling"], ["SMAW", "shielded metal arc welding"]
],
"units": [
 ["Stress", "F, σ", "MPa = N/mm²", "kg/(m·s²)", "MPa = 10⁶ Pa"],
 ["Force", "P, V", "kN", "kg·m/s²", "1 kN = 1000 N"],
 ["Moment", "M", "kN·m", "kg·m²/s²", "kN × m"],
 ["Section modulus", "S, Z", "mm³, cm³", "m³", "S = I / y;  1 cm³ = 10³ mm³"],
 ["Moment of inertia", "I", "mm⁴, cm⁴", "m⁴", "length⁴"],
 ["Area", "A", "mm², cm²", "m²", "1 cm² = 100 mm²"],
 ["Bolt diameter", "d", "mm (M16, M20, M24)", "m", "M20 = 20 mm nominal diameter"],
 ["Weld leg size", "w", "mm", "m", "length"],
 ["Slenderness", "KL/r", "no unit", "—", "length ÷ length"],
 ["Unit weight of steel", "γ", "kN/m³", "kg/(m²·s²)", "7850 kg/m³ × 9.81 m/s² = 77 kN/m³"]
],
"conv": [["1 ksi", "6.895 MPa"], ["36 ksi", "248 MPa (A36)"], ["1 kip", "4.448 kN"], ["1 in", "25.4 mm"], ["1 kip-ft", "1.356 kN·m"]]
}
