DATA = {
"title": "Water Supply and Sanitation Engineering",
"intro": "Population and demand, treatment units, chlorination, distribution pipes, wastewater flow, BOD, sewers and biological treatment.",
"formulas": [
 ["Population forecast and demand", [
  ["Arithmetic method", "Pₙ = P₀ + n x̄  (x̄ = average increase per decade)"],
  ["Geometric method", "Pₙ = P₀ (1 + r/100)ⁿ"],
  ["Incremental increase", "Pₙ = P₀ + n x̄ + n(n + 1)/2 × ȳ"],
  ["Water demand", "Q = population × per capita demand (lpcd)"],
  ["Peak demand", "Maximum daily demand ≈ 1.8 × average;  peak hourly ≈ 1.5 × maximum daily"],
  ["Fire demand (Kuichling)", "Q = 3182 √P  (L/min, P in thousands)"]]],
 ["Water quality", [
  ["Hardness as CaCO₃", "mg/L as CaCO₃ = ion (mg/L) × 50 / equivalent weight"],
  ["Total hardness", "TH = Ca²⁺ and Mg²⁺ expressed as CaCO₃;  carbonate hardness ≤ alkalinity"],
  ["Turbidity", "Measured in NTU (nephelometric turbidity units)"],
  ["Dissolved solids", "TDS in mg/L;  conductivity in µS/cm"]]],
 ["Treatment units", [
  ["Stokes' law (settling)", "v_s = g (ρ_s − ρ_w) d² / (18 μ)"],
  ["Overflow rate", "v₀ = Q / A  (particles with v_s ≥ v₀ are removed)"],
  ["Detention time", "t = V / Q"],
  ["Filtration rate", "Rate = Q / A  (rapid sand 4.5–6 m³/m²·h;  slow sand 0.1–0.4 m³/m²·h)"],
  ["Velocity gradient (mixing)", "G = √[ P / (μ V) ]  (power input P, viscosity μ, volume V)"],
  ["Chlorine requirement", "kg/day = Q (m³/day) × dose (mg/L) / 1000;  dose = demand + residual"],
  ["Bleaching powder", "Available chlorine 25–35 %: amount = chlorine needed / % available"]]],
 ["Water distribution", [
  ["Hazen–Williams (SI)", "V = 0.849 C R^0.63 S^0.54;  Q = 0.2785 C D^2.63 S^0.54  (Q m³/s, D m)"],
  ["Head loss (Hazen–Williams)", "h_f = 10.67 L Q^1.852 / (C^1.852 D^4.87)"],
  ["Darcy–Weisbach", "h_f = f L v² / (2 g D)"],
  ["Hardy Cross method", "ΔQ = − Σ h_f / (1.85 Σ |h_f / Q|)  (applied to each loop until ΔQ ≈ 0)"],
  ["Pumping power", "P = ρ g Q H / η"]]],
 ["Wastewater and sewers", [
  ["Sewage flow", "Average sewage ≈ 80 % of water supplied"],
  ["Peak factor (Harmon)", "M = 1 + 14 / (4 + √P)  (P in thousands)"],
  ["Manning for sewers", "v = (1/n) R^(2/3) S^(1/2);  minimum self-cleansing velocity about 0.6 m/s"],
  ["Gravity sewer full flow", "Q = A v;  partial flow uses hydraulic elements (d/D)"],
  ["Infiltration", "Allow about 5 % extra flow as infiltration"]]],
 ["BOD and biological treatment", [
  ["BOD exerted", "BOD_t = L₀ (1 − e^(−kt)) = L₀ (1 − 10^(−k′t));  k = 2.303 k′"],
  ["BOD₅", "BOD₅ is about 0.68 of ultimate BOD (k about 0.23 per day)"],
  ["Food to microorganism ratio", "F/M = Q S₀ / (V X)  (S₀ influent BOD, X = MLSS)"],
  ["Sludge age (SRT)", "θ_c = V X / (Q_w X_r + Q_e X_e)"],
  ["Sludge volume index", "SVI = (settled sludge volume, mL/L) / (MLSS, g/L)  in mL/g"],
  ["Streeter–Phelps oxygen sag", "D_t = [k₁ L₀/(k₂ − k₁)] (e^(−k₁t) − e^(−k₂t)) + D₀ e^(−k₂t)"]]]
],
"abbr": [
 ["lpcd", "litres per capita per day"], ["MLD", "million litres per day"], ["DWASA", "Dhaka Water Supply and Sewerage Authority"], ["WASA", "Water Supply and Sewerage Authority"],
 ["BOD / COD", "biochemical / chemical oxygen demand"], ["DO", "dissolved oxygen"], ["TDS / TSS", "total dissolved / suspended solids"], ["MLSS / MLVSS", "mixed liquor (volatile) suspended solids"],
 ["SVI", "sludge volume index"], ["F/M", "food to microorganism ratio"], ["SRT", "solids retention time (sludge age)"], ["NTU", "nephelometric turbidity unit"], ["pH", "negative log of hydrogen ion concentration"],
 ["WHO", "World Health Organization"], ["DoE", "Department of Environment (Bangladesh)"], ["DPHE", "Department of Public Health Engineering"], ["STP / WTP / ETP", "sewage / water / effluent treatment plant"],
 ["HW", "Hazen–Williams"], ["UASB", "upflow anaerobic sludge blanket"], ["ppm", "parts per million (= mg/L for water)"]
],
"units": [
 ["Per capita demand", "q", "lpcd", "m³/(s·person)", "litres per person per day;  1 L = 10⁻³ m³"],
 ["Flow", "Q", "m³/s, m³/day, MLD", "m³/s", "1 MLD = 1000 m³/day = 11.57 L/s"],
 ["Concentration", "C", "mg/L = g/m³ = ppm", "kg/m³", "1 mg/L = 10⁻³ g/L = 1 g/m³"],
 ["Overflow rate", "v₀", "m³/m²·day, m/h", "m/s", "Q ÷ A = (m³/s)/m² = m/s"],
 ["Detention time", "t", "hour, min", "s", "volume ÷ flow"],
 ["Head loss", "h_f", "m", "m", "energy per unit weight = J/N"],
 ["Velocity gradient", "G", "per second (s⁻¹)", "1/s", "G = √[P/(μ V)] = √[W ÷ (Pa·s·m³)] = √(1/s²) = 1/s"],
 ["Turbidity", "—", "NTU", "—", "optical scattering unit"],
 ["Chlorine dose", "—", "mg/L", "kg/m³", "mass of chlorine per volume of water"],
 ["Organic loading", "—", "kg BOD/m³·day", "kg/(m³·s)", "BOD mass per tank volume per time"],
 ["Rate constant", "k", "per day (d⁻¹)", "1/s", "BOD rate constant"]
],
"conv": [["1 MLD", "1000 m³/day = 11.57 L/s"], ["1 ppm", "1 mg/L (water)"], ["1 m³", "1000 L"], ["1 gal (US)", "3.785 L"], ["1 cusec", "28.32 L/s"]]
}
