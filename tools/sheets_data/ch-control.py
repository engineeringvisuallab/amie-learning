import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm-control.py')
_s = importlib.util.spec_from_file_location('mcontrol_base', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Process Control and Instrumentation"
DATA['intro'] = "Process dynamics, control valves, controller tuning, stability and the sensors and signals used in chemical process measurement."
_keep = [g for g in _m.DATA['formulas'] if g[0] in ('Transfer functions', 'Time response', 'Stability', 'Controllers')]
DATA['formulas'] = _keep + [
 ["Process dynamics", [
  ["First-order process", "τ dy/dt + y = K u;  G(s) = K / (τ s + 1);  K = steady-state gain"],
  ["Dead time", "G(s) = K e^(−θ s) / (τ s + 1)  (θ = transport delay)"],
  ["Liquid tank", "A dh/dt = q_in − q_out;  with linear resistance R = h / q: τ = R A"],
  ["Thermal system", "τ = m c / (U A) for a well-mixed vessel"],
  ["Second-order (interacting tanks)", "G(s) = K / [(τ₁ s + 1)(τ₂ s + 1)]"],
  ["Process reaction curve", "Gain K = Δ output / Δ input;  τ and θ from the tangent at the inflection point"]]],
 ["Tuning and control strategies", [
  ["Ziegler–Nichols (open loop)", "P: K_c = τ / (K θ);  PI: K_c = 0.9 τ / (K θ), T_i = 3.33 θ;  PID: K_c = 1.2 τ / (K θ), T_i = 2 θ, T_d = 0.5 θ"],
  ["Proportional band", "PB = 100 / K_c  (%)"],
  ["Cascade control", "Inner (secondary) loop rejects disturbances before they reach the primary loop"],
  ["Feedforward", "G_ff = − G_d / G_p  (cancels a measured disturbance)"],
  ["Ratio control", "Keeps one flow at a set ratio to another (for example fuel to air)"]]],
 ["Control valves and flow", [
  ["Valve sizing", "q = C_v √(ΔP / SG)  (q in US gpm, ΔP in psi);  SI: Q = K_v √(ΔP / ρ_r)"],
  ["Inherent characteristics", "Linear q = q_max x;  equal percentage q = q_max R^(x − 1) (R ≈ 50);  quick opening"],
  ["Valve action", "Air to open (fail closed) or air to close (fail open) chosen for safety"],
  ["Orifice flow", "Q = C_d A √(2 ΔP / ρ);  differential pressure is proportional to Q²"]]],
 ["Signals, sensors, safety", [
  ["Current signal", "I = 4 + 16 × (PV − min) / (max − min)  mA;  pneumatic 3–15 psi"],
  ["Level (hydrostatic)", "P = ρ g h;  h = ΔP / (ρ g)"],
  ["Temperature", "Thermocouples type J, K, T, E;  RTD Pt100: R = 100 Ω at 0 °C"],
  ["Analytical", "pH = −log [H⁺];  conductivity in µS/cm"],
  ["Safety", "HAZOP study;  safety integrity levels SIL 1–4;  alarm and trip hierarchy"]]]
]
DATA['abbr'] = list(_m.DATA['abbr']) + [["P&ID", "piping and instrumentation diagram"], ["DCS", "distributed control system"], ["CV / PV / SP", "controlled / process / set point variable"], ["C_v", "valve flow coefficient"], ["HAZOP", "hazard and operability study"], ["SIL", "safety integrity level"], ["FO / FC", "fail open / fail closed"]]
