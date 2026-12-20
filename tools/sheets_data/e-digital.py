import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'dld.py')
_s = importlib.util.spec_from_file_location('dld_base', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Digital Electronics"
DATA['intro'] = "Number systems, Boolean algebra, combinational and sequential circuits, plus the logic families, timing and converter formulas used in digital electronics."
DATA['formulas'] = list(_m.DATA['formulas']) + [
 ["Logic families and timing", [
  ["TTL levels", "V_IH(min) = 2.0 V;  V_IL(max) = 0.8 V;  V_OH(min) = 2.4 V;  V_OL(max) = 0.4 V;  supply 5 V"],
  ["Noise margin", "NM_H = V_OH(min) − V_IH(min);  NM_L = V_IL(max) − V_OL(max)"],
  ["Fan-out", "Fan-out = min [ I_OH / I_IH , I_OL / I_IL ]"],
  ["Propagation delay", "t_pd = (t_PLH + t_PHL) / 2"],
  ["Power dissipation", "P = V_CC I_CC;  speed–power product = t_pd × P"],
  ["CMOS", "Very low static power;  dynamic power P = C V² f"]]],
 ["Converters", [
  ["DAC (binary weighted)", "V_out = −R_f V_ref Σ (b_i / R_i)"],
  ["R-2R ladder", "V_out = V_ref (D / 2ⁿ)"],
  ["ADC resolution", "LSB = V_FS / 2ⁿ;  quantisation error = ± ½ LSB"],
  ["Sampling theorem", "f_s ≥ 2 f_max"],
  ["Conversion time", "Flash: 1 clock;  successive approximation: n clocks;  counter type: up to 2ⁿ clocks"]]]
]
DATA['abbr'] = list(_m.DATA['abbr']) + [["V_IH / V_IL / V_OH / V_OL", "input / output high and low voltage levels"], ["NM", "noise margin"], ["LSB / V_FS", "least significant bit / full-scale voltage"], ["PLH / PHL", "propagation delay low-to-high / high-to-low"], ["SAR", "successive approximation register"]]
