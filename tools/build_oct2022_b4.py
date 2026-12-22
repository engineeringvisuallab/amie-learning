# Math-I Oct 2022, batch 4: Q6(b)(c), Q7(a)(b)(c). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['oct2022']"))
W="win(-4,4,-4,4);frame();const k=performance.now()/1500;"
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw=W+draw,**kw)

add('z22-perpendicular-line-vector','Q6(b)','Vectors','Line through a point perpendicular to a line',
 'The green line leaves B and meets the given line at a right angle.','The shortest pipe branch to a main line is perpendicular to it.',
 [('Setup','Write the given line and point.',[("Given line r = a + βc, point B (b). The required line is taken to meet the given line.","A perpendicular usually means one that meets the line.")]),
  ('Foot','Find the foot of the perpendicular.',[("Foot N = a + βc, with (b − a − βc) · c = 0",""),("β = ${f('(b − a) · c','|c|²')}","")]),
  ('Direction','Find the direction.',[("d = b − N = (b − a) − ${f('(b − a) · c','|c|²')} c","d is perpendicular to c.")]),
  ('Result','Write the equation.',[("<div class='box'>r = b + t [(b − a) − ${f('(b − a) · c','|c|²')} c] &nbsp; (Ans.)</div>","Valid when B is not on the given line.")])],
 "ln2(-4,-1,4,-1,wire,4);ln2(1,3,1,-1,good,4);pt(1,3,red,false,'B');pt(1,-1,good,false,'N');pt(3*Math.sin(k),-1,ink,false,'r');",
 note='The question does not say the two lines meet. That is assumed.')

add('z22-spinning-acceleration','Q6(c)','Vectors','Acceleration of a spinning body',
 'The green arrow always points to the axis.','A point on a turbine blade is pulled towards the shaft in this way.',
 [('Velocity','Write the velocity of a particle.',[("Take O on the axis, r = position vector, ω = angular velocity (constant).",""),("v = ${f('dr','dt')} = ω × r","")]),
  ('Differentiate','Differentiate the velocity.',[("a = ${f('dv','dt')} = ${f('dω','dt')} × r + ω × ${f('dr','dt')}","Product rule."),("${f('dω','dt')} = 0 ⇒ a = ω × v = ω × (ω × r)","")]),
  ('Expand','Expand the triple product.',[("<div class='box'>a = (ω · r) ω − ω² r &nbsp; (Ans.)</div>","It points to the axis, with size ω² times the distance from the axis.")])],
 "c.strokeStyle=wire;c.lineWidth=3;c.beginPath();c.arc(GX(0),GY(0),GX(2.5)-GX(0),0,7);c.stroke();const x=2.5*Math.cos(k),y=2.5*Math.sin(k);ln2(x,y,x*0.4,y*0.4,good,4);ln2(x,y,x-y*0.5,y+x*0.5,red,3);pt(x,y,ink,false,'P');pt(0,0,ink,false,'axis');")

add('z22-direction-cosine-conditions','Q7(a)','3D geometry','Perpendicular and parallel conditions for two lines',
 'Two roots of one quadratic give the two lines.','Surveyors compare directions of two lines from their direction cosines.',
 [('Eliminate','Eliminate m.',[("m = ${f('al + cn','b')}, b ≠ 0","From al − bm + cn = 0."),("(ub² + va²) (${f('l','n')})² + 2vac (${f('l','n')}) + (vc² + wb²) = 0","Put m in ul² + vm² + wn² = 0.")]),
  ('Products','Use the product of the roots.',[("${f('l<sub>1</sub>l<sub>2</sub>','b²w + c²v')} = ${f('n<sub>1</sub>n<sub>2</sub>','a²v + b²u')} = ${f('m<sub>1</sub>m<sub>2</sub>','c²u + a²w')}","Third ratio by symmetry.")]),
  ('Perpendicular','Apply the perpendicular condition.',[("l<sub>1</sub>l<sub>2</sub> + m<sub>1</sub>m<sub>2</sub> + n<sub>1</sub>n<sub>2</sub> = 0",""),("<div class='box'>a²(v + w) + b²(w + u) + c²(u + v) = 0</div>","")]),
  ('Parallel','Parallel lines mean equal roots.',[("(vac)² = (ub² + va²)(vc² + wb²)","Discriminant is zero."),("b²(vwa² + uwb² + uvc²) = 0","Simplify."),("<div class='box'>${f('a²','u')} + ${f('b²','v')} + ${f('c²','w')} = 0 &nbsp; (Ans.)</div>","u, v, w non-zero.")])],
 "const t=0.6*Math.sin(k);ln2(0,0,3,3*t,wire,4);ln2(0,0,-3*t,3,good,4);pt(0,0,ink,false,'O');",
 note='The printed question is unclear in the scan. Check it against the hard copy.')

add('z22-locus-three-planes','Q7(b)','3D geometry','Locus with three perpendicular planes',
 'The locus is a sphere of radius 3, shown in section.','Perpendicular reference planes act like a new set of coordinate axes.',
 [('Distances','Write the three distances.',[("Let the point be (x, y, z). Then ${f('(x + y + z)²','3')} + ${f('(x − z)²','2')} + ${f('(x − 2y + z)²','6')} = 9","Square of distance from each plane.")]),
  ('Simplify','Take the common denominator six.',[("2(x + y + z)² + 3(x − z)² + (x − 2y + z)² = 54",""),("6x² + 6y² + 6z² = 54","All product terms cancel.")]),
  ('Result','State the locus.',[("<div class='box'>x² + y² + z² = 9 &nbsp; (Ans.)</div>","A sphere, centre at the origin, radius 3.")])],
 "c.strokeStyle=wire;c.lineWidth=3;c.beginPath();c.arc(GX(0),GY(0),GX(3)-GX(0),0,7);c.stroke();const x=3*Math.cos(k),y=3*Math.sin(k);ln2(0,0,x,y,good,3);pt(x,y,red,false,'P');")

add('z22-line-plane-distance','Q7(c)','3D geometry','Distance to the point where a line meets a plane',
 'Schematic: find where the line pierces the plane, then measure.','This finds how far a sensor is from where a beam hits a wall.',
 [('Point on line','Write a general point.',[("${f('x − 2','2')} = ${f('y + 1','4')} = ${f('z − 2','12')} = t",""),("Point: (2 + 2t, −1 + 4t, 2 + 12t)","")]),
  ('Intersection','Put it in the plane.',[("(2 + 2t) − (−1 + 4t) + (2 + 12t) = 6",""),("5 + 10t = 6 ⇒ t = ${f('1','10')}","")]),
  ('Point','Find the point.',[("Point of intersection: (2.2, −0.6, 3.2)","")]),
  ('Distance','Use the distance formula.',[("d = √(3.2² + 4.4² + 13.2²) = √203.84","From (−1, −5, −10)."),("<div class='box'>d ≈ 14.28 units &nbsp; (Ans.)</div>","")])],
 "ln2(-3,-1,3,1,wire,5);const s=(Math.sin(k)+1)/2;ln2(-2,3,1,0.33,good,3);pt(1,0.33,red,false,'Q');pt(-2,3,ink,false,'P');pt(-2+3*s,3-2.67*s,good,false,'');",
 note='Check the hard copy: with 3 in place of 2, and plane x − y + z = 5, the answer would be 13.')

tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Oct 2022").replace("April 2023","October 2022").replace("[['apr2023', d['q']","[['oct2022', d['q']")
exec(tail)
