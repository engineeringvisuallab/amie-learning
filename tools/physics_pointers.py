"""Teacher's-pointer targets for the Physics lessons (PTR_PHY). Same format as PTRS in tools/add_ui.py:
for each step a list of [fraction_of_step, [x, y], "label"] in canvas pixels (520 x 520)."""
PTR_PHY = {}

PTR_PHY['kinetic-theory-molecule-energy'] = r'''return [
[[0,[100,175],"a gas in a closed box"],[.6,[60,215],"molecules fly at random"]],
[[0,[276,70],"the assumptions"],[.5,[60,215],"tiny, random, elastic"]],
[[0,[100,175],"one molecule, speed u"],[.5,[244,151],"it hits the wall"],[.8,[100,356],"momentum change 2mu"]],
[[0,[100,215],"many hits = one push"],[.5,[150,330],"add all the u squared"],[.9,[276,112],"pressure P = F / area"]],
[[0,[100,215],"no direction is special"],[.5,[200,350],"three equal parts"],[.9,[276,91],"PV = 1/3 m N c2"]],
[[0,[276,70],"compare with PV = NkT"],[.5,[276,112],"mean K.E. = 3/2 kT"],[.9,[TX(300),EY(EE(300))],"a straight line"]],
[[0,[276,70],"E = 3/2 k T"],[.5,[TX(305),EY(EE(305))],"305 K: 6.31e-21 J"],[.9,[276,133],"answer with unit"]]][st]'''

PTR_PHY['carnot-engine-efficiency'] = r'''return [
[[0,[100,70],"the hot source"],[.5,[100,215],"the engine"],[.9,[100,415],"the cold sink"]],
[[0,[100,140],"engine needs a sink"],[.5,[100,300],"no sink: impossible"],[.9,[24,478],"Q = dU + W"]],
[[0,[100,120],"Q1 taken in"],[.4,[300,215],"W = work done"],[.8,[100,330],"Q2 thrown away"]],
[[0,[PX(1),PY(K1)],"A: start"],[.3,[PX(VB),PY(PB)],"B"],[.6,[PX(VC),PY(PC)],"C"],[.85,[PX(VD),PY(PD)],"D"]],
[[0,[290,70],"heat = work"],[.5,[PX(VB),PY(0)],"volumes V1, V2"],[.9,[290,150],"the ratios are equal"]],
[[0,[290,70],"divide Q2 by Q1"],[.5,[290,110],"the efficiency"],[.9,[RX(.5),EY(.5)],"a straight line"]],
[[0,[100,120],"Q1 = 1250 Cal"],[.5,[100,330],"Q2 = ?"],[.9,[300,215],"W = 297.6 Cal"]]][st]'''
