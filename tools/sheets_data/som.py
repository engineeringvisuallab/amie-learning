DATA = {
"title": "Strength of Materials",
"intro": "Stress and strain, torsion, beams, deflection, columns, principal stresses, springs, riveted joints, boiler shells and welds. Units use N, mm and MPa together.",
"formulas": [
 ["Simple stress and strain", [
  ["Normal stress and strain", "σ = P/A;  ε = δ/L"],
  ["Hooke's law", "σ = E ε;  elongation δ = P L / (A E)"],
  ["Poisson's ratio", "ν = − lateral strain / axial strain"],
  ["Elastic constants", "G = E / (2(1 + ν));  K = E / (3(1 − 2ν));  E = 9KG/(3K + G)"],
  ["Shear stress and strain", "τ = V/A;  τ = G γ"],
  ["Stepped or composite bar", "Total δ = Σ Pᵢ Lᵢ / (Aᵢ Eᵢ);  parallel bars share equal strain, so P₁/(A₁E₁) = P₂/(A₂E₂)"],
  ["Temperature effect", "Free expansion δ = α L ΔT;  if prevented, σ = E α ΔT"],
  ["Hanging bar weight", "δ = W L / (2 A E)  (self-weight);  stress at top = ρ g L"]]],
 ["Strain energy", [
  ["Strain energy", "U = P² L / (2 A E) = σ² V / (2E) = ½ P δ"],
  ["Modulus of resilience", "u = σ² / (2E)  (energy per unit volume)"],
  ["Sudden and impact load", "Sudden load: σ = 2P/A;  falling weight: σ = (P/A)[1 + √(1 + 2hAE/(PL))]"]]],
 ["Torsion", [
  ["Torsion equation", "T/J = τ/r = G θ / L"],
  ["Polar moment of inertia", "Solid shaft J = π d⁴/32;  hollow J = π (D⁴ − d⁴)/32"],
  ["Power transmitted", "P = 2π N T / 60  (N in rpm, T in N·m, P in W)"],
  ["Shafts in series, parallel", "Series: same T, θ adds;  parallel: same θ, T shared"]]],
 ["Bending", [
  ["Flexure formula", "M/I = σ/y = E/R"],
  ["Bending stress", "σ = M y / I;  σ_max = M / Z,  Z = I / y_max"],
  ["Moment of inertia", "Rectangle I = b d³/12;  circle I = π d⁴/64;  hollow circle π (D⁴ − d⁴)/64;  parallel axis I = I_G + A h²"],
  ["Shear stress in beams", "τ = V A ȳ / (I b);  rectangle τ_max = 1.5 τ_avg;  circle τ_max = (4/3) τ_avg"],
  ["Load, shear, moment relations", "dV/dx = −w;  dM/dx = V;  M is maximum where V = 0"],
  ["Support reactions", "ΣFy = 0;  ΣM = 0"],
  ["Glued or bolted joint shear flow", "q = V A ȳ / I  (force per unit length on the joint)"]]],
 ["Deflection of beams", [
  ["Elastic curve", "E I d²y/dx² = M"],
  ["Cantilever, end load P", "δ_max = P L³ / (3 E I);  slope θ = P L² / (2 E I)"],
  ["Cantilever, UDL w", "δ_max = w L⁴ / (8 E I);  θ = w L³ / (6 E I)"],
  ["Simply supported, central load", "δ_max = P L³ / (48 E I);  θ = P L² / (16 E I)"],
  ["Simply supported, UDL", "δ_max = 5 w L⁴ / (384 E I);  θ = w L³ / (24 E I)"]]],
 ["Columns", [
  ["Euler's buckling load", "P_cr = π² E I / L_e²"],
  ["Effective length", "Both ends hinged L_e = L;  fixed–free 2L;  fixed–fixed 0.5L;  fixed–hinged 0.7L"],
  ["Slenderness ratio", "λ = L_e / r;  r = √(I/A)"],
  ["Rankine's formula", "P = σ_c A / (1 + a (L_e/r)²)"]]],
 ["Principal stresses", [
  ["Stress on an inclined plane", "σ_θ = (σx+σy)/2 + (σx−σy)/2 cos 2θ + τxy sin 2θ;  τ_θ = −(σx−σy)/2 sin 2θ + τxy cos 2θ"],
  ["Principal stresses", "σ₁,₂ = (σx+σy)/2 ± √[((σx−σy)/2)² + τxy²]"],
  ["Principal plane", "tan 2θ_p = 2 τxy / (σx − σy)"],
  ["Maximum shear", "τ_max = (σ₁ − σ₂)/2 = √[((σx−σy)/2)² + τxy²]"],
  ["Mohr's circle", "Centre ((σx+σy)/2, 0);  radius = τ_max"]]],
 ["Springs, rivets, shells and welds", [
  ["Close-coiled helical spring", "δ = 64 W R³ n / (G d⁴);  τ = 16 W R / (π d³);  stiffness k = W/δ"],
  ["Riveted joint strengths", "Tearing P_t = (p − d) t σ_t;  shearing P_s = n (π/4) d² τ;  crushing P_c = n d t σ_c"],
  ["Efficiency of joint", "η = least of P_t, P_s, P_c / (p t σ_t) (strength of the solid plate)"],
  ["Thin cylinder, boiler shell", "Hoop σ_c = p d / (2 t);  longitudinal σ_l = p d / (4 t)"],
  ["Thin sphere", "σ = p d / (4 t)"],
  ["Fillet weld", "Throat = 0.707 s;  strength P = 0.707 s L τ_allow"]]]
],
"abbr": [
 ["SFD", "shear force diagram"], ["BMD", "bending moment diagram"], ["AFD", "axial force diagram"], ["FBD", "free body diagram"],
 ["UDL", "uniformly distributed load"], ["UVL", "uniformly varying load"], ["NA", "neutral axis"], ["SF, BM", "shear force, bending moment"],
 ["E, G, K", "Young's, shear and bulk modulus"], ["ν (μ)", "Poisson's ratio"], ["FoS", "factor of safety = ultimate stress ÷ working stress"],
 ["I, J", "second moment of area, polar moment of inertia"], ["Z", "section modulus"], ["EI", "flexural rigidity"], ["GJ", "torsional rigidity"],
 ["r", "radius of gyration √(I/A)"], ["L_e", "effective length"]
],
"units": [
 ["Force", "P", "newton (N)", "kg·m/s²", "P = m a"],
 ["Stress", "σ, τ", "pascal (Pa), MPa", "kg/(m·s²)", "Pa = N/m²;  1 MPa = 1 N/mm² = 10⁶ Pa"],
 ["Strain", "ε", "no unit", "—", "δ/L, both are lengths so the unit cancels"],
 ["Modulus", "E, G, K", "GPa", "kg/(m·s²)", "E = σ/ε = Pa ÷ 1;  steel E ≈ 200 GPa = 2 × 10⁵ N/mm²"],
 ["Bending moment / torque", "M, T", "N·m, N·mm, kN·m", "kg·m²/s²", "M = force × distance"],
 ["Second moment of area", "I, J", "mm⁴, m⁴", "m⁴", "I = ∫y² dA = m² × m²"],
 ["Section modulus", "Z", "mm³, m³", "m³", "Z = I/y = m⁴ ÷ m"],
 ["Strain energy", "U", "joule (J), N·mm", "kg·m²/s²", "U = ½ P δ = N × m"],
 ["Resilience per volume", "u", "J/m³ = Pa", "kg/(m·s²)", "u = σ²/2E = Pa²/Pa = Pa"],
 ["Power", "P", "watt (W)", "kg·m²/s³", "P = 2πNT/60: (2πN/60) is rad/s, times N·m gives J/s = W"],
 ["Angle of twist", "θ", "radian (rad)", "1", "θ = T L/(G J) = (N·m·m)/(Pa·m⁴) = dimensionless"],
 ["Spring stiffness", "k", "N/m", "kg/s²", "k = W/δ = N ÷ m"],
 ["Load per length", "w", "N/m, kN/m", "kg/s²", "w = force ÷ length"],
 ["Pressure in shells", "p", "N/mm² = MPa", "kg/(m·s²)", "same as stress"],
 ["Slope of beam", "θ", "radian", "1", "dy/dx = m/m"],
 ["Temperature coefficient", "α", "per °C (/K)", "1/K", "α = δ / (L ΔT) = (m/m) / K"]
],
"conv": [
 ["1 MPa", "1 N/mm² = 145 psi"], ["1 GPa", "1000 MPa = 10⁹ Pa"], ["1 kN·m", "10⁶ N·mm"], ["1 kgf", "9.81 N"], ["1 ksi", "6.895 MPa"],
 ["1 kip", "4.448 kN"], ["1 in", "25.4 mm"], ["1 rpm", "2π/60 rad/s = 0.1047 rad/s"]
]
}
