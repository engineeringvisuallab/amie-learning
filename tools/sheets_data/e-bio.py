DATA = {
"title": "Biomedical Instrumentation",
"intro": "Bio-potentials and their electrodes, ECG and other recordings, amplifier requirements, defibrillators, blood pressure and flow, ultrasound and electrical safety limits.",
"formulas": [
 ["Bio-potentials", [
  ["Nernst equation", "E = (R T / z F) ln (C_o / C_i) = 61.5 log₁₀ (C_o / C_i) mV  at 37 °C (z = 1)"],
  ["Resting membrane potential", "About −70 to −90 mV;  action potential peaks at about +30 mV"],
  ["Typical signals", "ECG 0.5–4 mV, 0.05–100 Hz;  EEG 2–200 µV, 0.5–100 Hz;  EMG 0.1–5 mV, 20–2000 Hz;  EOG 10–3500 µV, DC–100 Hz"],
  ["Half-cell potential", "Ag/AgCl electrode about 0.22 V;  use of electrode jelly lowers the contact impedance"]]],
 ["ECG", [
  ["Heart rate from RR interval", "HR = 60 / RR (s);  300 / large squares;  1500 / small squares"],
  ["Paper speed", "25 mm/s standard: 1 small square (1 mm) = 0.04 s;  1 large square (5 mm) = 0.2 s"],
  ["Sensitivity", "10 mm per 1 mV"],
  ["Normal intervals", "PR 0.12–0.20 s;  QRS < 0.12 s;  QT about 0.35–0.45 s"],
  ["Leads", "Standard limb leads I, II, III (Einthoven): II = I + III;  augmented aVR, aVL, aVF;  chest leads V1–V6"]]],
 ["Amplifiers and signal handling", [
  ["Differential amplifier", "V_o = A_d (V₁ − V₂) + A_c (V₁ + V₂)/2;  CMRR = A_d / A_c (needs > 100 dB for ECG)"],
  ["Bandwidth", "ECG 0.05–100 Hz;  notch filter at 50 Hz removes mains interference"],
  ["Input impedance", "Must be much larger than the electrode–skin impedance to avoid loading"],
  ["Right leg drive", "Feeds back the common-mode voltage to reduce interference"]]],
 ["Therapeutic equipment", [
  ["Defibrillator energy", "E = ½ C V²  (delivered 200–360 J for adults, external)"],
  ["Pacemaker rate", "Typical fixed rate 70 pulses/min;  demand pacemaker fires only if no natural beat"],
  ["Diathermy", "Heating at radio frequency 0.3–3 MHz so as to avoid nerve stimulation"],
  ["Ventilator", "Minute volume = tidal volume × breaths per minute"]]],
 ["Blood pressure, flow and gases", [
  ["Cardiac output", "CO = HR × SV  (stroke volume, about 70 mL)"],
  ["Mean arterial pressure", "MAP = P_diastolic + (P_systolic − P_diastolic) / 3"],
  ["Normal blood pressure", "120 / 80 mmHg (systolic / diastolic)"],
  ["Pulse oximetry", "SpO₂ = HbO₂ / (HbO₂ + Hb) × 100 %  (two wavelengths: 660 nm and 940 nm)"],
  ["Electromagnetic flow meter", "e = B d v  (B field, d vessel diameter, v mean velocity)"]]],
 ["Ultrasound and imaging", [
  ["Acoustic impedance", "Z = ρ c"],
  ["Reflection", "R = [(Z₂ − Z₁) / (Z₂ + Z₁)]²  (fraction of intensity reflected)"],
  ["Doppler shift", "f_d = 2 f₀ v cos θ / c"],
  ["Depth from echo", "d = c t / 2  (c ≈ 1540 m/s in soft tissue)"],
  ["X-ray attenuation", "I = I₀ e^(−µ x)"]]],
 ["Electrical safety", [
  ["Macroshock thresholds (50 Hz)", "Perception about 1 mA;  let-go about 10 mA;  ventricular fibrillation about 100 mA"],
  ["Microshock", "10 µA through the heart can be dangerous;  leakage limit 10 µA for cardiac catheters"],
  ["Leakage current", "Limit 100 µA (patient equipment, normal);  isolation transformers and earth leakage devices protect patients"]]]
],
"abbr": [
 ["ECG / EKG", "electrocardiogram"], ["EEG", "electroencephalogram"], ["EMG", "electromyogram"], ["EOG", "electrooculogram"], ["ERG", "electroretinogram"], ["CMRR", "common mode rejection ratio"], ["Ag/AgCl", "silver / silver chloride electrode"],
 ["HR / SV / CO", "heart rate / stroke volume / cardiac output"], ["BP / MAP", "blood pressure / mean arterial pressure"], ["SpO₂", "peripheral oxygen saturation"], ["CT / MRI / PET", "computed tomography / magnetic resonance / positron emission imaging"],
 ["AED", "automated external defibrillator"], ["ICU / CCU", "intensive / coronary care unit"], ["PR, QRS, QT", "ECG intervals"], ["US", "ultrasound"]
],
"units": [
 ["Bio-potential", "V", "µV, mV", "kg·m²/(s³·A)", "1 mV = 10⁻³ V"],
 ["Pressure (blood)", "P", "mmHg, kPa", "kg/(m·s²)", "1 mmHg = 133.3 Pa"],
 ["Heart rate", "HR", "beats/min", "1/s", "count ÷ time"],
 ["Cardiac output", "CO", "L/min", "m³/s", "volume ÷ time"],
 ["Energy (defibrillator)", "E", "joule (J)", "kg·m²/s²", "J = ½ C V²"],
 ["Frequency", "f", "Hz, MHz", "1/s", "ultrasound 1–15 MHz"],
 ["Speed of sound", "c", "m/s", "m/s", "soft tissue 1540 m/s"],
 ["Current (safety)", "I", "µA, mA", "A", "microshock vs macroshock"],
 ["Acoustic impedance", "Z", "rayl (kg/m²·s)", "kg/(m²·s)", "Z = ρ c = (kg/m³)(m/s)"],
 ["SpO₂", "—", "%", "—", "fraction of oxygenated haemoglobin"]
],
"conv": [["1 mmHg", "133.3 Pa"], ["1 mV", "1000 µV"], ["1 small ECG square", "0.04 s"], ["1 L/min", "1.67 × 10⁻⁵ m³/s"], ["37 °C", "310 K"]]
}
