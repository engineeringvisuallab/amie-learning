DATA = {
"title": "Electric Transmission and Distribution System",
"intro": "Line parameters, performance of short, medium and long lines, ABCD constants, corona, sag, insulators, cables and distribution feeders.",
"formulas": [
 ["Line parameters", [
  ["Inductance per conductor", "L = 2 × 10⁻⁷ ln (GMD / GMR)  H/m;  GMR of a solid conductor = 0.7788 r"],
  ["Capacitance", "C = 2π ε₀ / ln (GMD / r)  F/m  (ε₀ = 8.854 × 10⁻¹² F/m)"],
  ["Resistance", "R = ρ l / A;  ac resistance is higher because of the skin effect"],
  ["Reactances", "X_L = 2π f L;  X_C = 1 / (2π f C)"],
  ["Bundled conductors", "GMR_bundle = (n r′ d^(n−1))^(1/n) (symmetrical);  lowers L and corona"]]],
 ["Short and medium lines", [
  ["Short line", "V_s = V_r + I Z;  I_s = I_r"],
  ["Voltage regulation", "VR = (V_s − V_r) / V_r × 100  (no-load receiving end voltage in the general case)"],
  ["Efficiency", "η = P_r / P_s × 100;  line loss = 3 I² R"],
  ["Nominal π", "A = D = 1 + Y Z / 2;  B = Z;  C = Y (1 + Y Z / 4)"],
  ["Nominal T", "A = D = 1 + Y Z / 2;  B = Z (1 + Y Z / 4);  C = Y"],
  ["Rule for ABCD", "V_s = A V_r + B I_r;  I_s = C V_r + D I_r;  A D − B C = 1"]]],
 ["Long lines", [
  ["Propagation constant", "γ = √(Z Y) = α + j β;  characteristic impedance Z_c = √(Z / Y)"],
  ["ABCD constants", "A = D = cosh γ l;  B = Z_c sinh γ l;  C = sinh γ l / Z_c"],
  ["Surge impedance loading", "SIL = V_L² / Z_c  (about 400 Ω for overhead lines)"],
  ["Ferranti effect", "Receiving end voltage rises above sending end voltage at light load"],
  ["Power transfer", "P = V_s V_r sin δ / X"]]],
 ["Mechanical design, insulators", [
  ["Sag (level supports)", "S = w l² / (8 T);  conductor length L = l + 8 S² / (3 l)"],
  ["Sag at a distance x from the lowest point", "y = w x² / (2 T)  (supports at different levels: x₁ = l/2 + T h / (w l), x₂ = l − x₁)"],
  ["Loading", "Weight of ice and wind: resultant w_t = √[(w + w_i)² + w_w²]"],
  ["String efficiency", "η = V_string / (n × V_unit nearest the conductor) × 100"],
  ["Pin insulator", "Used up to 33 kV;  suspension and strain types for higher voltages"]]],
 ["Corona", [
  ["Critical disruptive voltage", "V_c = m_o g_o δ r ln (D / r)  kV (rms to neutral);  g_o = 21.1 kV/cm"],
  ["Air density factor", "δ = 3.92 b / (273 + t)  (b = barometric pressure in cm Hg)"],
  ["Peek's loss", "P = (241 / δ)(f + 25) √(r / D) (V − V_c)² × 10⁻⁵  kW/km/phase"],
  ["Visual critical voltage", "V_v = m_v g_o δ r (1 + 0.3 / √(δ r)) ln (D / r)"]]],
 ["Distribution and cables", [
  ["Voltage drop (feeder)", "ΔV = I (R cos φ + X sin φ);  3-phase line drop = √3 I (R cos φ + X sin φ)"],
  ["Power loss", "P_loss = 3 I² R = P² R / (V² cos² φ)"],
  ["Kelvin's law", "Most economical section: annual cost of energy loss = annual interest and depreciation on the conductor cost"],
  ["Cable capacitance (single core)", "C = 2π ε₀ ε_r / ln (R / r)  F/m"],
  ["Cable insulation stress", "g_max = V / (r ln (R / r));  minimum when R/r = e"],
  ["Systems", "Radial, ring main, interconnected;  1 φ 2 wire, 3 φ 4 wire (400/230 V in Bangladesh)"]]]
],
"abbr": [
 ["GMD / GMR", "geometric mean distance / radius"], ["ABCD", "transmission line (two-port) constants"], ["SIL", "surge impedance loading"], ["HVAC / HVDC", "high voltage alternating / direct current"], ["EHV / UHV", "extra / ultra high voltage"],
 ["ACSR", "aluminium conductor steel reinforced"], ["XLPE", "cross-linked polyethylene (cable insulation)"], ["VR", "voltage regulation"], ["PGCB", "Power Grid Company of Bangladesh"], ["BPDB / DPDC / DESCO / REB", "Bangladesh power utilities"],
 ["T&D", "transmission and distribution"], ["GIS / AIS", "gas / air insulated substation"], ["FACTS", "flexible AC transmission systems"], ["pf", "power factor"], ["kV", "kilovolt"]
],
"units": [
 ["Voltage", "V", "kV, V", "kg·m²/(s³·A)", "1 kV = 1000 V"],
 ["Inductance per length", "L", "H/m, mH/km", "kg·m/(s²·A²)", "H ÷ m"],
 ["Capacitance per length", "C", "F/m, µF/km", "s⁴·A²/(kg·m³)", "F ÷ m"],
 ["Impedance", "Z", "Ω", "kg·m²/(s³·A²)", "V ÷ A"],
 ["Admittance", "Y", "siemens (S)", "s³·A²/(kg·m²)", "1 ÷ Ω"],
 ["Power", "P", "MW, MVA", "kg·m²/s³", "VA = V × A"],
 ["Sag", "S", "m", "m", "vertical dip of the conductor"],
 ["Conductor weight", "w", "N/m, kg/m", "kg/s²", "weight per length"],
 ["Corona loss", "P", "kW/km/phase", "kg·m/s³", "power ÷ length"],
 ["Tension", "T", "N, kN", "kg·m/s²", "force"]
],
"conv": [["1 kV", "1000 V"], ["1 MVA", "1000 kVA"], ["1 mile", "1.609 km"], ["1 circular mil", "5.067 × 10⁻⁴ mm²"], ["1 kg", "9.81 N weight"]]
}
