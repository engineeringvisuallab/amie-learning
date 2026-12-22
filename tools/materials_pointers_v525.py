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

PTR_EM['workability-factors'] = r'''return [
[[0,[130,170],"the cone"],[.5,[330,170],"concrete slumps"],[.9,[24,344],"what workability means"]],
[[0,[310,200],"more water, more slump"],[.5,[400,120],"202 kg: slump 150-175"],[.9,[24,404],"too much water: bleeding"]],
[[0,[145,185],"rounded: rolls easily"],[.5,[385,185],"angular: locks together"],[.9,[24,366],"larger size, porous"]],
[[0,[145,185],"small fill the gaps"],[.5,[385,185],"big voids need paste"],[.9,[24,346],"fines"]],
[[0,[145,185],"rich: much paste"],[.5,[385,185],"lean: little paste"],[.9,[24,372],"summary"]]][st]'''

PTR_EM['painting-defects-glass'] = r'''return [
[[0,[250,200],"finishing coat, undercoat, primer"],[.5,[250,232],"the wall"],[.9,[24,320],"what goes wrong"]],
[[0,[80,170],"blisters"],[.35,[250,190],"peeling"],[.7,[420,175],"cracking"],[.95,[330,320],"remedy"]],
[[0,[80,200],"sagging"],[.35,[250,185],"chalking"],[.7,[420,175],"wrinkling"],[.95,[330,344],"remedy"]],
[[0,[150,145],"silica: the main part"],[.45,[320,145],"soda"],[.75,[400,145],"lime"],[.95,[330,360],"melting temperature"]],
[[0,[80,125],"silica forms"],[.35,[80,205],"soda melts"],[.7,[80,285],"lime stabilizes"],[.95,[330,420],"remember"]]][st]'''

PTR_EM['aci-field-mix-beam'] = r'''return [
[[0,[220,170],"the beam, 25 ft long"],[.4,[24,270],"quantities per cubic metre"],[.8,[24,330],"assumptions"]],
[[0,[260,120],"cement volume"],[.35,[260,160],"sand volume"],[.7,[260,200],"stone volume"],[.9,[250,356],"mix ratio"]],
[[0,[220,236],"beam volume 1.77 m3"],[.5,[400,290],"15 bags of cement"],[.9,[24,390],"aggregates are not dry"]],
[[0,[300,123],"sand gains moisture"],[.45,[300,193],"stone gains moisture"],[.85,[330,342],"3.22 tonnes"]],
[[0,[290,125],"extra water in the sand"],[.45,[220,171],"stone absorbs water"],[.85,[380,330],"301 litres"]],
[[0,[40,130],"cement"],[.4,[40,170],"aggregates"],[.75,[40,250],"water"],[.95,[24,330],"mix ratio"]]][st]'''

PTR_EM['brick-kilns'] = r'''return [
[[0,[110,175],"intermittent kiln"],[.5,[380,180],"Hoffman ring"],[.9,[24,358],"what is asked"]],
[[0,[GX0+80,GY0-90],"heats up"],[.4,[GX0+200,GY1+10],"burning"],[.75,[GX0+280,GY0-50],"cools: heat lost"],[.95,[330,376],"disadvantages"]]
,[[0,[300,100],"fire zone"],[.4,[360,150],"pre-heating ahead"],[.7,[200,250],"cooling behind"],[.95,[400,368],"costly, hard to stop"]],
[[0,[100,130],"batch"],[.4,[360,130],"continuous"],[.9,[100,420],"remember"]]][st]'''

PTR_EM['short-notes-oct2024'] = r'''return [
[[0,[170,180],"coarse aggregate leaves voids"],[.45,[400,130],"sand, then cement fill them"],[.85,[330,336],"cement volume"]],
[[0,[245,140],"logs in running water"],[.4,[110,170],"flow, thick end upstream"],[.8,[330,338],"advantages"]],
[[0,[260,110],"water rises"],[.45,[260,240],"particles settle"],[.85,[330,374],"effects"]],
[[0,[GX0+80,GY0-90],"bulking rises"],[.45,[GX0+250,GY0-60],"then falls when flooded"],[.85,[330,402],"field test"]],
[[0,[130,190],"chains slide: weak"],[.45,[390,190],"cross-links spring back"],[.85,[330,372],"properties and uses"]]][st]'''

