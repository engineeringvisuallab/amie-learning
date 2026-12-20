DATA = {
"title": "Measurement and Instrumentation",
"intro": "Errors and statistics, analogue meters with shunts and multipliers, bridges, oscilloscope, energy meters, instrument transformers and transducers.",
"formulas": [
 ["Errors and statistics", [
  ["Absolute and relative error", "Error = measured − true;  % error = (measured − true) / true × 100"],
  ["Accuracy", "% of full scale or % of reading as stated by the maker"],
  ["Mean and standard deviation", "x̄ = Σ x / n;  σ = √[Σ (x − x̄)² / (n − 1)]"],
  ["Limiting error of a combination", "Sum or difference: add absolute errors;  product or quotient: add relative errors"],
  ["Sensitivity and resolution", "Sensitivity = Δ output / Δ input;  resolution = smallest change detected"]]],
 ["PMMC meter and range extension", [
  ["Deflection", "Torque ∝ I;  scale is linear"],
  ["Ammeter shunt", "R_sh = I_m R_m / (I − I_m);  multiplying power m = I / I_m = 1 + R_m / R_sh"],
  ["Voltmeter multiplier", "R_s = V / I_m − R_m;  multiplying power m = V / V_m = 1 + R_s / R_m"],
  ["Voltmeter sensitivity", "S = 1 / I_fsd  (Ω/V);  R_total = S × range"],
  ["Loading effect", "Error = R_in || R_circuit lower than the true voltage when the meter resistance is small"],
  ["Ohmmeter", "Mid-scale resistance equals the internal resistance"]]],
 ["Bridges", [
  ["Wheatstone", "Balanced when R₁ R₄ = R₂ R₃;  R_x = R₂ R₃ / R₁"],
  ["Kelvin double bridge", "Measures low resistances (< 1 Ω) by removing lead resistance"],
  ["Maxwell's inductance–capacitance", "L_x = R₂ R₃ C₄;  R_x = R₂ R₃ / R₄;  Q = ω C₄ R₄"],
  ["Hay's bridge", "L_x = R₂ R₃ C₄ / (1 + ω² C₄² R₄²) (high Q coils)"],
  ["Schering bridge", "C_x = C₂ R₄ / R₃;  tan δ = ω C₄ R₄"],
  ["Wien bridge", "Frequency f = 1 / (2π R C) at balance (equal R and C)"]]],
 ["Oscilloscope and signals", [
  ["Frequency", "f = 1 / T;  T = (divisions) × (time/div)"],
  ["Voltage", "V_pp = (divisions) × (volts/div);  V_rms = V_pp / (2√2) for a sine wave"],
  ["Lissajous", "f_y / f_x = number of horizontal tangents / number of vertical tangents"],
  ["Probe", "10 × probe attenuates by 10 and raises the input resistance to 10 MΩ"],
  ["Rise time and bandwidth", "t_r = 0.35 / BW"]]],
 ["Energy meter, wattmeter, instrument transformers", [
  ["Energy meter constant", "K = revolutions per kWh;  energy = N / K  (N revolutions)"],
  ["Meter error", "% error = (recorded − true) / true × 100"],
  ["Power", "P = V I cos φ;  3 φ two wattmeters: P = W₁ + W₂"],
  ["Current transformer", "Ratio K_n = I_p / I_s ≈ N_s / N_p;  secondary never opened"],
  ["Potential transformer", "K_n = V_p / V_s ≈ N_p / N_s;  secondary never shorted"],
  ["Burden", "VA rating of the connected instruments and leads"]]],
 ["Transducers and digital meters", [
  ["Strain gauge", "GF = (ΔR / R) / ε"],
  ["RTD, thermistor", "R_T = R₀ (1 + α T);  thermistor R = R₀ e^(β (1/T − 1/T₀))"],
  ["Thermocouple", "e = a ΔT + b ΔT² (Seebeck effect)"],
  ["LVDT", "Output ∝ core displacement from null;  linear within the range"],
  ["Digital voltmeter resolution", "Resolution = full scale / number of counts;  a 3½ digit meter reads up to 1999"],
  ["ADC", "LSB = V_FS / 2ⁿ"]]]
],
"abbr": [
 ["PMMC / MI / EDM", "permanent magnet moving coil / moving iron / electrodynamometer"], ["CRO / DSO", "cathode ray / digital storage oscilloscope"], ["CT / PT (VT)", "current / potential (voltage) transformer"], ["DVM / DMM", "digital voltmeter / multimeter"],
 ["LVDT", "linear variable differential transformer"], ["RTD", "resistance temperature detector"], ["GF", "gauge factor"], ["FSD", "full-scale deflection"], ["SNR", "signal to noise ratio"], ["DAQ", "data acquisition"],
 ["ADC / DAC", "analog to digital / digital to analog converter"], ["LSB", "least significant bit"], ["Q", "quality factor"], ["tan δ", "dissipation factor"], ["BSTI", "Bangladesh Standards and Testing Institution"]
],
"units": [
 ["Current", "I", "A, mA, µA", "A", "SI base unit"],
 ["Voltage", "V", "V, mV", "kg·m²/(s³·A)", "J ÷ C"],
 ["Resistance", "R", "Ω, mΩ, kΩ", "kg·m²/(s³·A²)", "V ÷ A"],
 ["Voltmeter sensitivity", "S", "Ω/V", "1/A", "Ω/V = 1 ÷ A (inverse of full-scale current)"],
 ["Energy", "W", "kWh, J", "kg·m²/s²", "1 kWh = 3.6 × 10⁶ J"],
 ["Meter constant", "K", "rev/kWh", "—", "revolutions ÷ energy"],
 ["Frequency", "f", "Hz", "1/s", "1/T"],
 ["Time base", "—", "s/div, ms/div", "s", "time per horizontal division"],
 ["Strain", "ε", "no unit (µε)", "—", "ΔL ÷ L"],
 ["Temperature", "T", "°C, K", "K", "T(K) = T(°C) + 273.15"]
],
"conv": [["1 kWh", "3.6 MJ"], ["1 mA", "10⁻³ A"], ["1 µε", "10⁻⁶ strain"], ["1 s/div", "1 s per division"], ["3½ digit", "max reading 1999"]]
}
