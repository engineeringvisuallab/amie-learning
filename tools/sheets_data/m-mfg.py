DATA = {
"title": "Manufacturing Process",
"intro": "Casting, metal forming, welding, sheet metal work, powder metallurgy and basic machining calculations.",
"formulas": [
 ["Casting", [
  ["Chvorinov's rule", "Solidification time t = B (V / A)²  (V volume, A surface area of the casting)"],
  ["Shrinkage allowance", "Pattern dimension = casting dimension × (1 + shrinkage)  (cast iron ≈ 1 %, steel ≈ 2 %)"],
  ["Gating velocity", "v = √(2 g h);  Q = A v;  pouring time t = V / (A_choke v)"],
  ["Riser design", "(V/A)_riser ≥ 1.2 (V/A)_casting"],
  ["Mould types", "Green sand, dry sand, die, investment (lost wax), centrifugal, shell moulding"]]],
 ["Metal forming", [
  ["True stress and strain", "σ_t = σ (1 + ε);  ε_t = ln (1 + ε) = ln (L / L₀)"],
  ["Flow stress", "σ = K ε_tⁿ  (strength coefficient K, strain hardening exponent n)"],
  ["Rolling draft", "Δh = h₀ − h_f;  maximum draft Δh_max = μ² R"],
  ["Drawing reduction", "r = (A₀ − A_f) / A₀;  draw ratio = A₀ / A_f"],
  ["Extrusion ratio", "R_x = A₀ / A_f"],
  ["Forging load (flat dies)", "F = σ_f A (1 + 2 μ r / (3 h))"],
  ["Volume constancy", "A₀ L₀ = A_f L_f in plastic deformation"]]],
 ["Sheet metal", [
  ["Blanking and punching force", "F = L t τ_s  (L = cut perimeter, t thickness, τ_s shear strength)"],
  ["Clearance", "Clearance per side ≈ 5 to 10 % of t"],
  ["Bending allowance", "BA = α (R + K t)  (α in radians, K ≈ 0.33 to 0.5)"],
  ["Deep drawing ratio", "Limiting drawing ratio LDR = D_blank / D_punch ≈ 2.0"]]],
 ["Welding", [
  ["Heat input", "H = η V I / v  (J/mm;  V volt, I ampere, v mm/s, η arc efficiency)"],
  ["Resistance spot welding heat", "Q = I² R t"],
  ["Weld strength", "P = 0.707 s L τ  (fillet)"],
  ["Processes", "SMAW, MIG/MAG (GMAW), TIG (GTAW), submerged arc, oxy-acetylene, resistance, friction"]]],
 ["Machining basics", [
  ["Cutting speed", "V = π D N / 1000  (m/min, D in mm, N in rpm)"],
  ["Material removal rate (turning)", "MRR = V f d  (mm³/min with V in mm/min, feed f in mm/rev, depth d in mm)"],
  ["Machining time (turning)", "T = L / (f N)"],
  ["Taylor tool life", "V Tⁿ = C;  n ≈ 0.1–0.15 (HSS), 0.2–0.4 (carbide)"],
  ["Chip thickness ratio", "r = t / t_c;  tan φ = r cos α / (1 − r sin α)"]]],
 ["Powder metallurgy and plastics", [
  ["Steps", "Powder production → blending → compaction → sintering → finishing"],
  ["Density", "Relative density = green density / theoretical density"],
  ["Injection moulding cycle", "Cycle time = injection + cooling + ejection + mould open and close"]]]
],
"abbr": [
 ["V/A", "volume to surface area ratio"], ["B", "mould constant in Chvorinov's rule"], ["SMAW", "shielded metal arc welding"], ["GMAW / MIG", "gas metal arc welding"], ["GTAW / TIG", "gas tungsten arc welding"],
 ["HAZ", "heat affected zone"], ["CNC / NC", "computer / numerical control"], ["CAD / CAM", "computer-aided design / manufacturing"], ["EDM", "electrical discharge machining"], ["HSS", "high speed steel"],
 ["P/M", "powder metallurgy"], ["LDR", "limiting drawing ratio"], ["MRR", "material removal rate"], ["TIG", "tungsten inert gas"], ["JIT", "just in time"]
],
"units": [
 ["Cutting speed", "V", "m/min", "m/s", "1 m/min = 1/60 m/s"],
 ["Spindle speed", "N", "rpm", "1/s", "rev/min ÷ 60"],
 ["Feed (turning)", "f", "mm/rev", "m", "tool advance per revolution"],
 ["Depth of cut", "d", "mm", "m", "length"],
 ["MRR", "—", "mm³/min, cm³/min", "m³/s", "volume ÷ time"],
 ["Force", "F", "kN, N", "kg·m/s²", "blanking force = L t τ_s"],
 ["Heat input", "H", "J/mm, kJ/mm", "kg·m/s²", "(V·A)/(mm/s) = J/mm = N"],
 ["Shear strength", "τ_s", "MPa", "kg/(m·s²)", "force ÷ area"],
 ["Temperature", "T", "°C", "K", "T(K) = T(°C) + 273.15"],
 ["Strain", "ε", "no unit", "—", "ΔL ÷ L"]
],
"conv": [["1 m/min", "3.281 ft/min"], ["1 in", "25.4 mm"], ["1 ton force", "9.81 kN"], ["1 mm/rev", "0.0394 in/rev"], ["1 hp", "745.7 W"]]
}
