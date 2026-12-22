DATA = {
"title": "Heat and Mass Transfer",
"intro": "Conduction, fins, transient heat flow, forced and natural convection, radiation, heat exchangers and mass diffusion.",
"formulas": [
 ["Conduction", [
  ["Fourier's law", "q = − k dT/dx;  Q = − k A dT/dx"],
  ["Plane wall", "Q = k A (T₁ − T₂) / L;  thermal resistance R = L / (k A)"],
  ["Composite wall", "Q = ΔT / Σ R;  R_total = L₁/(k₁A) + L₂/(k₂A) + 1/(h A)"],
  ["Cylinder", "Q = 2π k L (T₁ − T₂) / ln(r₂/r₁)"],
  ["Sphere", "Q = 4π k (T₁ − T₂) / (1/r₁ − 1/r₂)"],
  ["Critical radius of insulation", "Cylinder r_c = k / h;  sphere r_c = 2k / h"],
  ["Heat generation (plane wall)", "T_max − T_w = q_g L² / (2k)  (L half thickness)"]]],
 ["Fins and transient conduction", [
  ["Fin parameter", "m = √(h P / (k A_c))"],
  ["Fin heat (insulated tip)", "Q = √(h P k A_c) θ₀ tanh(m L)"],
  ["Fin efficiency", "η_fin = tanh(m L) / (m L)"],
  ["Biot number", "Bi = h L_c / k;  lumped analysis valid if Bi < 0.1"],
  ["Lumped capacity", "(T − T_inf) / (T_i − T_inf) = e^(−t/τ);  τ = ρ V c / (h A)"],
  ["Fourier number", "Fo = α t / L²;  α = k / (ρ c)"]]],
 ["Convection", [
  ["Newton's law of cooling", "Q = h A (T_s − T_inf)"],
  ["Dimensionless numbers", "Nu = h L / k;  Re = ρ V L / μ;  Pr = μ c_p / k;  Gr = g β ΔT L³ / ν²;  Ra = Gr Pr"],
  ["Pipe flow (Dittus–Boelter)", "Nu = 0.023 Re^0.8 Pr^n  (n = 0.4 heating, 0.3 cooling), Re > 10 000"],
  ["Laminar pipe flow", "Nu = 3.66 (constant wall temperature);  4.36 (constant heat flux)"],
  ["Flat plate, laminar", "Nu_x = 0.332 Re_x^(1/2) Pr^(1/3);  average Nu_L = 0.664 Re_L^(1/2) Pr^(1/3)"],
  ["Flat plate, turbulent", "Nu_x = 0.0296 Re_x^0.8 Pr^(1/3)"],
  ["Natural convection", "Nu = C (Gr Pr)^n;  vertical plate laminar C = 0.59, n = 1/4"],
  ["Boundary layer", "Laminar δ = 5 x / √Re_x;  transition near Re = 5 × 10⁵"]]],
 ["Radiation", [
  ["Stefan–Boltzmann", "E_b = σ T⁴;  Q = ε σ A T⁴;  σ = 5.67 × 10⁻⁸ W/(m²·K⁴)"],
  ["Net exchange (small body in large enclosure)", "Q = ε σ A (T₁⁴ − T₂⁴)"],
  ["Two surfaces", "Q₁₂ = σ (T₁⁴ − T₂⁴) / [(1 − ε₁)/(A₁ε₁) + 1/(A₁F₁₂) + (1 − ε₂)/(A₂ε₂)]"],
  ["View factors", "Reciprocity A₁F₁₂ = A₂F₂₁;  summation Σ_j F_ij = 1"],
  ["Wien's law", "λ_max T = 2898 µm·K"],
  ["Radiation shield", "With one shield between parallel plates the exchange is about halved"]]],
 ["Heat exchangers", [
  ["Heat duty", "Q = U A ΔT_lm = m c_p ΔT"],
  ["LMTD", "ΔT_lm = (ΔT₁ − ΔT₂) / ln(ΔT₁ / ΔT₂);  use a correction factor F for cross and multipass flow"],
  ["NTU method", "NTU = U A / C_min;  C = m c_p;  ε = Q / Q_max;  Q_max = C_min (T_h,in − T_c,in)"],
  ["Effectiveness, parallel flow", "ε = [1 − e^(−NTU (1 + C_r))] / (1 + C_r)"],
  ["Effectiveness, counter flow", "ε = [1 − e^(−NTU (1 − C_r))] / [1 − C_r e^(−NTU (1 − C_r))]"],
  ["Overall coefficient", "1 / U = 1/h_i + R_fi + L/k + R_fo + 1/h_o"]]],
 ["Mass transfer", [
  ["Fick's law", "J = − D dC/dx;  N = − D dC/dx (molar flux)"],
  ["Mass convection", "N = h_m (C_s − C_inf);  Sh = h_m L / D;  Sc = ν / D"],
  ["Analogy", "Le = α / D;  Sh and Nu share the same form with Sc replacing Pr"]]]
],
"abbr": [
 ["Q / q", "heat rate / heat flux"], ["k", "thermal conductivity"], ["h", "convection heat transfer coefficient"], ["U", "overall heat transfer coefficient"], ["Nu / Re / Pr / Gr / Ra", "Nusselt, Reynolds, Prandtl, Grashof, Rayleigh numbers"],
 ["Bi / Fo", "Biot / Fourier number"], ["LMTD", "log mean temperature difference"], ["NTU", "number of transfer units"], ["ε", "emissivity or exchanger effectiveness"], ["F_ij", "view (shape) factor"],
 ["α", "thermal diffusivity"], ["β", "volumetric expansion coefficient"], ["D, Sh, Sc", "mass diffusivity, Sherwood, Schmidt numbers"], ["C_r", "capacity ratio C_min / C_max"]
],
"units": [
 ["Heat rate", "Q", "watt (W)", "kg·m²/s³", "W = J/s"],
 ["Heat flux", "q", "W/m²", "kg/s³", "W ÷ m²"],
 ["Thermal conductivity", "k", "W/(m·K)", "kg·m/(s³·K)", "q ÷ temperature gradient = (W/m²) ÷ (K/m)"],
 ["Heat transfer coefficient", "h, U", "W/(m²·K)", "kg/(s³·K)", "q ÷ ΔT"],
 ["Thermal resistance", "R", "K/W", "K·s³/(kg·m²)", "ΔT ÷ Q"],
 ["Thermal diffusivity", "α", "m²/s", "m²/s", "k ÷ (ρ c)"],
 ["Specific heat", "c", "J/(kg·K)", "m²/(s²·K)", "energy ÷ (mass × temperature)"],
 ["Emissive power", "E", "W/m²", "kg/s³", "energy per area per time"],
 ["Mass diffusivity", "D", "m²/s", "m²/s", "same unit as α and ν"],
 ["Dimensionless groups", "Nu, Re, Pr", "no unit", "—", "ratios of like quantities"]
],
"conv": [["1 W/(m²·K)", "0.1761 Btu/(h·ft²·°F)"], ["1 Btu/h", "0.2931 W"], ["1 kcal/h", "1.163 W"], ["0 °C", "273.15 K"], ["σ", "5.67 × 10⁻⁸ W/(m²·K⁴)"]]
}
