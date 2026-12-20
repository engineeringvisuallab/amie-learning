DATA = {
"title": "Socio-economic Aspects of Development Projects",
"intro": "Project appraisal measures, social cost-benefit analysis, poverty and inequality indices, population and demographic rates, and the environmental and social assessment of projects.",
"formulas": [
 ["Project appraisal", [
  ["Net present value", "NPV = Σ (B_t − C_t) / (1 + i)ᵗ;  accept if NPV > 0"],
  ["Benefit–cost ratio", "BCR = PV of benefits / PV of costs;  accept if BCR > 1"],
  ["Internal rate of return", "IRR is the discount rate at which NPV = 0;  accept if IRR > required rate"],
  ["Payback period", "Initial investment / annual net benefit"],
  ["EIRR and FIRR", "Economic IRR uses shadow prices and social benefits;  financial IRR uses market prices"],
  ["Discount factor", "DF = 1 / (1 + i)ᵗ"]]],
 ["Social cost-benefit analysis", [
  ["Shadow price", "Economic value of an input or output when the market price is distorted"],
  ["Conversion factor", "SCF = shadow price / market price"],
  ["Distribution weight", "Benefit to the poor is multiplied by a weight greater than 1"],
  ["Externalities", "Include unpriced effects: pollution, displacement, health, time saved"]]],
 ["Poverty and inequality", [
  ["Headcount ratio", "H = q / n  (q people below the poverty line, n population)"],
  ["Poverty gap index", "PG = (1/n) Σ (z − y_i) / z  (z poverty line, y_i income)"],
  ["Gini coefficient", "G = A / (A + B)  (A area between the equality line and the Lorenz curve)"],
  ["Human development index", "HDI = (I_health × I_education × I_income)^(1/3)"],
  ["Per capita income", "GDP / population"]]],
 ["Demographic rates", [
  ["Population growth rate", "r = (P_t − P₀) / P₀ × 100  (per period)"],
  ["Doubling time", "t ≈ 70 / r  (rule of 70, r in % per year)"],
  ["Crude birth rate", "CBR = births / mid-year population × 1000"],
  ["Crude death rate", "CDR = deaths / mid-year population × 1000"],
  ["Infant mortality rate", "IMR = infant deaths / live births × 1000"],
  ["Maternal mortality ratio", "MMR = maternal deaths / live births × 100 000"],
  ["Dependency ratio", "(population 0–14 + population 65 and over) / population 15–64 × 100"],
  ["Literacy rate", "Literate persons (age 7 and over) / population (age 7 and over) × 100"]]],
 ["Labour and employment", [
  ["Unemployment rate", "Unemployed / labour force × 100"],
  ["Labour force participation", "Labour force / working-age population × 100"],
  ["Employment generated", "Person-days = labour per unit × quantity of work"]]],
 ["Environmental and social assessment", [
  ["EIA steps", "Screening → scoping → baseline → impact prediction → mitigation → public consultation → report → monitoring"],
  ["Resettlement", "Compensation at replacement cost; resettlement action plan (RAP) for displaced people"],
  ["Sustainable development goals", "17 goals adopted in 2015 for 2030, including SDG 6 (water) and SDG 9 (infrastructure)"]]]
],
"abbr": [
 ["NPV / IRR / BCR", "net present value / internal rate of return / benefit–cost ratio"], ["EIRR / FIRR", "economic / financial internal rate of return"], ["SCBA", "social cost-benefit analysis"],
 ["SCF", "standard conversion factor"], ["GDP / GNI", "gross domestic product / gross national income"], ["HDI", "human development index"], ["MDG / SDG", "millennium / sustainable development goals"],
 ["EIA / SIA", "environmental / social impact assessment"], ["RAP", "resettlement action plan"], ["CBR / CDR / IMR / MMR", "birth / death / infant mortality / maternal mortality rate"], ["TFR", "total fertility rate"],
 ["BBS", "Bangladesh Bureau of Statistics"], ["DPP", "Development Project Proforma"], ["ADP", "Annual Development Programme"], ["PPP", "public–private partnership or purchasing power parity"],
 ["NGO", "non-governmental organisation"], ["UN / UNDP / WB / ADB", "United Nations / UN Development Programme / World Bank / Asian Development Bank"]
],
"units": [
 ["Money", "—", "taka (Tk), US$", "—", "1 lakh = 10⁵;  1 crore = 10⁷"],
 ["Discount / interest rate", "i", "% per year", "—", "use i/100 in formulas"],
 ["Rates (CBR, CDR, IMR)", "—", "per 1000", "—", "events ÷ population × 1000"],
 ["Maternal mortality", "MMR", "per 100 000 live births", "—", "deaths ÷ live births × 100 000"],
 ["Growth rate", "r", "% per year", "—", "(change ÷ original) × 100"],
 ["Index (HDI, Gini)", "—", "0 to 1", "—", "dimensionless index"],
 ["Per capita income", "—", "Tk or US$ per person per year", "—", "income ÷ population"],
 ["Ratios (BCR, dependency)", "—", "ratio or %", "—", "ratio of like quantities"],
 ["Person-days", "—", "man-days", "—", "number of workers × days worked"],
 ["Land area", "—", "acre, ha, decimal", "m²", "1 decimal = 40.47 m²;  1 acre = 100 decimal"]
],
"conv": [["1 lakh", "10⁵"], ["1 crore", "10⁷"], ["1 acre", "100 decimal = 4047 m²"], ["1 bigha", "about 33 decimal"], ["1 ha", "10⁴ m² = 2.471 acre"]]
}
