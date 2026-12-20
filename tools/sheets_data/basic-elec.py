DATA = {
"title": "Basic Electrical Engineering",
"intro": "DC circuit laws and theorems, transients, single-phase and three-phase AC, transformers, DC machines, induction motors and alternators.",
"formulas": [
 ["DC circuits", [
  ["Ohm's law", "V = I R;  R = ρ L / A"],
  ["Power and energy", "P = V I = I² R = V² / R;  energy W = P t  (1 kWh = 3.6 MJ)"],
  ["Series and parallel", "Series R = R₁ + R₂ + …;  parallel 1/R = 1/R₁ + 1/R₂ + …;  two in parallel R = R₁R₂/(R₁ + R₂)"],
  ["Voltage and current divider", "V₁ = V R₁ / (R₁ + R₂);  I₁ = I R₂ / (R₁ + R₂)"],
  ["Kirchhoff's laws", "KCL: Σ I at a node = 0;  KVL: Σ V around a loop = 0"],
  ["Delta to star", "R_a = R_ab R_ac / (R_ab + R_bc + R_ca)  (and cyclic)"],
  ["Thevenin", "I_L = V_th / (R_th + R_L);  maximum power when R_L = R_th, P_max = V_th² / (4 R_th)"],
  ["Temperature effect", "R_t = R₀ (1 + α t)"]]],
 ["Capacitors, inductors, transients", [
  ["Capacitor", "C = Q / V;  energy = ½ C V²;  series 1/C = Σ 1/C_i;  parallel C = Σ C_i"],
  ["Inductor", "e = −L dI/dt;  energy = ½ L I²"],
  ["Time constants", "RC circuit τ = R C;  RL circuit τ = L / R"],
  ["Charging", "v_c = V (1 − e^(−t/RC));  discharging v_c = V e^(−t/RC)"]]],
 ["Single-phase AC", [
  ["Sinusoid", "v = V_m sin ωt;  ω = 2π f;  T = 1/f"],
  ["RMS and average", "V_rms = V_m / √2 = 0.707 V_m;  V_avg = 2 V_m / π = 0.637 V_m;  form factor 1.11;  peak factor 1.414"],
  ["Reactances", "X_L = ω L = 2π f L;  X_C = 1 / (ω C)"],
  ["Impedance", "Z = √(R² + X²);  series RLC: Z = √(R² + (X_L − X_C)²);  tan φ = X / R"],
  ["Power", "P = V I cos φ (W);  Q = V I sin φ (VAR);  S = V I (VA);  power factor = cos φ = R / Z"],
  ["Series resonance", "f₀ = 1 / (2π √(L C));  Q = ω₀ L / R = (1/R) √(L/C)"]]],
 ["Three-phase AC", [
  ["Star connection", "V_L = √3 V_ph;  I_L = I_ph"],
  ["Delta connection", "V_L = V_ph;  I_L = √3 I_ph"],
  ["Power", "P = √3 V_L I_L cos φ;  S = √3 V_L I_L;  Q = √3 V_L I_L sin φ"],
  ["Two-wattmeter method", "P = W₁ + W₂;  tan φ = √3 (W₁ − W₂) / (W₁ + W₂)"]]],
 ["Transformer", [
  ["Turns ratio", "V₁ / V₂ = N₁ / N₂ = I₂ / I₁ = a"],
  ["EMF equation", "E = 4.44 f N Φ_m = 4.44 f N B_m A"],
  ["Efficiency", "η = output / (output + iron loss + copper loss) × 100;  maximum when Cu loss = iron loss"],
  ["Voltage regulation", "VR = (E₂ − V₂) / E₂ × 100"],
  ["Rating", "kVA = V I / 1000 (single phase);  √3 V_L I_L / 1000 (three phase)"]]],
 ["DC machines", [
  ["Generator EMF", "E = (P Φ Z N) / (60 A)  (P poles, Z conductors, A parallel paths)"],
  ["Motor back EMF", "E_b = V − I_a R_a;  P_mech = E_b I_a"],
  ["Torque", "T = k Φ I_a = (P Z Φ I_a) / (2π A);  also T = P / ω"],
  ["Speed", "N ∝ E_b / Φ;  N₂ / N₁ = (E_b2 / E_b1)(Φ₁ / Φ₂)"],
  ["Efficiency", "η = output / input × 100"]]],
 ["AC machines", [
  ["Synchronous speed", "N_s = 120 f / P"],
  ["Slip", "s = (N_s − N) / N_s;  rotor frequency f_r = s f"],
  ["Induction motor torque", "Rotor input : copper loss : mechanical output = 1 : s : (1 − s)"],
  ["Alternator EMF", "E = 4.44 K_w f Φ T_ph"],
  ["Voltage regulation (alternator)", "VR = (E₀ − V) / V × 100"]]]
],
"abbr": [
 ["AC / DC", "alternating / direct current"], ["RMS", "root mean square"], ["KCL / KVL", "Kirchhoff's current / voltage law"], ["EMF", "electromotive force"], ["PF", "power factor"], ["VA / VAR / W", "apparent / reactive / real power"],
 ["RLC", "resistor–inductor–capacitor"], ["Z", "impedance"], ["φ", "phase angle"], ["rpm", "revolutions per minute"], ["MMF", "magnetomotive force"], ["PMMC / MI", "permanent magnet moving coil / moving iron"],
 ["BREB / DESCO / DPDC", "Bangladesh power distributors"], ["BPDB", "Bangladesh Power Development Board"], ["PGCB", "Power Grid Company of Bangladesh"], ["LT / HT", "low / high tension"], ["CT / PT", "current / potential transformer"]
],
"units": [
 ["Current", "I", "ampere (A)", "A", "SI base unit"],
 ["Voltage", "V", "volt (V)", "kg·m²/(s³·A)", "V = W / A = J / C"],
 ["Resistance", "R", "ohm (Ω)", "kg·m²/(s³·A²)", "Ω = V / A"],
 ["Charge", "Q", "coulomb (C)", "A·s", "C = A × s"],
 ["Power", "P", "watt (W)", "kg·m²/s³", "W = V × A = J / s"],
 ["Energy", "W", "joule (J), kWh", "kg·m²/s²", "kWh = 3.6 × 10⁶ J"],
 ["Capacitance", "C", "farad (F)", "s⁴·A²/(kg·m²)", "F = C / V"],
 ["Inductance", "L", "henry (H)", "kg·m²/(s²·A²)", "H = V·s / A"],
 ["Frequency", "f", "hertz (Hz)", "1/s", "50 Hz in Bangladesh"],
 ["Magnetic flux", "Φ", "weber (Wb)", "kg·m²/(s²·A)", "Wb = V·s"],
 ["Flux density", "B", "tesla (T)", "kg/(s²·A)", "T = Wb / m²"],
 ["Reactive power", "Q", "VAR", "kg·m²/s³", "dimension of power"]
],
"conv": [["1 hp", "746 W"], ["1 kWh", "3.6 MJ"], ["1 Wb", "10⁸ maxwell"], ["1 T", "10⁴ gauss"], ["1 kVA", "1000 VA"]]
}
