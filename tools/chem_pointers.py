"""Teacher's-pointer targets for the Chemistry lessons (PTR_CHEM). Same format as PTRS in tools/add_ui.py:
for each step a list of [fraction_of_step, [x, y], "label"] in canvas pixels (520 x 520)."""
PTR_CHEM = {}
PTR_CHEM['pcl5-kp-derivation'] = r'''return [
[[0,[134,140],"a flask of PCl5"],[.6,[200,120],"it splits and re-joins"]],
[[0,[268,70],"Kp: products over reactants"]],
[[0,[150,200],"1 \u2212 \u03b1 left"],[.5,[24,332],"table of moles"],[.8,[150,452],"total = 1 + \u03b1"]],
[[0,[268,133],"p = mole fraction \u00d7 P"],[.6,[200,300],"each fraction counts"]],
[[0,[268,154],"put them in Kp"],[.7,[268,154],"cancel (1 + \u03b1) and one P"]],
[[0,[310,380],"the curve falls"],[.5,[420,420],"more P, less \u03b1"],[.8,[268,196],"shifts LEFT"]],
[[0,[PX(1),PY(.5)],"1 atm: 0.50"],[.5,[PX(4),PY(alf(4))],"4 atm: 0.28"]]][st]'''

PTR_CHEM['n2o4-kp-numerical'] = r'''return [
[[0,[120,180],"brown = NO2"],[.6,[110,250],"pale = N2O4"]],
[[0,[24,384],"one N2O4 gives TWO NO2"],[.6,[250,400],"moles table"]],
[[0,[236,114],"square from the 2 in the equation"],[.7,[236,135],"Kp = 4a2P/(1-a2)"]],
[[0,[160,200],"argon: no reaction"],[.5,[200,380],"constant volume: no shift"],[.8,[200,410],"constant P: shifts right"]],
[[0,[100,120],"half the N2O4 left"],[.6,[200,385],"1/3 + 2/3 = 1 atm"]],
[[0,[100,385],"1/3 atm"],[.4,[300,385],"2/3 atm"],[.8,[260,470],"Kp = 1.33 atm"]],
[[0,[260,470],"Kp = 1.33 atm"],[.6,[260,498],"formula agrees"]]][st]'''

PTR_CHEM['first-order-kinetics'] = r'''return [
[[0,[60,80],"start: 100"],[.6,[250,300],"fast at first, slow later"]],
[[0,[100,200],"rate"],[.5,[250,200],"order from experiment"],[.8,[300,300],"half-life"]],
[[0,[100,100],"rate = k (a - x)"],[.7,[300,200],"integrate"]],
[[0,[160,100],"k = 2.303/t log a/(a-x)"]],
[[0,[167,260],"half-life: 50"],[.4,[275,350],"same time again: 25"],[.8,[382,395],"12.5"]],
[[0,[203,224],"40% done: 60 left"],[.6,[200,70],"put into the formula"]],
[[0,[100,70],"k = 0.450 per s"],[.6,[170,260],"t half = 1.54 s"]],
[[0,[203,224],"60% left < half"],[.6,[170,260],"exactly half left"]]][st]'''

PTR_CHEM['raoult-vapour-pressure'] = r'''return [
[[0,[105,150],"pure water: many escape"],[.6,[325,150],"with urea: fewer escape"]],
[[0,[325,112],"solute blocks the surface"],[.5,[180,340],"P is lower than P0"],[.8,[30,430],"relative lowering = x2"]],
[[0,[30,452],"P = P0 x1"],[.7,[30,452],"P0 - P = P0 x2"]],
[[0,[30,474],"moles = w/m and W/M1"],[.7,[30,474],"dilute: drop n2 below"]],
[[0,[30,496],"m = w M1 P0 / W(P0-P)"]],
[[0,[200,309],"urea: a tiny sliver"],[.5,[300,349],"water: almost all"],[.8,[200,392],"x(water) = 0.9845"]],
[[0,[200,430],"P = 23.38 mm Hg"],[.6,[200,340],"almost equal bars"]],
[[0,[200,462],"same answer: 23.38"]]][st]'''

