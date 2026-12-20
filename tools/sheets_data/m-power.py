DATA = {
"title": "Power Plant Engineering",
"intro": "Load curves and plant factors, steam, gas, diesel, hydro, nuclear, solar and wind plant formulas, and cost of generation.",
"formulas": [
 ["Load and plant factors", [
  ["Load factor", "LF = average load / maximum (peak) demand = energy generated / (peak demand × hours)"],
  ["Demand factor", "DF = maximum demand / connected load"],
  ["Diversity factor", "Σ individual maximum demands / system maximum demand (> 1)"],
  ["Plant capacity factor", "PCF = actual energy produced / (plant capacity × hours)"],
  ["Plant use factor", "PUF = energy produced / (capacity × hours of operation)"],
  ["Reserve", "Reserve capacity = installed capacity − peak demand"]]],
 ["Steam power plant", [
  ["Overall efficiency", "η_overall = η_boiler × η_cycle × η_turbine × η_generator"],
  ["Heat rate", "Heat rate = fuel energy input / electrical output (kJ/kWh) = 3600 / η"],
  ["Coal consumption", "Coal per hour = electrical power / (η_overall × calorific value)"],
  ["Rankine cycle efficiency", "η = (W_t − W_p) / Q_in"],
  ["Reheat and regeneration", "Raise cycle efficiency by increasing the mean temperature of heat addition"]]],
 ["Gas turbine and diesel plant", [
  ["Brayton cycle", "η = 1 − 1 / r_p^((γ−1)/γ);  work ratio = net work / turbine work"],
  ["Combined cycle", "η_cc = η_gas + η_steam (1 − η_gas)"],
  ["Diesel plant", "Brake power = 2π N T / 60;  specific fuel consumption in kg/kWh"]]],
 ["Hydro power", [
  ["Power", "P = ρ g Q H η = 9.81 Q H η  (kW with Q in m³/s, H in m)"],
  ["Specific speed", "N_s = N √P / H^(5/4)  (P in kW)"],
  ["Turbine types", "Pelton (high head, N_s low), Francis (medium head), Kaplan (low head, N_s high)"],
  ["Energy stored in a reservoir", "E = ρ g V H / (3.6 × 10⁶)  (kWh, V in m³, H in m)"]]],
 ["Nuclear power", [
  ["Mass–energy", "E = m c²;  1 u = 931.5 MeV"],
  ["Fission energy", "About 200 MeV per fission of U-235;  1 kg U-235 ≈ 8.2 × 10¹³ J"],
  ["Radioactive decay", "N = N₀ e^(−λ t);  half-life T½ = 0.693 / λ"],
  ["Reactor power", "P = Σ_f φ V E_f  (flux × fission cross-section × volume × energy)"]]],
 ["Renewable power", [
  ["Wind power", "P = ½ ρ A v³ C_p;  Betz limit C_p ≤ 0.593"],
  ["Solar PV power", "P = η A G  (G = irradiance, W/m²)"],
  ["Solar thermal", "Q_useful = A F_R [S − U_L (T_i − T_a)]"]]],
 ["Cost of generation", [
  ["Annual cost", "Fixed cost (interest, depreciation, insurance) + running cost (fuel, labour, maintenance)"],
  ["Cost per kWh", "Cost per unit = total annual cost / annual energy generated"],
  ["Depreciation (sinking fund)", "A = P i / [(1 + i)ⁿ − 1]"],
  ["Tariff forms", "Flat rate, block rate, two-part (kW and kWh), maximum demand, power factor tariff"]]]
],
"abbr": [
 ["LF / DF / PCF / PUF", "load / demand / plant capacity / plant use factor"], ["MW / kW / kWh", "megawatt / kilowatt / kilowatt-hour"], ["BPDB", "Bangladesh Power Development Board"], ["PGCB", "Power Grid Company of Bangladesh"],
 ["CCGT / OCGT", "combined / open cycle gas turbine"], ["HFO", "heavy fuel oil"], ["LNG", "liquefied natural gas"], ["PWR / BWR", "pressurised / boiling water reactor"], ["RNPP", "Rooppur Nuclear Power Plant"],
 ["PV", "photovoltaic"], ["MPPT", "maximum power point tracking"], ["IPP / REB", "independent power producer / Rural Electrification Board"], ["T&D", "transmission and distribution"], ["N_s", "specific speed"], ["λ", "decay constant"]
],
"units": [
 ["Power", "P", "W, kW, MW", "kg·m²/s³", "1 MW = 10⁶ W"],
 ["Energy", "E", "kWh, MWh", "kg·m²/s²", "1 kWh = 3.6 × 10⁶ J"],
 ["Heat rate", "—", "kJ/kWh", "—", "heat input ÷ electrical energy output"],
 ["Calorific value", "CV", "kJ/kg, MJ/m³", "m²/s²", "energy per mass of fuel"],
 ["Specific fuel consumption", "—", "kg/kWh", "s²/m²", "mass ÷ energy"],
 ["Head", "H", "m", "m", "height of water column"],
 ["Discharge", "Q", "m³/s", "m³/s", "volume ÷ time"],
 ["Wind speed", "v", "m/s", "m/s", "length ÷ time"],
 ["Irradiance", "G", "W/m²", "kg/s³", "power ÷ area"],
 ["Factors (LF, DF)", "—", "ratio or %", "—", "ratio of like quantities"]
],
"conv": [["1 kWh", "3.6 MJ = 3412 Btu"], ["1 MW", "1000 kW"], ["1 hp", "0.7457 kW"], ["1 Btu/kWh", "1.055 kJ/kWh"], ["1 tonne coal", "about 25 000 MJ"]]
}
