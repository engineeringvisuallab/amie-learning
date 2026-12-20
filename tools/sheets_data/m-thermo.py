import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thermal.py')
_s = importlib.util.spec_from_file_location('thermal_base', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Engineering Thermodynamics"
DATA['intro'] = "Properties, first and second laws, entropy and availability, ideal gas mixtures, psychrometrics, air standard and steam cycles."
_keep = [g for g in _m.DATA['formulas'] if g[0] not in ('Boilers', 'IC engines and compressors', 'Heat transfer basics')]
DATA['formulas'] = _keep + [
 ["Availability and property relations", [
  ["Availability (flow exergy)", "ψ = (h − h₀) − T₀ (s − s₀) + V²/2 + g z"],
  ["Irreversibility", "I = T₀ S_gen = W_rev − W_actual"],
  ["Second law efficiency", "η_II = useful exergy output / exergy input"],
  ["Gibbs and Helmholtz", "g = h − T s;  a = u − T s"],
  ["Maxwell relations", "(∂T/∂v)_s = −(∂P/∂s)_v;  (∂T/∂P)_s = (∂v/∂s)_P;  (∂P/∂T)_v = (∂s/∂v)_T;  (∂v/∂T)_P = −(∂s/∂P)_T"],
  ["Clapeyron equation", "dP/dT = h_fg / (T v_fg)"]]],
 ["Gas mixtures and psychrometrics", [
  ["Dalton's law", "P = Σ P_i;  P_i = y_i P  (y = mole fraction)"],
  ["Amagat's law", "V = Σ V_i at the same T and P"],
  ["Mixture properties", "M = Σ y_i M_i;  R_mix = R_u / M;  C_p,mix = Σ m_i C_p,i / m"],
  ["Specific humidity", "ω = 0.622 p_v / (P − p_v)"],
  ["Relative humidity", "φ = p_v / p_g  (at the dry bulb temperature)"],
  ["Enthalpy of moist air", "h = 1.005 T + ω (2500 + 1.88 T)  (kJ/kg dry air, T in °C)"]]]
]
