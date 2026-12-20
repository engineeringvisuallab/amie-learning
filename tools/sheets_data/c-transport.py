DATA = {
"title": "Transportation and Highway Engineering",
"intro": "Sight distance, horizontal and vertical curves, traffic flow, signals, pavement design and highway materials.",
"formulas": [
 ["Sight distance", [
  ["Stopping sight distance (SI)", "SSD = 0.278 V t + V² / (254 (f ± G/100));  V km/h, t = 2.5 s, G grade % (+ uphill)"],
  ["Stopping sight distance (US)", "SSD = 1.47 V t + V² / (30 (f ± G));  V mph, SSD ft"],
  ["Overtaking sight distance", "OSD = d₁ + d₂ + d₃  (reaction, overtaking, opposing vehicle distances)"],
  ["Braking distance", "d = V² / (254 f)  (V in km/h, d in m)"]]],
 ["Horizontal alignment", [
  ["Superelevation and friction", "e + f = V² / (127 R);  V km/h, R m;  e_max about 7 %"],
  ["Minimum radius", "R = V² / (127 (e + f))"],
  ["Transition curve length (IRC)", "L_s = 0.0215 V³ / (C R);  C = 80/(75 + V) (not more than 0.8 and not less than 0.5)"],
  ["Extra widening", "W_e = n l² / (2R) + V / (9.5 √R)  (n lanes, l wheel base)"],
  ["Simple circular curve", "T = R tan(Δ/2);  L = π R Δ / 180;  long chord 2R sin(Δ/2)"]]],
 ["Vertical alignment", [
  ["Gradient", "G = rise / run × 100 (%)"],
  ["Rate of change of grade", "r = (g₂ − g₁) / L"],
  ["Summit curve (S < L)", "L = N S² / (2 (√h₁ + √h₂)²);  N = deviation angle = algebraic grade difference"],
  ["Sag curve (S < L)", "L = N S² / (1.5 + 0.035 S)  (headlight criterion)"],
  ["Parabola offset", "y = (N/(2L)) x²;  y = (g₂ − g₁) x² / (2L)"]]],
 ["Traffic engineering", [
  ["Fundamental relation", "q = k v  (flow veh/h = density veh/km × speed km/h)"],
  ["Greenshields model", "v = v_f (1 − k/k_j);  q_max = v_f k_j / 4 at k = k_j/2"],
  ["Headway and spacing", "Headway h = 3600/q (s);  spacing s = 1000/k (m)"],
  ["Lane capacity", "C = 1000 V / S  (V km/h, S = 0.278 V t + V²/(254 f) + l, minimum spacing in m)"],
  ["Webster's signal cycle", "C₀ = (1.5 L + 5) / (1 − Y)  (L total lost time in s, Y = Σ critical flow ratios)"],
  ["PCU", "Flow in PCU/h = Σ (vehicles × PCU factor)"]]],
 ["Pavement design", [
  ["CBR value", "CBR = (test load / standard load) × 100;  standard load 13.44 kN at 2.5 mm, 20.16 kN at 5.0 mm penetration"],
  ["Equivalent axle load", "LEF = (axle load / standard axle load)⁴  (standard 80 kN or 8.16 t)"],
  ["Design traffic (IRC 37)", "N = 365 A [(1 + r)ⁿ − 1] / r × F  (A initial traffic, F vehicle damage factor, r growth rate)"],
  ["Radius of relative stiffness (rigid)", "ℓ = [E h³ / (12 (1 − μ²) k)]^(1/4)"],
  ["Joint spacing", "Contraction joint spacing about 4.5 m (plain slab)"]]],
 ["Highway materials", [
  ["Bitumen tests", "Penetration (0.1 mm units), softening point (ring and ball, °C), ductility (cm), flash and fire point (°C), viscosity"],
  ["Aggregate tests", "Los Angeles abrasion value (%), aggregate impact value (%), crushing value (%), water absorption (%), flakiness and elongation index"],
  ["Marshall mix", "Stability (kN), flow (mm), air voids, VMA, VFB; bitumen content from the peaks of density and stability"]]]
],
"abbr": [
 ["SSD / OSD / ISD", "stopping / overtaking / intermediate sight distance"], ["PRT", "perception–reaction time (2.5 s)"], ["PCU", "passenger car unit"], ["AADT / ADT", "annual / average daily traffic"],
 ["V, f, e, R", "speed, friction coefficient, superelevation, radius"], ["CBR", "California Bearing Ratio"], ["ESAL / ESWL", "equivalent single axle load / single wheel load"], ["VDF / LEF", "vehicle damage factor / load equivalency factor"],
 ["IRC", "Indian Roads Congress"], ["AASHTO", "American Association of State Highway and Transportation Officials"], ["RHD", "Roads and Highways Department (Bangladesh)"], ["LGED", "Local Government Engineering Department"],
 ["BRTA", "Bangladesh Road Transport Authority"], ["LOS", "level of service"], ["OMC / MDD", "optimum moisture content / maximum dry density"], ["HMA / DBM / BC", "hot mix asphalt / dense bituminous macadam / bituminous concrete"],
 ["WBM / WMM", "water bound macadam / wet mix macadam"], ["VG / VMA / VFB", "viscosity grade / voids in mineral aggregate / voids filled with bitumen"]
],
"units": [
 ["Speed", "V", "km/h, m/s", "m/s", "1 km/h = 1/3.6 m/s = 0.278 m/s"],
 ["Distance", "SSD, R", "m", "m", "length;  SSD in the first term 0.278 V t is (m/s) × s"],
 ["Traffic flow", "q", "veh/h, PCU/h", "1/s", "count ÷ time"],
 ["Density", "k", "veh/km", "1/m", "count ÷ length"],
 ["Headway", "h", "s", "s", "h = 3600/q"],
 ["Superelevation", "e", "ratio or %", "—", "rise ÷ width, e.g. 0.07 = 7 %"],
 ["Gradient", "G", "% or 1 in n", "—", "rise ÷ run × 100"],
 ["CBR", "—", "%", "—", "load ratio × 100, no unit"],
 ["Axle load", "—", "kN, tonne", "kg·m/s²", "1 tonne-force = 9.81 kN"],
 ["Penetration (bitumen)", "—", "0.1 mm", "m", "depth of needle in 5 s under 100 g at 25 °C"],
 ["Marshall stability", "—", "kN", "kg·m/s²", "maximum load before failure"]
],
"conv": [["1 km/h", "0.2778 m/s = 0.6214 mph"], ["1 mph", "1.609 km/h"], ["1 ft", "0.3048 m"], ["1 mile", "1.609 km"], ["1 tonne-force", "9.81 kN"]]
}
