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
}, 'oct2024':{
'Q1(a)':(7,"Discuss the continuity and differentiability of the function f(x) = 5x &minus; 1, 0 &lt; x &le; 1; &nbsp; f(x) = 4x&sup2;, 1 &lt; x &le; 2, at the point x = 1. Also, sketch the graph of the function."),
'Q1(b)':(7,"State Leibnitz&rsquo;s theorem. If y = x cos(ln x), calculate the value of the expression: x&sup2;y<sub>n+2</sub> + (2n &minus; 1)xy<sub>n+1</sub> + (n&sup2; &minus; 2n + 2)y<sub>n</sub>."),
'Q1(c)':(6,f"If x<sup>y</sup> = e<sup>x&minus;y</sup>, find the derivative {F('dy','dx')}."),
'Q2(a)':(7,"Verify Rolle&rsquo;s theorem for the function f(x) = x(x + 3)e<sup>&minus;x/2</sup> in the interval [&minus;3, 0]."),
'Q2(b)':(7,f"Expand the function f(x) = sin({F('&pi;','4')} + x) in power of x."),
'Q2(c)':(6,"Evaluate: lim<sub>x&rarr;0</sub> (x ln sin x)."),
'Q3(a)':(7,f"If u = f(y &minus; z, z &minus; x, x &minus; y), show that {pd('x')} + {pd('y')} + {pd('z')} = 0."),
'Q3(b)':(7,f"State Euler&rsquo;s theorem of homogeneous function. If u = tan<sup>&minus;1</sup>[(x&sup3; + y&sup3;)/(x + y)], show that x{pd('x')} + y{pd('y')} = sin 2u."),
'Q3(c)':(6,"Find the maximum and minimum values of the function f(x) = x&sup3; &minus; 3x&sup2; + x &minus; 2. Also, discuss the concavity and find the point of inflection the function."),
'Q4(a)':(7,"Find the condition that the curves ax&sup2; + by&sup2; = 1 and a<sub>1</sub>x&sup2; + b<sub>1</sub>y&sup2; = 1 should cut orthogonally."),
'Q4(b)':(7,f"Show that the radius of curvature at any point on the cardioid r = a(1 &minus; cos &theta;) is {F('2','3')} &radic;(2ar)."),
'Q4(c)':(6,"Find the equation of all asymptotes of the curve: x&sup3; + x&sup2;y &minus; xy&sup2; &minus; y&sup3; &minus; 3x &minus; y &minus; 1 = 0."),
'Q5(a)':(7,"Prove by vector method that perpendiculars from the vertices of the opposite sides of a triangle are concurrent."),
'Q5(b)':(7,"Verify whether the vectors u = (2i &minus; 2j + k)/3, v = (i + 2j + 2k)/3 and w = (2i + j &minus; 2k)/3 are mutually orthogonal unit vectors or not."),
'Q5(c)':(6,"Find a unit vector perpendicular to the plane of a = 4i + 3j &minus; k and b = 2i &minus; 6j &minus; 3k. Also find the angle between them."),
'Q6(a)':(7,"Find the volume of the tetrahedron whose vertices are the points A (2, &minus;1, &minus;3), B (4, 1, 3), C (3, 2, &minus;1) and D (1, 4, 2)."),
'Q6(b)':(7,"Find the vector moment of the three forces i + 2j &minus; 3k, 2i + 3j + 4k and &minus;i &minus; j + k acting on a particle at the point A (0, 1, 2) about the point B (1, &minus;2, 0)."),
'Q6(c)':(6,"Find the work done in moving an object along a straight line from (3, 2, &minus;1) to (2, &minus;1, 4) in a force field given by F = 4i &minus; 3j + 2k."),
'Q7(a)':(7,"Show that the straight lines whose direction cosines are given by 2l + 2m &minus; n = 0 and mn + nl + lm = 0 are at right angles."),
'Q7(b)':(7,"Find the equation of the line which passes through the point (1, 2, 4) and is parallel to the lines 3x + 2y &minus; z &minus; 4 = 0 and x &minus; 2y &minus; 2z = 5."),
'Q7(c)':(6,f"Find the equation of the plane through the line {F('x &minus; 1','3')} = {F('y + 6','4')} = {F('z + 1','2')} and parallel to the line {F('x &minus; 2','2')} = {F('y &minus; 1','&minus;3')} = {F('z &minus; 4','5')}."),
}, 'apr2024':{
'Q1(a)':(7,"Discuss the continuity and differentiability of the function f(x) = 5x &minus; 4, 0 &lt; x &le; 1; &nbsp; 4x&sup2; &minus; 3x, 1 &lt; x &le; 2; &nbsp; 3x + 4, x &gt; 2, at the point x = 2. Also, sketch the graph of the function."),
'Q1(b)':(7,"State Leibnitz&rsquo;s theorem. If y = sin(m sin<sup>&minus;1</sup>x), calculate the value of the expression: (1 &minus; x&sup2;)y<sub>n+2</sub> &minus; (2n + 1)xy<sub>n+1</sub> + (m&sup2; &minus; n&sup2;)y<sub>n</sub>."),
'Q1(c)':(6,"Find the derivative of the parametric function: x = a(t &minus; sin t), y = a(1 &minus; cos t)."),
'Q2(a)':(7,"Verify Cauchy&rsquo;s mean value theorem for the functions f(x) = x&sup2; &minus; 2x + 3 and g(x) = x&sup3; &minus; 7x&sup2; + 26x &minus; 5 in the interval [&minus;1, 1]."),
'Q2(b)':(7,f"Expand the function f(x) = sin x in power of (x &minus; {F('&pi;','2')})."),
'Q2(c)':(6,"Evaluate: lim<sub>x&rarr;&infin;</sub> (x + e<sup>x</sup>)<sup>2/x</sup>."),
'Q3(a)':(7,f"If u = &radic;(x&sup2; + y&sup2; + z&sup2;), then show that {F('&part;&sup2;u','&part;x&sup2;')} + {F('&part;&sup2;u','&part;y&sup2;')} + {F('&part;&sup2;u','&part;z&sup2;')} = {F('2','u')}."),
'Q3(b)':(7,f"If u = sin<sup>&minus;1</sup>(x/y) + tan<sup>&minus;1</sup>(y/x), show that x{pd('x')} + y{pd('y')} = 0."),
'Q3(c)':(6,f"Find the maximum and minimum values of the function f(x) = x&sup2; log({F('1','x')}). Also find the point of inflection."),
'Q4(a)':(7,"Find the condition that the curves ax&sup2; + by&sup2; = 1 and a<sub>1</sub>x&sup2; + b<sub>1</sub>y&sup2; = 1 should cut orthogonally."),
'Q4(b)':(7,"Show that the pedal equation of the cardioide r = a(1 + cos &theta;) is r&sup3; = 2ap&sup2;."),
'Q4(c)':(6,"Find the equation of all asymptotes of the curve: y&sup3; &minus; 3x&sup2;y + xy&sup2; &minus; 3x&sup3; + 2y&sup2; + 2xy + 4x + 5y + 6 = 0."),
'Q5(a)':(7,"The position vectors of the three vertices A, B and C of a triangle ABC are &minus;i + 2j + 2k, &minus;2i + j + k and 3i &minus; j &minus; 2k respectively, prove that it is a right-angled triangle."),
'Q5(b)':(7,"Find a unit vector parallel to the plane containing the vectors i + j &minus; 2k and 3i &minus; 2j + k but perpendicular to 2i + 2j &minus; k."),
'Q5(c)':(6,"Find a set of vectors reciprocal to the three vectors: &minus;i + j + k, i &minus; j + k and i + j &minus; k."),
'Q6(a)':(7,"Find the distance of the point (1, 4, &minus;2) from the line joining the origin and the point (3, 1, &minus;4) measured parallel to the vector (6, &minus;2, 3)."),
'Q6(b)':(7,"A force of F = 4i &minus; 6j + k newtons is applied to a point that moves a distance of 15 meters in the direction of the vector i + j + k. How much work is done?"),
'Q6(c)':(6,"Find the moment about the point i + 2j &minus; k of a force represented by i + 2j + k acting through the point 2i + 3j + k."),
'Q7(a)':(7,"Show that the four points (5, &minus;1, 1), (7, &minus;4, 7), (1, &minus;6, 10) and (&minus;1, &minus;3, 4) form a rhombus."),
'Q7(b)':(7,"Show that the equation 2x&sup2; &minus; 6y&sup2; &minus; 12z&sup2; + 18yz + 2xz + xy = 0 represents a pair of planes and find angle between them."),
'Q7(c)':(6,f"Prove the lines {F('x &minus; 1','2')} = {F('y &minus; 2','3')} = {F('z &minus; 3','4')} and {F('x &minus; 2','3')} = {F('y &minus; 3','4')} = {F('z &minus; 4','5')} are coplanar. Also find their point of intersection."),
}}
for line in open(R+'/tools/q_rest.txt',encoding='utf-8').read().splitlines():
    if line.startswith('@'): P=line[1:]; Q[P]={}; continue
    k,m,t=line.split('|',2)
    t=t.replace('<','&lt;')
    t=re.sub(r'\^\{(.*?)\}',r'<sup>\1</sup>',t); t=re.sub(r'_\{(.*?)\}',r'<sub>\1</sub>',t)
    Q[P][f'Q{k[0]}({k[1]})']=(int(m),t.replace('⚠','<br><em>⚠ Scan unclear: check against the hard copy.</em>'))
