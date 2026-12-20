DATA = {
"title": "Refrigeration and Air-conditioning",
"intro": "Refrigeration cycles and COP, vapour compression and absorption systems, refrigerants, psychrometrics and cooling load calculations.",
"formulas": [
 ["Refrigeration basics", [
  ["COP of refrigerator", "COP = Q_L / W = refrigeration effect / work input"],
  ["Carnot COP", "COP_Carnot = T_L / (T_H − T_L)  (T in kelvin)"],
  ["Heat pump COP", "COP_HP = Q_H / W = COP_R + 1"],
  ["Ton of refrigeration", "1 TR = 3.517 kW = 211 kJ/min = 12 000 Btu/h"],
  ["Refrigeration capacity", "Q_L = m_r (h₁ − h₄)  (kW, with m_r in kg/s)"],
  ["Power per ton", "kW/TR = 3.517 / COP"]]],
 ["Vapour compression cycle", [
  ["Cycle states", "1 compressor inlet (saturated vapour);  2 compressor outlet;  3 condenser outlet (saturated liquid);  4 after expansion valve (h₄ = h₃)"],
  ["Refrigeration effect", "q_L = h₁ − h₄"],
  ["Compressor work", "w = h₂ − h₁"],
  ["Cycle COP", "COP = (h₁ − h₄) / (h₂ − h₁)"],
  ["Heat rejected", "q_H = h₂ − h₃ = q_L + w"],
  ["Refrigerant flow", "m_r = Q_L / (h₁ − h₄)"],
  ["Volumetric flow at compressor", "V = m_r v₁"]]],
 ["Absorption refrigeration", [
  ["COP", "COP = Q_evaporator / (Q_generator + W_pump)"],
  ["Maximum COP", "COP_max = [(T_g − T_c) / T_g] × [T_e / (T_c − T_e)]"],
  ["Working pairs", "NH₃–water (ammonia refrigerant);  LiBr–water (water refrigerant)"]]],
 ["Psychrometrics", [
  ["Specific humidity", "ω = 0.622 p_v / (P − p_v)  (kg of vapour per kg of dry air)"],
  ["Relative humidity", "φ = p_v / p_g at dry bulb temperature;  degree of saturation μ = ω / ω_s"],
  ["Enthalpy of moist air", "h = 1.005 T + ω (2500 + 1.88 T)  (kJ/kg dry air, T in °C)"],
  ["Dew point", "Temperature at which p_g = p_v"],
  ["Mixing of two streams", "ω_m = (m₁ ω₁ + m₂ ω₂) / (m₁ + m₂);  h_m likewise"],
  ["Wet bulb depression", "Dry bulb − wet bulb;  zero at saturation"]]],
 ["Air conditioning loads", [
  ["Sensible heat", "SH = 1.2 × Q (L/s) × ΔT  (W;  Q airflow, ΔT in °C)"],
  ["Latent heat", "LH = 3000 × Q (L/s) × Δω  (W, Δω in kg/kg)"],
  ["Sensible heat factor", "SHF = SH / (SH + LH)"],
  ["Bypass factor", "BPF = (t₃ − t₂) / (t₁ − t₂)  (apparatus dew point t₂, inlet t₁, outlet t₃)"],
  ["Contact factor", "CF = 1 − BPF"],
  ["Air flow rate required", "Q = SH / (1.2 × (t_room − t_supply))  (L/s with SH in W)"],
  ["Fresh air", "Typically 5–10 L/s per person;  ventilation rate in air changes per hour = Q / room volume"]]],
 ["Refrigerants and equipment", [
  ["Common refrigerants", "R-717 ammonia, R-134a, R-22, R-410A, R-290 propane;  chosen by boiling point, ODP and GWP"],
  ["Compressors", "Reciprocating, scroll, rotary, screw, centrifugal;  volumetric efficiency η_v = actual / swept volume"],
  ["Energy efficiency ratio", "EER = Btu/h of cooling per watt = 3.412 × COP"]]]
],
"abbr": [
 ["COP", "coefficient of performance"], ["TR", "ton of refrigeration"], ["EER / SEER", "(seasonal) energy efficiency ratio"], ["VCR / VAR", "vapour compression / absorption refrigeration"], ["ODP / GWP", "ozone depletion / global warming potential"],
 ["CFC / HCFC / HFC", "chlorofluorocarbon / hydrochlorofluorocarbon / hydrofluorocarbon"], ["SHF", "sensible heat factor"], ["BPF", "bypass factor"], ["ADP", "apparatus dew point"], ["DBT / WBT / DPT", "dry bulb / wet bulb / dew point temperature"],
 ["RH", "relative humidity"], ["AHU", "air handling unit"], ["HVAC", "heating, ventilation and air conditioning"], ["ASHRAE", "American Society of Heating, Refrigerating and Air-Conditioning Engineers"], ["VRF", "variable refrigerant flow"]
],
"units": [
 ["Refrigeration capacity", "Q", "kW, TR, Btu/h", "kg·m²/s³", "1 TR = 3.517 kW"],
 ["Enthalpy", "h", "kJ/kg", "m²/s²", "energy ÷ mass"],
 ["Mass flow of refrigerant", "m_r", "kg/s", "kg/s", "mass ÷ time"],
 ["Pressure", "P", "bar, kPa", "kg/(m·s²)", "1 bar = 100 kPa"],
 ["Specific humidity", "ω", "kg/kg dry air (g/kg)", "—", "mass of vapour ÷ mass of dry air"],
 ["Relative humidity", "φ", "%", "—", "p_v ÷ p_g × 100"],
 ["Airflow", "Q", "L/s, m³/s, CFM", "m³/s", "volume ÷ time;  1 CFM = 0.4719 L/s"],
 ["Temperature", "T", "°C, K", "K", "T(K) = T(°C) + 273.15"],
 ["COP, SHF, BPF", "—", "no unit", "—", "ratios of like quantities"],
 ["Specific volume", "v", "m³/kg", "m³/kg", "volume ÷ mass"]
],
"conv": [["1 TR", "3.517 kW = 12 000 Btu/h"], ["1 CFM", "0.4719 L/s = 1.699 m³/h"], ["1 kW", "3412 Btu/h"], ["1 Btu/h", "0.2931 W"], ["1 bar", "14.5 psi"]]
}
