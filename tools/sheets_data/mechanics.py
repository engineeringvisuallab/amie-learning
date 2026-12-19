DATA = {
"title": "Engineering Mechanics",
"intro": "Statics, friction, centroids and moments of inertia, trusses, kinematics and dynamics of particles and rigid bodies.",
"formulas": [
 ["Statics: forces and moments", [
  ["Equilibrium (plane)", "ΣFx = 0, ΣFy = 0, ΣM = 0"],
  ["Resultant of forces", "R = √[(ΣFx)² + (ΣFy)²];  tan θ = ΣFy / ΣFx"],
  ["Moment and couple", "M = F × d (perpendicular distance);  couple = F × d between two equal opposite parallel forces"],
  ["Varignon's theorem", "Moment of the resultant about a point = sum of moments of the components"],
  ["Lami's theorem (3 concurrent forces)", "F₁/sin α = F₂/sin β = F₃/sin γ  (α, β, γ opposite to F₁, F₂, F₃)"],
  ["Equivalent of UDL", "Point load W = w L acting at the centre of the loaded length"]]],
 ["Friction", [
  ["Limiting friction", "F = μ N;  tan φ = μ  (φ = angle of friction = angle of repose)"],
  ["Block on incline", "Slides when tan α > μ;  pull up the plane P = W (sin α + μ cos α)"],
  ["Belt friction", "T₁/T₂ = e^(μθ)  (θ in radians, T₁ tight side)"],
  ["Ladder", "Use ΣFx = 0, ΣFy = 0, ΣM = 0 with F = μN at wall and floor"]]],
 ["Centroid and moment of inertia", [
  ["Centroid of composite area", "x̄ = Σ A x / Σ A;  ȳ = Σ A y / Σ A"],
  ["Standard centroids", "Triangle: h/3 from base;  semicircle: 4r/(3π) from the diameter;  quarter circle: 4r/(3π) from each straight edge"],
  ["MOI about centroidal axis", "Rectangle I = b h³/12;  triangle (base axis) b h³/12, (centroid) b h³/36;  circle I = π d⁴/64"],
  ["Parallel axis theorem", "I = I_G + A d²"],
  ["Perpendicular axis theorem", "I_z = I_x + I_y"],
  ["Radius of gyration", "k = √(I / A) (area);  k = √(I / m) (mass)"],
  ["Mass MOI", "Solid cylinder I = ½ m r²;  thin ring m r²;  rod about centre m L²/12;  sphere (2/5) m r²"]]],
 ["Trusses", [
  ["Perfect truss", "m = 2j − 3  (m members, j joints, simply supported)"],
  ["Method of joints", "At each joint ΣFx = 0, ΣFy = 0 (tension positive)"],
  ["Method of sections", "Cut through at most 3 members and take ΣM about the point where two of them meet"]]],
 ["Kinematics", [
  ["Straight line, constant a", "v = u + a t;  s = u t + ½ a t²;  v² = u² + 2 a s"],
  ["Projectile", "Time of flight T = 2 u sin θ / g;  range R = u² sin 2θ / g;  max height H = u² sin²θ / (2g)"],
  ["Circular motion", "v = ω r;  a_c = v²/r = ω² r;  ω = 2π N / 60"],
  ["Rotation with constant α", "ω = ω₀ + α t;  θ = ω₀ t + ½ α t²"],
  ["Relative velocity", "v_AB = v_A − v_B (vector difference)"]]],
 ["Kinetics", [
  ["Newton's second law", "ΣF = m a;  torque τ = I α"],
  ["D'Alembert's principle", "ΣF − m a = 0 (add the inertia force m a opposite to a)"],
  ["Work, energy, power", "W = F s cos θ;  KE = ½ m v²;  PE = m g h;  P = F v;  rotational KE = ½ I ω²"],
  ["Work-energy theorem", "Net work = change in kinetic energy"],
  ["Impulse and momentum", "F Δt = m (v − u);  conservation: m₁u₁ + m₂u₂ = m₁v₁ + m₂v₂"],
  ["Coefficient of restitution", "e = (v₂ − v₁)/(u₁ − u₂);  e = 1 elastic, e = 0 perfectly plastic"],
  ["Simple pendulum / spring", "T = 2π√(L/g);  T = 2π√(m/k)"]]]
],
"abbr": [
 ["FBD", "free body diagram"], ["CG / COM", "centre of gravity / centre of mass"], ["MOI", "moment of inertia"], ["UDL", "uniformly distributed load"],
 ["UVL", "uniformly varying load"], ["KE / PE", "kinetic / potential energy"], ["rpm", "revolutions per minute"], ["μ", "coefficient of friction"],
 ["φ", "angle of friction"], ["e", "coefficient of restitution"], ["ω, α", "angular velocity, angular acceleration"], ["T, C", "tension, compression"], ["SI", "International System of Units"]
],
"units": [
 ["Force", "F", "newton (N)", "kg·m/s²", "F = m a = kg × m/s²"],
 ["Moment / torque", "M, τ", "N·m", "kg·m²/s²", "M = F × d = N × m"],
 ["Work / energy", "W, E", "joule (J)", "kg·m²/s²", "J = N × m = (kg·m/s²) × m"],
 ["Power", "P", "watt (W)", "kg·m²/s³", "W = J/s;  1 hp = 745.7 W"],
 ["Momentum", "p", "kg·m/s", "kg·m/s", "p = m v"],
 ["Impulse", "F Δt", "N·s", "kg·m/s", "N × s = (kg·m/s²) × s, same as momentum"],
 ["Area moment of inertia", "I", "m⁴, mm⁴", "m⁴", "I = ∫y² dA = m² × m²"],
 ["Mass moment of inertia", "I", "kg·m²", "kg·m²", "I = ∫r² dm = m² × kg"],
 ["Angular velocity", "ω", "rad/s", "1/s", "ω = 2πN/60;  rad has no dimension"],
 ["Angular acceleration", "α", "rad/s²", "1/s²", "α = dω/dt"],
 ["Pressure / stress", "p", "pascal (Pa)", "kg/(m·s²)", "Pa = N/m²"],
 ["Coefficient of friction", "μ", "no unit", "—", "μ = F/N, both are forces"]
],
"conv": [["1 kgf", "9.81 N"], ["1 hp", "745.7 W"], ["1 rpm", "0.1047 rad/s"], ["1 kN", "1000 N"], ["g", "9.81 m/s²"]]
}
