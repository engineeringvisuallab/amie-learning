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

'o24-altitudes-concurrent': r'''
const t=performance.now()/2000,A=[1.8*Math.sin(t),4],B=[-3,0],C=[4,0],dd=(u,v)=>u[0]*v[0]+u[1]*v[1],sb=(u,v)=>[u[0]-v[0],u[1]-v[1]],CB=sb(C,B),CA=sb(C,A),d1=dd(CB,A),d2=dd(CA,B),dt=CB[0]*CA[1]-CB[1]*CA[0],H=[(d1*CA[1]-CB[1]*d2)/dt,(CB[0]*d2-CA[0]*d1)/dt],md=(u,v)=>[(u[0]+v[0])/2,(u[1]+v[1])/2],mA=md(A,H),mB=md(B,H);
return [
[[0,P2(A[0],A[1]),"vertex A"],[.3,P2(-3,0),"vertex B"],[.6,P2(4,0),"vertex C"]],
[[0,P2(H[0],H[1]),"O: where the lines from A and B meet"]],
[[0,P2(mA[0],mA[1]),"OA is perpendicular to BC"]],
[[0,P2(mB[0],mB[1]),"OB is perpendicular to CA"]],
[[0,P2(4,0),"the line from C"],[.6,P2(H[0],H[1]),"passes through O"]]][st]''',

'o24-plane-unit-normal': r'''
const a=[4,3,-1],b=[2,-6,-3],n=[3/7,-2/7,6/7];
return [
[[0,P3(a),"a"],[.4,P3(b),"b"],[.8,P3(O),"both start at one point"]],
[[0,P3(ad(a,b)),"a and b span a flat plane"],[.6,[300,108],"a \u00d7 b = (\u221215, 10, \u221230)"]],
[[0,P3(sc(n,5)),"n: straight out of the plane, length 1"]],
[[0,P3(a),"a"],[.4,P3(b),"b"],[.8,[300,108],"cos\u03b8 = \u22121/\u221a26: \u03b8 \u2248 101.3\u00b0"]],
[[0,P3(sc(n,5)),"\u00b1(3i \u2212 2j + 6k)/7"],[.6,P3(ad(a,b)),"angle \u2248 101.3\u00b0"]]][st]''',

'o24-tetrahedron-volume': r'''
const A=[2,-1,-3],B=[4,1,3],C=[3,2,-1],D=[1,4,2];
return [
[[0,P3(A),"corner A"],[.4,P3(B),"B"],[.6,P3(C),"C"],[.8,P3(D),"D"]],
[[0,P3(ad(A,sc(ad(B,sc(A,-1)),.5))),"AB = (2, 2, 6)"],[.35,P3(ad(A,sc(ad(C,sc(A,-1)),.5))),"AC = (1, 3, 2)"],[.7,P3(ad(A,sc(ad(D,sc(A,-1)),.5))),"AD = (\u22121, 5, 5)"]],
[[0,P3(C),"AC \u00d7 AD is at 90\u00b0 to both"],[.5,[300,108],"= (5, \u22127, 8)"]],
[[0,P3(B),"AB \u00b7 (AC \u00d7 AD) = 44"]],
[[0,P3([2.5,1.5,.25]),"the tetrahedron: V = 44/6 = 22/3"]]][st]''',

'o24-moment-three-forces': r'''
const B=[1,-2,0],A=[0,1,2],F1=[1,2,-3],F2=[2,3,4],F3=[-1,-1,1],F=[2,4,2],M=[-2,6,-10],h=(u,v,k)=>[u[0]+v[0]*k,u[1]+v[1]*k,u[2]+v[2]*k];
return [
[[0,P3(B),"B: the point we turn about"],[.3,P3(A),"A: all three forces act here"],[.6,P3(h(A,F2,1)),"three forces"]],
[[0,P3(h(A,F,1)),"F = F1 + F2 + F3 = (2, 4, 2)"]],
[[0,P3(h(B,[-1,3,2],.5)),"r: from B to A"]],
[[0,P3(h(B,M,.5)),"M = r \u00d7 F, at 90\u00b0 to r and F"]],
[[0,P3(h(B,M,.5)),"size \u221a140 \u2248 11.83"]]][st]''',

