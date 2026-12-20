"""Teacher's-pointer targets for the Mathematics-II lessons (PTR_M2). Same format as PTRS in tools/add_ui.py:
for each step a list of [fraction_of_step, [x, y], "label"] in canvas pixels (520 x 520). Helpers: P2(x, y) = graph coordinates."""
PTR_M2 = {}

PTR_M2['integral-sqrt-quadratic'] = r'''return [
[[0,[40,36],"the fraction to integrate"],[.5,P2(XM(),fF(XM())),"its height f(x)"],[.9,P2(XM()*.5,fF(XM()*.5)*.4),"area under the curve"]],
[[0,[40,36],"divide the numerator"],[.4,P2(XM(),g1(XM())),"orange piece"],[.8,P2(XM(),h1(XM())),"red piece"]],
[[0,[40,36],"I1: substitute u"],[.5,P2(XM(),I1(XM())),"the integral I1"],[.9,P2(XM(),g1(XM())),"slope = orange height"]],
[[0,[40,60],"I2: standard form"],[.5,P2(XM(),I2(XM())),"minus 3 ln(...)"],[.9,P2(XM(),h1(XM())),"slope = red height"]],
[[0,[40,36],"I = I1 - 3 I2"],[.5,P2(XM(),FF(XM())),"the sum curve"],[.9,[40,84],"always add + C"]],
[[0,[40,36],"differentiate the answer"],[.5,P2(XM(),FF(XM())),"slope of the answer"],[.9,P2(XM(),fF(XM())),"same height: correct"]]][st]'''
