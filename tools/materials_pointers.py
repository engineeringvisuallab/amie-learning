"""Teacher's-pointer targets for the Engineering Materials lessons (PTR_EM). Same format as PTRS in tools/add_ui.py:
for each step a list of [fraction_of_step, [x, y], "label"] in canvas pixels (520 x 520)."""
PTR_EM = {}

PTR_EM['corrosion-reinforcement'] = r'''return [
[[0,[CX,CY],"steel bar"],[.45,[CX+40,CY+R+30],"concrete cover"],[.85,[BXL+60,SY],"exposed surface"]],
[[0,[24,364],"the causes"],[.5,[24,394],"moisture and oxygen"],[.9,[392,440],"steel falls back to oxide"]],
[[0,[CX,CY],"the bar shrinks"],[.5,[200,372],"strength left"],[.9,[24,412],"safety, economy, durability"]],
[[0,[24,356],"moisture, oxygen"],[.45,[262,356],"salts, metals, cracks"],[.9,[300,473],"rate goes up"]],
[[0,[260,320],"CO2 and chloride enter"],[.4,[CX,CY+60],"carbonation front"],[.8,[CX,CY+R+5],"film lost"]],
[[0,[CX,CY+R],"anode: iron dissolves"],[.35,[CX,CY-R],"cathode: OH- forms"],[.7,[330,358],"Fe gives Fe2+ and 2e-"],[.95,[330,452],"rust"]],
[[0,[CX,CY],"rust grows"],[.4,[CX+10,CY+R+30],"cracks"],[.7,[CX,SY],"cover spalls"],[.95,[330,490],"failure"]]][st]'''

PTR_EM['timber-defects-preservation'] = r'''return [
[[0,[LX,LY],"pith"],[.35,[LX+60,LY-50],"sapwood and heartwood"],[.7,[390,155],"a plank from the log"]],
[[0,[LX,LY],"a shake is a crack"],[.5,[290,130],"five types"],[.9,[340,380],"cause and effect"]],
[[0,[170,190],"live knot"],[.4,[380,175],"dead knot"],[.7,[240,92],"load on the beam"],[.95,[24,358],"grain bends"]],
[[0,[192,190],"rind gall"],[.4,[190,134],"where the branch was cut"],[.75,[400,195],"bark enclosed"]],
[[0,[120,145],"fungi"],[.3,[150,126],"termites"],[.55,[300,130],"enemies of timber"],[.85,[24,328],"preservative types"]],
[[0,[100,160],"brushing"],[.35,[260,190],"dipping, steeping"],[.7,[416,230],"charring"],[.95,[24,428],"four surface methods"]],
[[0,[85,200],"hot bath"],[.3,[230,200],"cold bath: sucks in"],[.6,[408,200],"pressure cylinder"],[.8,[24,356],"full-cell, empty-cell"],[.95,[24,466],"deepest treatment"]]][st]'''

PTR_EM['ferrocement-slab-repair'] = r'''return [
[[0,[270,SY1-17],"spalled zone"],[.5,[400,288],"mesh layers"],[.9,[24,360],"rich mortar"]],
[[0,[400,288],"thin, closely spaced mesh"],[.5,[24,380],"advantages"],[.95,[24,490],"quick repair"]],
[[0,[210,SY1-26],"rusty bars"],[.5,[270,SY0+30],"chip and clean"],[.9,[24,396],"coat the steel"]],
[[0,[270,SY1-17],"bonding coat"],[.5,[CX0-14,SY1-24],"pins into sound concrete"],[.9,[270,SY1-24],"mesh layers"]],
[[0,[270,SY1-10],"mortar fills the cavity"],[.6,[24,396],"cure 7 days"],[.95,[330,470],"patch complete"]]][st]'''

