DATA = {
"title": "Machine Design",
"intro": "Stress and failure theories, shafts, keys, bolts, springs, gears, bearings, belts, fatigue and flywheels.",
"formulas": [
 ["Stress and failure theories", [
  ["Factor of safety", "FoS = yield (or ultimate) stress / working stress"],
  ["Direct and shear stress", "σ = P / A;  τ = V / A"],
  ["Principal stresses", "σ₁,₂ = (σx + σy)/2 ± √[((σx − σy)/2)² + τxy²]"],
  ["Maximum shear (Tresca)", "τ_max = (σ₁ − σ₂)/2 ≤ σ_y / (2 FoS)"],
  ["Distortion energy (von Mises)", "σ_vm = √(σ₁² − σ₁σ₂ + σ₂²) ≤ σ_y / FoS"],
  ["Stress concentration", "σ_max = K_t σ_nominal"]]],
 ["Shafts and keys", [
  ["Torsion", "τ = 16 T / (π d³);  T = 9550 P / N  (N·m, P in kW, N in rpm)"],
  ["Bending", "σ = 32 M / (π d³)"],
  ["Equivalent torque", "T_e = √(M² + T²) = (π/16) τ d³"],
  ["Equivalent bending moment", "M_e = ½ [M + √(M² + T²)] = (π/32) σ d³"],
  ["Hollow shaft", "T = (π/16) τ (D⁴ − d⁴) / D"],
  ["Key shear and crushing", "τ = 2T / (d l w);  σ_c = 4T / (d l t)"]]],
 ["Fasteners and joints", [
  ["Bolt tensile stress", "σ_t = P / A_t;  A_t = (π/4) d_c² (core area)"],
  ["Preloaded bolt", "Initial tension P_i; total load = P_i + share of external load"],
  ["Riveted joint", "Tearing P_t = (p − d) t σ_t;  shearing P_s = n (π/4) d² τ;  crushing P_c = n d t σ_c;  η = least / (p t σ_t)"],
  ["Fillet weld", "P = 0.707 s L τ_allow"]]],
 ["Springs", [
  ["Spring index", "C = D / d"],
  ["Wahl factor", "K_w = (4C − 1)/(4C − 4) + 0.615 / C"],
  ["Shear stress", "τ = K_w 8 F D / (π d³)"],
  ["Deflection", "δ = 8 F D³ n / (G d⁴);  stiffness k = G d⁴ / (8 D³ n)"],
  ["Series and parallel", "Series 1/k = 1/k₁ + 1/k₂;  parallel k = k₁ + k₂"]]],
 ["Gears, belts, bearings", [
  ["Lewis equation", "F_t = σ b m y  (y = Lewis form factor, b face width, m module)"],
  ["Pitch line velocity", "v = π D N / 60;  tangential force F_t = P / v"],
  ["Velocity factor", "C_v = 3.05 / (3.05 + v) (cast, v < 12.5 m/s)"],
  ["Belt tension ratio", "T₁ / T₂ = e^(μ θ);  power P = (T₁ − T₂) v"],
  ["Rolling bearing life", "L₁₀ = (C / P)ᵖ million revolutions;  p = 3 (ball), 10/3 (roller)"],
  ["Equivalent load", "P = X V F_r + Y F_a"]]],
 ["Fatigue", [
  ["Endurance limit", "S_e′ = 0.5 S_ut (steel, S_ut < 1400 MPa);  S_e = k_a k_b k_c k_d k_e S_e′"],
  ["Goodman line", "σ_a / S_e + σ_m / S_ut = 1 / FoS"],
  ["Stress amplitude and mean", "σ_a = (σ_max − σ_min)/2;  σ_m = (σ_max + σ_min)/2"],
  ["Soderberg", "σ_a / S_e + σ_m / S_y = 1 / FoS"]]],
 ["Flywheel, clutch, brake", [
  ["Energy fluctuation", "ΔE = I ω² C_s;  C_s = (ω_max − ω_min) / ω_mean"],
  ["Kinetic energy", "E = ½ I ω²;  solid disc I = ½ m R²"],
  ["Plate clutch (uniform wear)", "T = μ W n (R + r) / 2"],
  ["Plate clutch (uniform pressure)", "T = (2/3) μ W n (R³ − r³) / (R² − r²)"]]]
],
"abbr": [
 ["FoS", "factor of safety"], ["S_ut / S_y / S_e", "ultimate, yield, endurance strength"], ["K_t", "stress concentration factor"], ["τ, σ", "shear, normal stress"], ["T, M", "torque, bending moment"], ["PCD", "pitch circle diameter"],
 ["m", "module of gear"], ["C", "spring index or basic dynamic load rating (read context)"], ["L₁₀", "bearing life with 90 % reliability"], ["ASME / AGMA / ISO", "machine design standards bodies"], ["BHN", "Brinell hardness number"],
 ["Cs", "coefficient of fluctuation of speed"], ["rpm", "revolutions per minute"], ["SN", "stress–life diagram"], ["EP", "equivalent load"]
],
"units": [
 ["Stress", "σ, τ", "MPa = N/mm²", "kg/(m·s²)", "MPa = 10⁶ Pa"],
 ["Torque", "T", "N·m, N·mm", "kg·m²/s²", "force × distance"],
 ["Power", "P", "kW, W", "kg·m²/s³", "T = 9550 P/N gives N·m from kW and rpm"],
 ["Module", "m", "mm", "m", "pitch diameter ÷ teeth"],
 ["Spring stiffness", "k", "N/mm, N/m", "kg/s²", "force ÷ deflection"],
 ["Moment of inertia (mass)", "I", "kg·m²", "kg·m²", "∫ r² dm"],
 ["Speed", "N", "rpm", "1/s", "ω = 2πN/60 rad/s"],
 ["Bearing life", "L₁₀", "million revolutions", "—", "or hours = 10⁶ L₁₀ / (60 N)"],
 ["Velocity", "v", "m/s", "m/s", "π D N / 60"],
 ["Fatigue strength", "S_e", "MPa", "kg/(m·s²)", "stress"]
],
"conv": [["1 kW", "1.341 hp"], ["1 hp", "0.7457 kW"], ["1 N·m", "1000 N·mm"], ["1 MPa", "145 psi"], ["1 kgf", "9.81 N"]]
}