'o24-work-force-path': r'''
const P=[3,2,-1],Q=[2,-1,4],F=[4,-3,2],d=[-1,-3,5],h=(u,v,k)=>[u[0]+v[0]*k,u[1]+v[1]*k,u[2]+v[2]*k];
return [
[[0,P3(P),"start P"],[.4,P3(Q),"end Q"],[.8,P3(h(P,F,1)),"the force F"]],
[[0,P3(h(P,d,.5)),"d = Q \u2212 P = (\u22121, \u22123, 5)"]],
[[0,P3(h(P,d,3/7)),"only this part of F does work"],[.6,[300,108],"F \u00b7 d = \u22124 + 9 + 10"]],
[[0,P3(h(P,d,3/7)),"work done = 15"]]][st]''',

'o24-direction-cosines-right-angle': r'''
const d1=[1,-2,-2],d2=[2,-1,2];
return [
[[0,P3(O),"two lines through O"],[.5,[300,108],"2l + 2m \u2212 n = 0  and  mn + nl + lm = 0"]],
[[0,[300,108],"n = 2l + 2m, put in the second rule"]],
[[0,[300,108],"(2l + m)(l + 2m) = 0"]],
[[0,P3(sc(d1,1.6)),"case 1: 1 : \u22122 : \u22122"],[.55,P3(sc(d2,1.6)),"case 2: 2 : \u22121 : 2"]],
[[0,P3(sc(nrm(d1),1.2)),"first line"],[.4,P3(sc(nrm(d2),1.2)),"second line"],[.75,P3(ad(sc(nrm(d1),1.2),sc(nrm(d2),1.2))),"cos\u03b8 = 0: 90\u00b0"]]][st]''',

'o24-line-parallel-to-planes-intersection': r'''
const n1=[3,2,-1],n2=[1,-2,-2],d=[-6,5,-8],P=[1,2,4],h=(u,v,k)=>[u[0]+v[0]*k,u[1]+v[1]*k,u[2]+v[2]*k];
return [
[[0,[300,108],"two planes meet along a ridge"],[.6,P3(P),"the point (1, 2, 4)"]],
[[0,P3(sc(n1,.9)),"normal of plane (1)"],[.5,P3(sc(n2,.9)),"normal of plane (2)"]],
[[0,P3(sc(d,.35)),"d = n1 \u00d7 n2: 90\u00b0 to both normals"],[.6,[300,108],"d = (\u22126, 5, \u22128)"]],
[[0,P3(P),"the line passes through here"],[.5,P3(h(P,d,.3)),"parallel to d"],[.85,P3(h(P,d,-.3)),"direction ratios \u22126, 5, \u22128"]]][st]''',

'o24-plane-through-line-parallel-line': r'''
const P1=[1,-3,-1],d1=[3,4,2],d2=[2,-3,5],N=[26,-11,-17],h=(u,v,k)=>[u[0]+v[0]*k,u[1]+v[1]*k,u[2]+v[2]*k];
return [
[[0,P3(P1),"the first line passes through P"],[.45,P3(h(P1,d1,1.2)),"direction d1"],[.8,P3(sc(d2,.8)),"second line: direction d2"]],
[[0,P3(h(P1,d1,.6)),"d1 lies in the plane"],[.5,P3(sc(d2,.8)),"d2 is parallel to the plane"]],
[[0,P3(h(P1,N,.1)),"N = d1 \u00d7 d2: 90\u00b0 to both"],[.6,[300,108],"N = (26, \u221211, \u221217)"]],
[[0,P3(P1),"the plane passes through P"],[.5,P3(h(P1,[1,3,0],1)),"26x \u2212 11y \u2212 17z \u2212 109 = 0"]],
[[0,P3(h(P1,N,.1)),"N \u00b7 d1 = 0 and N \u00b7 d2 = 0"]]][st]''',
}
