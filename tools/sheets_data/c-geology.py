DATA = {
"title": "Engineering Geology and Geomorphology",
"intro": "Minerals and rocks, structural geology, rock mass quality, geological time and dating, earthquakes and river landforms.",
"formulas": [
 ["Minerals and rocks", [
  ["Mohs hardness scale", "1 talc, 2 gypsum, 3 calcite, 4 fluorite, 5 apatite, 6 orthoclase, 7 quartz, 8 topaz, 9 corundum, 10 diamond"],
  ["Rock groups", "Igneous (from magma), sedimentary (deposited and cemented), metamorphic (changed by heat and pressure)"],
  ["Igneous silica content", "Acidic > 65 % SiO₂;  intermediate 55–65 %;  basic 45–55 %;  ultrabasic < 45 %"],
  ["Porosity", "n = V_v / V × 100;  density = mass / volume"],
  ["Specific gravity", "SG = (weight in air) / (weight in air − weight in water)"]]],
 ["Structural geology", [
  ["Strike and dip", "Strike: horizontal line on a bed;  dip: maximum angle of the bed below horizontal, at 90° to strike"],
  ["Apparent dip", "tan (apparent dip) = tan (true dip) × sin β  (β = angle between the section line and the strike)"],
  ["Bed thickness (level ground)", "t = w sin δ  (w width of outcrop measured at right angles to strike, δ dip)"],
  ["Vertical thickness", "t_vertical = t / cos δ"],
  ["Types of fold and fault", "Anticline, syncline, monocline;  normal, reverse, strike-slip fault"],
  ["Unconformity", "A surface of erosion or non-deposition between two rock groups of different ages"]]],
 ["Rock mass quality", [
  ["Rock quality designation", "RQD = Σ (core pieces longer than 10 cm) / total core run length × 100"],
  ["RQD classes", "90–100 excellent;  75–90 good;  50–75 fair;  25–50 poor;  < 25 very poor"],
  ["Q-system", "Q = (RQD / J_n) × (J_r / J_a) × (J_w / SRF)"],
  ["RMR", "Rock mass rating = sum of ratings for strength, RQD, joint spacing, joint condition and groundwater"],
  ["Core recovery", "Recovery = length of core recovered / length drilled × 100"]]],
 ["Geological time and dating", [
  ["Radioactive decay", "N = N₀ e^(−λ t);  half-life T½ = 0.693 / λ"],
  ["Age of a rock", "t = (1/λ) ln (N₀ / N)  (N₀ parent atoms at start, N remaining)"],
  ["Eras", "Precambrian, Palaeozoic, Mesozoic, Cenozoic;  Earth about 4.6 billion years old"],
  ["Law of superposition", "In undisturbed layers the oldest bed is at the bottom"]]],
 ["Earthquakes", [
  ["Richter local magnitude", "M_L = log₁₀ A − log₁₀ A₀  (A = maximum trace amplitude)"],
  ["Energy released", "log₁₀ E = 1.5 M + 4.8  (E in joules);  one magnitude step = 32 times more energy"],
  ["Moment magnitude", "M_w = (2/3) log₁₀ M₀ − 10.7  (M₀ in dyne·cm)"],
  ["Seismic waves", "P (compression, fastest), S (shear), then surface waves (Love, Rayleigh)"],
  ["Epicentral distance", "Distance = (t_S − t_P) × (V_P V_S) / (V_P − V_S)"],
  ["Intensity", "Modified Mercalli scale I to XII (effects on people and structures)"]]],
 ["Geomorphology and rivers", [
  ["Drainage density", "D_d = Σ L / A  (total stream length / basin area)"],
  ["Bifurcation ratio", "R_b = N_u / N_next  (number of streams of order u over order u + 1 (N_next))"],
  ["Relief ratio", "R_h = basin relief / basin length"],
  ["Sinuosity", "Channel length / straight valley length"],
  ["River landforms", "Meander, oxbow lake, levee, floodplain, delta, braided channel, terrace"],
  ["Weathering and erosion", "Physical, chemical and biological weathering;  erosion by water, wind and ice"]]]
],
"abbr": [
 ["RQD", "rock quality designation"], ["RMR", "rock mass rating"], ["Q", "tunnelling quality index"], ["SRF", "stress reduction factor"], ["J_n, J_r, J_a, J_w", "joint set, roughness, alteration, water factors"],
 ["SG", "specific gravity"], ["ML / Mw", "Richter local / moment magnitude"], ["MMI", "Modified Mercalli Intensity"], ["GSB", "Geological Survey of Bangladesh"], ["GPS / GIS", "global positioning / geographic information system"],
 ["P / S waves", "primary / secondary seismic waves"], ["T½", "half-life"], ["UCS", "unconfined compressive strength"], ["DEM", "digital elevation model"], ["BP", "before present"], ["Ma", "million years ago"]
],
"units": [
 ["Dip, strike", "δ", "degree (°)", "—", "plane angle measured from horizontal or north"],
 ["Thickness, width", "t, w", "m", "m", "length"],
 ["Compressive strength", "UCS", "MPa", "kg/(m·s²)", "force ÷ area"],
 ["Density", "ρ", "kg/m³, g/cm³", "kg/m³", "mass ÷ volume"],
 ["Energy of earthquake", "E", "joule (J)", "kg·m²/s²", "J = N·m"],
 ["Magnitude", "M", "no unit", "—", "logarithmic scale"],
 ["Half-life", "T½", "years, million years", "s", "time for half of the parent atoms to decay"],
 ["Decay constant", "λ", "per year", "1/s", "λ = 0.693 / T½"],
 ["Drainage density", "D_d", "km/km²", "1/m", "length ÷ area"],
 ["Seismic wave velocity", "V", "km/s, m/s", "m/s", "distance ÷ time"]
],
"conv": [["1 Ma", "10⁶ years"], ["1 Ga", "10⁹ years"], ["1 km/s", "1000 m/s"], ["1 dyne·cm", "10⁻⁷ J"], ["1 MPa", "10⁶ Pa"]]
}