PTR_EM['cement-setting-gypsum-hydration'] = r'''return [
[[0,[260,125],"paste stiffens"],[.5,[120,176],"initial set"],[.9,[24,250],"two parts"]],
[[0,[GX0+60,GY0-120],"stiffens, little heat"],[.5,[GX0+195,GY0-100],"remix"],[.9,[420,374],"harmless"]],
[[0,[GX0+60,GY0-190],"rigid in minutes"],[.5,[GX0+50,GY0-120],"heat spike"],[.9,[420,398],"unusable"]],
[[0,[150,190],"C3A grain"],[.5,[180,150],"ettringite needles"],[.9,[420,330],"delays the set"]],
[[0,[GX0+40,GY1+40],"first burst"],[.4,[GX0+160,GY1+70],"the set"],[.75,[GX0+300,GY0-50],"slow tail"],[.95,[420,374],"how much water"]]][st]'''

PTR_EM['corrosion-prevention-measures'] = r'''return [
[[0,[250,190],"steel bar"],[.5,[230,100],"moisture and oxygen"],[.9,[330,326],"two questions"]],
[[0,[250,200],"water drop: anode and cathode"],[.5,[250,246],"current flows"],[.9,[330,364],"more causes"]],
[[0,[135,246],"water reaches the steel"],[.45,[375,220],"coating blocks water"],[.85,[330,362],"galvanizing"]],
[[0,[190,238],"the pipe"],[.45,[420,238],"zinc dissolves"],[.85,[330,362],"sacrificial anode"]],
[[0,[200,150],"epoxy-coated bar"],[.4,[260,222],"cover stops chlorides"],[.8,[330,350],"concrete measures"],[.95,[330,424],"remember"]]][st]'''

PTR_EM['lime-hydraulicity'] = r'''return [
[[0,[135,230],"fat lime crumbles"],[.5,[385,230],"hydraulic lime hardens"],[.9,[24,378],"cause: clay"]],
[[0,[120,155],"fat lime"],[.5,[300,155],"more clay, more hydraulic"],[.9,[24,356],"remember"]],
[[0,[200,176],"under-burnt"],[.4,[320,176],"correct burning"],[.8,[420,176],"over-burnt"],[.95,[24,336],"clay content"]]][st]'''
PTR_EM['rubber-properties-uses'] = r'''return [
[[0,[160,130],"rubber strip stretches"],[.5,[240,258],"waterproof, insulating"],[.9,[24,342],"weak: oils, ozone, sun"]],
[[0,[105,135],"bearing pad"],[.35,[265,135],"seals"],[.7,[420,135],"waterstop"],[.95,[260,275],"flooring, tyres, mounts"]],
[[0,[100,130],"what attacks rubber"],[.6,[100,174],"heat"],[.95,[40,350],"remember"]]][st]'''

PTR_EM['ferrocement-damp-wall'] = r'''return [
[[0,[185,260],"damp stain rising"],[.5,[185,200],"salts, bubbling plaster"],[.9,[330,380],"repair with ferrocement"]]
,[[0,[145,280],"the damp: find the cause"],[.5,[185,200],"strip to sound masonry"],[.9,[330,356],"rake the joints"]],
[[0,[185,215],"clean the wall"],[.5,[185,230],"bonding coat"],[.9,[120,293],"DPC at the base"]],
[[0,[100,180],"wire mesh"],[.5,[185,200],"nails at 300 mm"],[.9,[375,200],"the mesh in section"]],
[[0,[185,250],"first coat"],[.5,[185,200],"second coat"],[.9,[330,382],"cure 7 days"]]][st]'''

