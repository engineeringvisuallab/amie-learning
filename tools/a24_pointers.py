#!/usr/bin/env python3
"""Teacher's-pointer targets for the April 2024 lessons (a24-*). Same format as tools/o24_pointers.py.
Notes with no spot on the figure use [300,108]."""

PTR_A24 = {
'a24-continuity-three-pieces': r'''
const Fn=x=>x<=1?5*x-4:x<=2?4*x*x-3*x:3*x+4;
return [
[[0,P2(.5,-1.5),"piece 1: 5x \u2212 4"],[.3,P2(1.5,Fn(1.5)),"piece 2: 4x\u00b2 \u2212 3x"],[.6,P2(2.6,Fn(2.6)),"piece 3: 3x + 4"],[.85,P2(2,10),"the point x = 2"]],
[[0,P2(2,10),"f(2) = 10"],[.4,P2(1.8,Fn(1.8)),"left limit = 10"],[.7,P2(2.2,Fn(2.2)),"right limit = 10"]],
[[0,P2(1.7,Fn(1.7)),"slope from the left: 13"],[.5,P2(2.4,Fn(2.4)),"slope from the right: 3"],[.85,P2(2,10),"different slopes: a corner"]],
[[0,P2(2,10),"continuous, not differentiable"],[.6,P2(1,1),"smooth join at x = 1"]]][st]''',

'a24-leibnitz-sin-arcsin': r'''
const Fn=x=>Math.sin(3*Math.asin(x));
return [
[[0,P2(.5,Fn(.5)),"y = sin(m sin\u207b\u00b9x)"],[.6,[300,108],"Leibnitz: derivative of a product"]],
[[0,P2(.3,Fn(.3)),"differentiate once"],[.6,[300,108],"\u221a(1\u2212x\u00b2) y1 = m cos(m sin\u207b\u00b9x)"]],
[[0,P2(-.6,Fn(-.6)),"differentiate again"],[.6,[300,108],"(1\u2212x\u00b2)y2 \u2212 x y1 + m\u00b2y = 0"]],
[[0,P2(.8,Fn(.8)),"apply Leibnitz n times"],[.6,[300,108],"three terms, two terms, one term"]],
[[0,P2(0,0),"the expression equals zero"]]][st]''',

'a24-cycloid-derivative': r'''
const X=t=>t-Math.sin(t),Y=t=>1-Math.cos(t),tt=Math.PI+2.2*Math.sin(performance.now()/1500);
return [
[[0,P2(0,0),"the wheel starts to roll"],[.5,P2(Math.PI,2),"top of the arch"],[.85,P2(X(tt),Y(tt)),"the moving point"]],
[[0,P2(X(tt),Y(tt)),"dx/dt = a(1 \u2212 cos t)"],[.6,[300,108],"dy/dt = a sin t"]],
[[0,P2(X(tt),Y(tt)),"dy/dx = (dy/dt) / (dx/dt)"],[.6,[300,108],"= cot(t/2)"]],
[[0,P2(X(tt),Y(tt)),"the tangent has slope cot(t/2)"]]][st]''',

'a24-cauchy-mvt': r'''
const f=x=>x*x-2*x+3,g=x=>x*x*x-7*x*x+26*x-5,cc=(-13+Math.sqrt(181))/6;
return [
[[0,P2(g(-1),f(-1)),"start: x = \u22121"],[.5,P2(g(1),f(1)),"end: x = 1"],[.85,[300,108],"f along up, g along the side"]],
[[0,[300,108],"f and g are polynomials: smooth"],[.6,P2(g(0),f(0)),"g\u2032 is never zero"]],
[[0,P2(g(-1),f(-1)),"f: 6, g: \u221239"],[.4,P2(g(1),f(1)),"f: 2, g: 15"],[.8,P2((g(-1)+g(1))/2,(f(-1)+f(1))/2),"chord slope = \u22122/27"]],
[[0,P2(g(cc),f(cc)),"c: tangent parallel to the chord"],[.6,[300,108],"3c\u00b2 + 13c \u2212 1 = 0"]],
[[0,P2(g(cc),f(cc)),"c \u2248 0.0756, inside (\u22121, 1)"]]][st]''',

'a24-limit-power-infinity': r'''
const G=x=>Math.pow(x+Math.exp(x),2/x);
return [
[[0,P2(1.5,G(1.5)),"the curve for small x"],[.5,P2(12,G(12)),"it levels off"],[.85,P2(7,Math.E*Math.E),"at what height?"]],
[[0,[300,108],"ln L = lim 2 ln(x + e^x) / x"]],
[[0,[300,108],"differentiate top and bottom"],[.6,P2(10,Math.E*Math.E),"the ratio tends to 2"]],
[[0,P2(10,Math.E*Math.E),"ln L = 2, so L = e\u00b2 \u2248 7.389"]]][st]''',
}
