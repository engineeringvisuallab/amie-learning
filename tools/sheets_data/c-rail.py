DATA = {
"title": "Railway and Airport Engineering",
"intro": "Track, gauges, curves and cant, sleepers, train resistance and tractive effort, then airport runway length corrections, orientation and taxiways.",
"formulas": [
 ["Track and gauge", [
  ["Gauges", "Broad gauge (BG) 1676 mm;  standard gauge 1435 mm;  metre gauge (MG) 1000 mm;  narrow gauge 762 mm"],
  ["Number of sleepers", "n = (rail length in m) + x per rail, written 'M + x';  for a 13 m rail with M + 7 = 20 sleepers;  sleeper density = n per rail length"],
  ["Rail section", "Weight per metre in kg (for example 52 kg/m, 60 kg/m)"],
  ["Gradient", "Gradient = rise / run;  1 in n = 100/n %;  gradient resistance ≈ W × G / 100 (W weight, G in %)"],
  ["Ballast depth", "Typically 250–350 mm under sleepers"]]],
 ["Curves and cant", [
  ["Degree of curve", "D = 1750 / R  (R in m, D in degrees for a 30.5 m chord)"],
  ["Cant (superelevation)", "e = G V² / (127 R)  (G effective gauge in mm, V in km/h, R in m, e in mm)"],
  ["Equilibrium and actual cant", "Cant deficiency C_d = e_equilibrium − C_a;  maximum cant 165 mm on BG"],
  ["Safe speed on a curve (BG)", "V = 0.27 √[(C_a + C_d) R]  (MG: V = 0.347 √[(C_a + C_d) R])"],
  ["Speed limit (Martin's formula, transitioned)", "V = 4.4 √(R − 70)  (BG)"],
  ["Length of transition curve", "L = 0.008 C_a V  (mm, km/h, m);  also L = 0.72 C_a"]]],
 ["Train resistance and traction", [
  ["Davis equation", "R = a + b V + c V²  (rolling, flange and air resistance)"],
  ["Tractive effort of a diesel locomotive", "TE = 270 P η / V  (kgf, with P in hp, V in km/h)"],
  ["Haulage capacity", "Total resistance = rolling + gradient + curve + acceleration;  TE ≥ total resistance"],
  ["Adhesion limit", "TE_max = μ × adhesive weight  (μ = 0.2–0.25)"],
  ["Curve resistance", "R_c = 0.4 W D  (kg, W in tonnes, D in degrees)"]]],
 ["Airport runway", [
  ["Standard temperature", "T_a = 15 − 0.0065 h  (°C, h in m above MSL)"],
  ["Reference temperature", "T_r = T_a + (T_m − T_a) / 3  (T_m = mean monthly maximum of the hottest month)"],
  ["Elevation correction", "+ 7 % of the basic length for each 300 m above MSL"],
  ["Temperature correction", "+ 1 % of the length (after elevation) for each 1 °C of (T_r − T_a)"],
  ["Gradient correction", "+ 20 % of the length for each 1 % effective gradient"],
  ["Corrected runway length", "L = L_basic × (1 + 0.07 h/300) × (1 + 0.01 (T_r − T_a)) × (1 + 0.20 G)"]]],
 ["Orientation and taxiways", [
  ["Wind coverage", "Runway oriented so the usable wind coverage is at least 95 %"],
  ["Crosswind limit (ICAO)", "37 km/h (20 knots) for runways ≥ 1500 m;  24 km/h (13 knots) for runways < 1200 m"],
  ["Crosswind component", "V_c = V sin θ  (θ = angle between wind and runway)"],
  ["Taxiway turning radius", "R = V² / (125 μ)  (V in km/h, μ = friction factor)"],
  ["Holding bay, apron", "Located near the runway end; apron area = number of gates × aircraft footprint"]]]
],
"abbr": [
 ["BG / MG / NG", "broad / metre / narrow gauge"], ["BR", "Bangladesh Railway"], ["CWR", "continuous welded rail"], ["LWR", "long welded rail"], ["PSC", "prestressed concrete (sleeper)"],
 ["TE", "tractive effort"], ["HP", "horsepower"], ["Ca / Cd", "actual cant / cant deficiency"], ["R, D", "radius, degree of curve"], ["ICAO", "International Civil Aviation Organization"],
 ["MSL", "mean sea level"], ["ARP", "airport reference point"], ["ILS", "instrument landing system"], ["VOR", "VHF omnidirectional range"], ["ATC", "air traffic control"], ["CAAB", "Civil Aviation Authority of Bangladesh"],
 ["TORA / TODA / ASDA", "take-off run / take-off distance / accelerate-stop distance available"], ["PCN / ACN", "pavement / aircraft classification number"], ["MTOW", "maximum take-off weight"]
],
"units": [
 ["Gauge", "G", "mm", "m", "distance between inner faces of rails"],
 ["Cant", "e, C_a", "mm", "m", "height of outer rail above inner rail"],
 ["Speed", "V", "km/h, knot", "m/s", "1 km/h = 0.278 m/s;  1 knot = 1.852 km/h"],
 ["Radius of curve", "R", "m", "m", "length"],
 ["Tractive effort", "TE", "kN, kgf, tonne", "kg·m/s²", "force;  1 kgf = 9.81 N"],
 ["Axle load", "—", "tonne, kN", "kg", "mass or weight carried by one axle"],
 ["Rail weight", "—", "kg/m", "kg/m", "mass per metre length"],
 ["Gradient", "G", "% or 1 in n", "—", "rise ÷ run"],
 ["Runway length", "L", "m", "m", "length"],
 ["Temperature", "T", "°C", "K", "T(K) = T(°C) + 273.15"]
],
"conv": [["1 knot", "1.852 km/h = 0.514 m/s"], ["1 km/h", "0.278 m/s"], ["1 ft", "0.3048 m"], ["1 tonne-force", "9.81 kN"], ["1 mile", "1.609 km"]]
}
