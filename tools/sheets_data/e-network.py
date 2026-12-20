DATA = {
"title": "Network Analysis",
"intro": "Circuit theorems, mesh and nodal analysis, transients, resonance, two-port networks, filters and network graphs.",
"formulas": [
 ["Circuit laws and methods", [
  ["Kirchhoff", "KCL: Σ I = 0 at a node;  KVL: Σ V = 0 around a loop"],
  ["Nodal analysis", "[Y] [V] = [I];  Σ currents leaving a node = 0"],
  ["Mesh analysis", "[Z] [I] = [V];  Σ voltage rises = Σ drops in each mesh"],
  ["Source transformation", "Voltage source V in series with R ↔ current source I = V / R in parallel with R"],
  ["Star–delta", "R_Y = R₁ R₂ / (R₁ + R₂ + R₃);  R_Δ = (R_a R_b + R_b R_c + R_c R_a) / R_opposite"]]],
 ["Network theorems", [
  ["Superposition", "Response = sum of responses to each independent source alone (others off: voltage sources shorted, current sources opened)"],
  ["Thevenin and Norton", "V_th = open-circuit voltage;  R_th = V_oc / I_sc;  I_N = I_sc = V_th / R_th"],
  ["Maximum power transfer", "R_L = R_th (dc);  Z_L = Z_th* (ac);  P_max = V_th² / (4 R_th)"],
  ["Millman's theorem", "V = Σ (V_k G_k) / Σ G_k"],
  ["Reciprocity", "Ratio of response to excitation is unchanged when they are interchanged (linear bilateral network)"],
  ["Tellegen, compensation", "Σ v_k i_k = 0 over all branches;  compensation replaces an element by a source"]]],
 ["Transients and Laplace", [
  ["First order", "x(t) = x_f + (x₀ − x_f) e^(−t/τ);  τ = R C or L / R"],
  ["Initial conditions", "Capacitor voltage and inductor current cannot change instantly"],
  ["Series RLC", "α = R / (2L);  ω₀ = 1 / √(L C);  overdamped α > ω₀;  critical α = ω₀;  underdamped α < ω₀"],
  ["Laplace transforms", "L{1} = 1/s;  L{t} = 1/s²;  L{e^(−at)} = 1/(s + a);  L{sin ωt} = ω / (s² + ω²);  L{cos ωt} = s / (s² + ω²)"],
  ["Elements in s-domain", "R;  sL (initial current source L i₀);  1 / (sC) (initial voltage source v₀ / s)"],
  ["Initial and final value", "f(0⁺) = lim sF(s) as s → ∞;  f(∞) = lim sF(s) as s → 0"]]],
 ["AC and resonance", [
  ["Phasors and impedance", "Z = R + jX;  X_L = ω L;  X_C = −1 / (ω C);  S = V I* = P + jQ"],
  ["Series resonance", "ω₀ = 1 / √(L C);  Q = ω₀ L / R = 1 / (ω₀ C R);  BW = f₀ / Q = R / (2π L)"],
  ["Parallel resonance", "ω₀ = 1 / √(L C);  Q = R / (ω₀ L);  dynamic impedance L / (C R)"],
  ["Half-power frequencies", "f₁,₂ = f₀ ∓ BW / 2;  gain 0.707 of peak"],
  ["Coupled coils", "M = k √(L₁ L₂);  series aiding L = L₁ + L₂ + 2M"]]],
 ["Two-port networks", [
  ["Z-parameters", "V₁ = Z₁₁ I₁ + Z₁₂ I₂;  V₂ = Z₂₁ I₁ + Z₂₂ I₂;  Z₁₁ = V₁ / I₁ with I₂ = 0"],
  ["Y-parameters", "I₁ = Y₁₁ V₁ + Y₁₂ V₂;  I₂ = Y₂₁ V₁ + Y₂₂ V₂"],
  ["ABCD parameters", "V₁ = A V₂ − B I₂;  I₁ = C V₂ − D I₂;  A D − B C = 1 for reciprocal networks"],
  ["Reciprocity", "Z₁₂ = Z₂₁;  Y₁₂ = Y₂₁;  h₁₂ = −h₂₁;  AD − BC = 1"],
  ["Interconnection", "Series: add Z;  parallel: add Y;  cascade: multiply ABCD matrices"]]],
 ["Filters and graph theory", [
  ["RC low-pass cut-off", "f_c = 1 / (2π R C);  |H| = 1 / √(1 + (f / f_c)²)"],
  ["Passive filter types", "Low-pass, high-pass, band-pass, band-stop; attenuation in dB = 20 log |H|"],
  ["Graph relations", "Tree branches = n − 1;  links (chords) l = b − n + 1;  independent loops = l"],
  ["Incidence and tie-set", "A (reduced incidence matrix), B (tie-set matrix), Q (cut-set matrix); A Bᵗ = 0"],
  ["Fourier series", "f(t) = a₀ + Σ (a_n cos nωt + b_n sin nωt);  rms² = a₀² + ½ Σ (a_n² + b_n²)"]]]
],
"abbr": [
 ["KCL / KVL", "Kirchhoff's current / voltage law"], ["R, L, C", "resistance, inductance, capacitance"], ["Z / Y", "impedance / admittance"], ["Q", "quality factor (or reactive power)"], ["BW", "bandwidth"],
 ["τ", "time constant"], ["ω₀", "resonant angular frequency"], ["α", "damping coefficient"], ["Z₁₁… / Y₁₁… / h / ABCD", "two-port parameter sets"], ["LTI", "linear time-invariant"], ["ROC", "region of convergence"],
 ["L{ }", "Laplace transform"], ["VCVS / CCCS", "controlled sources"], ["V_th, R_th, I_N", "Thevenin voltage and resistance, Norton current"], ["LPF / HPF / BPF", "low-pass / high-pass / band-pass filter"]
],
"units": [
 ["Impedance", "Z", "ohm (Ω)", "kg·m²/(s³·A²)", "V ÷ A"],
 ["Admittance", "Y", "siemens (S)", "s³·A²/(kg·m²)", "1 ÷ Ω"],
 ["Time constant", "τ", "second (s)", "s", "R C = Ω × F = s;  L / R = H ÷ Ω = s"],
 ["Frequency", "f", "hertz (Hz)", "1/s", "ω = 2π f in rad/s"],
 ["Quality factor", "Q", "no unit", "—", "ω₀ L / R, reactance ÷ resistance"],
 ["Mutual inductance", "M", "henry (H)", "kg·m²/(s²·A²)", "V·s ÷ A"],
 ["Complex power", "S", "VA", "kg·m²/s³", "V × I*"],
 ["Bandwidth", "BW", "Hz", "1/s", "f₂ − f₁"],
 ["Laplace variable", "s", "1/s (complex frequency)", "1/s", "s = σ + jω"],
 ["Attenuation", "—", "dB, neper", "—", "1 neper = 8.686 dB"]
],
"conv": [["1 Np", "8.686 dB"], ["f", "ω / 2π"], ["3 dB", "0.707 in amplitude"], ["j", "√−1 = 1∠90°"], ["1 mH", "10⁻³ H"]]
}
