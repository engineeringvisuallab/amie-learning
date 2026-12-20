DATA = {
"title": "Project Planning and Construction Management",
"intro": "Network scheduling (CPM, PERT), crashing, engineering economics, earned value, estimating and the public procurement terms used in Bangladesh projects.",
"formulas": [
 ["CPM network", [
  ["Forward pass", "EF = ES + D;  ES of a node = largest EF of its predecessors"],
  ["Backward pass", "LS = LF − D;  LF of a node = smallest LS of its successors"],
  ["Total float", "TF = LS − ES = LF − EF"],
  ["Free float", "FF = ES (next activity) − EF (this activity)"],
  ["Independent float", "IF = ES (next) − LF (previous) − D (can be negative, then taken as zero)"],
  ["Critical path", "Longest path through the network; critical activities have TF = 0; project duration = EF of the last activity"]]],
 ["PERT", [
  ["Expected time", "t_e = (t_o + 4 t_m + t_p) / 6"],
  ["Variance", "σ² = [(t_p − t_o) / 6]²"],
  ["Path variance", "σ_path² = Σ σ² of the activities on the critical path"],
  ["Probability of completion", "Z = (T_S − T_E) / σ_path;  read the probability from the normal table"]]],
 ["Time-cost trade-off (crashing)", [
  ["Cost slope", "Cost slope = (crash cost − normal cost) / (normal time − crash time)"],
  ["Crashing rule", "Crash the critical activity with the lowest cost slope first; recheck the critical path after each step"],
  ["Total project cost", "Total cost = direct cost + indirect cost (rises with duration)"]]],
 ["Engineering economics", [
  ["Future worth", "F = P (1 + i)ⁿ"],
  ["Present worth", "P = F / (1 + i)ⁿ"],
  ["Uniform series: future worth", "F = A [(1 + i)ⁿ − 1] / i"],
  ["Uniform series: present worth", "P = A [(1 + i)ⁿ − 1] / [i (1 + i)ⁿ]"],
  ["Capital recovery", "A = P i (1 + i)ⁿ / [(1 + i)ⁿ − 1]"],
  ["Net present value", "NPV = Σ (B_t − C_t)/(1 + i)ᵗ;  accept if NPV > 0"],
  ["Benefit–cost ratio", "B/C = PW of benefits / PW of costs;  accept if B/C > 1"],
  ["IRR", "The rate i at which NPV = 0"],
  ["Payback period", "Initial investment / annual net cash flow"],
  ["Straight-line depreciation", "D = (C − S) / n  (C cost, S salvage value, n life)"]]],
 ["Cost control and earned value", [
  ["Cost and schedule variance", "CV = EV − AC;  SV = EV − PV"],
  ["Performance indices", "CPI = EV / AC;  SPI = EV / PV"],
  ["Estimate at completion", "EAC = BAC / CPI;  ETC = EAC − AC"],
  ["Percent complete", "% complete = EV / BAC × 100"]]],
 ["Estimating and productivity", [
  ["Quantity of work", "Quantity = length × breadth × height (or depth)"],
  ["Rate of an item", "Rate = (materials + labour + equipment + overhead + profit) / unit quantity"],
  ["Productivity", "Productivity = output / input (for example m³ per man-day)"],
  ["Equipment output", "Output = capacity × cycles per hour × efficiency"],
  ["Break-even", "Q = fixed cost / (price − variable cost per unit)"]]]
],
"abbr": [
 ["CPM / PERT", "critical path method / programme evaluation and review technique"], ["WBS", "work breakdown structure"], ["ES / EF / LS / LF", "earliest start / finish, latest start / finish"],
 ["TF / FF / IF", "total / free / independent float"], ["t_o, t_m, t_p", "optimistic, most likely, pessimistic time"], ["EV / PV / AC", "earned value / planned value / actual cost"],
 ["CPI / SPI", "cost / schedule performance index"], ["BAC / EAC / ETC", "budget at completion / estimate at completion / estimate to complete"], ["NPV / IRR", "net present value / internal rate of return"],
 ["B/C", "benefit–cost ratio"], ["MARR", "minimum attractive rate of return"], ["BOQ", "bill of quantities"], ["BOT / PPP", "build–operate–transfer / public–private partnership"],
 ["PPA / PPR", "Public Procurement Act 2006 / Rules 2008"], ["CPTU", "Central Procurement Technical Unit"], ["e-GP", "electronic government procurement"], ["DPP", "Development Project Proforma"],
 ["ADP", "Annual Development Programme"], ["LGED / RHD / BWDB / PWD", "Bangladesh public works agencies"], ["RFP / RFQ", "request for proposal / quotation"], ["Gantt", "bar chart of activities against time"]
],
"units": [
 ["Duration", "D", "day, week, month", "s", "time of an activity"],
 ["Cost", "C", "taka (Tk), lakh, crore", "—", "1 lakh = 10⁵;  1 crore = 10⁷"],
 ["Interest rate", "i", "% per period", "—", "use i/100 in formulas"],
 ["Productivity", "—", "m³/man-day, m²/hour", "—", "output ÷ labour time"],
 ["Rate of an item", "—", "Tk/m³, Tk/m², Tk/kg", "—", "cost ÷ quantity"],
 ["Float", "TF", "days", "s", "LS − ES, a time"],
 ["Variance", "σ²", "days²", "s²", "square of a duration"],
 ["Z value", "Z", "no unit", "—", "(T_S − T_E)/σ, units cancel"],
 ["Performance index", "CPI, SPI", "no unit", "—", "ratio of two costs or two values"],
 ["Equipment output", "—", "m³/h, tonne/h", "—", "volume or mass per hour"]
],
"conv": [["1 lakh", "100 000"], ["1 crore", "10 000 000"], ["1 week", "7 days (5 or 6 working days)"], ["1 man-day", "8 working hours of one worker"], ["1 year", "about 250 to 300 working days"]]
}
