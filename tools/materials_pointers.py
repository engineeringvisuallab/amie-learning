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