PTR_EM['brick-earth-oxides'] = r'''return [
[[0,[130,145],"silica, about half"],[.5,[300,145],"alumina"],[.9,[330,280],"small amounts"]],
[[0,[135,165],"silica: strength"],[.5,[400,165],"alumina: plasticity"],[.9,[330,352],"excess effects"]],
[[0,[95,130],"lime: flux"],[.35,[255,130],"iron oxide: red"],[.7,[415,130],"magnesia: yellow"],[.95,[330,410],"remember"]]][st]'''

PTR_EM['graded-aggregates-curves'] = r'''return [
[[0,[290,200],"well graded: smooth S"],[.5,[24,350],"gradation"],[.9,[330,406],"asked: three types"]],
[[0,[150,110],"steep in the coarse sizes"],[.5,[330,225],"flat, few fines"],[.9,[330,376],"drainage uses"]],
[[0,[130,150],"nearly vertical"],[.5,[130,200],"one narrow size range"],[.9,[330,376],"harsh, much paste"]],
[[0,[250,150],"coarse stone"],[.45,[300,170],"flat: missing sizes"],[.8,[400,225],"sand fraction"],[.95,[330,376],"can segregate"]],
[[0,[200,130],"all four curves"],[.5,[330,100],"legend"],[.9,[330,388],"best for concrete"]]][st]'''

PTR_EM['short-notes-apr2023'] = r'''return [
[[0,[110,215],"penetration test"],[.45,[365,205],"road layers"],[.85,[330,360],"uses"]],
[[0,[165,175],"the kiln"],[.45,[410,190],"temperature up, humidity down"],[.85,[330,336],"other methods"]],
[[0,[260,170],"glossy transparent film"],[.5,[330,326],"oil, spirit, water varnish"],[.9,[330,378],"uses"]],
[[0,[GX0+120,GY1+80],"ductile: long plastic range"],[.5,[GX0+90,GY1+30],"brittle: sudden break"],[.9,[330,378],"examples"]],
[[0,[250,118],"layers at right angles"],[.5,[250,230],"odd number of plies"],[.9,[330,398],"uses"]]][st]'''

PTR_EM['aggregate-blend-specification'] = r'''return [
[[0,[100,126],"three specified sieves"],[.5,[24,260],"find the proportions"],[.9,[24,330],"dash = 100 %"]],
[[0,[120,110],"proportions add up to one"],[.4,[120,210],"2.36 mm equation"],[.75,[120,260],"9.5 mm equation"],[.95,[120,310],"25 mm: the check"]],
[[0,[100,172],"c = 0.5"],[.45,[120,284],"a = 0.214, b = 0.286"],[.85,[120,366],"ratio 3 : 4 : 7"]],
[[0,[126,94],"25 mm: 97.93 %"],[.4,[203,200],"9.5 mm: 45 %"],[.75,[315,278],"2.36 mm: 6 %"],[.95,[330,378],"specification met"]],
[[0,[150,130],"cumulative retained"],[.5,[330,250],"add them up"],[.9,[24,376],"FM = 6.46"]]][st]'''

PTR_EM['aci-mix-design-column'] = r'''return [
[[0,[95,135],"the column"],[.4,[250,140],"the given data"],[.8,[250,330],"the chain of steps"]],
[[0,[24,86],"required average strength"],[.5,[200,205],"w/c from Table 2: 0.416"],[.9,[330,348],"0.40 governs"]],
[[0,[290,111],"179 kg/m3 from Table 4"],[.35,[290,145],"10 % less water"],[.65,[290,191],"cement = water / w/c"],[.9,[330,288],"admixture"]],
[[0,[130,260],"0.68 m3 of coarse aggregate"],[.5,[330,230],"dry-rodded"],[.9,[330,330],"1122 kg"]],
[[0,[100,138],"water, cement, coarse, air"],[.5,[420,138],"sand fills the rest"],[.9,[330,350],"688 kg"]],
[[0,[100,110],"strength"],[.35,[100,202],"aggregates"],[.65,[100,248],"water, cement, admixture"],[.9,[100,294],"mix ratio"]]][st]'''
