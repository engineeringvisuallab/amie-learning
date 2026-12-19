DATA = {
"title": "Geotechnical and Foundation Engineering",
"intro": "Soil phase relations, classification, effective stress, permeability and seepage, consolidation, shear strength, earth pressure, bearing capacity, piles and slope stability.",
"formulas": [
 ["Phase relations", [
  ["Void ratio, porosity", "e = V_v/V_s;  n = V_v/V = e/(1 + e)"],
  ["Water content", "w = W_w/W_s × 100;  degree of saturation S = V_w/V_v"],
  ["Basic relation", "S e = w G_s"],
  ["Unit weights", "γ = (G_s + S e) γ_w/(1 + e);  γ_d = G_s γ_w/(1 + e) = γ/(1 + w);  γ_sat = (G_s + e) γ_w/(1 + e);  γ′ = γ_sat − γ_w"],
  ["Relative density", "D_r = (e_max − e)/(e_max − e_min)"],
  ["Zero air voids", "γ_d = G_s γ_w/(1 + w G_s)"]]],
 ["Index properties and classification", [
  ["Plasticity index", "PI = LL − PL"],
  ["Liquidity index", "LI = (w − PL)/PI"],
  ["Uniformity and curvature", "C_u = D₆₀/D₁₀;  C_c = D₃₀²/(D₁₀ D₆₀)"],
  ["Compaction", "Maximum dry density at optimum moisture content (OMC) from the Proctor test"]]],
 ["Stresses in soil", [
  ["Total vertical stress", "σ = Σ γ z"],
  ["Pore water pressure", "u = γ_w h_w"],
  ["Effective stress", "σ′ = σ − u"],
  ["Point load (Boussinesq)", "Δσ = (3Q/(2π z²)) [1/(1 + (r/z)²)]^(5/2)"],
  ["2:1 dispersion method", "Δσ = Q / [(B + z)(L + z)]"]]],
 ["Permeability and seepage", [
  ["Darcy's law", "v = k i;  q = k i A;  i = Δh/L"],
  ["Constant head test", "k = Q L / (A h t)"],
  ["Falling head test", "k = 2.303 (a L/(A t)) log₁₀(h₁/h₂)"],
  ["Flow net", "q = k H (N_f/N_d)"],
  ["Critical hydraulic gradient", "i_c = (G_s − 1)/(1 + e) = γ′/γ_w"]]],
 ["Consolidation", [
  ["Settlement (normally consolidated)", "S_c = [C_c H/(1 + e₀)] log₁₀[(σ′₀ + Δσ)/σ′₀]"],
  ["Compression index", "C_c = 0.009 (LL − 10)"],
  ["Time factor", "T_v = c_v t / H_dr²;  T_v = (π/4) U² for U < 60 %"],
  ["Drainage path", "H_dr = H/2 (double drainage);  H (single drainage)"]]],
 ["Shear strength", [
  ["Mohr–Coulomb", "τ_f = c + σ′ tan φ"],
  ["Triaxial relation", "σ₁ = σ₃ tan²(45° + φ/2) + 2c tan(45° + φ/2)"],
  ["Failure plane", "θ = 45° + φ/2 from the major principal plane"],
  ["Unconfined compression", "q_u = 2c (for φ = 0)"]]],
 ["Earth pressure and retaining walls", [
  ["Rankine coefficients", "K_a = (1 − sin φ)/(1 + sin φ) = tan²(45° − φ/2);  K_p = 1/K_a;  K₀ = 1 − sin φ"],
  ["Active force", "P_a = ½ K_a γ H² (dry cohesionless);  acts at H/3 from base"],
  ["With cohesion", "σ_a = K_a γ z − 2c √K_a;  depth of tension crack z₀ = 2c/(γ √K_a)"],
  ["Wall stability", "FS overturning = ΣM_resisting/ΣM_overturning ≥ 2;  FS sliding = μ ΣV / ΣH ≥ 1.5"]]],
 ["Foundations and slopes", [
  ["Terzaghi, strip footing", "q_u = c N_c + γ D_f N_q + 0.5 γ B N_γ"],
  ["Terzaghi, square footing", "q_u = 1.3 c N_c + γ D_f N_q + 0.4 γ B N_γ"],
  ["Terzaghi, circular footing", "q_u = 1.3 c N_c + γ D_f N_q + 0.3 γ B N_γ"],
  ["Allowable bearing", "q_all = q_u / FS (FS = 3);  q_net = q_u − γ D_f"],
  ["Pile capacity", "Q_u = Q_p + Q_s;  Q_s = α c A_s (clay);  Q_p = A_p q′ N_q (sand)"],
  ["Infinite slope (dry sand)", "FS = tan φ / tan β"]]]
],
"abbr": [
 ["LL, PL, SL", "liquid limit, plastic limit, shrinkage limit"], ["PI, LI", "plasticity index, liquidity index"], ["OMC", "optimum moisture content"], ["MDD", "maximum dry density"],
 ["Gs", "specific gravity of soil solids"], ["USCS", "Unified Soil Classification System"], ["SPT, CPT", "standard / cone penetration test"], ["N", "SPT blow count"],
 ["UU, CU, CD", "unconsolidated-undrained, consolidated-undrained, consolidated-drained triaxial tests"], ["OCR", "over-consolidation ratio"], ["WT / GWT", "water table / ground water table"],
 ["FS", "factor of safety"], ["Nc, Nq, Nγ", "bearing capacity factors"], ["cv", "coefficient of consolidation"], ["BH", "bore hole"]
],
"units": [
 ["Unit weight", "γ", "kN/m³", "kg/(m²·s²)", "γ = ρ g;  water 9.81 kN/m³"],
 ["Density", "ρ", "kg/m³, g/cm³", "kg/m³", "1 g/cm³ = 1000 kg/m³"],
 ["Stress, pressure", "σ, u, q", "kPa = kN/m²", "kg/(m·s²)", "kPa = 10³ Pa = kN/m²"],
 ["Cohesion", "c", "kPa", "kg/(m·s²)", "same as stress"],
 ["Permeability", "k", "m/s, cm/s", "m/s", "k = v/i, i has no unit"],
 ["Coefficient of consolidation", "c_v", "m²/year, cm²/s", "m²/s", "c_v = k/(m_v γ_w) = (m/s) ÷ ((m²/kN)(kN/m³))"],
 ["Compressibility", "m_v", "m²/kN", "m·s²/kg", "strain per unit stress"],
 ["Void ratio, water content", "e, w", "ratio, %", "—", "volume ÷ volume, mass ÷ mass"],
 ["Force on wall", "P_a", "kN/m", "kg/s²", "force per metre length of wall"],
 ["Angle of friction", "φ", "degree", "—", "plane angle"]
],
"conv": [["1 kPa", "1 kN/m²"], ["1 t/m³", "1000 kg/m³ = 9.81 kN/m³"], ["1 kg/cm²", "98.1 kPa"], ["1 cm/s", "10⁻² m/s"], ["1 tsf", "95.76 kPa"], ["1 psf", "0.0479 kPa"]]
}
