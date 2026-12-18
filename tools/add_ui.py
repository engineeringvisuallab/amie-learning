#!/usr/bin/env python3
"""Adds the shared lesson UI to every lesson page (idempotent).
- links assets/lesson-ui.css and assets/lesson-ui.js (stage layout, rising answer board, teacher's pointer)
- inserts PTR(step): where the teacher's pointer goes at each step (list of [fraction_of_step, [x, y], "label"]).
Helpers inside PTR: P2(x, y) for 2D graph coordinates, P3(p) for 3D points (written P2/P3 here, converted to g2/g3 on insert), qa(a, b) add, qs(a, k) scale.
Run after tools/build_2026_lessons.py:  python3 tools/add_ui.py"""
import os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

PTRS = {
# ------------------------------------------------------------------ older lessons
'optimization-wire': r'''
const x=+sl.value,X=v=>50+v/12*440,Y=v=>560-(v-4)/8*230,r=x/(2*Math.PI),s=(12-x)/4,cut=[20+x*40,40];
return [
[[0,cut,"the cut point"],[.4,[120,180],"this piece: a circle"],[.7,[340,180],"this piece: a square"],[.9,[X(x),Y(A(x))],"total area"]],
[[0,[20+x*20,40],"x inches for the circle"],[.55,[20+(x+12)*20,40],"12 - x for the square"]],
[[0,[120,180],"circle: r = x / 2\u03c0"],[.6,[120+r*20,180],"area = x\u00b2 / 4\u03c0"]],
[[0,[340,180],"square: side = (12 - x)/4"],[.6,[340+s*10,180],"area = (12 - x)\u00b2 / 16"]],
[[0,[X(0),Y(A(0))],"all square: 9"],[.45,[X(12),Y(A(12))],"all circle: 11.46"],[.85,[X(x),Y(A(x))],"total area A(x)"]],
[[0,[X(xmin),Y(A(xmin))],"slope is zero: flat point"],[.6,[X(xmin),Y(A(xmin))+30],"x = 5.28 in"]],
[[0,[X(xmin),Y(A(xmin))],"bowl shape: a minimum, 5.04"]],
[[0,[X(0),Y(A(0))],"end point: 9"],[.4,[X(12),Y(A(12))],"end point: 11.46 is the maximum"],[.8,[120,180],"whole wire as a circle"]]][st]''',
'vectors-moment': r'''
const h=p=>[p[0]/2,p[1]/2,p[2]/2];
return [
[[0,P3(O),"P: the pivot"],[.35,P3(A),"A: force 1 acts here"],[.7,P3(B),"B: force 2 acts here"]],
[[0,P3(h(A)),"r1: from P to A"],[.5,P3(h(B)),"r2: from P to B"]],
[[0,P3(M1),"M1 = r1 \u00d7 F1: at right angles to both"]],
[[0,P3(M2),"M2 = r2 \u00d7 F2"]],
[[0,P3(qa(M1,M2)),"M2 moved to the tip of M1"],[.6,P3(M),"total moment M"]],
[[0,P3(M),"size of M = \u221a7629 \u2248 87.35"]]][st]''',
'vectors-torque-axis': r'''
return [
[[0,P3(O),"P: on the hinge line"],[.3,P3(d),"Q: the line goes this way"],[.6,P3(AA),"A: the push acts here"]],
[[0,P3(AA),"force acts at A"],[.5,P3(qa(AA,FF)),"F points along (1, 1, 1)"]],
[[0,P3(qs(AA,.5)),"r: from P to A"]],
[[0,P3(TAU),"torque about P = r \u00d7 F"]],
[[0,P3(qs(d,1.5)),"the axis line PQ"],[.6,P3(NV),"n: unit direction of the axis"]],
[[0,P3(COMP),"only this small part turns it about the line"],[.6,P3(TAU),"the rest is taken by the supports"]]][st]''',
'planes-skew-lines': r'''
return [
[[0,P3(L1[1]),"line A: one pipe"],[.4,P3(L2[1]),"line B: the other pipe"],[.8,P3(qs(qa(C1,C2),.5)),"they never meet"]],
[[0,P3(P1),"P1 on line A"],[.35,P3(qa(P1,qs(D1,.5))),"direction d1"],[.6,P3(P2),"P2 on line B"],[.85,P3(qa(P2,qs(D2,.5))),"direction d2"]],
[[0,P3(qa(C1,qs(nh,2.6))),"n = d1 \u00d7 d2: at right angles to both"]],
[[0,P3(P1),"start at P1"],[.6,P3(P2),"join to P2: a slanted arrow"]],
[[0,P3(qa(P1,PR)),"projection of P1P2 on n"],[.6,P3(P2),"dashed: meets it at 90\u00b0"]],
[[0,P3(qs(qa(C1,C2),.5)),"closest approach = 1/\u221a6"]]][st]''',
'plane-perpendicular': r'''
return [
[[0,P3(qa(LP,qs(ND,3))),"the ridge where the slopes meet"],[.5,P3(Q1),"roof slope A"],[.8,P3(Q2),"roof slope B"]],
[[0,P3(O),"the chosen point (-1, 3, 2)"],[.5,P3(qa(Q1,qs(nrm(n1),2))),"normal of A"],[.85,P3(qa(Q2,qs(nrm(n2),2))),"normal of B"]],
[[0,P3(qs(ND,3)),"N: at right angles to both normals"],[.6,P3(qs(ND,-4)),"it lies along the ridge"]],
[[0,P3(O),"the new plane passes through the point"],[.6,P3(qs(ND,3)),"standing across the ridge"]],
[[0,P3(O),"2x - 4y + 3z + 8 = 0"]],
[[0,P3(qs(ND,3)),"normal (2, -4, 3): perpendicular to both"],[.6,P3(O),"and the point fits"]]][st]''',
'partial-derivatives': r'''
const lam=1.8*Math.sin(performance.now()/1100),pt=qs([1,1,1],lam);
return [
[[0,P3(pt),"the point slides along the diagonal"],[.5,P3(qs([1,1,1],-3)),"x, y, z all change together"],[.8,[150,72],"but u stays the same"]],
[[0,[150,48],"r, s, t: the differences"],[.5,P3(pt),"they never change as it slides"]],
[[0,P3(pt),"x moves: only s and t feel it"]],
[[0,P3(pt),"y: r and t.   z: r and s"]],
[[0,[150,96],"the terms cancel in pairs"],[.6,P3(qa(pt,GR)),"gradient of u"]],
[[0,P3(qa(pt,qs([1,1,1],1.2))),"moving along the diagonal"],[.5,P3(qa(pt,GR)),"gradient: at 90\u00b0 to the diagonal"],[.85,[150,72],"u never changes: rate = 0"]]][st]''',
'euler-homogeneous': r'''
const t=1+.9*Math.sin(performance.now()/1100),pt=qs(PP,t),GX2=v=>300+v/2*200,GY2=v=>500-Math.min(v,12)/12*120;
return [
[[0,P3(pt),"zooming: the point moves along a ray"],[.5,P3(qs(PP,2)),"farther from the origin"],[.8,P3(qs(PP,.3)),"closer to the origin"]],
[[0,[GX2(1),GY2(U0)],"value after zooming by t"],[.5,[GX2(1.6),GY2(U0*2.56)],"n = 2 grows fastest"],[.8,[GX2(1.6),GY2(U0*1.6)],"n = 1 grows steadily"]],
[[0,[GX2(1.2),GY2(U0)],"n = 0: flat, u does not change"],[.6,P3(pt),"same u all along the ray"]],
[[0,[150,50],"u = x/y + y/z + z/x"]],
[[0,[150,50],"each term cancels: the sum is 0"]],
[[0,[GX2(1),GY2(U0)],"slope at t = 1 is n times u"],[.6,[GX2(1.4),GY2(U0)],"flat, because n = 0"]]][st]''',
'taylor-series': r'''
const GX=x=>34+(x+1)/5.5*460,GY=y=>460-(y+1.6)/3.2*330,xd=A0+1.7*Math.sin(performance.now()/1400);
return [
[[0,[GX(A0),GY(1)],"top of the wave, x = \u03c0/2"],[.5,[GX(xd),GY(Math.sin(xd))],"the moving dot"],[.8,[150,28],"true value vs the copy"]],
[[0,[GX(A0),GY(1)],"first term: a flat line at 1"],[.6,[GX(0),GY(1)],"too flat away from the top"]],
[[0,[GX(A0),GY(1)],"sin x gives 1"],[.35,[GX(A0),GY(0)],"cos x gives 0"],[.7,[GX(A0),GY(-1)],"-sin x gives -1"]],
[[0,[GX(A0+1),GY(TP[2](1))],"fourth power added"],[.6,[GX(A0-1),GY(TP[2](-1))],"the copy hugs the curve"]],
[[0,[GX(A0+2),GY(TP[4](2))],"more terms"],[.6,[GX(A0-2),GY(TP[4](-2))],"follows the wave farther"]],
[[0,[GX(1.7),GY(Math.sin(1.7))],"x = 1.7"],[.5,[150,52],"gap about 0.00001"]]][st]''',
# ------------------------------------------------------------------ 2D (template) lessons
'continuity-sign': r'''
return [
[[0,P2(-2,-1),"left of home: -1"],[.45,P2(2,1),"right of home: +1"],[.8,P2(0,0),"home, x = 0"]],
[[0,P2(2,1),"x > 0: the value is 1"],[.5,P2(-2,-1),"x < 0: the value is -1"],[.85,P2(0,0),"x = 0: no value"]],
[[0,P2(0,1),"open circle: f(0) is missing"],[.5,P2(0,-1),"missing here too"]],
[[0,P2(-1.5,-1),"left limit = -1"],[.4,P2(1.5,1),"right limit = +1"],[.75,P2(0,0),"they disagree: a jump"]],
[[0,P2(0,0),"no single tangent here"],[.5,P2(2,1),"flat: slope 0"],[.8,P2(-2,-1),"flat: slope 0"]],
[[0,P2(2,1),"y = 1 for x > 0"],[.4,P2(-2,-1),"y = -1 for x < 0"],[.75,P2(0,1),"open circles at 0"]]][st]''',
'leibnitz-atan': r'''
const Y=x=>Math.exp(Math.atan(x)),Y2=x=>Y(x)*(1-2*x)/Math.pow(1+x*x,2);
return [
[[0,P2(-3,Y(-3)),"y = e to the angle"],[.5,P2(3,Y(3)),"it grows to the right"]],
[[0,P2(1,Y(1)),"the curve y"],[.45,P2(1,Y(1)/2),"y1 = y / (1 + x\u00b2)"],[.8,[160,72],"this check stays true"]],
[[0,P2(0,Y(0)),"differentiate n times"],[.6,[160,48],"Leibnitz: three terms survive"]],
[[0,P2(.5,Y(.5)),"each derivative uses the two before"]],
[[0,P2(1,Y(1)),"replace n by n + 1"],[.6,[160,48],"this gives y(n+2)"]],
[[0,P2(1.5,Y2(1.5)),"y2, the second derivative"],[.6,[160,96],"n = 0 check: always 0"]]][st]''',
'derivative-atan-ratio': r'''
const F=x=>Math.atan(2*Math.cos(2*x)/(1+Math.sin(x)));
return [
[[0,P2(1,F(1)),"the curve f"],[.6,P2(2,F(2)),"red line: its slope"]],
[[0,P2(0,F(0)),"f = tan\u207b\u00b9 g"],[.6,[150,26],"f' = g' / (1 + g\u00b2)"]],
[[0,P2(1,F(1)),"g' by the quotient rule"]],
[[0,P2(1.5,F(1.5)),"1 + g\u00b2 over a common bottom"]],
[[0,[150,50],"the formula for f'"],[.6,P2(1,F(1)),"orange curve = f'"]],
[[0,[150,50],"slope by formula"],[.5,[150,74],"slope by numbers: the same"]]][st]''',
'rolle-piecewise': r'''
const Fn=x=>x<=1?x*x+1:3-x;
return [
[[0,P2(0,1),"road starts at height 1"],[.5,P2(2,1),"and ends at height 1"],[.85,P2(1,2),"must there be a flat spot?"]],
[[0,P2(0,1),"f(0) = 1"],[.4,P2(2,1),"f(2) = 1: equal ends"]],
[[0,P2(.9,Fn(.9)),"from the left: height 2"],[.5,P2(1.1,Fn(1.1)),"from the right: height 2"],[.85,P2(1,2),"no break at x = 1"]],
[[0,P2(.7,Fn(.7)),"slope 2"],[.5,P2(1.3,Fn(1.3)),"slope -1"],[.85,P2(1,2),"a sharp corner"]],
[[0,P2(.5,Fn(.5)),"slope 2x: zero only at x = 0"],[.5,P2(1.5,Fn(1.5)),"slope always -1"]],
[[0,P2(1,2),"slope jumps from 2 to -1"],[.6,[150,100],"it skips 0"]]][st]''',
'maclaurin-logistic': r'''
const F=x=>1/(1+Math.exp(-x));
return [
[[0,P2(-4,F(-4)),"starts near 0"],[.5,P2(4,F(4)),"levels off near 1"],[.85,P2(0,.5),"S-curve through (0, 1/2)"]],
[[0,P2(0,.5),"f(0) = 1/2"]],
[[0,P2(0,.5),"slope at 0 is 1/4"],[.5,P2(.4,.5),"second derivative 0, third -1/8"]],
[[0,P2(1,F(1)),"the cubic copy bends with the curve"],[.6,P2(-1,F(-1)),"also on the left"]],
[[0,P2(2,F(2)),"the x\u2075 term widens the match"],[.6,P2(-2,F(-2)),"the copy follows the S shape"]],
[[0,P2(.5,F(.5)),"x = 0.5"],[.6,[150,50],"the gap is tiny"]]][st]''',
'limit-lhopital': r'''
const G=x=>1/Math.log(x-1)-1/(x-2);
return [
[[0,P2(1.6,G(1.6)),"left of x = 2"],[.5,P2(2.4,G(2.4)),"right of x = 2"],[.85,P2(2,.5),"a hole here"]],
[[0,P2(2,.5),"at x = 2 both terms blow up"],[.6,[150,52],"infinity minus infinity"]],
[[0,P2(2,.5),"0/0: differentiate top and bottom"]],
[[0,P2(2,.5),"0/0 again: differentiate again"],[.6,P2(2,.5),"1 / (0 + 2) = 1/2"]],
[[0,P2(1.8,G(1.8)),"from the left"],[.5,P2(2.2,G(2.2)),"from the right"],[.85,P2(2,.5),"both close in on 1/2"]],
[[0,[150,28],"x = 2.01 gives 0.4992"],[.5,P2(2,.5),"x = 1.99 gives 0.5008"]]][st]''',
'tangent-normal-curve': r'''
const Y=x=>(x-7)/((x-2)*(x-3));
return [
[[0,P2(2,0),"wall at x = 2"],[.3,P2(3,0),"wall at x = 3"],[.65,P2(7,0),"we need this crossing"]],
[[0,P2(7,0),"y = 0 gives x = 7"]],
[[0,P2(7,0),"slope y' = 1/20: very gentle"],[.6,P2(9,Y(9)),"almost flat here"]],
[[0,P2(9,(9-7)/20),"tangent: a gentle slope"],[.6,P2(4,(4-7)/20),"touches the curve at (7, 0)"]],
[[0,P2(7.05,-1),"normal: very steep"],[.6,P2(6.95,1),"at right angles to the tangent"]],
[[0,P2(7,0),"two lines cross at 90\u00b0 here"]]][st]''',
'astroid-pedal': r'''
const t=Math.PI/2*(.5+.42*Math.sin(performance.now()/1500)),px=Math.pow(Math.cos(t),3),py=Math.pow(Math.sin(t),3),p=Math.sin(t)*Math.cos(t);
return [
[[0,P2(Math.cos(t),0),"foot of the ladder, on the floor"],[.4,P2(0,Math.sin(t)),"top of the ladder, on the wall"],[.8,P2(px,py),"the curve it sweeps out"]],
[[0,P2(px,py),"x = a cos\u00b3t, y = a sin\u00b3t"]],
[[0,P2(Math.cos(t),0),"the tangent meets the floor here"],[.5,P2(0,Math.sin(t)),"and the wall here"]],
[[0,P2(0,0),"the corner (origin)"],[.5,P2(p*Math.sin(t),p*Math.cos(t)),"p: corner to ladder, at 90\u00b0"]],
[[0,P2(0,0),"the corner"],[.5,P2(px,py),"r: corner to the point"]],
[[0,P2(p*Math.sin(t),p*Math.cos(t)),"p"],[.4,P2(px/2,py/2),"r"],[.8,[150,114],"r\u00b2 + 3p\u00b2 = a\u00b2"]]][st]''',
'asymptotes-cubic': r'''
return [
[[0,P2(5,4),"a branch runs off to the right"],[.5,P2(-5,-4),"another runs to the left"]],
[[0,[150,26],"keep only the highest-degree terms"]],
[[0,P2(-4,3),"asymptote x + y + 1 = 0"],[.6,P2(4,-5),"the curve hugs it far away"]],
[[0,[150,26],"repeated root: use the second formula"],[.6,P2(4,2.5),"two parallel lines appear"]],
[[0,P2(5,3),"x - 2y + 1 = 0"],[.5,P2(5,2),"x - 2y - 1 = 0"]],
[[0,P2(-4,3),"line 1"],[.35,P2(5,3),"line 2"],[.7,P2(5,2),"line 3"]]][st]''',
'midpoints-quadrilateral': r'''
const tm=performance.now(),wb=k=>.17*Math.sin(tm/1000+k),A=[-1.3+wb(0),-.8+wb(1)],B=[1.2+wb(2),-.9+wb(3)],C=[1+wb(4),.9+wb(5)],D=[-.9+wb(6),1+wb(7)],mid=(a,b)=>[(a[0]+b[0])/2,(a[1]+b[1])/2],P=mid(A,B),R=mid(B,C),Q=mid(C,D),S=mid(D,A),M=mid(A,C),Nn=mid(B,D),G=[(A[0]+B[0]+C[0]+D[0])/4,(A[1]+B[1]+C[1]+D[1])/4],q=p=>P2(p[0],p[1]);
return [
[[0,q(A),"corner A"],[.25,q(B),"B"],[.5,q(C),"C"],[.75,q(D),"D"]],
[[0,q(P),"P: midpoint of AB"],[.25,q(R),"R: midpoint of BC"],[.5,q(Q),"Q: midpoint of CD"],[.75,q(S),"S: midpoint of DA"]],
[[0,q(P),"join P to Q"],[.4,q(Q),""],[.8,q(G),"its midpoint is G"]],
[[0,q(R),"join R to S"],[.4,q(S),""],[.8,q(G),"same midpoint G"]],
[[0,q(M),"M: midpoint of diagonal AC"],[.4,q(Nn),"N: midpoint of diagonal BD"],[.8,q(G),"MN also has midpoint G"]],
[[0,q(G),"G: all three meet and bisect"],[.6,[150,26],"G = average of the four corners"]]][st]''',
# ------------------------------------------------------------------ 3D (template) lessons
'orthonormal-vectors': r'''
const U=[2/3,-2/3,1/3],V=[1/3,2/3,2/3],W3=[2/3,1/3,-2/3],k=3.2;
return [
[[0,P3(qs(U,k)),"u"],[.3,P3(qs(V,k)),"v"],[.6,P3(qs(W3,k)),"w"],[.9,P3([0,0,0]),"three axes from one point"]],
[[0,P3(qs(U,k)),"|u| = 1"],[.33,P3(qs(V,k)),"|v| = 1"],[.66,P3(qs(W3,k)),"|w| = 1"]],
[[0,P3(qs(U,k)),"u"],[.4,P3(qs(V,k)),"v: at 90\u00b0 to u"],[.85,[150,50],"u \u00b7 v = 0"]],
[[0,P3(qs(V,k)),"v"],[.4,P3(qs(W3,k)),"w: at 90\u00b0 to v"],[.85,[150,74],"v \u00b7 w = 0"]],
[[0,P3(qs(W3,k)),"w"],[.4,P3(qs(U,k)),"u: at 90\u00b0 to w"],[.85,[150,98],"w \u00b7 u = 0"]],
[[0,P3(qs(U,k)),"u"],[.25,P3(qs(V,k)),"v"],[.5,P3(qs(W3,k)),"w"],[.8,P3([0,0,0]),"a tilted set of axes"]]][st]''',
'coplanar-unit-vector': r'''
const a=[2,1,-1],b=[1,1,2],cc=[3,2,1],rr=nrm([1,0,-3]),nn=cr(a,b),k=1.2;
return [
[[0,P3(qs(a,k)),"rafter a"],[.3,P3(qs(b,k)),"rafter b"],[.6,P3(qs(cc,k)),"rafter c"]],
[[0,P3(qs(a,k)),"a"],[.3,P3(qs(b,k)),"+ b"],[.6,P3(qs(cc,k)),"= c: all in one flat roof"]],
[[0,P3(qs(a,.6)),"\u03bb a"],[.5,P3(qs(b,.9)),"+ \u03bc b: any direction on the roof"]],
[[0,P3(qs(cc,k)),"c"],[.5,P3(qs(rr,3.2)),"our direction: across c at 90\u00b0"]],
[[0,P3(qs(rr,3.2)),"length of i - 3k is \u221a10"],[.6,P3(qs(rr,1.6)),"divide by it: a unit vector"]],
[[0,P3(qs(rr,3.2)),"it lies in the roof plane"],[.5,P3(qs(nrm(nn),2.6)),"roof normal: also at 90\u00b0"]]][st]''',
'triple-product': r'''
const t=st>=5?1:1+.8*Math.sin(performance.now()/1400),u=[2*t,1,-t*t],v=[1,-2,2],w=[3,0,4],uv=cr(u,v),Mv=cr(uv,w);
return [
[[0,P3(u),"u: changes with t"],[.3,P3(v),"v"],[.6,P3(w),"w"],[.85,P3(qs(Mv,.15)),"red: the final result"]],
[[0,P3(u),"u"],[.3,P3(v),"v"],[.6,P3(w),"w"]],
[[0,P3(qs(uv,.3)),"u \u00d7 v: at 90\u00b0 to u and v"],[.6,P3(qs(Mv,.15)),"then crossed with w"]],
[[0,P3(u),"u \u00b7 w = 6t - 4t\u00b2"],[.5,P3(v),"v \u00b7 w = 11"]],
[[0,P3(qs(u,-11*.15)),"-11 u"],[.5,P3(qs(Mv,.15)),"plus (6t - 4t\u00b2) v makes M"]],
[[0,P3(qs(Mv,.15)),"the direct result"],[.6,[150,74],"the formula gives the same"]]][st]''',
'point-line-distance': r'''
const Rl=p=>qs(qa(p,[1.5,-3,-3]),1.9),A=[-1,3,2],Pp=[-2,3,4],d=[12,3,-4],dh=qs(d,1/13),AP=[-1,0,2],s=dt(AP,dh),Ft=qa(A,qs(dh,s)),cx=cr(AP,d);
return [
[[0,P3(Rl(Pp)),"P: the drone"],[.4,P3(Rl(A)),"A: a point on the cable"],[.8,P3(Rl(qa(A,qs(dh,4)))),"the straight cable"]],
[[0,P3(Rl(A)),"A"],[.4,P3(Rl(qa(A,qs(dh,3)))),"direction (12, 3, -4), length 13"],[.8,P3(Rl(Pp)),"P"]],
[[0,P3(Rl(A)),"from A"],[.6,P3(Rl(Pp)),"to P: the slanted arrow AP"]],
[[0,P3(qa(Rl(A),qs(cx,.25))),"AP \u00d7 d: area of the parallelogram"]],
[[0,P3(Rl(Pp)),"P"],[.6,P3(Rl(Ft)),"foot of the perpendicular: the shortest distance"]],
[[0,P3(Rl(Ft)),"projection gives the same"],[.6,P3(Rl(Pp)),"distance 1.62"]]][st]''',
'skew-lines-planes': r'''
const Rl=p=>qs(qa(p,[-.09,.33,-1.94]),2.2),P1=[0,-1,2],P2b=[0,3/13,24/13],d1=[4,3,2],d2=[1,1,1],nh=nrm([1,-2,1]),C1=qa(P1,qs(d1,1/13)),C2=qa(P2b,qs(d2,-5/39));
return [
[[0,P3(Rl(qa(P1,qs(d1,.5)))),"line L1: one pipe"],[.4,P3(Rl(qa(P2b,qs(d2,1.2)))),"line L2: where two walls meet"],[.8,P3(Rl(C1)),"they never touch"]],
[[0,P3(Rl(P1)),"P1, direction (4, 3, 2)"],[.6,P3(Rl(P2b)),"P2, direction (1, 1, 1)"]],
[[0,P3(qa(Rl(C1),qs(nh,2.4))),"n = d1 \u00d7 d2: at 90\u00b0 to both"]],
[[0,P3(Rl(C1)),"closest point on L1"],[.5,P3(Rl(C2)),"closest point on L2: distance 1.07"]],
[[0,P3(qa(Rl(C1),qs(nh,1.9))),"plane through L1 and n"],[.5,P3(qa(Rl(C1),qs(nh,-1.9))),"the line of shortest distance"]],
[[0,P3(Rl(C1)),"7x - 2y - 11z + 20 = 0"],[.5,P3(Rl(C2)),"13x - 13z + 24 = 0"]]][st]''',
# ------------------------------------------------------------------ Basic Fluid Mechanics (lessons/bfm)
'manometer-oil-mercury': r'''
const mx=(XL+XR)/2,ym=(yD+yB)/2;
return [
[[0,[90,YA],"oil flows through the pipe"],[.3,[XL,YA],"A: we want the pressure here"],[.6,[mx,yB+28],"mercury in the U-tube"],[.85,[292,ym],"h = ? is the unknown"]],
[[0,[376,128],"oil: 7.358 kN/m\u00b3"],[.55,[376,147],"mercury: 133.42 kN/m\u00b3"]],
[[0,[XL,yB],"B: oil meets mercury"],[.4,[XR,yB],"C: same level"],[.8,[mx,yB],"same level, so p_B = p_C"]],
[[0,[XL,YA],"start at A: 138 kPa"],[.4,[XL,yD],"down 0.8 m of oil"],[.75,[XL,yB],"then h more: reach B"]],
[[0,[XR,yD],"D: open to air, 0 gauge"],[.5,[XR,ym],"down h of mercury"],[.85,[XR,yB],"C"]],
[[0,[gxp(.25),gyp(145.7)],"left side: p_B"],[.35,[gxp(1.5),gyp(200)],"right side: p_C"],[.7,[gxp(HH),gyp(152.29)],"they meet: h = 1.141 m"]],
[[0,[gxp(HH),gyp(152.29)],"both sides 152.3 kPa"],[.6,[292,ym],"h = 1.14 m"]]][st]''',
'triangular-notch': r'''
const yh=YS+.4*HP,vl=70*Math.sqrt(.4);
return [
[[0,[XC,YAP],"apex of the V-notch"],[.35,[XC+HP,YS],"water surface: head H above the apex"],[.7,[XC,(YS+YAP)/2],"all the water flows through the V"]],
[[0,[60,112],"1 Venturimeter"],[.17,[60,142],"2 Orifice meter"],[.34,[60,172],"3 Flow nozzle"],[.5,[60,202],"4 Pitot tube"],[.66,[60,232],"5 Rotameter"],[.82,[60,262],"6 Notch and weir"]],
[[0,[XC,yh],"a thin strip at depth h"],[.45,[XC+.6*HP,yh],"width b = 2(H - h) tan(\u03b8/2)"],[.8,[XC-.6*HP-16,(YS+yh)/2],"h: depth below the surface"]],
[[0,[420+vl,yh],"speed = \u221a(2gh): deeper is faster"],[.55,[XC,yh],"dQ = speed \u00d7 width \u00d7 dh"]],
[[0,[ifx(0),ify(0)],"start at the surface, h = 0"],[.5,[ifx(.33),ify(ig(.33))],"each strip adds a little flow"],[.9,[ifx(1),ify(0)],"end at the apex, h = H: area = Q"]],
[[0,[XC,YAP],"actual Q = Cd \u00d7 theoretical"],[.5,[ifx(.6),440],"area = (4/15) H^(5/2)"],[.85,[330,368],"example: 25.4 litres per second"]]][st]''',
'orifice-coefficient': r'''
return [
[[0,[175,YSF],"free surface: head H = 12 m"],[.3,[TX1,YOR],"the orifice: d = 10 cm"],[.6,[XV+80,YOR],"the jet leaves here"],[.85,[170,YOR],"water speeds up near the hole"]],
[[0,[175,YSF],"point 1: free surface, v is almost 0"],[.4,[XV,YOR],"point 2: the jet, pressure = atmosphere"],[.75,[440,YOR+30],"ideal speed = \u221a(2gH)"]],
[[0,[TX1,YOR-12],"orifice area a"],[.3,[XV,YOR-9],"vena contracta: area a_c < a"],[.6,[300,143],"Cd = actual / ideal"]],
[[0,[300,162],"Q = 0.075 m\u00b3/s"],[.35,[300,181],"a = 7.854\u00d710\u207b\u00b3 m\u00b2"],[.7,[300,200],"v = 15.34 m/s"]],
[[0,[300,219],"Cd = 0.075 / 0.1205"],[.4,[480,369],"ideal flow: 0.1205"],[.8,[314,423],"actual flow: 0.075"]],
[[0,[314,423],"actual = Cd \u00d7 ideal"],[.5,[40,462],"check: 0.0750 = 0.075"],[.85,[TX1,YOR],"62% of the ideal flow passes"]]][st]''',
}

