DATA = {
"title": "Surveying",
"intro": "Chain and tape, compass, levelling, theodolite, tacheometry, traverse, areas, curves and map scales.",
"formulas": [
 ["Chain and tape corrections", [
  ["Wrong tape length", "True length = measured length × (L′/L)  (L′ actual tape length, L nominal)"],
  ["Slope", "Horizontal L_h = L cos θ;  correction = −h²/(2L)"],
  ["Temperature", "C_t = α (T − T₀) L"],
  ["Pull (tension)", "C_p = (P − P₀) L / (A E)"],
  ["Sag", "C_s = − w² l³ / (24 P²)  per span (w = weight per length, l = span, P = pull)"],
  ["Area from wrong chain", "True area = measured area × (L′/L)²"]]],
 ["Bearings and compass", [
  ["Back bearing", "BB = FB ± 180° (add if FB < 180°, subtract if FB > 180°)"],
  ["Included angle", "Interior angle = difference of bearings; for a closed traverse Σ interior = (2n − 4) × 90°"],
  ["Declination", "True bearing = magnetic bearing ± declination (east +, west −)"]]],
 ["Levelling", [
  ["Height of instrument method", "HI = RL of BM + BS;  RL of point = HI − FS (or IS)"],
  ["Rise and fall method", "Rise or fall = previous reading − present reading;  RL = previous RL ± rise or fall"],
  ["Arithmetic check", "ΣBS − ΣFS = Σ rise − Σ fall = last RL − first RL"],
  ["Curvature correction", "C_c = d²/(2R) = 0.0785 d² metres  (d in km)  (subtract)"],
  ["Refraction correction", "C_r = 0.0112 d² metres (d in km) (add)"],
  ["Combined correction", "C = 0.0673 d² metres (d in km), subtracted from the staff reading"],
  ["Reciprocal levelling", "True difference of level = mean of the two apparent differences"]]],
 ["Tacheometry", [
  ["Horizontal staff, inclined sight", "D = K s cos²θ + C cos θ;  V = ½ K s sin 2θ + C sin θ"],
  ["Horizontal sight", "D = K s + C  (K = 100, C = 0 for an internal focusing instrument)"],
  ["Stadia intercept", "s = upper hair reading − lower hair reading"]]],
 ["Traverse and area", [
  ["Latitude and departure", "L = l cos θ;  D = l sin θ  (θ = whole circle bearing)"],
  ["Closing error", "e = √[(ΣL)² + (ΣD)²];  relative precision = 1 / (perimeter / e)"],
  ["Bowditch rule", "Correction to latitude = −ΣL × (l / perimeter);  likewise for departure"],
  ["Coordinates method", "Area = ½ |Σ (xᵢ yᵢ₊₁ − xᵢ₊₁ yᵢ)|"],
  ["Trapezoidal rule", "A = d [ (O₀ + Oₙ)/2 + O₁ + … + Oₙ₋₁ ]"],
  ["Simpson's rule", "A = (d/3) [O₀ + Oₙ + 4 (odd ordinates) + 2 (even ordinates)]  (even number of strips)"]]],
 ["Circular curves", [
  ["Radius and degree of curve", "R = 5729.58 / D  (D = degree of curve for a 100 ft arc, R in ft);  R = 1718.9 / D (chord basis)"],
  ["Tangent length", "T = R tan(Δ/2)"],
  ["Length of curve", "L = π R Δ / 180  (Δ in degrees)"],
  ["Long chord", "C = 2 R sin(Δ/2)"],
  ["External distance and mid-ordinate", "E = R [sec(Δ/2) − 1];  M = R [1 − cos(Δ/2)]"],
  ["Deflection angle (chord c)", "δ = 1718.9 c / R minutes  (c and R in the same unit)"]]],
 ["Scale and maps", [
  ["Representative fraction", "RF = distance on map / distance on ground (same unit)"],
  ["Area on map", "Map area = ground area × RF²"],
  ["Contour interval", "Vertical distance between successive contour lines"]]]
],
"abbr": [
 ["BM / TBM", "bench mark / temporary bench mark"], ["RL", "reduced level"], ["HI", "height of instrument"], ["BS / IS / FS", "back sight / intermediate sight / fore sight"],
 ["CP", "change point (turning point)"], ["WCB / RB", "whole circle bearing / reduced bearing"], ["FB / BB", "fore bearing / back bearing"], ["MSL", "mean sea level"],
 ["EDM", "electronic distance measurement"], ["GPS / GNSS", "global positioning system / global navigation satellite system"], ["GIS", "geographic information system"],
 ["DEM", "digital elevation model"], ["RF", "representative fraction"], ["PC / PT / PI", "point of curve / of tangent / of intersection"], ["Δ", "deflection angle of the curve"], ["K, C", "tacheometer multiplying and additive constants"]
],
"units": [
 ["Length", "l, d", "metre (m)", "m", "SI base unit;  1 chain = 20 m (metric) = 66 ft (Gunter's)"],
 ["Plane angle", "θ", "degree (°), gon", "—", "1 right angle = 90° = 100 gon;  1° = 60′ = 3600″"],
 ["Angle in curves", "Δ", "degree or radian", "—", "L = R × Δ(rad) = π R Δ/180"],
 ["Area", "A", "m², hectare (ha), acre", "m²", "1 ha = 10⁴ m²;  1 acre = 4046.9 m² = 43560 ft²"],
 ["Volume (earthwork)", "V", "m³", "m³", "area × length"],
 ["Level difference", "h", "metre (m)", "m", "RL difference between two points"],
 ["Weight per length (tape)", "w", "N/m", "kg/s²", "N ÷ m"],
 ["Pull on tape", "P", "newton (N)", "kg·m/s²", "1 kgf = 9.81 N"],
 ["Gradient", "—", "1 in n or %", "—", "rise ÷ run, a ratio"],
 ["Scale", "RF", "ratio, no unit", "—", "map length ÷ ground length"]
],
"conv": [["1 chain (metric)", "20 m = 100 links"], ["1 link", "0.2 m"], ["1 acre", "4046.9 m²"], ["1 hectare", "2.471 acre"], ["1 ft", "0.3048 m"], ["1 mile", "1.609 km"], ["1 gon", "0.9°"]]
}
