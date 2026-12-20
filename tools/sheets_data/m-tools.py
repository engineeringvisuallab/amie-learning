DATA = {
"title": "Machine Tools",
"intro": "Lathe, drilling, milling, shaping and grinding calculations: cutting speed, feed, time, power, tool geometry and tool life.",
"formulas": [
 ["Cutting parameters", [
  ["Cutting speed", "V = π D N / 1000  (m/min, D in mm, N in rpm);  N = 1000 V / (π D)"],
  ["Feed", "Turning: f in mm/rev;  milling: feed per tooth f_z, table feed F = f_z z N (mm/min)"],
  ["Depth of cut", "d = (D₀ − D_f) / 2  (turning)"],
  ["Tool life (Taylor)", "V Tⁿ = C;  n ≈ 0.125 (HSS), 0.25 (carbide), 0.4 (ceramic)"],
  ["Extended Taylor", "V Tⁿ f^a d^b = C"]]],
 ["Lathe", [
  ["Machining time (turning)", "T = L / (f N)  (L length of travel including approach)"],
  ["Material removal rate", "MRR = π D_avg d f N  (mm³/min)"],
  ["Facing time", "T = (D / 2) / (f N)"],
  ["Taper turning", "tan α = (D − d) / (2 L)  (half taper angle);  by tailstock offset e = L_total (D − d) / (2 L)"],
  ["Thread cutting", "Lead of lead screw / pitch of thread = gear ratio = (driver teeth / driven teeth)"]]],
 ["Drilling", [
  ["Time to drill", "T = (L + A) / (f N)  (A = approach ≈ 0.3 d;  L depth)"],
  ["Drill point allowance", "A = 0.5 d cot (point angle/2) for the tip"],
  ["MRR in drilling", "MRR = (π / 4) d² f N"]]],
 ["Milling", [
  ["Table feed", "F = f_z z N  (z teeth, N rpm)"],
  ["Machining time", "T = (L + approach + overtravel) / F"],
  ["MRR", "MRR = w d F  (width of cut × depth × table feed)"],
  ["Slab milling approach", "A = √(d (D − d))"],
  ["Indexing (simple)", "Crank turns = 40 / N  (N divisions;  dividing head 40 : 1)"]]],
 ["Shaping and planing", [
  ["Cutting speed", "V = L (1 + m) N_s / 1000  (m/min, m = return stroke ratio factor, N_s strokes/min)"],
  ["Time per cut", "T = W / (f N_s)  (W width of work)"],
  ["Quick return ratio", "Cutting time / return time = (360 − α) / α"]]],
 ["Cutting forces, power and grinding", [
  ["Merchant's relations", "tan φ = r cos α / (1 − r sin α);  r = t / t_c;  φ = 45° + α/2 − β/2"],
  ["Cutting power", "P = F_c V / 60 000  (kW;  F_c in N, V in m/min)"],
  ["Specific cutting energy", "u = P / MRR"],
  ["Grinding wheel speed", "V = π D N / 60  (m/s;  D in m, N in rpm);  typical 30 m/s"],
  ["Tool angles", "Rake, clearance (relief), cutting edge, nose radius;  single point tool signature in order of angles"]]]
],
"abbr": [
 ["HSS", "high speed steel"], ["CNC / NC", "computer / numerical control"], ["MRR", "material removal rate"], ["T", "tool life (min)"], ["V, N, f, d", "cutting speed, rpm, feed, depth of cut"], ["f_z", "feed per tooth"],
 ["z", "number of teeth"], ["α, β, φ", "rake, friction, shear angle"], ["CBN", "cubic boron nitride"], ["PCD", "polycrystalline diamond"], ["ATC", "automatic tool changer"], ["VMC / HMC", "vertical / horizontal machining centre"],
 ["EDM", "electrical discharge machining"], ["ECM", "electrochemical machining"], ["SPM", "special purpose machine"]
],
"units": [
 ["Cutting speed", "V", "m/min", "m/s", "m/min ÷ 60 = m/s"],
 ["Spindle speed", "N", "rpm", "1/s", "rev/min ÷ 60"],
 ["Feed (turning, drilling)", "f", "mm/rev", "m", "advance per revolution"],
 ["Table feed (milling)", "F", "mm/min", "m/s", "f_z z N"],
 ["Depth of cut", "d", "mm", "m", "length"],
 ["Material removal rate", "MRR", "mm³/min, cm³/min", "m³/s", "volume ÷ time"],
 ["Cutting force", "F_c", "N", "kg·m/s²", "force"],
 ["Power", "P", "kW", "kg·m²/s³", "F V ÷ 60 000"],
 ["Tool life", "T", "min", "s", "time between tool changes"],
 ["Taylor exponent", "n", "no unit", "—", "material constant"]
],
"conv": [["1 m/min", "3.281 ft/min"], ["1 mm/rev", "0.0394 in/rev"], ["1 in", "25.4 mm"], ["1 kW", "1.341 hp"], ["1 min", "60 s"]]
}
