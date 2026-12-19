DATA = {
"title": "Mathematics-I",
"intro": "Calculus, vectors and 3D geometry. Maths has few physical units, so the units part shows angle, work, moment and the dimensions that appear in vector and geometry problems.",
"formulas": [
 ["Limits and continuity", [
  ["Basic limit", "lim(x→0) sin x / x = 1"],
  ["Exponential limits", "lim(x→0) (eˣ − 1)/x = 1;  lim(x→0) ln(1+x)/x = 1"],
  ["Number e", "lim(x→∞) (1 + 1/x)ˣ = e;  lim(x→0) (1 + x)^(1/x) = e"],
  ["L'Hôpital's rule", "If f/g is 0/0 or ∞/∞ then lim f/g = lim f′/g′"],
  ["Continuity at x = a", "lim(x→a⁻) f(x) = lim(x→a⁺) f(x) = f(a)"],
  ["Differentiable and continuous", "Differentiable at a ⇒ continuous at a (the reverse is not true)"]]],
 ["Derivatives", [
  ["Power, exponential, log", "d(xⁿ)/dx = n xⁿ⁻¹;  d(eˣ)/dx = eˣ;  d(aˣ)/dx = aˣ ln a;  d(ln x)/dx = 1/x"],
  ["Trigonometric", "d(sin x) = cos x;  d(cos x) = −sin x;  d(tan x) = sec²x;  d(cot x) = −cosec²x;  d(sec x) = sec x tan x;  d(cosec x) = −cosec x cot x"],
  ["Inverse trigonometric", "d(sin⁻¹x) = 1/√(1−x²);  d(cos⁻¹x) = −1/√(1−x²);  d(tan⁻¹x) = 1/(1+x²)"],
  ["Product rule", "(uv)′ = u′v + uv′"],
  ["Quotient rule", "(u/v)′ = (u′v − uv′) / v²"],
  ["Chain rule", "dy/dx = (dy/du)(du/dx)"],
  ["Parametric", "dy/dx = (dy/dt)/(dx/dt)"]]],
 ["Successive derivatives and Leibnitz", [
  ["nth derivative of e^(ax)", "Dⁿ e^(ax) = aⁿ e^(ax)"],
  ["nth derivative of sin, cos", "Dⁿ sin(ax+b) = aⁿ sin(ax + b + nπ/2);  Dⁿ cos(ax+b) = aⁿ cos(ax + b + nπ/2)"],
  ["nth derivative of a power", "Dⁿ (ax+b)^m = m(m−1)…(m−n+1) aⁿ (ax+b)^(m−n)"],
  ["nth derivative of ln", "Dⁿ ln(ax+b) = (−1)^(n−1) (n−1)! aⁿ / (ax+b)ⁿ"],
  ["Leibnitz theorem", "Dⁿ(uv) = Σ (r = 0 to n) ⁿCᵣ · D^(n−r)u · Dʳv"]]],
 ["Mean value theorems and series", [
  ["Rolle's theorem", "f continuous on [a,b], differentiable on (a,b), f(a) = f(b) ⇒ f′(c) = 0 for some c in (a,b)"],
  ["Lagrange MVT", "f′(c) = [f(b) − f(a)] / (b − a)"],
  ["Cauchy MVT", "f′(c)/g′(c) = [f(b) − f(a)] / [g(b) − g(a)]"],
  ["Taylor series", "f(x) = f(a) + (x−a)f′(a) + (x−a)²/2! f″(a) + (x−a)³/3! f‴(a) + …"],
  ["Maclaurin series", "f(x) = f(0) + x f′(0) + x²/2! f″(0) + x³/3! f‴(0) + …"],
  ["Standard series", "eˣ = 1 + x + x²/2! + x³/3! + …;  sin x = x − x³/3! + x⁵/5! − …;  cos x = 1 − x²/2! + x⁴/4! − …"],
  ["More series", "ln(1+x) = x − x²/2 + x³/3 − … (−1 < x ≤ 1);  (1+x)^m = 1 + mx + m(m−1)x²/2! + …"]]],
 ["Partial derivatives", [
  ["Total differential", "dz = (∂z/∂x) dx + (∂z/∂y) dy"],
  ["Chain rule", "dz/dt = (∂z/∂x)(dx/dt) + (∂z/∂y)(dy/dt)"],
  ["Euler's theorem (f homogeneous, degree n)", "x f_x + y f_y = n f"],
  ["Euler second form", "x² f_xx + 2xy f_xy + y² f_yy = n(n−1) f"],
  ["Jacobian", "J = ∂(u,v)/∂(x,y) = u_x v_y − u_y v_x"]]],
 ["Maxima and minima", [
  ["One variable", "f′(x) = 0 gives stationary points; f″ > 0 minimum; f″ < 0 maximum; f″ = 0 test fails"],
  ["Point of inflection", "f″(x) = 0 and f″ changes sign"],
  ["Two variables", "r = f_xx, s = f_xy, t = f_yy. rt − s² > 0 and r < 0 maximum; rt − s² > 0 and r > 0 minimum; rt − s² < 0 saddle"]]],
 ["Curves: tangent, curvature, asymptotes", [
  ["Tangent and normal", "Tangent: y − y₁ = m(x − x₁), m = dy/dx;  normal slope = −1/m"],
  ["Angle between curves", "tan ψ = |(m₁ − m₂)/(1 + m₁m₂)|;  orthogonal when m₁m₂ = −1"],
  ["Curvature (Cartesian)", "κ = |y″| / (1 + y′²)^(3/2);  radius of curvature ρ = 1/κ"],
  ["Pedal and polar forms", "ρ = r dr/dp;  tan φ = r dθ/dr;  x = r cos θ, y = r sin θ"],
  ["Centre of curvature (evolute)", "x̄ = x − y′(1 + y′²)/y″;  ȳ = y + (1 + y′²)/y″"],
  ["Asymptote", "Line y = mx + c with m = lim(x→∞) y/x, c = lim(x→∞)(y − mx). Parallel to y-axis: equate the coefficient of the highest power of y to zero"],
  ["Arc length", "s = ∫ √(1 + (dy/dx)²) dx"]]],
 ["Vectors", [
  ["Dot product", "a·b = |a||b| cos θ = a₁b₁ + a₂b₂ + a₃b₃"],
  ["Cross product", "|a × b| = |a||b| sin θ;  a × b = determinant of [i j k; a₁ a₂ a₃; b₁ b₂ b₃]"],
  ["Scalar triple product", "[a b c] = a·(b × c) = determinant of the three rows"],
  ["Coplanar vectors", "[a b c] = 0"],
  ["Areas and volumes", "Parallelogram = |a × b|;  triangle = ½|a × b|;  parallelepiped = |[a b c]|;  tetrahedron = (1/6)|[a b c]|"],
  ["Vector triple product", "a × (b × c) = b (a·c) − c (a·b)"],
  ["Projection and unit vector", "Projection of a on b = a·b / |b|;  â = a / |a|"],
  ["Lagrange's identity", "|a × b|² = |a|²|b|² − (a·b)²"],
  ["Reciprocal system", "a′ = (b × c)/[a b c],  b′ = (c × a)/[a b c],  c′ = (a × b)/[a b c]"],
  ["Work, moment, velocity", "W = F·d;  moment M = r × F;  velocity of a point of a rigid body v = ω × r"]]],
 ["3D geometry", [
  ["Distance", "d = √[(x₂−x₁)² + (y₂−y₁)² + (z₂−z₁)²]"],
  ["Direction cosines", "l = cos α, m = cos β, n = cos γ;  l² + m² + n² = 1;  for ratios a, b, c: l = a/√(a²+b²+c²)"],
  ["Angle between lines", "cos θ = |l₁l₂ + m₁m₂ + n₁n₂|"],
  ["Line", "(x − x₁)/l = (y − y₁)/m = (z − z₁)/n"],
  ["Plane", "ax + by + cz + d = 0, normal vector (a, b, c)"],
  ["Distance of point from plane", "|ax₁ + by₁ + cz₁ + d| / √(a² + b² + c²)"],
  ["Angle between planes", "cos θ = |a₁a₂ + b₁b₂ + c₁c₂| / (√(a₁²+b₁²+c₁²) √(a₂²+b₂²+c₂²))"],
  ["Distance of point from line", "|(P − A) × b| / |b|  (A on the line, b its direction)"],
  ["Shortest distance, skew lines", "|(a₂ − a₁)·(b₁ × b₂)| / |b₁ × b₂|"]]]
],
"abbr": [
 ["w.r.t.", "with respect to"], ["LHS / RHS", "left-hand side / right-hand side"], ["MVT", "Mean Value Theorem"],
 ["LMVT / CMVT", "Lagrange / Cauchy Mean Value Theorem"], ["L'H", "L'Hôpital's rule"],
 ["DC", "direction cosines (l, m, n)"], ["DR", "direction ratios (a, b, c)"],
 ["ODE", "ordinary differential equation"], ["iff", "if and only if"],
 ["⇒", "implies"], ["∴", "therefore"], ["∵", "because"], ["Q.E.D.", "quod erat demonstrandum (which was to be proved)"],
 ["i, j, k", "unit vectors along x, y, z"], ["[a b c]", "scalar triple product"], ["ⁿCᵣ", "number of combinations of n things taken r at a time = n!/(r!(n−r)!)"],
 ["ρ, κ", "radius of curvature, curvature"], ["(x̄, ȳ)", "centre of curvature"], ["∂", "partial derivative symbol"],
 ["sup / inf", "supremum / infimum (least upper / greatest lower bound)"], ["e", "Euler's number, 2.71828…"], ["n!", "n factorial = n(n−1)…2·1"]
],
"units": [
 ["Plane angle", "θ", "radian (rad)", "m/m = 1 (dimensionless)", "rad = arc length ÷ radius = m ÷ m, so the radian has no dimension"],
 ["Degree to radian", "—", "degree (°)", "π/180 rad", "180° = π rad, so 1° = π/180 rad = 0.01745 rad"],
 ["Length / distance", "d, r", "metre (m)", "m", "SI base unit"],
 ["Area", "A", "square metre (m²)", "m²", "m × m; |a × b| gives an area when a, b are lengths"],
 ["Volume", "V", "cubic metre (m³)", "m³", "m × m × m; [a b c] gives a volume when a, b, c are lengths"],
 ["Force", "F", "newton (N)", "kg·m/s²", "F = m a, so N = kg × (m/s²)"],
 ["Work", "W", "joule (J)", "kg·m²/s²", "W = F·d, so J = N × m = (kg·m/s²) × m"],
 ["Moment / torque", "M, τ", "newton metre (N·m)", "kg·m²/s²", "M = r × F, so N·m = m × N (same base units as joule, but it is not energy)"],
 ["Angular velocity", "ω", "radian per second (rad/s)", "1/s", "ω = θ/t = rad/s; as rad is dimensionless, 1/s"],
 ["Linear velocity of a point", "v", "metre per second (m/s)", "m/s", "v = ω × r = (rad/s) × m = m/s"],
 ["Curvature", "κ", "per metre (m⁻¹)", "1/m", "κ = 1/ρ, ρ in metres"],
 ["Slope, direction cosines", "m, l, m, n", "no unit", "—", "ratio of two lengths, so unit cancels"]
],
"conv": [
 ["1 rad", "57.2958°"], ["π rad", "180°"], ["1 N·m", "1 J (for work), 1 N·m (for moment)"], ["1 kgf", "9.81 N"]
]
}
