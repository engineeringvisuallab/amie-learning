import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'basic-elec.py')
_s = importlib.util.spec_from_file_location('basic_elec_base2', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Energy Conversion and Electrical Machines"
DATA['intro'] = "Magnetic circuits, transformers, DC machines, induction motors and synchronous machines with the standard EMF, torque, loss and efficiency formulas."
_keep = [g for g in _m.DATA['formulas'] if g[0] in ('Transformer', 'DC machines', 'AC machines', 'Three-phase AC')]
DATA['formulas'] = [
 ["Magnetic circuits and energy conversion", [
  ["Reluctance", "S = l / (µ₀ µ_r A);  MMF F = N I = Φ S"],
  ["Flux density", "B = Φ / A;  B = µ H"],
  ["Energy stored", "W = ½ L I² = ½ Φ F;  per volume ½ B H"],
  ["Force and torque", "F = ∂W/∂x (at constant current);  T = ∂W/∂θ"],
  ["Core loss", "Hysteresis P_h = k_h f B_m^n;  eddy P_e = k_e f² B_m² t²"]]]] + _keep + [
 ["Transformer tests and equivalent circuit", [
  ["Open-circuit test", "Gives iron loss P_i = W_oc;  I_w = W_oc / V;  I_m = √(I_o² − I_w²);  R₀ = V / I_w, X₀ = V / I_m"],
  ["Short-circuit test", "Gives full-load copper loss;  R_e = W_sc / I_sc²;  Z_e = V_sc / I_sc;  X_e = √(Z_e² − R_e²)"],
  ["Voltage regulation", "VR ≈ I (R_e cos φ ± X_e sin φ) / V × 100  (+ lagging, − leading)"],
  ["Maximum efficiency", "At load fraction x = √(P_i / P_cu,fl);  η_max = x S cos φ / (x S cos φ + 2 P_i)"],
  ["All-day efficiency", "η = energy out in 24 h / energy in in 24 h"],
  ["Autotransformer saving", "Copper saved = 1 − (V₂ / V₁) (for V₂ < V₁)"]]],
 ["Induction motor", [
  ["Rotor frequency and EMF", "f_r = s f;  E_2s = s E_2"],
  ["Power flow", "P_gap = P_cu2 / s;  P_mech = (1 − s) P_gap;  P_cu2 = s P_gap"],
  ["Torque", "T = P_mech / ω_m = P_gap / ω_s;  T = [3 / ω_s] V₁² (R₂′ / s) / [(R₁ + R₂′/s)² + (X₁ + X₂′)²]"],
  ["Maximum torque", "At s_m = R₂′ / √(R₁² + (X₁ + X₂′)²);  T_max independent of R₂"],
  ["Starting", "DOL: I_st ≈ 6–7 I_fl;  star-delta: I_st and T_st fall to 1/3;  autotransformer: ∝ x²"],
  ["Efficiency", "η = P_out / P_in = (1 − s) (ideal ceiling)"]]],
 ["Synchronous machines", [
  ["Alternator EMF", "E = 4.44 K_p K_d f Φ T_ph;  speed N_s = 120 f / P"],
  ["Pitch and distribution factors", "K_p = cos (α/2);  K_d = sin (m γ / 2) / (m sin (γ / 2))"],
  ["Synchronous reactance", "Z_s = √(R_a² + X_s²);  E = V + I Z_s (phasor)"],
  ["Power developed", "P = (E V / X_s) sin δ  (per phase, R_a neglected)"],
  ["Voltage regulation", "VR = (E₀ − V) / V × 100"],
  ["Synchronous motor", "V-curves: armature current against field current;  over-excited gives leading pf"]]],
 ["Special machines", [
  ["Single phase induction", "Not self-starting; use split-phase, capacitor start or shaded pole"],
  ["Stepper motor", "Step angle = 360° / (number of steps per revolution);  speed (rpm) = step angle × pulse rate / 6"],
  ["Universal motor", "Series wound, runs on AC or DC"]]]
]
DATA['abbr'] = list(_m.DATA['abbr']) + [["MMF", "magnetomotive force"], ["S", "reluctance"], ["s", "slip"], ["SCR / OCC", "short circuit / open circuit characteristic"], ["DOL", "direct on line starting"], ["BLDC", "brushless DC motor"], ["V-curve", "armature current against field current of a synchronous motor"]]
