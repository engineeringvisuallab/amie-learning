DATA = {
"title": "Electronic Circuit Analysis",
"intro": "Small-signal analysis of BJT and FET amplifiers, frequency response, multistage and power amplifiers, feedback, differential amplifiers and op-amp limits.",
"formulas": [
 ["BJT small-signal (h-parameters, CE)", [
  ["Current gain", "A_i = h_fe / (1 + h_oe R_L)"],
  ["Input resistance", "R_i = h_ie + h_re A_i R_L"],
  ["Voltage gain", "A_v = A_i R_L / R_i ≈ − h_fe R_L / h_ie"],
  ["Output resistance", "R_o = 1 / [h_oe − h_fe h_re / (h_ie + R_s)]"],
  ["Hybrid-π", "g_m = I_C / V_T;  r_π = β / g_m;  r_e = V_T / I_E;  A_v = − g_m R_L"],
  ["Emitter follower", "A_v ≈ 1;  R_i ≈ β R_E;  R_o ≈ r_e"]]],
 ["FET amplifier", [
  ["Common source", "A_v = − g_m (r_d ‖ R_D ‖ R_L)"],
  ["Common drain (source follower)", "A_v = g_m R_S / (1 + g_m R_S);  R_o = 1 / g_m"],
  ["JFET", "g_m = 2 I_DSS / |V_P| × (1 − V_GS / V_P)"]]],
 ["Frequency response", [
  ["Cut-off frequency", "f = 1 / (2π R C);  gain falls by 3 dB at the cut-off"],
  ["Bandwidth", "BW = f_H − f_L"],
  ["Miller effect", "C_M = C_bc (1 − A_v)  at the input"],
  ["Gain–bandwidth", "f_T = β f_β ≈ g_m / (2π (C_π + C_μ))"],
  ["Rise time", "t_r = 0.35 / BW"],
  ["Cascaded stages", "A_total = A₁ A₂ …;  total dB = sum of dB;  bandwidth shrinks as stages are added"]]],
 ["Power amplifiers", [
  ["Class A (series-fed)", "η_max = 25 %;  transformer coupled: 50 %"],
  ["Class B push–pull", "η_max = π / 4 = 78.5 %"],
  ["Class AB, C", "Class AB 50–78 %;  class C up to about 90 % (tuned loads)"],
  ["Power", "P_dc = V_CC I_dc;  P_ac = V_rms I_rms;  η = P_ac / P_dc;  P_D = P_dc − P_ac"],
  ["Class B dissipation", "P_D,max = 2 V_CC² / (π² R_L) at about 63 % of peak"],
  ["Total harmonic distortion", "THD = √(D₂² + D₃² + …) × 100 %"]]],
 ["Feedback amplifiers", [
  ["Gain", "A_f = A / (1 + A β)  (negative feedback);  desensitivity D = 1 + A β"],
  ["Bandwidth", "BW_f = BW (1 + A β)"],
  ["Input and output resistance", "Series mixing: R_if = R_i (1 + A β);  shunt sampling: R_of = R_o / (1 + A β)"],
  ["Distortion and noise", "Reduced by the factor (1 + A β)"],
  ["Topologies", "Voltage-series, current-series, voltage-shunt, current-shunt"]]],
 ["Differential amplifier and op-amp", [
  ["Differential gain", "A_d = g_m R_C (balanced output);  A_c small for a good tail current source"],
  ["CMRR", "CMRR = |A_d / A_c|;  in dB = 20 log₁₀ (A_d / A_c)"],
  ["Slew rate", "SR = dV_o/dt |max = 2π f V_p  (full-power bandwidth f = SR / (2π V_p))"],
  ["Closed-loop bandwidth", "BW = GBW / closed-loop gain"],
  ["Offsets", "V_o(offset) = (1 + R_f/R₁) V_io;  bias current error I_B R_f"]]]
],
"abbr": [
 ["h_ie, h_fe, h_re, h_oe", "hybrid parameters of a CE transistor"], ["CE / CB / CC", "common emitter / base / collector"], ["CS / CD / CG", "common source / drain / gate"], ["g_m", "transconductance"],
 ["r_π, r_e", "hybrid-π base-emitter resistance, emitter ac resistance"], ["BW", "bandwidth"], ["GBW", "gain–bandwidth product"], ["f_T", "transition frequency"], ["CMRR", "common mode rejection ratio"],
 ["THD", "total harmonic distortion"], ["SR", "slew rate"], ["Op-amp", "operational amplifier"], ["RC / LC", "resistor–capacitor / inductor–capacitor coupling"], ["dB", "decibel"], ["Q-point", "quiescent point"]
],
"units": [
 ["Transconductance", "g_m", "mS (mA/V)", "s³·A²/(kg·m²)", "g_m = I ÷ V = siemens"],
 ["Resistance", "R", "Ω, kΩ", "kg·m²/(s³·A²)", "V ÷ A"],
 ["Capacitance", "C", "pF, µF", "s⁴·A²/(kg·m²)", "F = C ÷ V"],
 ["Frequency", "f", "Hz, kHz, MHz", "1/s", "cycles per second"],
 ["Gain", "A", "ratio, dB", "—", "20 log₁₀ for voltage, 10 log₁₀ for power"],
 ["Slew rate", "SR", "V/µs", "kg·m²/(s⁴·A)", "volt per second"],
 ["Power", "P", "mW, W", "kg·m²/s³", "V × I"],
 ["Efficiency", "η", "%", "—", "output ÷ input power × 100"],
 ["h_fe (β)", "β", "no unit", "—", "I_C ÷ I_B"],
 ["h_ie", "h_ie", "kΩ", "kg·m²/(s³·A²)", "input resistance of the CE transistor"]
],
"conv": [["20 dB", "voltage ratio 10"], ["3 dB", "power ratio 2"], ["1 V/µs", "10⁶ V/s"], ["V_T", "26 mV at 300 K"], ["1 mS", "10⁻³ S"]]
}
