DATA = {
"title": "Solid and Hazardous Waste Management",
"intro": "Waste generation, composition, energy content, collection, landfill design, composting, incineration and hazardous waste characteristics.",
"formulas": [
 ["Generation and properties", [
  ["Waste generated", "W = per capita rate × population;  rate in kg/capita/day"],
  ["Density", "ρ = mass / volume  (loose 100–200, compacted 300–500 kg/m³ for municipal waste)"],
  ["Moisture content (wet basis)", "MC = (w − d) / w × 100  (w = wet mass, d = dry mass)"],
  ["Compaction ratio", "CR = volume before compaction / volume after compaction"],
  ["Volume reduction", "% reduction = (V_i − V_f) / V_i × 100"],
  ["Recycling rate", "Rate = recycled mass / generated mass × 100"]]],
 ["Composition and energy", [
  ["Composition", "Percent of each component = mass of component / total mass × 100"],
  ["Dulong equation", "Energy (Btu/lb) = 145 C + 610 (H − O/8) + 40 S + 10 N  (C, H, O, S, N in % by mass)"],
  ["Heating value conversion", "1 Btu/lb = 2.326 kJ/kg"],
  ["Typical heating value", "Municipal solid waste about 8 000–12 000 kJ/kg"],
  ["Optimum C:N ratio for composting", "25–30 : 1;  moisture 50–60 %;  temperature 55–65 °C"]]],
 ["Collection and transfer", [
  ["Number of trips", "Trips per day = (waste per day) / (vehicle capacity × load factor)"],
  ["Time per trip", "T = pickup time + haul time + at-site time + off-route time"],
  ["Haul time", "t_haul = a + b x  (x = round-trip distance, a and b empirical)"],
  ["Collection cost", "Cost per tonne = total cost / tonnes collected"],
  ["Transfer station", "Used when haul distance is large; transfer vehicle capacity is larger than collection vehicle"]]],
 ["Landfill design", [
  ["Volume needed", "V = (mass / density) × (1 + cover ratio)"],
  ["Cover ratio", "Soil cover is about 1 part cover to 4–6 parts waste by volume"],
  ["Area of landfill", "A = V / depth of fill"],
  ["Life of landfill", "Life (years) = total capacity / annual waste volume"],
  ["Leachate water balance", "L = P − R − ET − ΔS_waste  (L leachate, P precipitation, R runoff, ET evapotranspiration)"],
  ["Leachate by rational method", "Q = C I A  (C coefficient of infiltration, I rainfall, A area)"],
  ["Landfill gas", "Methane production: Q_CH₄ = k L₀ M e^(−kt)  (first-order decay)"]]],
 ["Incineration and treatment", [
  ["Volume and mass reduction", "Incineration cuts volume by about 90 % and mass by about 75 %"],
  ["Combustion efficiency", "η = (CO₂ / (CO₂ + CO)) × 100"],
  ["Energy recovery", "Power = mass rate × heating value × efficiency"],
  ["Pyrolysis, gasification", "Thermal breakdown with little or no oxygen to give gas, oil and char"]]],
 ["Hazardous waste", [
  ["Characteristics", "Ignitable (flash point < 60 °C), corrosive (pH ≤ 2 or ≥ 12.5), reactive, toxic (TCLP test)"],
  ["Waste hierarchy", "Prevent → reduce → reuse → recycle → recover → dispose"],
  ["Stabilisation / solidification", "Cement or lime added to bind waste and reduce leachability"],
  ["Medical waste", "Colour-coded bags: yellow infectious, red recyclable plastics, black general, blue sharps containers"]]]
],
"abbr": [
 ["MSW", "municipal solid waste"], ["SWM", "solid waste management"], ["HW", "hazardous waste"], ["3R", "reduce, reuse, recycle"], ["TCLP", "toxicity characteristic leaching procedure"],
 ["C/N", "carbon to nitrogen ratio"], ["WtE", "waste to energy"], ["RDF", "refuse derived fuel"], ["MRF", "material recovery facility"], ["CNG", "compressed natural gas"], ["LFG", "landfill gas"],
 ["DoE", "Department of Environment (Bangladesh)"], ["DCC / DNCC / DSCC", "Dhaka City Corporations"], ["EIA", "environmental impact assessment"], ["Btu", "British thermal unit"],
 ["BOD / COD", "biochemical / chemical oxygen demand"], ["VOC", "volatile organic compound"], ["kg/c/d", "kilogram per capita per day"]
],
"units": [
 ["Per capita generation", "—", "kg/capita/day", "kg/(s·person)", "mass ÷ (person × time)"],
 ["Waste quantity", "W", "tonne/day, t/yr", "kg/s", "1 tonne = 1000 kg"],
 ["Density of waste", "ρ", "kg/m³", "kg/m³", "mass ÷ volume"],
 ["Heating value", "—", "kJ/kg, MJ/kg, Btu/lb", "m²/s²", "energy ÷ mass = J/kg"],
 ["Moisture content", "MC", "%", "—", "mass ÷ mass × 100"],
 ["Volume", "V", "m³", "m³", "length³"],
 ["Landfill gas rate", "Q", "m³/day", "m³/s", "volume ÷ time"],
 ["Leachate", "L", "m³/day, mm/year", "m³/s", "volume ÷ time, or depth ÷ time"],
 ["Temperature", "T", "°C", "K", "T(K) = T(°C) + 273.15"],
 ["C:N ratio", "—", "ratio", "—", "mass of carbon ÷ mass of nitrogen"]
],
"conv": [["1 tonne", "1000 kg"], ["1 Btu/lb", "2.326 kJ/kg"], ["1 MJ", "1000 kJ"], ["1 m³ water", "1000 L"], ["1 acre", "4047 m²"]]
}
