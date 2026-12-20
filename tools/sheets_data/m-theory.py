DATA = {
"title": "Theory of Machines",
"intro": "Mechanisms, velocity analysis, gears and gear trains, cams, belts, balancing, governors, flywheels, gyroscopes and vibration.",
"formulas": [
 ["Mechanisms", [
  ["Degrees of freedom (Kutzbach)", "F = 3 (n − 1) − 2 j − h  (n links, j lower pairs, h higher pairs)"],
  ["Grübler's criterion", "F = 3 (n − 1) − 2 j = 1 for a single-DOF mechanism"],
  ["Grashof's law", "s + l ≤ p + q  (shortest + longest ≤ the other two) for a continuously rotating link"],
  ["Number of instantaneous centres", "N = n (n − 1) / 2"],
  ["Mechanical advantage", "MA = output force / input force = 1 / velocity ratio"]]],
 ["Velocity and acceleration", [
  ["Rotating link", "v = ω r;  a_t = α r;  a_n = ω² r"],
  ["Coriolis acceleration", "a_c = 2 ω v_slide"],
  ["Piston (slider-crank)", "x ≈ r (1 − cos θ) + r² sin²θ / (2 l);  v ≈ r ω [sin θ + sin 2θ / (2n)];  n = l / r"],
  ["Relative velocity", "v_AB = v_A − v_B;  perpendicular to the link AB"]]],
 ["Gears and gear trains", [
  ["Velocity ratio", "N₁ / N₂ = T₂ / T₁ = D₂ / D₁"],
  ["Compound gear train", "Train value = (product of driver teeth) / (product of driven teeth)"],
  ["Contact ratio", "Arc of contact / circular pitch (at least 1.2)"],
  ["Interference limit", "Minimum teeth T_min = 2 / sin²φ  (17 for 20° pressure angle)"],
  ["Epicyclic train", "N_arm and N_gear from the tabular method: fix the arm, then add the arm's motion"]]],
 ["Belts and friction", [
  ["Belt length (open)", "L = π (r₁ + r₂) + 2x + (r₁ − r₂)² / x"],
  ["Belt length (cross)", "L = π (r₁ + r₂) + 2x + (r₁ + r₂)² / x"],
  ["Tension ratio", "T₁ / T₂ = e^(μ θ);  with a V groove e^(μ θ / sin β)"],
  ["Power transmitted", "P = (T₁ − T₂) v;  maximum when T_c = T / 3 (centrifugal tension)"],
  ["Clutch", "T = μ W R_m n (uniform wear);  T = (2/3) μ W (R³ − r³)/(R² − r²) n (uniform pressure)"]]],
 ["Balancing and governors", [
  ["Static balance", "Σ m r cos θ = 0;  Σ m r sin θ = 0  (rotating masses in one plane)"],
  ["Dynamic balance", "Also Σ m r l cos θ = 0 and Σ m r l sin θ = 0 (couples)"],
  ["Watt governor", "h = g / ω² = 895 / N²  (h in mm, N in rpm)"],
  ["Sensitiveness", "Range of speed / mean speed = (N₂ − N₁) / N_mean"],
  ["Flywheel", "ΔE = I ω² C_s;  E = ½ I ω²;  C_s = (ω_max − ω_min) / ω_mean"]]],
 ["Gyroscope and vibration", [
  ["Gyroscopic couple", "C = I ω ω_p  (spin ω, precession ω_p)"],
  ["Natural frequency", "ω_n = √(k / m);  torsional ω_n = √(k_t / I)"],
  ["Damping ratio", "ζ = c / (2 √(k m))"],
  ["Critical speed of a shaft", "ω_c = √(g / δ)  (δ static deflection)"],
  ["Cam follower", "Follower displacement s(θ), velocity ds/dt = ω ds/dθ;  SHM rise s = (h/2)(1 − cos(π θ/β))"]]]
],
"abbr": [
 ["DOF", "degrees of freedom"], ["IC / ICs", "instantaneous centre(s)"], ["MA / VR", "mechanical advantage / velocity ratio"], ["SHM", "simple harmonic motion"], ["CG", "centre of gravity"], ["TDC / BDC", "top / bottom dead centre"],
 ["ω, α", "angular velocity, acceleration"], ["T₁, T₂", "tight and slack side tension"], ["N", "speed in rpm"], ["C_s", "coefficient of fluctuation of speed"], ["h", "governor height"], ["R_m", "mean radius of clutch"],
 ["PCD", "pitch circle diameter"], ["T", "number of teeth (or torque, read the context)"], ["θ, β", "cam angle, angle of action"]
],
"units": [
 ["Angular velocity", "ω", "rad/s", "1/s", "ω = 2πN/60"],
 ["Angular acceleration", "α", "rad/s²", "1/s²", "dω/dt"],
 ["Torque, couple", "T, C", "N·m", "kg·m²/s²", "force × distance"],
 ["Moment of inertia", "I", "kg·m²", "kg·m²", "Σ m r²"],
 ["Power", "P", "W, kW", "kg·m²/s³", "P = T ω = F v"],
 ["Belt tension", "T", "N", "kg·m/s²", "force"],
 ["Speed", "N", "rpm", "1/s", "rev/min ÷ 60"],
 ["Stiffness", "k", "N/m", "kg/s²", "force ÷ displacement"],
 ["Frequency", "f", "Hz", "1/s", "f = ω / 2π"],
 ["Governor height", "h", "m, mm", "m", "895 / N² with N in rpm gives metres"]
],
"conv": [["1 rpm", "0.1047 rad/s"], ["1 rev", "2π rad"], ["1 Hz", "2π rad/s"], ["1 hp", "745.7 W"], ["g", "9.81 m/s²"]]
}
