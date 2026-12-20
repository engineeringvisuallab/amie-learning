DATA = {
"title": "Elementary Electronics",
"intro": "Diodes and rectifiers, BJT and FET biasing and gain, op-amp circuits, oscillators and decibels.",
"formulas": [
 ["Diodes", [
  ["Diode equation", "I = I_s (e^(V / (n V_T)) − 1);  V_T = k T / q ≈ 26 mV at 300 K"],
  ["Silicon and germanium drop", "V_γ = 0.7 V (Si);  0.3 V (Ge)"],
  ["Dynamic resistance", "r_d = V_T / I_D  (about 26 mV / I_D)"],
  ["Zener regulator", "I_S = (V_in − V_Z) / R_s;  I_Z = I_S − I_L"]]],
 ["Rectifiers and filters", [
  ["Half-wave", "V_dc = V_m / π;  V_rms = V_m / 2;  ripple factor 1.21;  efficiency 40.6 %;  PIV = V_m"],
  ["Full-wave", "V_dc = 2 V_m / π;  V_rms = V_m / √2;  ripple factor 0.48;  efficiency 81.2 %;  PIV = V_m (bridge) or 2 V_m (centre tap)"],
  ["Ripple factor", "r = V_ac(rms) / V_dc"],
  ["Capacitor filter ripple (full-wave)", "r = 1 / (4√3 f R_L C)"],
  ["Rectifier efficiency", "η = P_dc / P_ac × 100"]]],
 ["BJT", [
  ["Currents", "I_E = I_B + I_C;  α = I_C / I_E;  β = I_C / I_B;  β = α / (1 − α);  α = β / (1 + β)"],
  ["Leakage", "I_C = β I_B + (1 + β) I_CBO"],
  ["Fixed bias", "I_B = (V_CC − V_BE) / R_B;  I_C = β I_B;  V_CE = V_CC − I_C R_C"],
  ["Voltage divider bias", "V_th = V_CC R₂ / (R₁ + R₂);  I_E = (V_th − V_BE) / (R_E + R_th/β)"],
  ["Load line", "Saturation I_C(sat) = V_CC / R_C;  cut-off V_CE = V_CC"],
  ["Small signal", "r_e = 26 mV / I_E;  A_v = − R_C / r_e (CE amplifier)"]]],
 ["FET", [
  ["JFET drain current", "I_D = I_DSS (1 − V_GS / V_P)²"],
  ["Transconductance", "g_m = ΔI_D / ΔV_GS = g_m0 (1 − V_GS / V_P);  g_m0 = 2 I_DSS / |V_P|"],
  ["Amplification factor", "μ = g_m r_d"]]],
 ["Operational amplifier", [
  ["Ideal rules", "Input current = 0;  V⁺ = V⁻ (virtual short);  infinite gain"],
  ["Inverting amplifier", "A_v = − R_f / R₁"],
  ["Non-inverting amplifier", "A_v = 1 + R_f / R₁"],
  ["Summing amplifier", "V_o = − R_f (V₁/R₁ + V₂/R₂ + …)"],
  ["Integrator and differentiator", "V_o = −(1/RC) ∫ V_in dt;  V_o = − R C dV_in/dt"],
  ["Difference amplifier", "V_o = (R_f / R₁)(V₂ − V₁)  when resistors are matched"]]],
 ["Feedback and oscillators", [
  ["Gain with feedback", "A_f = A / (1 + A β)  (negative feedback)"],
  ["Barkhausen criterion", "|A β| = 1 and phase shift 0° or 360° around the loop"],
  ["RC phase-shift oscillator", "f = 1 / (2π R C √6);  gain ≥ 29"],
  ["Wien bridge oscillator", "f = 1 / (2π R C);  gain ≥ 3"],
  ["LC oscillator", "f = 1 / (2π √(L C))"]]],
 ["Decibels and gain", [
  ["Voltage gain in dB", "A_v(dB) = 20 log₁₀ (V_o / V_i)"],
  ["Power gain in dB", "A_p(dB) = 10 log₁₀ (P_o / P_i)"],
  ["Cascaded stages", "Total gain = A₁ × A₂ in ratio, or A₁(dB) + A₂(dB) in decibels"],
  ["Bandwidth", "BW = f_H − f_L;  gain at cut-off = 0.707 of mid-band (−3 dB)"]]]
],
"abbr": [
 ["PN", "p-type and n-type junction"], ["BJT / FET / MOSFET / JFET", "bipolar junction / field-effect / metal oxide semiconductor / junction FET transistors"], ["CE / CB / CC", "common emitter / base / collector"],
 ["Op-amp", "operational amplifier"], ["PIV", "peak inverse voltage"], ["Q-point", "quiescent (operating) point"], ["V_CC / V_BE / V_CE", "collector supply / base–emitter / collector–emitter voltage"],
 ["I_DSS / V_P", "drain current at V_GS = 0 / pinch-off voltage"], ["g_m", "transconductance"], ["CMRR", "common-mode rejection ratio"], ["SCR / UJT / TRIAC", "silicon controlled rectifier / unijunction transistor / triode for AC"],
 ["LED / LDR", "light emitting diode / light dependent resistor"], ["IC", "integrated circuit"], ["dB", "decibel"], ["f_H / f_L", "upper / lower cut-off frequency"]
],
"units": [
 ["Voltage", "V", "volt (V), mV", "kg·m²/(s³·A)", "V = J / C"],
 ["Current", "I", "ampere (A), mA, µA", "A", "1 mA = 10⁻³ A"],
 ["Resistance", "R", "ohm (Ω), kΩ, MΩ", "kg·m²/(s³·A²)", "Ω = V / A"],
 ["Capacitance", "C", "µF, nF, pF", "s⁴·A²/(kg·m²)", "1 µF = 10⁻⁶ F"],
 ["Inductance", "L", "mH, H", "kg·m²/(s²·A²)", "H = V·s / A"],
 ["Frequency", "f", "Hz, kHz, MHz", "1/s", "Hz = cycles per second"],
 ["Gain", "A", "ratio or dB", "—", "output ÷ input, dB = 20 log₁₀(ratio) for voltage"],
 ["Transconductance", "g_m", "mS, A/V", "s³·A²/(kg·m²)", "g_m = I ÷ V = siemens (S)"],
 ["Thermal voltage", "V_T", "mV", "kg·m²/(s³·A)", "V_T = kT / q = 25.9 mV at 300 K"],
 ["Power", "P", "mW, W", "kg·m²/s³", "P = V × I"]
],
"conv": [["1 kΩ", "1000 Ω"], ["1 µF", "10⁻⁶ F = 1000 nF"], ["20 dB", "voltage ratio 10"], ["6 dB", "voltage ratio 2"], ["3 dB", "power ratio 2 (voltage ratio 1.414)"]]
}