# SOM-PTRS
PTRS.update({'p101-stepped-bar': 'return [[[0,[125,245],"bronze"]],[[0,[30,245],"4000 lb"]],[[0,[250,245],"aluminium"]],[[0,[385,245],"force / area"]],[[0,[250,190],"answers"]]][st]', 'p102-truss-members': 'return [[[0,[110,300],"AC"],[.5,[210,210],"BD"]],[[0,[60,300],"40 kN"]],[[0,[60,300],"joint A"]],[[0,[260,300],"moments about E"]],[[0,[210,430],"answers"]]][st]', 'p103-hanging-block': 'return [[[0,[270,378],"block W"]],[[0,[270,281],"joint A"]],[[0,[180,205],"AB"],[.5,[315,205],"AC"]],[[0,[315,205],"AC controls"]],[[0,[270,460],"answer"]]][st]', 'beam-overhang-sfd-bmd': 'return [[[0,[X(0),97],"A: hinge"],[.5,[X(4),97],"B: roller"]],[[0,[X(0),125],"R_A = 30 kN"],[.6,[X(4),125],"R_B = 70 kN"]],[[0,[260,170],"N = 0"]],[[0,[X(0),214],"+30"],[.4,[X(4),310],"-50"],[.75,[X(5),226],"+20"]],[[0,[X(1.5),364],"max +22.5"],[.5,[X(4),464],"-40 at B"],[.85,[X(6),400],"zero at C"]],[[0,[X(4),464],"largest moment"]]][st]', 'principal-stress': 'return [[[0,[260,210],"the element"]],[[0,[260,430],"average = -20"]],[[0,[350,210],"principal faces"]],[[0,[260,400],"-10.9 deg"],[.6,[260,480],"shear = 0"]],[[0,[260,400],"34.1 deg"],[.5,[260,480],"maximum shear"]],[[0,[260,210],"sketch both"]]][st]', 'cantilever-elastic-curve': 'return [[[0,[80,200],"free end A"]],[[0,[260,440],"moment is negative"]],[[0,[260,200],"elastic curve"]],[[0,[440,200],"fixed: no slope, no sag"]],[[0,[80,295],"10.38 mm down"]],[[0,[260,340],"answer"]]][st]', 'box-beam-bending': 'return [[[0,[140,110],"A"],[.6,[140,330],"B"]],[[0,[140,230],"rectangle minus hole"]],[[0,[370,170],"stress grows with y"]],[[0,[320,110],"top: compression"]],[[0,[411,330],"bottom: tension"]],[[0,[140,450],"element A"],[.5,[350,450],"element B"]]][st]', 't-beam-glue-shear': 'return [[[0,[260,280],"glue seam"]],[[0,[460,125],"V max = 19.5 kN"]],[[0,[260,320],"neutral axis"]],[[0,[260,380],"web"],[.5,[200,260],"flange"]],[[0,[200,260],"area for Q"],[.6,[260,280],"4.88 MPa"]],[[0,[260,280],"answer"]]][st]', 'column-buckling': 'return [[[0,[140,96],"fixed end"]],[[0,[380,240],"weak axis"]],[[0,[140,256],"KL = L/2"]],[[0,[370,370],"Euler load"]],[[0,[390,400],"divide by 2"]],[[0,[390,400],"136 kN"]]][st]', 'boiler-riveted-joint': 'return [[[0,[200,250],"rivet"]],[[0,[60,250],"plate pulls"]],[[0,[480,250],"one 50 mm strip"]],[[0,[260,208],"cover plate"]],[[0,[200,229],"shear face 1"],[.5,[200,271],"shear face 2"]],[[0,[260,430],"answers"]]][st]', 'helical-spring': 'return [[[0,[180,260],"the coil"]],[[0,[370,180],"load"]],[[0,[370,220],"turns"]],[[0,[370,260],"stiffness"]],[[0,[370,300],"torque"]],[[0,[180,260],"answer"]]][st]', 'weld-defects': 'return [[[0,[260,230],"butt weld"]],[[0,[260,240],"crack"]],[[0,[270,250],"gas holes"],[.5,[236,282],"slag"]],[[0,[316,250],"no bond"],[.5,[260,320],"root not filled"]],[[0,[192,228],"undercut"],[.5,[355,214],"overlap"]],[[0,[260,230],"sketch these"]]][st]', 'resilience-yield-rod': 'return [[[0,[110,230],"the rod"]],[[0,[420,170],"yield point"]],[[0,[110,380],"gets longer"]],[[0,[110,230],"gets thinner"]],[[0,[110,230],"11.992 mm"]],[[0,[420,170],"answers"]]][st]'})
# second batch of fluid lessons keeps its pointer targets in tools/fluid2_b*.py
try:
    import sys; sys.path.insert(0, os.path.join(ROOT, 'tools'))
    import fluid2_all; PTRS.update(fluid2_all.P)
