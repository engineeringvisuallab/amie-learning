DATA = {
"title": "Engineering Drawing (ME / EEE / Chemical)",
"intro": "Drawing standards, scales, projections, sections, threads, fasteners, fits and tolerances, gears and surface finish used in mechanical, electrical and chemical drawing.",
"formulas": [
 ["Sheets, lines and scales", [
  ["ISO sheet sizes", "A0 = 841 × 1189 mm (1 m²);  A1 594 × 841;  A2 420 × 594;  A3 297 × 420;  A4 210 × 297  (ratio 1 : √2)"],
  ["Line types", "Thick continuous = outline;  thin continuous = dimension, projection, hatching;  dashed = hidden;  chain thin = centre;  chain thick at ends = cutting plane"],
  ["Representative fraction", "RF = drawing length / actual length;  reducing 1:2, 1:5, 1:10;  enlarging 2:1, 5:1"],
  ["Diagonal scale least count", "LC = smallest main division / number of divisions"]]],
 ["Projections and sections", [
  ["First-angle projection", "Plan is below the elevation; left side view placed on the right of the elevation (ISO, BS, Bangladesh)"],
  ["Third-angle projection", "Plan above the elevation; right view placed on the right (US)"],
  ["True length", "A line parallel to a plane shows its true length in that plane;  inclined: projected length = true length × cos θ"],
  ["Isometric", "Axes at 120°;  isometric scale = 0.816 × true length;  isometric drawing uses true length"],
  ["Hatching", "45° thin lines, 2–3 mm apart; ribs, shafts, bolts, webs are not hatched when cut lengthwise"]]],
 ["Screw threads and fasteners", [
  ["Pitch and lead", "Lead = pitch × number of starts"],
  ["ISO metric thread", "Fundamental height H = 0.866 p;  thread depth = 0.6134 p;  core diameter d_c = d − 1.2268 p"],
  ["Hexagon bolt head (conventional)", "Across flats = 1.5 d + 3 mm;  head height = 0.7 d;  nut thickness = d;  chamfer 30°"],
  ["Rivet head", "Snap head diameter = 1.75 d;  height = 0.7 d"],
  ["Sunk key", "Width = d / 4;  thickness = d / 6;  length = 1.5 d  (d = shaft diameter)"]]],
 ["Gears", [
  ["Module", "m = D / N  (pitch circle diameter / number of teeth)"],
  ["Circular pitch", "p = π m = π D / N"],
  ["Proportions (20° involute)", "Addendum = m;  dedendum = 1.25 m;  tooth depth = 2.25 m;  tooth thickness = π m / 2"],
  ["Centre distance of two gears", "a = m (N₁ + N₂) / 2"],
  ["Outside diameter", "D_o = m (N + 2)"]]],
 ["Limits, fits and tolerances", [
  ["Tolerance", "Tolerance = upper limit − lower limit"],
  ["Clearance and interference", "Clearance = hole size − shaft size (positive);  interference = shaft size − hole size"],
  ["Allowance", "Allowance = minimum hole − maximum shaft (the tightest fit)"],
  ["Types of fit", "Clearance (loose), transition, interference (tight)"],
  ["Hole basis system", "H7 hole with shaft g6 (clearance), k6 (transition), p6 (interference);  H = lower deviation zero"]]],
 ["Surface finish and symbols", [
  ["Roughness", "R_a in µm: N6 = 0.8, N7 = 1.6, N8 = 3.2, N9 = 6.3, N10 = 12.5"],
  ["Welding symbol", "Arrow side, other side, fillet or butt shape, size and length shown on the reference line"],
  ["Electrical drawing", "Single line diagram, circuit symbols (resistor, capacitor, inductor, source, ground) and wiring diagram"],
  ["Process drawing", "Pipe and instrumentation diagram (P&ID) with equipment symbols, line numbers and valves"]]]
],
"abbr": [
 ["ISO / BS / BDS", "International / British / Bangladesh Standard"], ["HP / VP / PP", "horizontal / vertical / profile plane"], ["FV / TV / SV", "front / top / side view"], ["RF", "representative fraction"],
 ["m", "module of a gear"], ["N", "number of teeth"], ["p", "pitch"], ["PCD", "pitch circle diameter"], ["R_a", "arithmetic mean roughness"], ["IT", "international tolerance grade"], ["H7 / g6", "hole / shaft tolerance zone"],
 ["CAD", "computer-aided drawing"], ["P&ID", "piping and instrumentation diagram"], ["PFD", "process flow diagram"], ["NTS", "not to scale"], ["DIA, R, SQ", "diameter, radius, square"], ["c/c", "centre to centre"]
],
"units": [
 ["Length on drawing", "—", "millimetre (mm)", "m", "dimensions stated in mm unless noted"],
 ["Angle", "θ", "degree (°)", "—", "30° isometric axes, 45° hatching, 20° pressure angle"],
 ["Module", "m", "mm", "m", "m = D / N, length per tooth"],
 ["Pitch of thread", "p", "mm", "m", "distance between adjacent threads"],
 ["Tolerance", "—", "mm or µm", "m", "1 µm = 10⁻³ mm"],
 ["Roughness", "R_a", "µm", "m", "mean height of surface irregularities"],
 ["Scale", "RF", "ratio", "—", "drawing length ÷ actual length"],
 ["Area (sheet)", "—", "m², mm²", "m²", "A0 ≈ 1 m²"]
],
"conv": [["1 in", "25.4 mm"], ["1 µm", "10⁻³ mm"], ["Scale 1:2", "drawing is half size"], ["1 mm", "1000 µm"], ["1 thou (mil)", "0.0254 mm"]]
}