PTR_CHEM['second-order-kinetics'] = r'''return [
[[0,[SXP(1800),SYP(50)],"start with a: slower"],[.6,[SXP(900),SYP(50)],"start with 2a: faster"]],
[[0,[100,200],"rate"],[.5,[100,250],"half-life"],[.8,[100,300],"activation energy"]],
[[0,[150,200],"rate = k (a - x) squared"],[.7,[250,300],"integrate"]],
[[0,[200,200],"k = x / [t a (a - x)]"],[.6,[SXP(1800),SYP(50)],"t half = 1/(ka)"],[.9,[SXP(900),SYP(50)],"double a: half the time"]],
[[0,[SXP(600),SYP(75)],"25% done in 600 s"],[.6,[100,100],"k a = 1/1800"]],
[[0,[SXP(5400),SYP(25)],"75% done at 5400 s"],[.6,[100,122],"3 / (k a)"]],
[[0,[SXP(1800),SYP(50)],"50% at 1800 s"],[.6,[SXP(5400),SYP(25)],"25% at 5400 s"]]][st]'''

PTR_CHEM['cell-potential-nernst'] = r'''return [
[[0,[88,150],"zinc: electrons leave"],[.4,[230,60],"voltmeter"],[.8,[320,160],"hydrogen reference"]],
[[0,[24,314],"work = nF x E"],[.6,[24,282],"dG = -nFE"]],
[[0,[24,314],"dS from temperature coefficient"],[.6,[24,344],"dH = dG + T dS"]],
[[0,[100,326],"Nernst equation"],[.6,[FEX(-2),FEY(.822)],"less Zn2+: higher potential"]],
[[0,[FEX(-2),FEY(.822)],"0.822 V"],[.6,[100,60],"0.763 + 0.0591"]],
[[0,[330,322],"Ag is high on the ladder"],[.5,[330,435],"Zn is low"],[.8,[150,480],"uphill: not feasible"]],
[[0,[150,480],"E cell = -1.56 V"],[.6,[150,500],"dG is positive"]]][st]'''

PTR_CHEM['buffer-henderson'] = r'''return [
[[0,[100,180],"weak acid HA"],[.5,[190,170],"partner A minus"],[.8,[385,160],"pH meter"]],
[[0,[100,274],"weak acid: acid reserve"],[.6,[190,274],"salt: base reserve"]],
[[0,[110,100],"H plus arrives"],[.5,[150,170],"joins A minus"],[.8,[385,140],"pH moves a little"]],
[[0,[180,100],"OH minus arrives"],[.5,[150,170],"HA gives up H"],[.8,[385,140],"pH moves a little"]],
[[0,[230,320],"Henderson equation"],[.6,[BX(0),BY(3.745)],"pH = pKa when equal"]],
[[0,[BX(Math.log10(.4)),BY(3.35)],"ratio 0.4"],[.7,[BX(Math.log10(.4)),BY(3.35)],"pH = 3.35"]],
[[0,[BX(Math.log10(.4)),BY(3.35)],"below pKa"],[.6,[BX(0),BY(3.745)],"equal = pKa"]]][st]'''

PTR_CHEM['phase-rule-diagram'] = r'''return [
[[0,[120,110],"phase"],[.4,[120,150],"component"],[.7,[120,190],"degrees of freedom"],[.9,[120,260],"Gibbs rule"]],
[[0,[130,140],"composition tokens"],[.5,[255,258],"temperature and pressure"],[.8,[120,310],"4 variables"]],
[[0,[245,110],"chemical potentials equal"],[.5,[245,150],"2 equations"],[.8,[120,376],"F = C - P + 2"]],
[[0,[120,332],"how many to fix"],[.4,[120,360],"max phases C + 2"],[.8,[120,416],"classify systems"]],
[[0,[290,200],"region: F = 2"],[.4,[PO[0],PO[1]],"triple point: F = 0"],[.8,[360,270],"curve: F = 1"]],
[[0,[135,170],"Gibbs rule"],[.5,[375,170],"condensed: F = C - P + 1"]],
[[0,[PO[0],PO[1]],"3 phases only here"],[.6,[290,200],"one phase: F = 2"]]][st]'''

