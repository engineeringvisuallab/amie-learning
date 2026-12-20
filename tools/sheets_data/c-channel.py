DATA = {
"title": "Open Channel Hydraulics and River Training",
"intro": "Uniform flow, specific energy, critical flow, hydraulic jump, gradually varied flow, sediment motion and river training works.",
"formulas": [
 ["Geometry", [
  ["Hydraulic radius, depth", "R = A / P;  hydraulic depth D_h = A / T  (T = top width)"],
  ["Rectangle", "A = b y;  P = b + 2y;  T = b"],
  ["Trapezoid", "A = (b + z y) y;  P = b + 2 y √(1 + z²);  T = b + 2 z y"],
  ["Economical sections", "Rectangle b = 2y, R = y/2;  trapezoid: half a regular hexagon, R = y/2"]]],
 ["Uniform flow", [
  ["Chezy", "V = C √(R S)"],
  ["Manning (SI)", "V = (1/n) R^(2/3) S^(1/2);  Q = (1/n) A R^(2/3) S^(1/2)"],
  ["Friction slope", "S_f = n² V² / R^(4/3)"],
  ["Conveyance", "K = (1/n) A R^(2/3);  Q = K √S"]]],
 ["Specific energy and critical flow", [
  ["Specific energy", "E = y + V²/(2g) = y + Q² / (2 g A²)"],
  ["Froude number", "Fr = V / √(g D_h);  Fr < 1 subcritical, Fr = 1 critical, Fr > 1 supercritical"],
  ["Critical flow condition", "Q² / g = A³ / T"],
  ["Rectangular channel", "q = Q/b;  y_c = (q² / g)^(1/3);  E_c = 1.5 y_c;  V_c = √(g y_c)"],
  ["Alternate depths", "Two depths with the same E for a given Q (one subcritical, one supercritical)"]]],
 ["Hydraulic jump", [
  ["Sequent depth ratio", "y₂ / y₁ = ½ [√(1 + 8 Fr₁²) − 1]"],
  ["Energy loss", "ΔE = (y₂ − y₁)³ / (4 y₁ y₂)"],
  ["Length of jump", "L_j ≈ 6.9 (y₂ − y₁)"],
  ["Momentum equation", "Q²/(g A₁) + A₁ ȳ₁ = Q²/(g A₂) + A₂ ȳ₂"]]],
 ["Gradually varied flow", [
  ["GVF equation", "dy/dx = (S₀ − S_f) / (1 − Fr²)"],
  ["Direct step method", "Δx = (E₂ − E₁) / (S₀ − S̄_f)"],
  ["Profile types", "M (mild slope), S (steep), C (critical), H (horizontal), A (adverse)"]]],
 ["Weirs and structures", [
  ["Sharp-crested weir", "Q = 1.84 L H^(3/2)  (Francis: use L − 0.1 n H)"],
  ["Broad-crested weir", "Q = 1.705 C_d L H^(3/2)"],
  ["Rating by orifice", "Q = C_d a √(2 g h)"]]],
 ["Sediment and rivers", [
  ["Bed shear stress", "τ₀ = γ R S;  shear velocity u* = √(τ₀ / ρ) = √(g R S)"],
  ["Shields parameter", "τ* = τ₀ / [(ρ_s − ρ) g d]"],
  ["Lacey regime relations", "V = 0.4 (Q f²)^(1/6);  P = 4.75 √Q;  f = 1.76 √d (d in mm);  R = 5 V² / (2 f)"],
  ["Scour depth (Lacey)", "R = 0.47 (Q / f)^(1/3);  scour depth = 1.5 R (at piers 2 R)"],
  ["Sinuosity", "Sinuosity = channel length / valley length;  meandering if > 1.5"],
  ["River training", "Guide banks, spurs (groynes), bandals, revetment and embankments to control the river path"]]]
],
"abbr": [
 ["y, y_c, y_n", "depth, critical depth, normal depth"], ["E", "specific energy"], ["Fr", "Froude number"], ["S₀, S_f", "bed slope, friction slope"], ["GVF / RVF", "gradually / rapidly varied flow"],
 ["n", "Manning's roughness coefficient"], ["C", "Chezy coefficient"], ["R", "hydraulic radius"], ["D_h", "hydraulic depth A / T"], ["T", "top width"], ["z", "side slope (z horizontal : 1 vertical)"],
 ["f", "Lacey's silt factor"], ["τ₀", "bed shear stress"], ["BWDB", "Bangladesh Water Development Board"], ["Q", "discharge"], ["WL", "water level"], ["HFL", "highest flood level"]
],
"units": [
 ["Discharge", "Q", "m³/s", "m³/s", "A × V = m² × m/s"],
 ["Velocity", "V", "m/s", "m/s", "length ÷ time"],
 ["Manning's n", "n", "s/m^(1/3)", "s·m^(−1/3)", "n = R^(2/3) S^(1/2) / V = m^(2/3) ÷ (m/s)"],
 ["Specific discharge", "q", "m²/s", "m²/s", "Q ÷ b = (m³/s) ÷ m"],
 ["Bed shear stress", "τ₀", "N/m² = Pa", "kg/(m·s²)", "τ₀ = γ R S = (N/m³) × m"],
 ["Shear velocity", "u*", "m/s", "m/s", "√(τ₀ / ρ) = √(Pa ÷ (kg/m³))"],
 ["Specific energy", "E", "m", "m", "energy per unit weight (head)"],
 ["Froude number", "Fr", "no unit", "—", "V ÷ √(g D_h), both in m/s"],
 ["Slope", "S", "m/m or 1 in n", "—", "fall ÷ length"],
 ["Silt factor", "f", "no unit", "—", "1.76 √d with d in mm"]
],
"conv": [["1 cumec", "35.31 cusec"], ["1 ft/s", "0.3048 m/s"], ["1 m³/s", "1000 L/s"], ["n for concrete", "0.013–0.015"], ["n for earth channel", "0.022–0.030"]]
}
