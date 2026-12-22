DATA = {
"title": "Hydrology, Irrigation and Flood Management",
"intro": "Rainfall, runoff, flood frequency, groundwater, irrigation requirements, canal design and flood routing.",
"formulas": [
 ["Hydrologic cycle and rainfall", [
  ["Water balance", "P = R + ET + ΔS  (precipitation = runoff + evapotranspiration + change in storage)"],
  ["Arithmetic mean rainfall", "P̄ = (P₁ + P₂ + … + Pₙ)/n"],
  ["Thiessen polygon", "P̄ = Σ A_i P_i / Σ A_i"],
  ["Isohyetal method", "P̄ = Σ [ (P_a + P_b)/2 × A_ab ] / A_total"],
  ["Missing rainfall", "P_x = (1/n) Σ (N_x/N_i) P_i"]]],
 ["Evaporation and infiltration", [
  ["Dalton's law", "E = C (e_w − e_a)  (vapour pressure difference)"],
  ["Blaney–Criddle", "ET_o = p (0.46 T + 8.13)  mm/day  (T in °C, p = % daylight hours)"],
  ["Crop water use", "ET_c = K_c × ET_o"],
  ["Horton's infiltration", "f = f_c + (f₀ − f_c) e^(−kt)"],
  ["φ-index", "Runoff depth = rainfall − infiltration losses; φ = constant loss rate in mm/h"]]],
 ["Runoff and hydrographs", [
  ["Rational method", "Q = C i A / 360  (Q in m³/s, i in mm/h, A in ha);  Q = 0.278 C i A with A in km²"],
  ["Time of concentration (Kirpich)", "t_c = 0.0195 L^0.77 S^(−0.385)  (min; L in m, S slope)"],
  ["SCS curve number", "S = 25400/CN − 254 (mm);  Q = (P − 0.2S)² / (P + 0.8S) for P > 0.2S"],
  ["Unit hydrograph", "Direct runoff of 1 cm depth over the catchment: V = 1 cm × A;  ordinates are proportional and additive"],
  ["Runoff coefficient", "C = runoff / rainfall"]]],
 ["Flood frequency", [
  ["Return period", "T = 1/P;  probability of at least one occurrence in n years = 1 − (1 − 1/T)ⁿ"],
  ["Weibull plotting position", "T = (N + 1)/m  (m = rank, N = number of years)"],
  ["Gumbel's method", "x_T = x̄ + K σ;  K = −(√6/π) [0.5772 + ln ln(T/(T − 1))]"],
  ["Flood routing (storage)", "I − O = dS/dt;  Muskingum S = K [x I + (1 − x) O]"],
  ["Muskingum routing", "O₂ = C₀ I₂ + C₁ I₁ + C₂ O₁,  C₀ + C₁ + C₂ = 1"]]],
 ["Streamflow and groundwater", [
  ["Area-velocity method", "Q = Σ a_i v_i;  mean velocity v = v at 0.6 depth, or the average of the values at 0.2 and 0.8 depth"],
  ["Rating curve", "Q = C (G − a)ⁿ  (G stage)"],
  ["Darcy for aquifers", "Q = K A i;  transmissivity T = K b"],
  ["Confined well", "Q = 2π K b (h₂ − h₁) / ln(r₂/r₁)"],
  ["Unconfined well", "Q = π K (h₂² − h₁²) / ln(r₂/r₁)"]]],
 ["Irrigation requirements", [
  ["Duty and delta", "D = 8.64 B / Δ  (D ha/cumec, B base period in days, Δ delta in m)"],
  ["Net irrigation requirement", "NIR = ET_c − effective rainfall (+ leaching + pre-sowing)"],
  ["Gross irrigation requirement", "GIR = NIR / η  (η = field application efficiency)"],
  ["Efficiencies", "Conveyance η_c = water delivered / water diverted;  application η_a = water stored in root zone / water delivered"],
  ["Field capacity water", "d = (FC − PWP)/100 × γ_d × depth of root zone"]]],
 ["Canals and weirs", [
  ["Kennedy's silt theory", "V₀ = 0.55 m D^0.64  (V₀ critical velocity, D depth, m critical velocity ratio)"],
  ["Lacey's regime", "V = 0.4 (Q f²)^(1/6);  P = 4.75 √Q;  R = 5V²/(2f);  S = f^(5/3)/(3340 Q^(1/6));  f = 1.76 √d (d in mm)"],
  ["Discharge in a canal (Manning)", "Q = (1/n) A R^(2/3) S^(1/2)"],
  ["Weir discharge", "Q = 1.84 (L − 0.1 n H) H^(3/2)  (Francis, n end contractions)"],
  ["Khosla's exit gradient", "G_E = (H/d) (1/(π √λ))"]]]
],
"abbr": [
 ["P, R, ET, E", "precipitation, runoff, evapotranspiration, evaporation"], ["PET", "potential evapotranspiration"], ["CN", "curve number"], ["UH", "unit hydrograph"],
 ["IDF", "intensity–duration–frequency curve"], ["CWR / NIR / GIR", "crop water requirement / net / gross irrigation requirement"], ["FC / PWP", "field capacity / permanent wilting point"],
 ["FSL / HFL / MWL", "full supply level / highest flood level / maximum water level"], ["FRL", "full reservoir level"], ["CCA / GCA", "culturable / gross commanded area"],
 ["T", "return period or transmissivity (read the context)"], ["Q", "discharge"], ["BWDB", "Bangladesh Water Development Board"], ["FFWC", "Flood Forecasting and Warning Centre"],
 ["DEM", "digital elevation model"], ["GIS", "geographic information system"], ["cumec / cusec", "cubic metre / cubic foot per second"]
],
"units": [
 ["Rainfall, evaporation depth", "P, E", "mm", "m", "depth of water = volume ÷ area"],
 ["Rainfall intensity", "i", "mm/h", "m/s", "depth ÷ time"],
 ["Discharge", "Q", "m³/s (cumec)", "m³/s", "volume ÷ time;  1 cumec = 35.31 cusec"],
 ["Catchment area", "A", "ha, km²", "m²", "1 ha = 10⁴ m²;  1 km² = 100 ha"],
 ["Volume of runoff", "V", "m³, ha·m, Mm³", "m³", "1 ha·m = 10⁴ m³;  1 Mm³ = 10⁶ m³"],
 ["Duty", "D", "ha/cumec", "m²/(m³/s)", "area irrigated per unit discharge"],
 ["Delta", "Δ", "m, cm", "m", "depth of water over the field during the crop period"],
 ["Hydraulic conductivity", "K", "m/s, m/day", "m/s", "Darcy velocity ÷ hydraulic gradient"],
 ["Transmissivity", "T", "m²/day", "m²/s", "T = K b = (m/day) × m"],
 ["Infiltration capacity", "f", "mm/h", "m/s", "depth ÷ time"],
 ["Return period", "T", "years", "s", "average time between events"]
],
"conv": [["1 cumec", "35.31 cusec = 1000 L/s"], ["1 ha·m", "10 000 m³"], ["1 acre-ft", "1233.5 m³"], ["1 mm rain on 1 ha", "10 m³"], ["1 km²", "100 ha = 247 acre"]]
}