PTR_CHEM['boiling-point-elevation'] = r'''return [
[[0,[IXp(100),IYp(760)],"pure solvent boils at 100"],[.6,[200,IYp(760)],"external pressure"]],
[[0,[IXp(95),IYp(PvS(95))],"solution: lower curve"],[.5,[IXp(101),IYp(760)],"needs more heat"],[.8,[IXp(101),IYp(760)+22],"delta Tb"]],
[[0,[IXp(101),IYp(760)+22],"curves nearly parallel"],[.6,[100,120],"proportional to x2"]],
[[0,[100,100],"delta Tb = Kb m"],[.6,[100,124],"Kb for water"]],
[[0,[100,100],"rearrange for M"],[.5,[100,126],"substitute"],[.8,[100,152],"60.7 g/mol"]],
[[0,[100,178],"work it forward"]]][st]'''

PTR_CHEM['vsepr-hydrogen-bond'] = r'''return [
[[0,pr(SC([1.27,1.27,1.27])),"electron pairs push apart"],[.6,pr([0,0,0]),"central atom"]],
[[0,pr([0,0,0]),"4 bond pairs, 0 lone pair"],[.6,[110,76],"109.5 degrees"]],
[[0,pr(SC([0,0,1.7])),"lone pair"],[.5,pr(SC([2.04,0,-.82])),"3 N-H bonds"],[.8,[110,76],"107 degrees"]],
[[0,pr(SC([0,1.4,1.1])),"lone pair"],[.4,pr(SC([0,-1.4,1.1])),"lone pair"],[.7,pr(SC([1.74,0,-1.35])),"2 O-H bonds"],[.9,[110,76],"104.5 degrees"]],
[[0,pr(SC([0,0,2.6])),"axial Cl"],[.4,pr(SC([2.6,0,0])),"equatorial Cl"],[.8,[110,76],"90 and 120 degrees"]],
[[0,[140,130],"delta-plus hydrogen"],[.4,[137,140],"hydrogen bond"],[.8,[390,160],"H2S: no H-bond"]],
[[0,[160,399],"water: boils at 100"],[.5,[56,439],"H2S: boils at -60"]]][st]'''

PTR_CHEM['bohr-radius'] = r'''return [
[[0,[BCX,BCY],"proton"],[.5,[BCX+BR(1),BCY],"electron in orbit 1"]],
[[0,[310,80],"fixed orbits"],[.4,[310,106],"quantum condition"],[.8,[310,132],"light from jumps"]],
[[0,[BCX+BR(1),BCY],"attraction = centripetal force"],[.7,[330,108],"equation 1"]],
[[0,[330,80],"quantum condition"],[.5,[330,108],"speed v"],[.8,[330,136],"put v in equation 1"]],
[[0,[330,80],"cancel one r"],[.6,[330,112],"r = n2 h2 / 4 pi2 m e2"]],
[[0,[BCX+BR(1),BCY],"n = 1: 0.529 A"],[.4,[BCX+BR(2),BCY],"n = 2: 4 times"],[.7,[BCX+BR(3),BCY],"n = 3: 9 times"],[.9,[330,200],"r goes as n squared"]],
[[0,[330,262],"energy levels"],[.5,[340,420],"a jump emits light"]],
[[0,[330,460],"many-electron atoms"],[.5,[330,478],"fine structure"],[.8,[330,496],"uncertainty principle"]]][st]'''

PTR_CHEM['heat-of-reaction-kirchhoff'] = r'''return [
[[0,[120,200],"a cylinder with a piston"],[.5,[340,124],"two ways to measure"]],
[[0,[320,100],"q p = delta H"],[.4,[320,126],"q v = delta U"],[.8,[320,232],"delta H = delta U + delta n R T"]],
[[0,[100,250],"2 H2 gas molecules"],[.4,[120,170],"piston moves down"],[.8,[320,160],"delta n = -1"]],
[[0,[320,100],"delta U = delta H - delta n R T"],[.5,[320,150],"minus times minus = plus"],[.8,[320,218],"-17.30 kcal"]],
[[0,[250,110],"differentiate"],[.6,[280,260],"slope is delta C p"]],
[[0,[HX(.2),HY(.15+.15/.9*.7)],"T1"],[.4,[HX(.75),HY(.15+.7/.9*.7)],"T2"],[.8,[250,110],"delta C p times the interval"]],
[[0,[320,120],"constant pressure: -17.89"],[.5,[320,188],"constant volume: -17.30"]]][st]'''
