import importlib.util, os
_p = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'm-power.py')
_s = importlib.util.spec_from_file_location('mpower_base', _p); _m = importlib.util.module_from_spec(_s); _s.loader.exec_module(_m)
DATA = dict(_m.DATA)
DATA['title'] = "Power Station"
DATA['intro'] = "Load curves and plant factors, steam, gas, hydro, nuclear and renewable stations, substations and the cost and tariff of generation."
DATA['formulas'] = list(_m.DATA['formulas']) + [
 ["Substation and switchgear", [
  ["Transformer rating", "S = √3 V_L I_L;  load on a transformer = MVA demand / MVA rating × 100 %"],
  ["Power factor correction", "Q_c = P (tan φ₁ − tan φ₂)  (kVAR of capacitor needed)"],
  ["Busbar schemes", "Single bus, double bus, ring bus, breaker and a half"],
  ["Earthing grid", "Step and touch voltages kept within safe limits"]]],
 ["Load curve and demand analysis", [
  ["Energy from load curve", "E = area under the load curve (kWh)"],
  ["Average load", "Average load = energy generated / hours = area / 24 for a daily curve"],
  ["Maximum demand", "Highest average load over a short interval, usually 30 minutes"],
  ["Base load and peak load", "Base load plants (steam, nuclear) run all day;  peak load plants (hydro, gas turbine) cover peaks"]]],
 ["Tariff and cost per unit", [
  ["Two-part tariff", "Charge = a × kW of maximum demand + b × kWh"],
  ["Block rate tariff", "Different price per unit for each block of energy used"],
  ["Power factor tariff", "Extra charge for each 0.01 pf below the specified value"],
  ["Average cost per unit", "Total yearly cost / yearly units delivered"]]]
]
DATA['abbr'] = list(_m.DATA['abbr']) + [["GIS / AIS", "gas / air insulated substation"], ["VAR", "volt-ampere reactive"], ["pf", "power factor"], ["CT / PT", "current / potential transformer"], ["SCADA", "supervisory control and data acquisition"]]