except ImportError:
    pass
START, END = '<!--ui-start-->', '<!--ui-end-->'

def patch(folder, ptr, subject='math1'):
    p = os.path.join(ROOT, 'lessons', subject, folder, 'lesson.html')
    s = open(p).read()
    s = re.sub(r'<link rel="stylesheet" href="[^"]*lesson-ui\.css">\n?', '', s)
    s = re.sub(re.escape(START) + r'.*?' + re.escape(END) + r'\n?', '', s, flags=re.S)
    s = s.replace('</head>', '<link rel="stylesheet" href="../../../assets/lesson-ui.css">\n</head>', 1)
    ptr = re.sub(r'\bP2\(', 'g2(', ptr); ptr = re.sub(r'\bP3\(', 'g3(', ptr)
    block = START + '<script>PTR=function(st){' + ptr.strip() + '};</script><script src="../../../assets/lesson-ui.js"></script>' + END + '\n'
    s = s.replace('</body>', block + '</body>', 1)
    open(p, 'w').write(s)

if __name__ == '__main__':
    n = 0
    for subject in sorted(os.listdir(os.path.join(ROOT, 'lessons'))):
        base = os.path.join(ROOT, 'lessons', subject)
        for f in sorted(d for d in os.listdir(base) if os.path.exists(os.path.join(base, d, 'lesson.html'))):
            assert f in PTRS, 'no pointer targets for ' + f
            patch(f, PTRS[f], subject); n += 1
    print('UI added to', n, 'lessons')
