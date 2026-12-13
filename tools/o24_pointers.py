#!/usr/bin/env python3
"""Teacher's-pointer targets for the October 2024 lessons (o24-*).
Same format as PTRS in tools/add_ui.py: for each step a list of [fraction_of_step, [x, y], "label"];
P2(x, y) = graph coordinates, plain [px, py] = canvas pixels (top strip y < 120 is free for notes).
tools/build_oct2024_lessons.py reads PTR_O24 and passes it to add_ui.patch(). add_ui.py itself is NOT changed or run."""

PTR_O24 = {
'o24-continuity-joint': r'''
return [
[[0,P2(.5,1.5),"piece 1: y = 5x \u2212 1"],[.5,P2(1.6,10.24),"piece 2: y = 4x\u00b2"],[.85,P2(1,4),"the joint, x = 1"]],
[[0,P2(1,4),"f(1) = 4"],[.4,P2(.8,3),"left limit = 4"],[.7,P2(1.2,5.76),"right limit = 4"]],
[[0,P2(.7,2.5),"slope from the left: 5"],[.5,P2(1.3,6.76),"slope from the right: 8"],[.85,P2(1,4),"the slopes differ: a corner"]],
[[0,P2(1,4),"continuous, but not differentiable"]]][st]''',

'o24-leibnitz-xcoslog': r'''
const Fn=x=>x*Math.cos(Math.log(x));
return [
[[0,P2(2,Fn(2)),"the curve y = x cos(ln x)"],[.6,[300,108],"Leibnitz: derivative of a product"]],
[[0,P2(3,Fn(3)),"differentiate once"],[.6,[300,108],"x y1 = y \u2212 x sin(ln x)"]],
[[0,P2(6,Fn(6)),"differentiate again"],[.6,[300,108],"the sine term disappears"]],
[[0,P2(9,Fn(9)),"apply Leibnitz n times"],[.6,[300,108],"the expression equals zero"]]][st]''',

'o24-log-derivative': r'''
const Fn=x=>x/(1+Math.log(x));
return [
[[0,P2(2,Fn(2)),"the curve of y"],[.6,[300,108],"take logs: y ln x = x \u2212 y"]],
[[0,P2(3,Fn(3)),"y = x / (1 + ln x)"]],
[[0,P2(1,Fn(1)),"at x = 1 the slope is ln 1 = 0"],[.55,P2(4,Fn(4)),"after that the slope is positive"]]][st]''',

'o24-rolle-exp': r'''
const Fn=x=>x*(x+3)*Math.exp(-x/2);
return [
[[0,P2(-3,0),"starts at height 0"],[.5,P2(0,0),"ends at height 0"],[.85,P2(-1.5,Fn(-1.5)),"a smooth curve in between"]],
[[0,P2(-3,0),"f(\u22123) = 0"],[.5,P2(0,0),"f(0) = 0: equal ends"]],
[[0,P2(-2,Fn(-2)),"the flat point: c = \u22122"],[.6,[300,108],"f\u2032(c) = 0"]],
[[0,P2(-2,Fn(-2)),"c = \u22122 is inside (\u22123, 0)"]]][st]''',

'o24-series-sin': r'''
const Fn=x=>Math.sin(Math.PI/4+x);
return [
[[0,P2(0,Fn(0)),"expand about x = 0"],[.6,P2(2,Fn(2)),"the curve we want to copy"]],
[[0,P2(0,Fn(0)),"f(0) = 1/\u221a2"],[.5,[300,108],"signs repeat: + + \u2212 \u2212"]],
[[0,P2(1,Fn(1)),"a sum of simple powers"],[.6,P2(-2,Fn(-2)),"it copies the curve near 0"]]][st]''',

'o24-limit-xlnsin': r'''
const G=x=>x*Math.log(Math.sin(x));
return [
[[0,P2(.05,G(.05)),"x tends to 0 from the right"],[.6,[300,108],"0 \u00d7 \u221e: rewrite as a fraction"]],
[[0,P2(.3,G(.3)),"differentiate top and bottom"],[.6,[300,108],"cot x / (\u22121/x\u00b2)"]],
[[0,P2(.02,G(.02)),"the curve goes to 0"]]][st]''',

'o24-euler-atan': r'''
const F=t=>0.567*t*t;
return [
[[0,P2(1,F(1)),"along one ray, tan u = g t\u00b2"],[.6,P2(2.5,F(2.5)),"t is the scale of the point"]],
[[0,P2(1,F(1)),"scale t = 1"],[.5,P2(2,F(2)),"scale t = 2: four times higher"],[.85,[300,108],"degree 2: value \u00d7 t\u00b2"]],
[[0,P2(1.5,F(1.5)),"x f_x + y f_y = t \u00d7 slope"],[.6,P2(.75,0),"tangent meets the axis at t/2"],[.9,[300,108],"t \u00d7 slope = 2f"]],
[[0,P2(1.5,F(1.5)),"f = tan u"],[.6,[300,108],"sec\u00b2u (x u_x + y u_y) = 2 tan u"]],
[[0,P2(2.5,F(2.5)),"x u_x + y u_y = sin 2u"]]][st]''',

'o24-max-min-cubic': r'''
const F=x=>x*x*x-3*x*x+x-2,xm=1-Math.sqrt(6)/3,xn=1+Math.sqrt(6)/3;
return [
[[0,P2(0,F(0)),"f(x) = x\u00b3 \u2212 3x\u00b2 + x \u2212 2"],[.5,P2(xm,F(xm)),"a hilltop"],[.8,P2(xn,F(xn)),"a dip"]],
[[0,P2(xm,F(xm)),"slope zero here"],[.5,P2(xn,F(xn)),"and here"],[.85,[300,108],"f\u2032(x) = 3x\u00b2 \u2212 6x + 1 = 0"]],
[[0,P2(xm,F(xm)),"f\u2033 < 0: bends down, a maximum"],[.55,P2(xn,F(xn)),"f\u2033 > 0: bends up, a minimum"]],
[[0,P2(xm,F(xm)),"maximum \u2248 \u22121.911"],[.55,P2(xn,F(xn)),"minimum \u2248 \u22124.089"]],
[[0,P2(.4,F(.4)),"x < 1: concave downward"],[.55,P2(2.4,F(2.4)),"x > 1: concave upward"]],
[[0,P2(1,-3),"point of inflection (1, \u22123)"]]][st]''',

'o24-orthogonal-conics': r'''
const X1=Math.sqrt(15.625),Y1=Math.sqrt(3.375);
return [
[[0,P2(-3,2.4),"curve (1): an ellipse"],[.45,P2(-4.5,Math.sqrt(6*(20.25/10-1))),"curve (2): a hyperbola"],[.85,P2(X1,Y1),"they cross at P"]],
[[0,P2(X1,Y1),"P lies on both curves"],[.6,[300,108],"subtract (1) \u2212 (2): equation (3)"]],
[[0,P2(X1-1.8,Y1+1.8*.7746),"slope of curve (1) at P"],[.55,P2(X1+1.2,Y1+1.2*1.291),"slope of curve (2) at P"]],
[[0,P2(X1,Y1),"tangents at 90\u00b0: m1 \u00d7 m2 = \u22121"],[.6,[300,108],"a a1 x\u00b2 + b b1 y\u00b2 = 0"]],
[[0,[300,108],"eliminate x\u00b2 and y\u00b2"],[.6,P2(X1,Y1),"the crossing is a right angle"]],
[[0,P2(4,0),"both curves share the foci (\u00b14, 0)"],[.6,[300,108],"1/a \u2212 1/b = 1/a1 \u2212 1/b1"]]][st]''',

'o24-cardioid-curvature': r'''
const R=t=>1-Math.cos(t),th=Math.PI+1.5*Math.sin(performance.now()/1500),p=[R(th)*Math.cos(th),R(th)*Math.sin(th)];
return [
[[0,P2(0,0),"the cusp, pole O"],[.4,P2(-2,0),"farthest point: r = 2a"],[.8,P2(p[0],p[1]),"a point P(r, \u03b8) moves along"]],
[[0,P2(p[0],p[1]),"r changes with \u03b8"],[.6,[300,108],"r1 = a sin\u03b8,  r2 = a cos\u03b8"]],
[[0,P2(p[0],p[1]),"r\u00b2 + r1\u00b2 = 2ar"]],
[[0,P2(p[0],p[1]),"r\u00b2 + 2r1\u00b2 \u2212 r r2 = 3ar"]],
[[0,P2(p[0],p[1]),"the circle that hugs the curve here"],[.6,[300,108],"\u03c1 = (2/3)\u221a(2ar)"]]][st]''',

'o24-asymptotes-cubic': r'''
return [
[[0,P2(3.2,3.2),"the curve runs off to infinity"],[.6,P2(-3,3),"and on this side too"]],
[[0,P2(2.5,2.5),"slope m = 1 (once)"],[.5,P2(2.5,-2.5),"slope m = \u22121 (twice)"],[.85,[300,108],"\u03c6\u2083(m) = (1 + m)\u00b2(1 \u2212 m)"]],
[[0,P2(3.4,3.4),"asymptote y = x  (c = 0)"]],
[[0,P2(-2.3,3.3),"y = \u2212x + 1  (c = 1)"],[.5,P2(2.3,-3.3),"y = \u2212x \u2212 1  (c = \u22121)"],[.85,[300,108],"2c\u00b2 \u2212 2 = 0"]],
[[0,P2(3.4,3.4),"y = x"],[.35,P2(3.4,-2.4),"x + y = 1"],[.7,P2(2.3,-3.3),"x + y = \u22121"]]][st]''',
}