Q['2026']['Q3(a)']=(7,Q['2026']['Q3(a)'][1]+"<br><em>With p = y &minus; x, q = z &minus; x, r = x &minus; y: u<sub>x</sub> = &minus;f<sub>p</sub> &minus; f<sub>q</sub> + f<sub>r</sub>, u<sub>y</sub> = f<sub>p</sub> &minus; f<sub>r</sub>, u<sub>z</sub> = f<sub>q</sub>; the sum is 0.</em>")
# ---- keep catalog.js in step (build_catalog.py regenerates it): Apr 2022 tab + repeat-question links
_c=open(R+'/assets/catalog.js',encoding='utf-8').read(); _i=_c.index('{'); _j=_c.rindex('}')+1; _A=json.loads(_c[_i:_j]); _M=_A['math1']
if not any(x['id']=='apr2022' for x in _M['papers']):
    _k=[x['id'] for x in _M['papers']].index('nov2021')
    _M['papers'].insert(_k,{'id':'apr2022','short':'Apr 2022','label':'April 2022','info':'Section A (New) \u00b7 dated 23/05/2022'})
for _p,_k,_np,_nk,_mk in [('oct2024','Q1(b)','oct2023','Q1(b)',7),('oct2024','Q2(c)','oct2023','Q2(c)',6),('oct2024','Q3(b)','oct2023','Q3(b)',7),('2026','Q4(a)','oct2023','Q3(c)',6),('oct2024','Q3(c)','oct2023','Q4(a)',7),('oct2024','Q7(b)','oct2023','Q7(b)',7),('oct2024','Q7(c)','oct2023','Q7(c)',6),('oct2024','Q4(a)','oct2022','Q3(a)',6)]:
    _l=[l for l in _M['lessons'] if any(x[0]==_p and x[1]==_k for x in l['qs'])][0]
    if not any(x[0]==_np and x[1]==_nk for x in _l['qs']): _l['qs'].append([_np,_nk,_mk])
open(R+'/assets/catalog.js','w',encoding='utf-8').write(_c[:_i]+json.dumps(_A,ensure_ascii=False)+_c[_j:])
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

for p,d in json.load(open(R+'/tools/solutions.json',encoding='utf-8')).items():
    for k,v in d.items(): Q[p][k]=(Q[p][k][0],Q[p][k][1],v)
open(R+'/assets/questions.js','w',encoding='utf-8').write('window.AMIEQ='+json.dumps({'math1':Q})+';\n')
