DATA = {
"title": "Power System Protection",
"intro": "Fuses, overcurrent relay settings and time curves, differential and distance protection, instrument transformers, circuit breakers and fault levels.",
"formulas": [
 ["Fault levels", [
  ["Short-circuit MVA", "MVA_sc = √3 V_L I_sc × 10⁻⁶ = MVA_base / X_pu  (3 φ symmetrical fault)"],
  ["Fault current", "I_f = V / Z_th;  in per unit I_f = 1 / Z_pu"],
  ["Per unit impedance", "Z_pu = Z (Ω) × MVA_base / kV²"],
  ["Base current", "I_base = MVA_base / (√3 kV_base)"]]],
 ["Fuses", [
  ["Fusing factor", "FF = minimum fusing current / rated current  (always > 1)"],
  ["Prospective current", "Current that would flow if the fuse were replaced by a link"],
  ["I²t", "Let-through energy = ∫ i² dt;  pre-arcing and total I²t"],
  ["Discrimination", "Downstream fuse I²t (total) < upstream fuse I²t (pre-arcing)"]]],
 ["Overcurrent relay", [
  ["Plug setting multiplier", "PSM = (fault current in the CT secondary) / (relay current setting) = I_f / (CT ratio × plug setting)"],
  ["Pick-up current", "I_pickup = plug setting (PS) × rated secondary current of the CT"],
  ["Operating time (IDMT, normal inverse)", "t = TMS × 0.14 / (PSM^0.02 − 1)"],
  ["Very inverse", "t = TMS × 13.5 / (PSM − 1)"],
  ["Extremely inverse", "t = TMS × 80 / (PSM² − 1)"],
  ["Grading margin", "About 0.3 to 0.5 s between successive relays"],
  ["Relay setting (feeder)", "Plug setting 125–150 % of maximum load current;  TMS chosen for coordination"]]],
 ["Differential and distance protection", [
  ["Differential protection", "Operates when I₁ − I₂ exceeds the setting;  percentage differential: I_op > k (I₁ + I₂)/2"],
  ["Transformer CT ratios", "Choose the CTs so that secondary currents balance, with the delta side CTs connected in star and vice versa"],
  ["Impedance relay", "Operates when |Z| < setting; reach Z_r = V / I"],
  ["Zone settings", "Zone 1: 80–90 % of the line;  zone 2: 100 % + 50 % of the shortest adjacent line;  zone 3: 100 % + 120 % of the longest adjacent line"],
  ["Earth fault", "Zero sequence current I₀ = I_f / 3;  residual connection of CTs"]]],
 ["Circuit breakers", [
  ["Breaking capacity", "MVA_break = √3 V_L I_break × 10⁻⁶  (V_L is the system voltage before the fault)"],
  ["Making capacity", "= 2.55 × symmetrical breaking current (peak value)"],
  ["RRRV", "Rate of rise of restriking voltage = peak restriking voltage / time to peak"],
  ["Arc extinction", "Current zero method (AC);  media: oil, air blast, SF₆, vacuum"],
  ["Short-time rating", "Rated for 1 or 3 s without damage"]]],
 ["Instrument transformers and earthing", [
  ["CT ratio", "K_n = I_p / I_s;  accuracy class 5P10: 5 % error at 10 × rated current;  burden in VA"],
  ["CT saturation", "Knee point voltage V_k ≥ I_f (R_ct + R_L + R_relay)"],
  ["Earthing resistance", "Rod: R ≈ ρ / (2π L) ln (4L / d)"],
  ["Surge arrester", "Rated to limit overvoltage to a safe level, discharge energy kJ/kV"]]]
],
"abbr": [
 ["PSM / TMS / PS", "plug setting multiplier / time multiplier setting / plug setting"], ["IDMT", "inverse definite minimum time"], ["CT / PT (VT)", "current / potential transformer"], ["CB / ACB / VCB / SF₆ CB", "circuit breakers"],
 ["RRRV", "rate of rise of restriking voltage"], ["OC / EF", "overcurrent / earth fault"], ["MCB / MCCB / ELCB", "miniature / moulded case circuit breaker, earth leakage circuit breaker"], ["HRC", "high rupturing capacity (fuse)"],
 ["SCADA", "supervisory control and data acquisition"], ["LA", "lightning arrester"], ["pu", "per unit"], ["MVA_sc", "short-circuit MVA"], ["PGCB", "Power Grid Company of Bangladesh"], ["IED", "intelligent electronic device"]
],
"units": [
 ["Fault current", "I_f", "kA, A", "A", "ampere"],
 ["Short-circuit MVA", "—", "MVA", "kg·m²/s³", "√3 V I = apparent power"],
 ["Operating time", "t", "s, ms", "s", "relay or breaker time"],
 ["Plug setting", "PS", "% of CT rated current (50–200 %)", "—", "ratio"],
 ["TMS", "TMS", "no unit (0.05–1.0)", "—", "multiplier of the time curve"],
 ["Per unit impedance", "Z_pu", "pu", "—", "Z ÷ Z_base"],
 ["Burden", "—", "VA", "kg·m²/s³", "V × I"],
 ["Fusing factor", "FF", "no unit", "—", "ratio of currents"],
 ["I²t", "—", "A²·s", "A²·s", "let-through energy"],
 ["Resistance", "R", "Ω", "kg·m²/(s³·A²)", "V ÷ A"]
],
"conv": [["1 kA", "1000 A"], ["1 MVA", "1000 kVA"], ["Z_base", "kV² / MVA ohm"], ["1 cycle (50 Hz)", "20 ms"], ["2.55", "making ÷ symmetrical breaking ratio"]]
}
