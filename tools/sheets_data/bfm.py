DATA = {
"title": "Basic Fluid Mechanics",
"intro": "Fluid properties, hydrostatics, flow measurement, pipes, channels, jets, dimensional analysis and compressible flow. Unit breakdowns use kg, m and s.",
"formulas": [
 ["Fluid properties", [
  ["Density and specific weight", "ρ = m/V;  γ = ρ g;  specific gravity s = ρ/ρ_water (ρ_water = 1000 kg/m³, γ_water = 9.81 kN/m³)"],
  ["Newton's law of viscosity", "τ = μ du/dy;  kinematic viscosity ν = μ/ρ"],
  ["Capillary rise", "h = 4 σ cos θ / (ρ g d)"],
  ["Bulk modulus", "K = −dP / (dV/V)"],
  ["Gas law", "P = ρ R T"]]],
 ["Hydrostatics", [
  ["Pressure at depth", "p = ρ g h;  p_abs = p_atm + p_gauge"],
  ["Force on a plane surface", "F = ρ g h̄ A  (h̄ = depth of the centroid)"],
  ["Centre of pressure", "h* = h̄ + I_G sin²θ / (A h̄)"],
  ["Buoyancy", "F_B = ρ g V_displaced;  floating body: weight = F_B"],
  ["Metacentric height", "GM = I/V − BG;  stable if GM > 0"],
  ["Manometer", "p_A = ρ₂ g h₂ − ρ₁ g h₁ (read from the free surface, add going down, subtract going up)"],
  ["Rotating fluid in open vessel", "z = ω² r² / (2g) (paraboloid);  ω = 2πN/60"],
  ["Gas holder (bell)", "p = W / A  (weight of bell ÷ area)"]]],
 ["Flow equations", [
  ["Continuity", "Q = A v;  A₁v₁ = A₂v₂"],
  ["Bernoulli equation", "p/γ + v²/2g + z = constant (head H in metres)"],
  ["Momentum equation", "F = ρ Q (v₂ − v₁)"],
  ["Pitot tube", "v = √(2 g h)  (h = head difference of stagnation and static)"],
  ["Venturimeter", "Q = C_d a₁ a₂ √(2 g h) / √(a₁² − a₂²)"],
  ["Orifice", "Q = C_d a √(2 g H);  C_d = C_c C_v;  C_c = a_vena/a;  C_v = v_actual/√(2gH)"],
  ["Rectangular notch / weir", "Q = (2/3) C_d L √(2g) H^(3/2)"],
  ["Triangular notch", "Q = (8/15) C_d √(2g) tan(θ/2) H^(5/2)"]]],
 ["Jets and power", [
  ["Force of jet on fixed plate (normal)", "F = ρ a v²"],
  ["Force on a moving flat vane", "F = ρ a (v − u)²  (u = vane speed)"],
  ["Jet power", "P = ½ ρ Q v² = ½ ρ a v³"],
  ["Pump or turbine power", "P = ρ g Q H / η  (pump input);  P = ρ g Q H η (turbine output)"]]],
 ["Pipe flow", [
  ["Reynolds number", "Re = ρ v D / μ = v D / ν;  laminar below about 2000 in pipes"],
  ["Darcy–Weisbach", "h_f = f L v² / (2 g D)"],
  ["Laminar friction factor", "f = 64/Re"],
  ["Hagen–Poiseuille", "Q = π ΔP D⁴ / (128 μ L)"],
  ["Minor losses", "Sudden enlargement h = (v₁ − v₂)²/2g;  entrance 0.5 v²/2g;  exit v²/2g"],
  ["Reservoir with pipe", "H = h_f + minor losses + v²/2g"]]],
 ["Open channel flow", [
  ["Hydraulic radius", "R = A / P  (flow area ÷ wetted perimeter)"],
  ["Chezy formula", "v = C √(R S)"],
  ["Manning formula", "v = (1/n) R^(2/3) S^(1/2)  (SI units)"],
  ["Economical rectangular section", "b = 2y,  R = y/2"],
  ["Economical trapezoidal section", "R = y/2; half of the top width = slant side"],
  ["Froude number", "Fr = v/√(g y);  subcritical Fr < 1, supercritical Fr > 1"]]],
 ["Dimensional analysis", [
  ["Buckingham π theorem", "Number of π terms = n − m  (n variables, m fundamental dimensions)"],
  ["Dimensionless numbers", "Reynolds ρvL/μ;  Froude v/√(gL);  Mach v/c;  Euler Δp/(ρv²);  Weber ρv²L/σ"]]],
 ["Compressible flow", [
  ["Speed of sound", "c = √(k R T) = √(k p/ρ)"],
  ["Isentropic relation", "p/ρᵏ = constant;  T₂/T₁ = (p₂/p₁)^((k−1)/k)"],
  ["Mach number", "Ma = v/c"],
  ["Stagnation temperature", "T₀ = T (1 + (k−1)/2 · Ma²)"],
  ["Gas constants", "Air: R = 287 J/(kg·K), k = 1.4;  R = R_u/M, R_u = 8314 J/(kmol·K)"]]]
],
"abbr": [
 ["Q", "volume flow rate (discharge)"], ["Cd, Cc, Cv", "coefficients of discharge, contraction, velocity"], ["HGL / EGL", "hydraulic / energy grade line"],
 ["TEL", "total energy line"], ["Re", "Reynolds number"], ["Fr", "Froude number"], ["Ma", "Mach number"], ["NPSH", "net positive suction head"],
 ["G, B, M", "centre of gravity, buoyancy, metacentre"], ["GM", "metacentric height"], ["SG", "specific gravity"], ["abs / gauge", "absolute / gauge pressure"],
 ["atm", "standard atmosphere, 101325 Pa"], ["cSt", "centistokes, 10⁻⁶ m²/s"], ["P", "pressure, power or wetted perimeter (read the context)"], ["w.r.t.", "with respect to"], ["Hg", "mercury"]
],
"units": [
 ["Force", "F", "newton (N)", "kg·m/s²", "F = m a"],
 ["Pressure", "p", "pascal (Pa)", "kg/(m·s²)", "Pa = N/m² = (kg·m/s²)/m²"],
 ["Density", "ρ", "kg/m³", "kg/m³", "mass ÷ volume"],
 ["Specific weight", "γ", "N/m³", "kg/(m²·s²)", "γ = ρ g = (kg/m³)(m/s²)"],
 ["Dynamic viscosity", "μ", "Pa·s = N·s/m²", "kg/(m·s)", "μ = τ/(du/dy) = Pa ÷ (1/s) = (kg/(m·s²)) × s"],
 ["Kinematic viscosity", "ν", "m²/s", "m²/s", "ν = μ/ρ = (kg/(m·s)) ÷ (kg/m³)"],
 ["Surface tension", "σ", "N/m", "kg/s²", "force per unit length = N ÷ m"],
 ["Discharge", "Q", "m³/s", "m³/s", "Q = A v = m² × m/s"],
 ["Head", "h", "metre (m)", "m", "h = p/γ = (N/m²)/(N/m³) = m"],
 ["Power", "P", "watt (W)", "kg·m²/s³", "P = γ Q H = (N/m³)(m³/s)(m) = N·m/s = W"],
 ["Momentum force", "F", "newton (N)", "kg·m/s²", "ρ Q v = (kg/m³)(m³/s)(m/s) = kg·m/s²"],
 ["Angular speed", "ω", "rad/s", "1/s", "ω = 2πN/60, N in rpm"],
 ["Bulk modulus", "K", "pascal (Pa)", "kg/(m·s²)", "K = dp ÷ (dV/V), strain has no unit, so same as pressure"],
 ["Gas constant (specific)", "R", "J/(kg·K)", "m²/(s²·K)", "R = p/(ρ T) = Pa ÷ ((kg/m³) K)"],
 ["Manning's n", "n", "s/m^(1/3)", "s·m^(−1/3)", "n = R^(2/3) S^(1/2) / v = m^(2/3) ÷ (m/s)"],
 ["Dimensionless groups", "Re, Fr, Ma", "no unit", "—", "ratio of forces or speeds, units cancel"]
],
"conv": [
 ["1 poise", "0.1 Pa·s"], ["1 stokes", "10⁻⁴ m²/s"], ["1 atm", "101325 Pa = 10.33 m of water = 760 mm Hg"], ["1 bar", "10⁵ Pa"],
 ["Mercury, s", "13.6 (ρ = 13600 kg/m³)"], ["1 hp", "745.7 W"], ["1 kW", "1000 W = 1 kN·m/s"], ["1 L", "10⁻³ m³"], ["1 cusec", "0.02832 m³/s"]
]
}
