DATA = {
"title": "Mathematics-II",
"intro": "Integration, areas and volumes, differential equations and numerical methods. Units appear when an integral gives an area, volume, work or length.",
"formulas": [
 ["Standard integrals (add + C)", [
  ["Powers", "∫xⁿ dx = xⁿ⁺¹/(n+1) (n ≠ −1);  ∫dx/x = ln|x|"],
  ["Exponentials", "∫eˣ dx = eˣ;  ∫aˣ dx = aˣ/ln a;  ∫e^(ax) dx = e^(ax)/a"],
  ["Trigonometric", "∫sin x = −cos x;  ∫cos x = sin x;  ∫sec²x = tan x;  ∫cosec²x = −cot x;  ∫tan x = ln|sec x|;  ∫cot x = ln|sin x|"],
  ["sec, cosec", "∫sec x = ln|sec x + tan x|;  ∫cosec x = ln|cosec x − cot x|"],
  ["Algebraic forms", "∫dx/(a²+x²) = (1/a) tan⁻¹(x/a);  ∫dx/√(a²−x²) = sin⁻¹(x/a);  ∫dx/(x²−a²) = (1/2a) ln|(x−a)/(x+a)|"],
  ["Root forms", "∫√(a²−x²) dx = (x/2)√(a²−x²) + (a²/2) sin⁻¹(x/a);  ∫dx/√(x²±a²) = ln|x + √(x²±a²)|"]]],
 ["Methods of integration", [
  ["Substitution", "∫f(g(x)) g′(x) dx = ∫f(u) du with u = g(x)"],
  ["By parts", "∫u v dx = u∫v dx − ∫(u′ ∫v dx) dx  (choose u by ILATE: Inverse, Log, Algebraic, Trig, Exponential)"],
  ["Partial fractions", "Split P(x)/Q(x) into A/(x−a) + B/(x−b) + …; repeated and quadratic factors need extra terms"],
  ["Special by-parts result", "∫eᵃˣ[f(x) + f′(x)] dx = eᵃˣ f(x)  (for a = 1)"]]],
 ["Definite integrals", [
  ["Fundamental theorem", "∫(a to b) f dx = F(b) − F(a)"],
  ["Properties", "∫(a to b) f dx = −∫(b to a) f dx;  ∫(a to b) f(x) dx = ∫(a to b) f(a+b−x) dx"],
  ["Even and odd", "∫(−a to a) f dx = 2∫(0 to a) f dx if f even;  = 0 if f odd"],
  ["Limit of a sum", "lim(n→∞) (1/n) Σ (r = 1 to n) f(r/n) = ∫(0 to 1) f(x) dx"],
  ["Wallis formula", "∫(0 to π/2) sinⁿx dx = [(n−1)(n−3)…]/[n(n−2)…] × (π/2 if n is even, 1 if n is odd)"],
  ["Reduction formula", "∫sinⁿx dx = −sinⁿ⁻¹x cos x / n + ((n−1)/n) ∫sinⁿ⁻²x dx"]]],
 ["Gamma and Beta functions", [
  ["Gamma", "Γ(n) = ∫(0 to ∞) e⁻ˣ xⁿ⁻¹ dx;  Γ(n+1) = nΓ(n);  Γ(n+1) = n! for integer n;  Γ(½) = √π"],
  ["Beta", "B(m,n) = ∫(0 to 1) xᵐ⁻¹(1−x)ⁿ⁻¹ dx = Γ(m)Γ(n)/Γ(m+n)"],
  ["Trigonometric Beta", "2∫(0 to π/2) sin²ᵐ⁻¹θ cos²ⁿ⁻¹θ dθ = B(m,n)"]]],
 ["Areas, lengths, volumes", [
  ["Area under curve", "A = ∫(a to b) y dx;  between curves A = ∫(a to b)(y_upper − y_lower) dx"],
  ["Polar area", "A = ½ ∫ r² dθ"],
  ["Arc length", "s = ∫ √(1 + (dy/dx)²) dx;  polar: s = ∫ √(r² + (dr/dθ)²) dθ"],
  ["Volume of revolution", "About x-axis V = π∫ y² dx;  about y-axis V = π∫ x² dy"],
  ["Shell method", "V = 2π ∫ x y dx  (about the y-axis)"],
  ["Surface of revolution", "S = 2π ∫ y ds  (about the x-axis)"]]],
 ["Differential equations", [
  ["Separable", "dy/dx = f(x) g(y) ⇒ ∫dy/g(y) = ∫f(x) dx"],
  ["Homogeneous", "Put y = vx so dy/dx = v + x dv/dx"],
  ["Linear first order", "dy/dx + P y = Q;  integrating factor IF = e^(∫P dx);  solution y·IF = ∫Q·IF dx + C"],
  ["Bernoulli", "dy/dx + P y = Q yⁿ;  put z = y^(1−n) to make it linear"],
  ["Exact", "M dx + N dy = 0 is exact if ∂M/∂y = ∂N/∂x;  solution ∫M dx (y const) + ∫(terms of N free of x) dy = C"],
  ["Second order, constant coefficients", "y″ + a y′ + b y = 0, auxiliary m² + am + b = 0. Real distinct: y = C₁e^(m₁x) + C₂e^(m₂x); equal: (C₁ + C₂x)e^(mx); complex α ± iβ: e^(αx)(C₁cos βx + C₂sin βx)"],
  ["General solution", "y = complementary function (CF) + particular integral (PI)"]]],
 ["Numerical methods", [
  ["Bisection", "c = (a + b)/2; keep the half where f changes sign"],
  ["Newton–Raphson", "xₙ₊₁ = xₙ − f(xₙ)/f′(xₙ)"],
  ["Regula falsi", "c = [a f(b) − b f(a)] / [f(b) − f(a)]"],
  ["Trapezoidal rule", "∫ ≈ (h/2)[y₀ + 2(y₁ + … + yₙ₋₁) + yₙ]"],
  ["Simpson's 1/3 rule (n even)", "∫ ≈ (h/3)[y₀ + 4(y₁ + y₃ + …) + 2(y₂ + y₄ + …) + yₙ]"],
  ["Simpson's 3/8 rule (n multiple of 3)", "∫ ≈ (3h/8)[y₀ + 3(y₁ + y₂ + y₄ + y₅ + …) + 2(y₃ + y₆ + …) + yₙ]"],
  ["Euler's method", "yₙ₊₁ = yₙ + h f(xₙ, yₙ)"],
  ["Runge–Kutta (4th order)", "k₁ = h f(x,y); k₂ = h f(x+h/2, y+k₁/2); k₃ = h f(x+h/2, y+k₂/2); k₄ = h f(x+h, y+k₃); y₁ = y + (k₁ + 2k₂ + 2k₃ + k₄)/6"],
  ["Lagrange interpolation", "y = Σ yᵢ Π(j≠i) (x − xⱼ)/(xᵢ − xⱼ)"],
  ["Newton forward difference", "y = y₀ + pΔy₀ + p(p−1)/2! Δ²y₀ + …,  p = (x − x₀)/h"]]]
],
"abbr": [
 ["C", "constant of integration"], ["ILATE", "order for choosing u in integration by parts"], ["CF / PI", "complementary function / particular integral"],
 ["IF", "integrating factor"], ["ODE / PDE", "ordinary / partial differential equation"], ["IVP", "initial value problem"],
 ["BVP", "boundary value problem"], ["Γ, B", "Gamma function, Beta function"], ["RK4", "Runge–Kutta method of order 4"],
 ["N–R", "Newton–Raphson method"], ["h", "step size or interval width"], ["Δ, ∇", "forward and backward difference operators"],
 ["w.r.t.", "with respect to"], ["LHS / RHS", "left / right-hand side"], ["a.u.", "arbitrary unit"], ["Σ", "summation"], ["Π", "product"]
],
"units": [
 ["Length", "x, s", "metre (m)", "m", "SI base unit; arc length ∫ds has this unit"],
 ["Area", "A", "square metre (m²)", "m²", "A = ∫y dx = (m) × (m) = m²"],
 ["Volume", "V", "cubic metre (m³)", "m³", "V = π∫y² dx = (m²) × (m) = m³"],
 ["Surface area", "S", "square metre (m²)", "m²", "S = 2π∫y ds = (m) × (m) = m²"],
 ["Work from force-distance graph", "W", "joule (J)", "kg·m²/s²", "W = ∫F dx = N × m, so J = (kg·m/s²) × m"],
 ["Charge from current", "Q", "coulomb (C)", "A·s", "Q = ∫i dt = A × s"],
 ["Distance from velocity", "s", "metre (m)", "m", "s = ∫v dt = (m/s) × s = m"],
 ["Rate constant in dy/dt = k y", "k", "per second (s⁻¹)", "1/s", "dy/dt has unit [y]/s, so k = (1/s)"],
 ["Step size", "h", "same as x", "—", "h = (b − a)/n has the unit of x"],
 ["Angle in calculus", "θ", "radian (rad)", "1 (dimensionless)", "calculus formulas for sin, cos assume θ in radians"]
],
"conv": [
 ["1 integral unit", "unit of integrand × unit of variable"], ["π rad", "180°"], ["Γ(½)", "√π = 1.7725"]
]
}
