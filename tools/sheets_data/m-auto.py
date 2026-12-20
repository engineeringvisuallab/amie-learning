DATA = {
"title": "Automobile Engineering",
"intro": "Engine capacity and power, vehicle resistances and tractive effort, gear ratios, braking, steering geometry, tyres and suspension.",
"formulas": [
 ["Engine", [
  ["Swept volume", "V_s = (π / 4) d² L;  engine capacity = V_s × number of cylinders"],
  ["Compression ratio", "r = (V_s + V_c) / V_c  (V_c clearance volume)"],
  ["Brake power", "BP = 2π N T / 60;  also BP = T ω"],
  ["Indicated power", "IP = P_m L A n N / 60 (4-stroke: N/2 power strokes per minute)"],
  ["Mechanical efficiency", "η_m = BP / IP;  brake thermal efficiency η_bth = BP / (m_f × CV)"],
  ["Specific fuel consumption", "BSFC = m_f / BP  (kg/kWh)"]]],
 ["Resistances and tractive effort", [
  ["Rolling resistance", "R_r = f W  (f = 0.01–0.02 on road;  W weight)"],
  ["Air resistance", "R_a = ½ ρ C_d A v²"],
  ["Gradient resistance", "R_g = W sin θ ≈ W G / 100"],
  ["Total resistance", "R = R_r + R_a + R_g (+ acceleration resistance m a)"],
  ["Tractive effort", "TE = T_e G_overall η_t / r_w"],
  ["Power at the wheels", "P = TE × v;  required power = R v / η_t"],
  ["Maximum gradient", "Maximum TE = μ W_drive limits the climbing ability (adhesion limit)"]]],
 ["Transmission", [
  ["Overall gear ratio", "G = gearbox ratio × final drive ratio"],
  ["Vehicle speed", "v = π D N / (60 G)  (D wheel diameter, N engine rpm)"],
  ["Gear ratios in geometric progression", "G₂/G₁ = G₃/G₂ = … = constant (about √[G₁/G_top])"],
  ["Differential", "N_left + N_right = 2 N_cardan (ring gear);  N_left = N_right when going straight"],
  ["Clutch torque", "T = μ W R_m n (plate clutch);  R_m = mean radius"]]],
 ["Braking", [
  ["Deceleration", "a = μ g (all wheels locked on level road)"],
  ["Stopping distance", "s = v² / (2 μ g);  total distance = reaction distance v t + braking distance"],
  ["Stopping time", "t = v / (μ g)"],
  ["On a gradient", "s = v² / [2 g (μ ± sin θ)]  (+ uphill, − downhill)"],
  ["Brake efficiency", "η = (actual deceleration / g) × 100 %"]]],
 ["Steering and tyres", [
  ["Ackermann condition", "cot φ − cot θ = c / b  (φ outer, θ inner wheel angle, c track of pivots, b wheel base)"],
  ["Turning radius", "R = b / sin δ  (outer wheel steer angle δ);  minimum turning circle"],
  ["Wheel alignment", "Camber, caster, king pin inclination, toe-in (typically 1–3 mm)"],
  ["Tyre code", "205/55 R16: width 205 mm, aspect ratio 55 % of width, radial, rim 16 inch"],
  ["Tyre overall diameter", "D = rim diameter + 2 × (width × aspect ratio)"],
  ["Suspension frequency", "f = (1 / 2π) √(k / m)"]]]
],
"abbr": [
 ["IC", "internal combustion"], ["SI / CI", "spark ignition / compression ignition"], ["BP / IP / FP", "brake / indicated / friction power"], ["BSFC", "brake specific fuel consumption"],
 ["TDC / BDC", "top / bottom dead centre"], ["ABS", "anti-lock braking system"], ["EBD", "electronic brake force distribution"], ["ESC", "electronic stability control"], ["EFI / MPFI", "electronic / multi-point fuel injection"],
 ["CVT", "continuously variable transmission"], ["AWD / 4WD", "all wheel drive / four wheel drive"], ["EV / HEV", "electric / hybrid electric vehicle"], ["ECU", "engine control unit"], ["CNG / LPG", "compressed natural gas / liquefied petroleum gas"],
 ["GVW", "gross vehicle weight"], ["rpm", "revolutions per minute"]
],
"units": [
 ["Engine capacity", "V", "cc (cm³), litre", "m³", "1 L = 1000 cc = 10⁻³ m³"],
 ["Torque", "T", "N·m", "kg·m²/s²", "force × distance"],
 ["Power", "P", "kW, hp, PS", "kg·m²/s³", "1 hp = 0.7457 kW;  1 PS = 0.7355 kW"],
 ["Speed", "v", "km/h, m/s", "m/s", "1 km/h = 0.278 m/s"],
 ["Force", "R, TE", "N, kN", "kg·m/s²", "resistance or tractive effort"],
 ["Fuel economy", "—", "km/L, L/100 km", "m/m³", "distance ÷ fuel volume"],
 ["Compression ratio", "r", "e.g. 10 : 1", "—", "(V_s + V_c) ÷ V_c"],
 ["Gear ratio", "G", "no unit", "—", "input speed ÷ output speed"],
 ["Wheel base, track", "b, c", "mm, m", "m", "length"],
 ["Tyre pressure", "p", "kPa, psi, bar", "kg/(m·s²)", "1 bar = 14.5 psi"]
],
"conv": [["1 hp", "0.7457 kW"], ["1 km/h", "0.2778 m/s"], ["1 L", "1000 cc"], ["1 psi", "6.895 kPa"], ["1 mile/gallon (US)", "0.425 km/L"]]
}
