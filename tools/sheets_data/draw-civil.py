DATA = {
"title": "Engineering Drawing (Civil)",
"intro": "Drawing sheets, scales, projections, isometric views, sections and building drawing rules. Almost all values are lengths in mm and m.",
"formulas": [
 ["Sheets, lines and lettering", [
  ["ISO sheet sizes", "A0 = 841 × 1189 mm (area 1 m²);  A1 594 × 841;  A2 420 × 594;  A3 297 × 420;  A4 210 × 297  (each is half of the one before; ratio 1 : √2)"],
  ["Line types", "Thick continuous = visible outline;  thin continuous = dimension and projection lines;  dashed = hidden;  chain thin = centre line;  chain thick at ends = cutting plane"],
  ["Lettering", "Height h; stroke thickness about h/10; space between letters about h/5"],
  ["Dimensioning", "Dimension lines thin with arrowheads; figures placed above the line, read from the bottom or right; units stated once (mm)"]]],
 ["Scales", [
  ["Representative fraction", "RF = length on drawing / actual length (same unit)"],
  ["Length of scale", "Length of scale = RF × maximum length to be measured"],
  ["Types of scale", "Reducing 1:2, 1:5, 1:10, 1:50, 1:100;  full size 1:1;  enlarging 2:1, 5:1"],
  ["Diagonal scale", "Least count = smallest main division / number of divisions (small divisions × diagonal lines)"],
  ["Vernier scale", "Least count = 1 main scale division − 1 vernier scale division = MSD / n"],
  ["Common building scales", "Site plan 1:500 or 1:200;  floor plan 1:100 or 1:50;  sections 1:50;  details 1:20, 1:10, 1:5"]]],
 ["Orthographic projection", [
  ["Planes", "HP horizontal plane, VP vertical plane, PP profile plane;  XY is the reference line"],
  ["First-angle projection", "Object lies in the first quadrant;  plan (top view) is below the elevation (front view);  left view is placed on the right"],
  ["Third-angle projection", "Plan is above the elevation;  right view is placed on the right"],
  ["Line parallel to a plane", "Appears in true length in that plane"],
  ["Line inclined to a plane", "Appears shorter: projected length = true length × cos (inclination)"]]],
 ["Isometric drawing", [
  ["Axes", "Vertical axis and two axes at 30° to the horizontal (120° apart)"],
  ["Isometric scale", "Isometric length = 0.816 × true length (cos 35.26° / cos 30°)"],
  ["Isometric projection vs drawing", "Projection uses the 0.816 scale; a drawing is made with true lengths and is 1.22 times larger"],
  ["Non-isometric lines", "Plot the end points on the isometric axes and join them"]]],
 ["Sections", [
  ["Hatching", "45° lines, thin, 2 to 3 mm apart; same direction and spacing for one part"],
  ["Cutting plane", "Shown by a chain line; arrows show the viewing direction"],
  ["Not sectioned", "Bolts, nuts, rivets, shafts, ribs and webs cut along their length"]]],
 ["Building drawing", [
  ["Stair", "Riser R, tread T;  2R + T = 550 to 700 mm;  number of risers = floor height / R;  number of treads = risers − 1"],
  ["Typical sizes", "Riser 150–175 mm, tread 250–300 mm;  door height 2.1 m;  window sill 0.9 m;  ceiling height about 3.0 m;  slab 125–150 mm"],
  ["Plan", "Horizontal section at about 1 m above floor level, showing walls, doors, windows"],
  ["Elevation and section", "Elevation shows the outside face; section shows the vertical cut through foundation, walls, floors and roof"],
  ["Roof slope", "Slope = rise : run;  pitch angle = tan⁻¹(rise/run)"]]]
],
"abbr": [
 ["HP / VP / PP", "horizontal / vertical / profile plane"], ["FV / TV / SV", "front / top / side view"], ["XY", "reference line (ground line)"], ["RF", "representative fraction"],
 ["MSD / VSD", "main / vernier scale division"], ["LC", "least count"], ["BS", "British Standard"], ["ISO", "International Organization for Standardization"], ["BDS", "Bangladesh Standard"],
 ["BNBC", "Bangladesh National Building Code"], ["CAD", "computer-aided drawing / design"], ["GL", "ground level"], ["FFL", "finished floor level"], ["DPC", "damp proof course"],
 ["RCC / PCC", "reinforced / plain cement concrete"], ["R, T", "riser, tread"], ["Ø", "diameter"], ["c/c", "centre to centre"], ["TYP", "typical"], ["NTS", "not to scale"]
],
"units": [
 ["Length on drawing", "—", "millimetre (mm)", "m", "1 mm = 10⁻³ m;  drawings are dimensioned in mm unless stated"],
 ["Level, height", "—", "metre (m)", "m", "1 m = 1000 mm"],
 ["Scale", "RF", "ratio, no unit", "—", "drawing length ÷ actual length, same unit"],
 ["Angle", "θ", "degree (°)", "—", "30° for isometric axes; 45° for hatching"],
 ["Area (sheet)", "—", "m², mm²", "m²", "A0 = 0.841 m × 1.189 m ≈ 1 m²"],
 ["Stair dimensions", "R, T", "mm", "m", "length"],
 ["Roof slope", "—", "1 : n or degrees", "—", "rise ÷ run"],
 ["Pen thickness", "—", "mm (0.25, 0.35, 0.5, 0.7)", "m", "ISO series, step ratio √2"]
],
"conv": [["1 in", "25.4 mm"], ["1 ft", "304.8 mm"], ["1 m", "1000 mm = 3.281 ft"], ["Scale 1:100", "1 mm on drawing = 100 mm = 0.1 m on ground"], ["Scale 1:50", "1 cm on drawing = 0.5 m on ground"]]
}
