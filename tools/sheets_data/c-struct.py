DATA = {
"title": "Structural Analysis",
"intro": "Determinate and indeterminate beams, frames, trusses, arches and cables; deflection methods, slope-deflection, moment distribution and influence lines.",
"formulas": [
 ["Determinacy and equilibrium", [
  ["Beams and frames (plane)", "Degree of indeterminacy = r − 3 (beam, r reactions);  frame: 3·m + r − 3j"],
  ["Pin-jointed truss", "m + r − 2j  (m members, r reactions, j joints);  0 = determinate"],
  ["Equilibrium", "ΣFx = 0, ΣFy = 0, ΣM = 0"],
  ["Load relations", "dV/dx = −w;  dM/dx = V"],
  ["Internal hinge", "Moment at the hinge = 0 gives an extra equation"]]],
 ["Deflection of beams", [
  ["Double integration", "E I d²y/dx² = M(x)"],
  ["Moment-area theorems", "θ_AB = ∫ (M/EI) dx = area of the M/EI diagram;  deviation t_AB = moment of that area about A"],
  ["Conjugate beam", "Slope = shear in the conjugate beam;  deflection = moment in the conjugate beam (load = M/EI)"],
  ["Standard cantilever", "End load: δ = P L³/(3EI), θ = P L²/(2EI);  UDL: δ = w L⁴/(8EI), θ = w L³/(6EI)"],
  ["Standard simply supported", "Central load: δ = P L³/(48EI);  UDL: δ = 5 w L⁴/(384EI)"]]],
 ["Energy methods", [
  ["Strain energy", "U = ∫ M²/(2EI) dx (beams);  U = Σ F² L/(2AE) (trusses)"],
  ["Castigliano's theorem", "Δ = ∂U/∂P;  θ = ∂U/∂M"],
  ["Unit load method (beams)", "1·Δ = ∫ m M / (E I) dx"],
  ["Unit load method (trusses)", "1·Δ = Σ n N L / (A E)"],
  ["Maxwell's reciprocal theorem", "δ_ij = δ_ji"]]],
 ["Indeterminate beams and frames", [
  ["Fixed-end moments", "Central point load: PL/8;  UDL: wL²/12;  load at distance a (b = L − a): P a b²/L² and P a² b/L²"],
  ["Slope-deflection equation", "M_AB = (2EI/L)(2θ_A + θ_B − 3ψ) + FEM_AB,  ψ = Δ/L"],
  ["Stiffness", "Far end fixed: K = 4EI/L;  far end hinged: K = 3EI/L"],
  ["Distribution factor", "DF = K / ΣK at the joint;  carry-over factor = ½ (to a fixed far end)"],
  ["Propped cantilever, UDL", "Reaction at prop = 3wL/8;  fixed-end moment = wL²/8"],
  ["Three-moment equation", "M_A L₁ + 2 M_B (L₁ + L₂) + M_C L₂ = −6 A₁x̄₁/L₁ − 6 A₂x̄₂/L₂"]]],
 ["Influence lines and moving loads", [
  ["Influence line (simply supported)", "Reaction R_A for a unit load at x: (L − x)/L;  shear and moment ordinates follow from statics"],
  ["Maximum moment under moving loads", "Occurs under a load when the centre of the span is midway between that load and the resultant"],
  ["Absolute maximum BM, UDL moving", "At the centre, M = w_total L / 8 for a full-length UDL"]]],
 ["Arches and cables", [
  ["Three-hinged arch", "Horizontal thrust H = M_beam at the point / y (the moment about the crown hinge is zero)"],
  ["Parabolic arch", "y = 4 h x (L − x) / L²;  H = w L² / (8h) for a UDL"],
  ["Cable under UDL", "H = w L² / (8 h);  tension T = √(H² + V²);  T_max = √(H² + (wL/2)²)"],
  ["Cable length", "s ≈ L [1 + (8/3)(h/L)²]"]]],
 ["Matrix and stiffness methods", [
  ["Truss member stiffness", "k = A E / L"],
  ["Structure equation", "[F] = [K] [D]"],
  ["Beam element (end moment)", "k = 4EI/L (rotation at near end, far end fixed)"]]]
],
"abbr": [
 ["SFD / BMD / AFD", "shear force / bending moment / axial force diagram"], ["FEM", "fixed-end moment"], ["DF", "distribution factor"], ["COF", "carry-over factor"],
 ["ILD", "influence line diagram"], ["EI", "flexural rigidity"], ["AE", "axial rigidity"], ["UDL / UVL", "uniformly distributed / varying load"], ["FBD", "free body diagram"],
 ["DOF", "degrees of freedom"], ["MDM", "moment distribution method"], ["SDM", "slope-deflection method"], ["PVW", "principle of virtual work"], ["r, m, j", "reactions, members, joints"]
],
"units": [
 ["Force", "P, V", "kN, N", "kg·m/s²", "1 kN = 1000 N"],
 ["Bending moment", "M", "kN·m", "kg·m²/s²", "kN × m"],
 ["Distributed load", "w", "kN/m", "kg/s²", "force ÷ length"],
 ["Flexural rigidity", "E I", "kN·m²", "kg·m³/s²", "E (kN/m²) × I (m⁴)"],
 ["Axial rigidity", "A E", "kN", "kg·m/s²", "A (m²) × E (kN/m²)"],
 ["Deflection", "δ", "mm, m", "m", "length"],
 ["Slope", "θ", "radian", "—", "m/m"],
 ["Strain energy", "U", "kN·m = kJ", "kg·m²/s²", "force × displacement"],
 ["Stiffness", "k", "kN/m, kN·m/rad", "kg/s²", "force ÷ displacement;  rotational: moment ÷ rad"],
 ["Flexibility", "δ", "m/kN", "s²/kg", "displacement per unit force = 1/stiffness"],
 ["Horizontal thrust (arch, cable)", "H", "kN", "kg·m/s²", "force"]
],
"conv": [["1 kN", "1000 N = 101.97 kgf"], ["1 kN·m", "10⁶ N·mm"], ["1 kip", "4.448 kN"], ["1 ft", "0.3048 m"], ["1 kip/ft", "14.59 kN/m"]]
}