PTR_EM['concrete-strength-factors'] = r'''return [
[[0,[260,175],"concrete gains strength by hydration"],[.6,[24,362],"three factors"]],
[[0,[GX0+60,GY0-70],"3 days: 40 %"],[.4,[GX0+215,GY0-190],"14 days: 90 %"],[.8,[GX1-40,GY0-212],"28 days: 100 %"]],
[[0,[GX0+160,GY0-190],"cured: keeps gaining"],[.5,[GX0+160,GY0-60],"dried: stays low"],[.9,[24,388],"curing methods"]],
[[0,[GX0+100,GY0-190],"low w/c: high strength"],[.5,[GX0+250,GY0-100],"high w/c: low strength"],[.9,[330,388],"too low: voids"]],
[[0,[300,130],"age"],[.35,[300,174],"curing"],[.7,[300,218],"w/c ratio"]]][st]'''

PTR_EM['cement-compounds'] = r'''return [
[[0,[150,185],"C3S, about half"],[.5,[330,185],"C2S, C3A, C4AF"],[.9,[24,366],"each has its own job"]],
[[0,[GX0+60,GY0-120],"C3S: fast, early strength"],[.5,[GX1-60,GY0-190],"C2S catches up later"],[.9,[24,372],"heat and strength"]],
[[0,[GX0+160,GY0-30],"C3A and C4AF: little strength"],[.5,[340,430],"C3A: highest heat"],[.9,[330,420],"gypsum controls flash set"]],
[[0,[GX0+100,GY0-130],"C3S rises fast"],[.5,[GX1-30,GY0-190],"C2S later"],[.9,[24,346],"order of speed"]],
[[0,[75,117],"C3S early"],[.3,[75,169],"C2S later"],[.6,[75,221],"C3A heat"],[.85,[75,273],"C4AF colour"]]][st]'''

PTR_EM['cement-types-compared'] = r'''return [
[[0,[24,130],"Oct 2024 pairs"],[.6,[24,230],"Apr 2023 pairs"]],
[[0,[150,53],"OPC: mostly clinker"],[.4,[250,117],"PCC: mineral additions"],[.8,[24,372],"PCC: lower heat, durable"]],
[[0,[100,136],"normal setting time"],[.4,[60,196],"quick setting: minutes"],[.8,[24,326],"strength fast vs set fast"]],
[[0,[GX1-60,GY1+14],"high early strength"],[.5,[GX1-60,GY1+50],"OPC"],[.9,[24,346],"more C3S, finer"]],
[[0,[GX0+120,GY1+8],"OPC: high peak"],[.5,[GX0+200,GY0-110],"low heat: lower peak"],[.9,[24,346],"more C2S"]]][st]'''

PTR_EM['blended-aggregate-fm-cc-cu'] = r'''return [
[[0,[24,110],"mix ratio 2:4:6"],[.5,[24,196],"what to find"],[.9,[24,246],"dash = 100 % passing"]],
[[0,[220,168],"19 mm row"],[.5,[410,168],"combined % passing"],[.9,[24,392],"weighted average"]],
[[0,[410,168],"77.17 % passing"],[.5,[410,96],"cumulative % retained"],[.9,[24,360],"100 minus passing"]],
[[0,[110,106],"retained on each sieve"],[.5,[300,260],"add them up"],[.9,[24,376],"divide by 100"]],
[[0,[GX0+190,GY0-60],"the curve"],[.5,[GX0+190,GY0-125],"D60"],[.9,[24,360],"interpolate"]],
[[0,[330,376],"Cu"],[.4,[330,404],"Cc"],[.8,[330,440],"well graded"]]][st]'''

PTR_EM['plastics-building-material'] = r'''return [
[[0,[150,110],"a polymer chain"],[.5,[24,310],"what a plastic contains"],[.9,[24,410],"what is asked"]],
[[0,[200,101],"steel is heavy"],[.4,[200,191],"plastics are light"],[.8,[24,260],"six more properties"]],
[[0,[200,157],"high thermal expansion"],[.45,[300,260],"creep"],[.85,[24,350],"shortcomings"]],
[[0,[145,180],"chains slide when heated"],[.5,[400,180],"cross-links hold the chains"],[.9,[330,388],"network structure"]],
[[0,[40,130],"structure"],[.4,[280,182],"set once, never soften"],[.8,[24,420],"the key line"]]][st]'''
