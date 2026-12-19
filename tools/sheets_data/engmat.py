DATA = {
"title": "Engineering Materials",
"intro": "Cement, aggregates, concrete mix, timber, bricks, plastics, paints and corrosion. SI and common field units (bag, ft, in, psi) are both shown.",
"formulas": [
 ["Cement chemistry (cement notation)", [
  ["Cement notation", "C = CaO, S = SiO₂, A = Al₂O₃, F = Fe₂O₃, S̄ = SO₃, H = H₂O"],
  ["Main compounds", "C₃S (tricalcium silicate), C₂S (dicalcium silicate), C₃A (tricalcium aluminate), C₄AF (tetracalcium aluminoferrite)"],
  ["Bogue's equations (oxide % by mass)", "C₃S = 4.07C − 7.60S − 6.72A − 1.43F − 2.85S̄;  C₂S = 2.87S − 0.754 C₃S;  C₃A = 2.65A − 1.69F;  C₄AF = 3.04F"],
  ["Cement bag", "1 bag = 50 kg ≈ 0.035 m³ (density of cement about 1440 kg/m³)"]]],
 ["Aggregates", [
  ["Fineness modulus", "FM = Σ (cumulative % retained on standard sieves) / 100"],
  ["Uniformity coefficient", "Cu = D₆₀ / D₁₀"],
  ["Curvature coefficient", "Cc = D₃₀² / (D₁₀ × D₆₀);  well graded if Cu > 4 (gravel) or Cu > 6 (sand), and 1 < Cc < 3"],
  ["Blending two aggregates", "Fine fraction x = (FM_coarse − FM_required) / (FM_coarse − FM_fine)"],
  ["Bulking of sand", "Bulking % = (V_moist − V_dry)/V_dry × 100"],
  ["Water absorption", "(W_saturated − W_dry) / W_dry × 100"],
  ["Specific gravity", "SG = mass of solid / mass of equal volume of water"],
  ["Void ratio and porosity", "e = V_v / V_s;  n = V_v / V"],
  ["Moisture content", "MC = (W − W_oven-dry) / W_oven-dry × 100"]]],
 ["Concrete properties", [
  ["Water–cement ratio", "w/c = mass of water / mass of cement"],
  ["Abrams' law", "f_c = A / B^(w/c)  (strength falls as w/c rises)"],
  ["Compressive strength", "f_c = P / A  (cube or cylinder at 28 days)"],
  ["Split tensile strength", "f_t = 2P / (π L D)"],
  ["Flexural strength (modulus of rupture)", "f_r = P L / (b d²) (centre load);  ACI estimate f_r = 0.62 √f′c (MPa)"],
  ["Modulus of elasticity (ACI)", "E_c = 4700 √f′c (MPa) = 57000 √f′c (psi)"],
  ["Target strength", "f′cr = the larger of (f′c + 1.34 s) and (f′c + 2.33 s − 3.45 MPa) for f′c up to 35 MPa (ACI 318, s = standard deviation)"],
  ["Slump test", "Measures workability; height of subsidence in mm of a concrete cone"]]],
 ["Mix design and quantities", [
  ["Mix ratio by volume", "cement : sand : coarse aggregate, e.g. 1 : 2 : 4 (nominal mix)"],
  ["Dry volume from wet volume", "Dry volume = 1.54 to 1.57 × wet volume (allows for voids)"],
  ["Material quantity", "Cement volume = dry volume × (cement part / sum of parts);  same for sand and aggregate"],
  ["Absolute volume", "Absolute volume = mass / (SG × 1000 kg/m³)"],
  ["ACI 211.1 steps", "Slump → maximum aggregate size → water and air → w/c → cement = water / (w/c) → coarse aggregate from table → fine aggregate by absolute volume"],
  ["Cement bags", "Number of bags = mass of cement / 50 kg"]]],
 ["Timber", [
  ["Moisture content", "MC = (W_green − W_oven-dry) / W_oven-dry × 100"],
  ["Fibre saturation point", "About 25 to 30 % MC; strength rises as timber dries below it"],
  ["Shrinkage", "Highest tangentially, then radially, least along the grain"]]],
 ["Bricks, plastics, corrosion", [
  ["Brick compressive strength", "f = P / A (loaded area, flat faces)"],
  ["Brick water absorption", "(W_wet − W_dry)/W_dry × 100"],
  ["Degree of polymerisation", "DP = molecular mass of polymer / molecular mass of monomer"],
  ["Corrosion cell", "Anode: Fe → Fe²⁺ + 2e⁻;  cathode: O₂ + 2H₂O + 4e⁻ → 4OH⁻;  rust (Fe(OH)₂, Fe₂O₃·nH₂O) is 2 to 6 times the volume of iron"],
  ["Corrosion rate (Faraday)", "mass loss = M I t / (n F)"],
  ["Paint coverage", "Coverage = area / volume of paint, in m²/L"]]]
],
"abbr": [
 ["OPC", "ordinary Portland cement"], ["PPC", "Portland pozzolana cement"], ["PSC", "Portland slag cement"], ["SRC", "sulphate resisting cement"],
 ["RHC", "rapid hardening cement"], ["LHC", "low heat cement"], ["w/c", "water–cement ratio"], ["SSD", "saturated surface dry"],
 ["FM", "fineness modulus"], ["SG", "specific gravity"], ["Cu, Cc", "coefficient of uniformity / curvature"], ["ACI", "American Concrete Institute"],
 ["ASTM", "American Society for Testing and Materials"], ["BS", "British Standard"], ["BDS", "Bangladesh Standard"], ["BNBC", "Bangladesh National Building Code"],
 ["RCC", "reinforced cement concrete"], ["PCC", "plain cement concrete"], ["FRP", "fibre-reinforced polymer"], ["PVC", "polyvinyl chloride"],
 ["PE, PP, PS", "polyethylene, polypropylene, polystyrene"], ["PMMA", "polymethyl methacrylate (acrylic)"], ["UF, PF", "urea / phenol formaldehyde"],
 ["MC", "moisture content"], ["FSP", "fibre saturation point"], ["f′c", "specified compressive strength of concrete"], ["MPa", "megapascal = N/mm²"]
],
"units": [
 ["Density", "ρ", "kg/m³", "kg/m³", "mass ÷ volume;  1 g/cm³ = 1000 kg/m³"],
 ["Compressive strength", "f_c", "MPa = N/mm²", "kg/(m·s²)", "MPa = 10⁶ Pa = N/mm²;  load in N ÷ area in mm²"],
 ["Strength in US units", "f′c", "psi, ksi", "lb/in²", "1 psi = 6.895 kPa;  1 ksi = 6.895 MPa"],
 ["Elastic modulus", "E_c", "GPa", "kg/(m·s²)", "E = stress ÷ strain, strain has no unit"],
 ["Mass of cement", "—", "kg, bag", "kg", "1 bag = 50 kg"],
 ["Volume", "V", "m³, L", "m³", "1 m³ = 1000 L;  1 ft³ = 0.02832 m³;  1 yd³ = 0.7646 m³"],
 ["Length", "—", "mm, m, ft, in", "m", "1 in = 25.4 mm;  1 ft = 0.3048 m"],
 ["Sieve size", "—", "mm, µm", "m", "4.75 mm is the sand/gravel limit;  150 µm = 0.15 mm"],
 ["Moisture content", "MC", "%", "—", "ratio of masses × 100, no unit"],
 ["Force (test load)", "P", "kN", "kg·m/s²", "1 kN = 1000 N;  1 tonne-force ≈ 9.81 kN"],
 ["Water per volume", "—", "L/m³ or kg/m³", "kg/m³", "water content of mix, 1 L water = 1 kg"],
 ["Thermal expansion", "α", "per °C", "1/K", "concrete about 10 × 10⁻⁶ per °C"],
 ["Coverage of paint", "—", "m²/L", "1/m", "area ÷ volume = m²/L = m²/(10⁻³ m³) = 1000 per metre"]
],
"conv": [
 ["1 MPa", "1 N/mm² = 145 psi"], ["1 ksi", "6.895 MPa"], ["1 lb", "0.4536 kg"], ["1 kip", "4.448 kN"], ["1 ft", "0.3048 m"], ["1 in", "25.4 mm"],
 ["1 yd³", "0.7646 m³ = 27 ft³"], ["1 lb/ft³", "16.02 kg/m³"], ["1 pcf concrete", "about 150 lb/ft³ = 2400 kg/m³"]
]
}
