DATA = {
"title": "Instrumentation and Control Engineering",
"intro": "Transfer functions, time response, stability, steady-state error, frequency response, PID control and the main measurement sensors.",
"formulas": [
 ["Transfer functions", [
  ["Definition", "G(s) = C(s) / R(s)  (output over input, zero initial conditions)"],
  ["Closed loop (negative feedback)", "C/R = G / (1 + G H)"],
  ["Block reduction", "Series: G₁ G₂;  parallel: G₁ + G₂;  feedback: G / (1 + G H)"],
  ["Characteristic equation", "1 + G(s) H(s) = 0;  poles are its roots"],
  ["Laplace pairs", "1 ↔ δ(t);  1/s ↔ unit step;  1/s² ↔ ramp;  1/(s + a) ↔ e^(−at)"]]],
 ["Time response", [
  ["First order", "G = 1 / (τ s + 1);  step response c(t) = 1 − e^(−t/τ);  63.2 % at t = τ;  settling (2 %) = 4 τ"],
  ["Second order standard form", "G = ω_n² / (s² + 2 ζ ω_n s + ω_n²)"],
  ["Damped frequency", "ω_d = ω_n √(1 − ζ²)"],
  ["Peak time", "t_p = π / ω_d"],
  ["Percent overshoot", "%M_p = 100 e^(−π ζ / √(1 − ζ²))"],
  ["Settling time (2 %)", "t_s = 4 / (ζ ω_n)"],
  ["Rise time", "t_r ≈ (π − cos⁻¹ ζ) / ω_d"],
  ["Damping cases", "ζ > 1 overdamped;  ζ = 1 critical;  0 < ζ < 1 underdamped;  ζ = 0 undamped"]]],
 ["Steady-state error", [
  ["Error", "e_ss = lim (s → 0) s R(s) / (1 + G(s) H(s))"],
  ["Error constants", "K_p = lim G(s);  K_v = lim s G(s);  K_a = lim s² G(s)"],
  ["Error by input", "Step 1 / (1 + K_p);  ramp 1 / K_v;  parabola 1 / K_a"],
  ["System type", "Number of poles at the origin (type 0, 1, 2)"]]],
 ["Stability", [
  ["Routh criterion", "All terms of the first column of the Routh array must have the same sign;  sign changes = right half plane poles"],
  ["Necessary condition", "All coefficients of the characteristic equation positive"],
  ["Gain and phase margin", "GM = 1 / |G(jω_pc)|;  PM = 180° + ∠G(jω_gc);  stable if both positive"],
  ["Root locus", "Angle condition ∠G H = ±180° (2k + 1);  magnitude |G H| = 1"]]],
 ["Controllers", [
  ["PID", "u(t) = K_p e + K_i ∫ e dt + K_d de/dt;  G_c = K_p (1 + 1/(T_i s) + T_d s)"],
  ["Ziegler–Nichols (ultimate gain K_u, period P_u)", "P: K_p = 0.5 K_u;  PI: K_p = 0.45 K_u, T_i = P_u / 1.2;  PID: K_p = 0.6 K_u, T_i = 0.5 P_u, T_d = 0.125 P_u"],
  ["Effects", "P reduces error, I removes steady-state error, D improves damping"]]],
 ["Instrumentation", [
  ["Sensitivity", "S = change in output / change in input"],
  ["Accuracy and error", "% error = (measured − true) / true × 100;  precision relates to repeatability"],
  ["Strain gauge", "Gauge factor GF = (ΔR / R) / ε"],
  ["RTD", "R_T = R₀ (1 + α T)  (platinum α ≈ 0.00385 per °C)"],
  ["Wheatstone bridge", "V_o = V [R₃ / (R₃ + R₄) − R₂ / (R₁ + R₂)];  balanced when R₁R₄ = R₂R₃"],
  ["Flow by orifice or venturi", "Q = C_d A √(2 Δp / ρ)"],
  ["LVDT", "Output proportional to core displacement; linear over its range"]]]
],
"abbr": [
 ["TF", "transfer function"], ["ζ / ω_n", "damping ratio / natural frequency"], ["PID / PI / PD", "proportional–integral–derivative controllers"], ["GM / PM", "gain / phase margin"], ["SISO / MIMO", "single / multiple input output"],
 ["RTD", "resistance temperature detector"], ["LVDT", "linear variable differential transformer"], ["GF", "gauge factor"], ["DAQ", "data acquisition"], ["PLC", "programmable logic controller"], ["SCADA", "supervisory control and data acquisition"],
 ["ADC / DAC", "analog to digital / digital to analog converter"], ["K_p / K_v / K_a", "position, velocity, acceleration error constants"], ["LHP / RHP", "left / right half plane"], ["SNR", "signal to noise ratio"]
],
"units": [
 ["Time constant", "τ", "second (s)", "s", "time to reach 63.2 % of the final value"],
 ["Natural frequency", "ω_n", "rad/s", "1/s", "ω = 2π f"],
 ["Damping ratio", "ζ", "no unit", "—", "ratio of damping to critical damping"],
 ["Overshoot", "M_p", "%", "—", "(peak − final) ÷ final × 100"],
 ["Gain", "K", "ratio, dB", "—", "output ÷ input;  dB = 20 log₁₀ |G|"],
 ["Phase", "φ", "degree", "—", "angle of G(jω)"],
 ["Sensitivity", "S", "unit of output per unit of input", "—", "e.g. mV/°C, mV/V"],
 ["Strain", "ε", "no unit (µε)", "—", "ΔL ÷ L;  1 µε = 10⁻⁶"],
 ["Resistance", "R", "ohm (Ω)", "kg·m²/(s³·A²)", "V ÷ A"],
 ["Pressure", "p", "Pa, bar", "kg/(m·s²)", "N ÷ m²"]
],
"conv": [["20 dB", "ratio 10"], ["6 dB", "ratio 2"], ["−3 dB", "ratio 0.707"], ["1 bar", "10⁵ Pa"], ["4–20 mA", "standard process signal range"]]
}
