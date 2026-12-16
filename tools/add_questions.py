#!/usr/bin/env python3
"""Put the printed exam question above the solution of each lesson. Safe to re-run
(run again after any build_*_lessons.py, which overwrites lesson files)."""
import json,re,os
R=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def F(a,b): return f'<span class="fr"><span>{a}</span><span>{b}</span></span>'
def pd(v): return F('&part;u','&part;'+v)
Q={'2026':{
'Q1(a)':(7,f"Let the function f(x) = {F('|x|','x')}, x &ne; 0 and discuss the continuity and differentiability of the function at the point x = 0 and interpret your answer by sketching the graph."),
'Q1(b)':(7,"If ln y = tan<sup>&minus;1</sup> x, then apply Leibnitz&rsquo;s theorem to compute y<sub>n+2</sub>."),
'Q1(c)':(6,f"Find the derivative of the function: f(x) = tan<sup>&minus;1</sup> [ {F('2 cos 2x','1 + sin x')} ]."),
'Q2(a)':(7,"Discuss the applicability of Rolle&rsquo;s theorem for the function f(x) = x&sup2; + 1; 0 &le; x &le; 1, &nbsp; and &nbsp; f(x) = 3 &minus; x; 1 &lt; x &le; 2."),
'Q2(b)':(7,f"Expand the function f(x) = {F('e<sup>x</sup>','(1 + e<sup>x</sup>)')} by Maclaurin&rsquo;s theorem."),
'Q2(c)':(6,f"Apply the hypothesis of L&rsquo;H&ocirc;pital rule to evaluate the following limit: lim<sub>x&rarr;2</sub> [ {F('1','ln(x &minus; 1)')} &minus; {F('1','x &minus; 2')} ]."),
'Q3(a)':(7,f"If u = f(y &minus; x, z &minus; x, x &minus; y), show that {pd('x')} + {pd('y')} + {pd('z')} = 0."),
'Q3(b)':(7,"State Euler&rsquo;s homogeneous theorem and verify it for u = (x/y) + (y/z) + (z/x)."),
'Q3(c)':(6,"A wire of 12 inches length can be bent into a circle, bent into a square, or cut into two pieces to make both a circle and a square. How much wire should be used for the circle if the total area enclosed by the figures is to be maximum and minimum?"),
'Q4(a)':(7,"Find the equation of tangent and normal to the curve y(x &minus; 2)(x &minus; 3) &minus; x + 7 = 0 at the point where it cuts the x-axis."),
'Q4(b)':(7,"Find the pedal equation of the astroid x<sup>2/3</sup> + y<sup>2/3</sup> = a<sup>2/3</sup>."),
'Q4(c)':(6,"Find the equation of all asymptotes of the curve: x&sup3; &minus; 3x&sup2;y + 4y&sup3; &minus; 4xy + 4y&sup2; + x&sup2; &minus; x &minus; y + 7 = 0."),
'Q5(a)':(7,"Prove by vectorial method that the line segments joining the midpoints of the opposite sides of a quadrilateral and the line segment joining the midpoints of its diagonals are concurrent and bisect each other."),
'Q5(b)':(7,"Verify whether the vectors u = (2i &minus; 2j + k)/3, v = (i + 2j + 2k)/3 and w = (2i + j &minus; 2k)/3 are mutually orthogonal unit vectors or not."),
'Q5(c)':(6,"Find a unit vector coplanar with the vectors a = 2i + j &minus; k, b = i + j + 2k and c = 3i + 2j + k."),
'Q6(a)':(7,"Let three non-coplanar vectors be defined dynamically by an unknown scalar parameter t such as u = 2ti + j &minus; t&sup2;k, v = i &minus; 2j + 2k, w = 3i + 4k. Expand the vector triple product M(t) = (u(t) &times; v) &times; w into the linear combination form a(t)u(t) + b(t)v + c(t)w."),
'Q6(b)':(7,"A rigid frame is subjected to a system of two concurrent force F<sub>1</sub> = &minus;6i + 2j + 3k, acting at point A (1, 4, &minus;2) and F<sub>2</sub> = 2i &minus; 4j + 5k, acting at point B (&minus;3, 1, 5). Find the total resultant moment vector of this entire force system about point P (2, &minus;1, 3)."),
'Q6(c)':(6,"A force of magnitude 15N acts at the point A (1, &minus;2, 3) in a direction parallel to the vector i + j + k. Find the magnitude of the component of the torque produced by this force about a line passing through the points P (2, 0, &minus;1) and Q (4, 3, 1)."),
'Q7(a)':(7,"Find the distance of (&minus;2, 3, 4) from the line through the point (&minus;1, 3, 2) whose direction cosines are proportional to 12, 3, &minus;4."),
'Q7(b)':(7,"Find the equation of the plane which passes through the point (&minus;1, 3, 2) and is perpendicular to each of the planes x + 2y + 2z &minus; 5 = 0 and 3x + 3y + 2z &minus; 8 = 0."),
'Q7(c)':(6,f"Find the magnitude and the equations of the shortest distance between the lines: {F('x','4')} = {F('y + 1','3')} = {F('z &minus; 2','2')} and 5x &minus; 2y &minus; 3z + 6 = 0 = x &minus; 3y + 2z &minus; 3."),
}}
s=open(R+'/assets/catalog.js',encoding='utf-8').read()
L=json.loads(s[s.index('{'):s.rindex('}')+1])['math1']['lessons']
n=0
for l in L:
    cards=''.join(f'<div class="card examq" style="margin:12px 0;line-height:2"><span class="tag">Question &middot; AMIE {p} {k} &middot; {Q[p][k][0]} marks</span><div>{Q[p][k][1]}</div></div>' for p,k,_ in l['qs'] if k in Q.get(p,{}))
    if not cards: continue
    f=f"{R}/lessons/math1/{l['folder']}/lesson.html"
    h=open(f,encoding='utf-8',newline='').read()
    h=re.sub(r'\n?<!--examq-->.*?<!--/examq-->','',h,flags=re.S)
    h=h.replace('</h1>',f'</h1>\n<!--examq-->{cards}<!--/examq-->',1)
    open(f,'w',encoding='utf-8',newline='').write(h); n+=cards.count('examq')
print(n,'questions placed')
