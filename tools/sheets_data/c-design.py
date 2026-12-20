DATA = {
"title": "Structural Design",
"intro": "Loads on buildings, footings, steel member design and seismic and wind basics. Code values change between BNBC editions, so use the table or value given in your question.",
"formulas": [
 ["Loads and load combinations", [
  ["Typical unit weights", "Reinforced concrete 24–25 kN/m³;  brick masonry 19–20 kN/m³;  steel 78.5 kN/m³;  water 9.81 kN/m³;  soil about 18 kN/m³"],
  ["Dead load of a slab", "w = thickness (m) × unit weight (kN/m³)  in kN/m²  (+ finishes)"],
  ["Typical live loads (kN/m²)", "Residential about 2.0;  offices about 2.5;  corridors and stairs about 4.0–4.8  (check BNBC table)"],
  ["Strength design combination", "U = 1.2 D + 1.6 L  (and 1.2 D + 1.0 W + L, 0.9 D ± 1.0 W, 1.2 D + 1.0 E + L)"],
  ["Working stress combination", "D + L;  D + 0.75 (L + W)"],
  ["Tributary area", "Load on a beam = slab load × tributary width;  two-way slab: trapezoidal / triangular load"]]],
 ["Wind and seismic", [
  ["Velocity pressure", "q = ½ ρ V² = 0.613 V² N/m²  (V in m/s, ρ = 1.225 kg/m³)"],
  ["Design wind force", "F = q × C_p × G × A  (pressure coefficient, gust factor, area)"],
  ["Base shear (UBC / BNBC 1993 form)", "V = (Z I C / R_w) W;  C = 1.25 S / T^(2/3) ≤ 2.75"],
  ["Fundamental period", "T = C_t (h_n)^(3/4),  h_n in m;  C_t = 0.0731 RC moment frame, 0.0853 steel frame, 0.0488 other"],
  ["Distribution over height", "F_x = (V − F_t) w_x h_x / Σ w_i h_i"]]],
 ["Foundations", [
  ["Area of isolated footing", "A = P_service / q_allowable"],
  ["Net upward pressure", "q_u = P_u / (B L)  (factored load for structural design)"],
  ["Eccentric load", "q_max,min = (P/(B L)) (1 ± 6e/L)  for e ≤ L/6;  e = M/P"],
  ["One-way shear in footing", "V_u at distance d from the column face ≤ φ V_c, V_c = 0.17 √f′c b d"],
  ["Punching shear", "V_c = 0.33 √f′c b₀ d (smallest of the three ACI expressions);  b₀ = critical perimeter at d/2 from the column"],
  ["Retaining wall stability", "FS overturning ≥ 2;  FS sliding ≥ 1.5;  bearing pressure ≤ allowable"]]],
 ["Steel member design", [
  ["Allowable stress (ASD)", "Bending 0.66 F_y;  shear 0.40 F_y;  axial tension 0.60 F_y"],
  ["Plastic moment", "M_p = F_y Z_x;  shape factor = Z_x / S_x"],
  ["LRFD", "φ_b = 0.90 (flexure);  φ_t = 0.90 (yield in tension);  φ_c = 0.90 (compression);  M_n = F_y Z_x for compact sections"],
  ["Slenderness", "KL/r ≤ 200 for compression members;  r = √(I/A)"],
  ["Bolt and weld", "Bolt shear = n A_b F_nv;  fillet weld = 0.707 s L τ_allow"]]],
 ["Beam and slab quick checks", [
  ["Simply supported beam", "M_max = w L²/8;  V_max = w L/2;  δ = 5 w L⁴ / (384 E I)"],
  ["Cantilever", "M_max = w L²/2;  V_max = w L"],
  ["Deflection limit", "Total δ ≤ L/240 (typical);  live load δ ≤ L/360"],
  ["Slab thickness (RC)", "One-way simply supported ≥ L/20;  two-way: perimeter / 180 (rule of thumb)"]]]
],
"abbr": [
 ["DL / LL", "dead load / live load"], ["WL / EL / SL", "wind load / earthquake load / snow load"], ["BNBC", "Bangladesh National Building Code"], ["ASCE 7", "American standard for minimum design loads"],
 ["ACI 318", "American Concrete Institute building code"], ["AISC", "American Institute of Steel Construction"], ["ASD / LRFD", "allowable stress / load and resistance factor design"],
 ["WSD / USD", "working stress / ultimate strength design"], ["Z, I, C, R_w, S", "seismic zone, importance, response, structure and soil factors"], ["T", "fundamental period"], ["V", "base shear"],
 ["Z_x, S_x", "plastic / elastic section modulus"], ["F_y", "yield stress of steel"], ["KL/r", "slenderness ratio"], ["SFD / BMD", "shear force / bending moment diagram"], ["psf / kPa", "pound per square foot / kilopascal"]
],
"units": [
 ["Area load", "w", "kN/m² = kPa", "kg/(m·s²)", "kN/m² = 10³ N/m²;  1 psf = 0.0479 kPa"],
 ["Line load", "w", "kN/m", "kg/s²", "force ÷ length"],
 ["Point load", "P", "kN", "kg·m/s²", "1 kN = 1000 N"],
 ["Moment", "M", "kN·m", "kg·m²/s²", "force × distance"],
 ["Stress", "f", "MPa = N/mm²", "kg/(m·s²)", "MPa = 10⁶ Pa"],
 ["Unit weight", "γ", "kN/m³", "kg/(m²·s²)", "γ = ρ g"],
 ["Wind pressure", "q", "N/m², kPa", "kg/(m·s²)", "q = ½ρV² = (kg/m³)(m/s)² = kg/(m·s²)"],
 ["Seismic coefficients", "Z, I, C", "no unit", "—", "ratios and factors"],
 ["Period", "T", "second (s)", "s", "T = 0.0731 h^0.75 (h in m)"],
 ["Section modulus", "S, Z", "mm³, cm³", "m³", "I ÷ y"]
],
"conv": [["1 kPa", "1 kN/m² = 20.89 psf"], ["1 psf", "0.0479 kPa"], ["1 kip", "4.448 kN"], ["1 ksi", "6.895 MPa"], ["1 kip-ft", "1.356 kN·m"]]
}
