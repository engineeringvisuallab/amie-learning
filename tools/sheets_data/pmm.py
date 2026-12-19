DATA = {
"title": "Properties & Mechanics of Materials",
"intro": "Material properties from the tension test, stress and strain, elastic constants, torsion, bending, thermal effects, hardness, fatigue and impact.",
"formulas": [
 ["Tension test", [
  ["Engineering stress and strain", "σ = P/A₀;  ε = ΔL/L₀"],
  ["True stress and strain", "σ_true = σ (1 + ε);  ε_true = ln(1 + ε)  (up to the start of necking)"],
  ["Ductility", "% elongation = (L_f − L₀)/L₀ × 100;  % reduction in area = (A₀ − A_f)/A₀ × 100"],
  ["Hooke's law", "σ = E ε;  δ = P L / (A E)"],
  ["Toughness and resilience", "Modulus of resilience u = σ_y²/(2E);  toughness = area under the whole stress–strain curve"],
  ["Factor of safety", "FoS = yield (or ultimate) stress / working stress"],
  ["0.2 % proof stress", "Draw a line of slope E from ε = 0.002; where it cuts the curve is the proof stress"]]],
 ["Elastic constants", [
  ["Poisson's ratio", "ν = − ε_lateral / ε_axial"],
  ["Relations", "E = 2G(1 + ν) = 3K(1 − 2ν);  E = 9KG/(3K + G)"],
  ["Volumetric strain", "ΔV/V = ε_x + ε_y + ε_z = (σ/E)(1 − 2ν) for uniaxial stress"]]],
 ["Axial, thermal and composite", [
  ["Thermal strain and stress", "ε = α ΔT;  restrained σ = E α ΔT"],
  ["Bars in parallel", "Equal strain; P = P₁ + P₂;  σ₁/E₁ = σ₂/E₂"],
  ["Bars in series", "Equal force; δ = Σ P L/(A E)"]]],
 ["Torsion and bending", [
  ["Torsion", "T/J = τ/r = Gθ/L;  solid J = π d⁴/32;  hollow J = π(D⁴ − d⁴)/32"],
  ["Power", "P = 2π N T / 60"],
  ["Bending", "M/I = σ/y = E/R;  σ_max = M/Z"],
  ["Beam shear stress", "τ = V A ȳ /(I b)"],
  ["Thin cylinder", "σ_hoop = p d/(2t);  σ_long = p d/(4t)"]]],
 ["Combined stress", [
  ["Principal stresses", "σ₁,₂ = (σx+σy)/2 ± √[((σx−σy)/2)² + τxy²]"],
  ["Maximum shear", "τ_max = (σ₁ − σ₂)/2"],
  ["Failure theories", "Max principal stress: σ₁ ≤ σ_y;  Tresca: τ_max ≤ σ_y/2;  von Mises: σ_vm = √(σ₁² − σ₁σ₂ + σ₂²) ≤ σ_y"]]],
 ["Hardness, fatigue, impact, creep", [
  ["Brinell hardness", "HB = 2P / [π D (D − √(D² − d²))]  (P in kgf, D ball diameter, d indentation diameter, in mm)"],
  ["Stress concentration", "K_t = σ_max / σ_nominal"],
  ["Fatigue", "Endurance limit = stress below which life is infinite (steel about 0.5 × UTS);  S–N curve; Miner's rule Σ nᵢ/Nᵢ = 1"],
  ["Impact test", "Energy absorbed = m g (h₁ − h₂) (Charpy or Izod, in joules)"],
  ["Creep", "Strain grows with time at constant stress; stages: primary, secondary (steady), tertiary"]]],
 ["Columns", [
  ["Euler load", "P_cr = π² E I / L_e²;  slenderness λ = L_e/r"]]]
],
"abbr": [
 ["UTS", "ultimate tensile strength"], ["YS", "yield strength"], ["E, G, K", "Young's, shear and bulk modulus"], ["ν", "Poisson's ratio"],
 ["FoS", "factor of safety"], ["HB, HV, HRC", "Brinell, Vickers, Rockwell C hardness"], ["BHN", "Brinell hardness number"], ["S–N", "stress versus number of cycles"],
 ["DBTT", "ductile–brittle transition temperature"], ["Kt", "stress concentration factor"], ["NA", "neutral axis"], ["SFD / BMD", "shear force / bending moment diagram"],
 ["α", "coefficient of thermal expansion"]
],
"units": [
 ["Stress", "σ, τ", "pascal (Pa), MPa", "kg/(m·s²)", "Pa = N/m²;  1 MPa = 1 N/mm²"],
 ["Strain", "ε", "no unit (or %)", "—", "ΔL/L, length ÷ length"],
 ["Young's modulus", "E", "GPa", "kg/(m·s²)", "E = σ/ε, so unit is the same as stress"],
 ["Toughness (energy per volume)", "u", "J/m³", "kg/(m·s²)", "J/m³ = N·m/m³ = N/m² = Pa"],
 ["Impact energy", "—", "joule (J)", "kg·m²/s²", "J = N·m"],
 ["Torque / moment", "T, M", "N·m", "kg·m²/s²", "force × distance"],
 ["Polar / area MOI", "J, I", "mm⁴, m⁴", "m⁴", "length⁴"],
 ["Section modulus", "Z", "mm³, m³", "m³", "Z = I/y"],
 ["Thermal expansion coefficient", "α", "per °C", "1/K", "(ΔL/L)/ΔT"],
 ["Hardness (Brinell)", "HB", "kgf/mm²", "—", "load ÷ spherical indentation area; usually quoted without unit"],
 ["Fracture toughness", "K_IC", "MPa√m", "kg/(s²·√m)", "stress × √length = (kg/(m·s²)) × m^½"]
],
"conv": [["1 MPa", "1 N/mm² = 145 psi"], ["1 GPa", "10³ MPa"], ["1 kgf", "9.81 N"], ["1 ksi", "6.895 MPa"], ["1 ft·lbf", "1.356 J"]]
}
