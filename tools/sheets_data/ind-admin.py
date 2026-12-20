DATA = {
"title": "Industrial Administration and Management",
"intro": "Management principles, production and inventory, forecasting, quality control, work study, wage plans, cost and financial ratios.",
"formulas": [
 ["Management principles", [
  ["Functions of management", "Planning, organising, staffing, directing, controlling (POSDCORB adds coordinating, reporting, budgeting)"],
  ["Fayol's principles", "Division of work, authority, discipline, unity of command, unity of direction, remuneration, centralisation, scalar chain, order, equity, stability, initiative, esprit de corps"],
  ["Span of control", "Number of relationships = n [2^(n−1) + (n − 1)]  (Graicunas, n subordinates)"]]],
 ["Cost and break-even", [
  ["Total cost", "TC = fixed cost + variable cost per unit × quantity"],
  ["Break-even point", "Q_BE = FC / (P − VC);  in value: FC / (1 − VC/P)"],
  ["Margin of safety", "MOS = (actual sales − break-even sales) / actual sales × 100"],
  ["Profit", "Profit = (P − VC) Q − FC"],
  ["Depreciation (straight line)", "D = (C − S) / n;  declining balance D_t = R × book value"]]],
 ["Inventory control", [
  ["Economic order quantity", "EOQ = √(2 D S / H)  (D annual demand, S ordering cost per order, H holding cost per unit per year)"],
  ["Number of orders", "N = D / EOQ;  cycle time = EOQ / D"],
  ["Total inventory cost", "TC = (D / Q) S + (Q / 2) H + D C"],
  ["Reorder level", "ROL = demand rate × lead time + safety stock"],
  ["ABC analysis", "A = about 10 % of items and 70 % of value;  B = 20 % and 20 %;  C = 70 % and 10 %"]]],
 ["Forecasting", [
  ["Moving average", "F_(t+1) = (D_t + D_(t−1) + … + D_(t−n+1)) / n"],
  ["Exponential smoothing", "F_(t+1) = α D_t + (1 − α) F_t"],
  ["Forecast error", "MAD = Σ |D_t − F_t| / n;  MSE = Σ (D_t − F_t)² / n"]]],
 ["Quality control", [
  ["X-bar chart", "UCL = X̄ + 3σ / √n;  LCL = X̄ − 3σ / √n;  or X̿ ± A₂ R̄"],
  ["p-chart", "UCL, LCL = p̄ ± 3 √[p̄ (1 − p̄) / n]"],
  ["c-chart", "UCL, LCL = c̄ ± 3 √c̄"],
  ["Process capability", "C_p = (USL − LSL) / (6σ);  C_pk = min[(USL − μ), (μ − LSL)] / (3σ)"],
  ["Acceptance sampling", "AQL acceptable quality level;  producer's risk α, consumer's risk β"]]],
 ["Work study and wages", [
  ["Normal time", "Normal time = observed time × rating / 100"],
  ["Standard time", "Standard time = normal time × (1 + allowances)"],
  ["Output", "Output = available time / standard time per unit"],
  ["Halsey plan", "Wage = T_a R + 0.5 (T_s − T_a) R"],
  ["Rowan plan", "Wage = T_a R + [(T_s − T_a) / T_s] T_a R"],
  ["Taylor's differential piece rate", "Low rate below standard output, high rate at or above it"]]],
 ["Financial and productivity ratios", [
  ["Current ratio", "Current assets / current liabilities;  quick ratio = (current assets − inventory) / current liabilities"],
  ["Return on investment", "ROI = net profit / investment × 100"],
  ["Inventory turnover", "Cost of goods sold / average inventory"],
  ["Productivity", "Output / input;  labour productivity = output / man-hours"],
  ["Labour turnover", "Separations / average number of employees × 100"]]]
],
"abbr": [
 ["POSDCORB", "planning, organising, staffing, directing, coordinating, reporting, budgeting"], ["EOQ", "economic order quantity"], ["ROL", "reorder level"], ["MRP", "material requirements planning"], ["JIT", "just in time"],
 ["TQM", "total quality management"], ["SQC / SPC", "statistical quality / process control"], ["UCL / LCL", "upper / lower control limit"], ["AQL", "acceptable quality level"], ["CPM / PERT", "network scheduling methods"],
 ["FC / VC", "fixed / variable cost"], ["BEP", "break-even point"], ["ROI", "return on investment"], ["HRM", "human resource management"], ["KPI", "key performance indicator"], ["SOP", "standard operating procedure"], ["ISO 9001", "quality management standard"]
],
"units": [
 ["Money", "—", "taka (Tk)", "—", "currency"],
 ["Quantity", "Q", "units, pieces", "—", "count"],
 ["Demand", "D", "units per year", "1/s", "count ÷ time"],
 ["Time", "t", "minutes, hours, days", "s", "standard time per unit"],
 ["Holding cost", "H", "Tk per unit per year", "—", "cost ÷ (unit × year)"],
 ["Rate (wage)", "R", "Tk per hour", "—", "money ÷ time"],
 ["Rating", "—", "% (100 = normal pace)", "—", "observed pace ÷ standard pace × 100"],
 ["Defect rate", "p", "fraction or %", "—", "defectives ÷ sample size"],
 ["Process capability", "C_p", "no unit", "—", "tolerance width ÷ 6σ"],
 ["Ratios", "—", "ratio or %", "—", "ratio of like quantities"]
],
"conv": [["1 lakh", "10⁵"], ["1 crore", "10⁷"], ["1 year", "about 300 working days"], ["1 man-day", "8 hours"], ["6σ", "3.4 defects per million"]]
}
