import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'bfm.py')
_s = importlib.util.spec_from_file_location('bfm_base', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Fluid Mechanics and Machineries"
DATA['intro'] = "Fluid properties, statics, flow measurement, pipe flow and dimensional analysis, followed by the turbines and pumps that make up fluid machinery."
DATA['formulas'] = list(_m.DATA['formulas']) + [
 ["Impulse turbine (Pelton)", [
  ["Jet velocity", "V₁ = C_v √(2 g H)"],
  ["Power from the jet", "P = ρ Q V₁² / 2"],
  ["Work done on the wheel", "W = ρ Q (V_w1 + V_w2) u  (per second);  V_w = whirl velocity"],
  ["Hydraulic efficiency", "η_h = 2 (V₁ − u)(1 + k cos φ) u / V₁²;  maximum near u = V₁/2"],
  ["Overall efficiency", "η_o = shaft power / water power = η_h η_m η_v"]]],
 ["Reaction turbines (Francis, Kaplan)", [
  ["Euler's turbine equation", "W = ρ Q (V_w1 u₁ ± V_w2 u₂)"],
  ["Speed ratio, flow ratio", "φ = u / √(2 g H);  ψ = V_f / √(2 g H)"],
  ["Unit quantities", "Unit speed N_u = N / √H;  unit discharge Q_u = Q / √H;  unit power P_u = P / H^(3/2)"],
  ["Specific speed", "N_s = N √P / H^(5/4)"],
  ["Draft tube", "Recovers kinetic head at exit and gives a suction head at the runner"]]],
 ["Centrifugal pump", [
  ["Manometric head", "H_m = H_s + H_d + h_fs + h_fd + V_d²/2g"],
  ["Pump power", "P = ρ g Q H_m / η_o  (shaft power input)"],
  ["Euler head", "H_e = (V_w2 u₂ − V_w1 u₁) / g"],
  ["Efficiencies", "η_m = H_m / H_e (manometric);  η_o = η_m η_v η_mech"],
  ["Specific speed", "N_s = N √Q / H_m^(3/4)"],
  ["Affinity laws", "Q ∝ N D³;  H ∝ N² D²;  P ∝ N³ D⁵"],
  ["NPSH", "NPSH_available = (p_atm − p_v) / γ − H_s − h_fs;  must exceed NPSH required (avoids cavitation)"]]],
 ["Reciprocating pump", [
  ["Discharge", "Q = A L N / 60 (single acting);  Q = 2 A L N / 60 (double acting)"],
  ["Slip", "Slip = Q_th − Q_act;  % slip = (Q_th − Q_act) / Q_th × 100"],
  ["Power", "P = ρ g Q H / η"]]]
]
DATA['abbr'] = list(_m.DATA['abbr']) + [["N_s", "specific speed"], ["NPSH", "net positive suction head"], ["Cv", "coefficient of velocity"], ["φ / ψ", "speed / flow ratio"], ["u, V_w, V_f", "blade speed, whirl velocity, flow velocity"], ["η_h / η_m / η_o", "hydraulic / mechanical / overall efficiency"]]
