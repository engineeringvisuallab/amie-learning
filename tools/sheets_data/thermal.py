DATA = {
"title": "Thermal Engineering",
"intro": "Gas laws, first and second law, air standard cycles, steam properties, boilers, IC engines, compressors and basic heat transfer.",
"formulas": [
 ["Gas laws and processes", [
  ["Ideal gas", "P V = m R T;  R = R_u / M;  R_u = 8.314 kJ/(kmol·K)"],
  ["Specific heats", "C_p − C_v = R;  γ = C_p / C_v;  C_v = R / (γ − 1);  C_p = γ R / (γ − 1)"],
  ["Polytropic process", "P V^n = constant;  T₂/T₁ = (P₂/P₁)^((n−1)/n);  work W = (P₁V₁ − P₂V₂) / (n − 1)"],
  ["Isothermal, adiabatic", "Isothermal W = P₁V₁ ln(V₂/V₁);  adiabatic is polytropic with n = γ"],
  ["Heat", "Q = m C ΔT"]]],
 ["Laws of thermodynamics", [
  ["First law", "Q = ΔU + W;  ΔU = m C_v ΔT;  ΔH = m C_p ΔT"],
  ["Steady flow energy equation", "h₁ + V₁²/2 + g z₁ + q = h₂ + V₂²/2 + g z₂ + w"],
  ["Carnot efficiency", "η = 1 − T₂ / T₁;  COP of refrigerator = T₂ / (T₁ − T₂);  COP of heat pump = T₁ / (T₁ − T₂)"],
  ["Entropy", "dS = δQ / T;  ΔS = m C_p ln(T₂/T₁) − m R ln(P₂/P₁)"]]],
 ["Air standard cycles", [
  ["Otto cycle", "η = 1 − 1 / r^(γ−1)  (r = compression ratio)"],
  ["Diesel cycle", "η = 1 − [1 / r^(γ−1)] × [(ρ^γ − 1) / (γ (ρ − 1))]  (ρ = cut-off ratio)"],
  ["Dual cycle", "η = 1 − [1 / r^(γ−1)] × [(α β^γ − 1) / ((α − 1) + γ α (β − 1))]"],
  ["Brayton (gas turbine) cycle", "η = 1 − 1 / r_p^((γ−1)/γ)  (r_p = pressure ratio)"],
  ["Mean effective pressure", "MEP = net work per cycle / swept volume"]]],
 ["Steam properties and Rankine cycle", [
  ["Wet steam", "h = h_f + x h_fg;  v = v_f + x v_fg;  s = s_f + x s_fg  (x = dryness fraction)"],
  ["Superheated steam", "h = h_g + C_ps (T_sup − T_sat)"],
  ["Rankine efficiency", "η = (W_turbine − W_pump) / Q_in = [(h₁ − h₂) − (h₄ − h₃)] / (h₁ − h₄)"],
  ["Pump work", "W_pump = v_f (P₂ − P₁)"],
  ["Specific steam consumption", "SSC = 3600 / W_net  (kg/kWh)"]]],
 ["Boilers", [
  ["Equivalent evaporation", "E = m_s (h − h_fw) / 2257  (kg of steam from and at 100 °C per kg of fuel)"],
  ["Boiler efficiency", "η = m_s (h − h_fw) / (m_f × CV)"],
  ["Factor of evaporation", "F = (h − h_fw) / 2257"],
  ["Draught", "h_w = H (ρ_a − ρ_g) g;  chimney height in m of gas column"]]],
 ["IC engines and compressors", [
  ["Indicated power", "IP = P_m L A N n / 60  (in W;  N rpm, n = cylinders, N/2 working strokes for 4-stroke)"],
  ["Brake power", "BP = 2π N T / 60"],
  ["Efficiencies", "η_mech = BP / IP;  η_bth = BP / (m_f × CV);  η_vol = actual air / swept volume"],
  ["Specific fuel consumption", "BSFC = m_f / BP  (kg/kWh)"],
  ["Reciprocating compressor work", "Isothermal W = P₁V₁ ln(P₂/P₁);  polytropic W = [n/(n−1)] P₁V₁ [(P₂/P₁)^((n−1)/n) − 1]"],
  ["Volumetric efficiency", "η_v = 1 + C − C (P₂/P₁)^(1/n)  (C = clearance ratio)"]]],
 ["Heat transfer basics", [
  ["Conduction", "Q = k A (T₁ − T₂) / L"],
  ["Convection", "Q = h A (T_s − T_inf)"],
  ["Radiation", "Q = ε σ A T⁴;  σ = 5.67 × 10⁻⁸ W/(m²·K⁴)"],
  ["Overall coefficient", "1 / U = 1/h₁ + L/k + 1/h₂;  Q = U A ΔT"]]]
],
"abbr": [
 ["IC", "internal combustion"], ["SI / CI", "spark ignition / compression ignition"], ["IP / BP / FP", "indicated / brake / friction power"], ["MEP", "mean effective pressure"], ["BSFC", "brake specific fuel consumption"],
 ["CV", "calorific value"], ["TDC / BDC", "top / bottom dead centre"], ["COP", "coefficient of performance"], ["SFEE", "steady flow energy equation"], ["T-s / P-v / h-s", "thermodynamic diagrams"],
 ["x", "dryness fraction"], ["h_f, h_fg, h_g", "enthalpy of saturated liquid, of evaporation, of saturated vapour"], ["LMTD", "log mean temperature difference"], ["r", "compression ratio"], ["ρ", "cut-off ratio"], ["F.A.D.", "free air delivery"]
],
"units": [
 ["Pressure", "P", "kPa, bar, MPa", "kg/(m·s²)", "1 bar = 100 kPa = 10⁵ Pa"],
 ["Temperature", "T", "kelvin (K)", "K", "T(K) = T(°C) + 273.15"],
 ["Energy, heat, work", "Q, W", "kJ", "kg·m²/s²", "kJ = 1000 N·m"],
 ["Specific enthalpy", "h", "kJ/kg", "m²/s²", "energy ÷ mass"],
 ["Specific heat", "C", "kJ/(kg·K)", "m²/(s²·K)", "energy ÷ (mass × temperature)"],
 ["Entropy", "S", "kJ/K", "kg·m²/(s²·K)", "heat ÷ temperature"],
 ["Gas constant", "R", "kJ/(kg·K)", "m²/(s²·K)", "R = R_u / M"],
 ["Power", "P", "kW", "kg·m²/s³", "kW = kJ/s"],
 ["Calorific value", "CV", "kJ/kg", "m²/s²", "energy per unit mass of fuel"],
 ["Heat transfer coefficient", "h, U", "W/(m²·K)", "kg/(s³·K)", "W ÷ (m²·K)"],
 ["Thermal conductivity", "k", "W/(m·K)", "kg·m/(s³·K)", "W ÷ (m·K)"]
],
"conv": [["1 bar", "100 kPa = 0.9869 atm"], ["1 kcal", "4.1868 kJ"], ["1 hp", "0.7457 kW"], ["1 kWh", "3600 kJ"], ["1 atm", "101.325 kPa = 760 mm Hg"], ["1 kg steam from and at 100 °C", "2257 kJ"]]
}
