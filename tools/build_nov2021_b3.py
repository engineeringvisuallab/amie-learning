# Math-I Nov 2021, batch 3: Q5, Q6, Q7. Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['nov2021']"))
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

L2="win(-1,7,-2,6);frame();"
V="win(-3,3,-3,3);frame();"
def A(folder,q,topic,title,hint,real,steps,draw,**kw):
    add('n21-'+folder,q,topic,title,hint,real,steps,draw,**kw)
def arms(l): return ''.join("ln2(0,0,%s,%s,%s,4);pt(%s,%s,%s,false,'%s');"%(x,y,c,x,y,c,n) for x,y,c,n in l)
A('triple-product','Q5(a)','Vectors','Evaluate A × (B × C)','Schematic of the three vectors.','Torque on spinning parts uses repeated cross products.',
 [('Inner','First find B cross C.',[("B × C = (2, 1, −1) × (1, −2, 2) = (0, −5, −5)","")]),('Outer','Then cross A with it.',[("A × (B × C) = (3, −1, 2) × (0, −5, −5)",""),("<div class='box'>= 15i + 15j − 15k &nbsp; (Ans.)</div>","")])],
 V+arms([(2,0.5,'wire','A'),(-1,2,'good','B×C'),(0.5,-2,'red','result')]))
A('coplanar-lambda','Q5(b)','Vectors','Find λ so that three vectors are coplanar','Coplanar vectors give a flat box with zero volume.','A flat frame needs all its members in one plane.',
 [('Condition','Triple product must vanish.',[("det of rows (1, −λ, 1), (3, 2, −3), (2, −1, 1) = 0","")]),('Expand','Expand the determinant.',[("1(2 − 3) + λ(3 + 6) + 1(−3 − 4) = 0",""),("<div class='box'>9λ − 8 = 0 ⇒ λ = ${f('8','9')} &nbsp; (Ans.)</div>","")])],
 V+"const h=Math.sin(k);ln2(-2,-1,1,-1,wire,4);ln2(-2,-1,-1,-1+2*h,good,4);tx('height = '+h.toFixed(2),14,28,ink,14);")
A('box-product-determinant','Q5(c)','Vectors','Product of two box products','Volumes multiply like determinants.','Change of axes in solid mechanics uses this product.',
 [('Components','Write both as determinants.',[("[l m n] = det L, rows l, m, n. [a b c] = det M, rows a, b, c","")]),('Multiply','Use det of a transpose.',[("[l m n][a b c] = det L · det M<sup>T</sup> = det (L M<sup>T</sup>)","")]),('Entries','Each entry is a dot product.',[("<div class='box'>[l m n][a b c] = | l·a &nbsp; l·b &nbsp; l·c ; &nbsp; m·a &nbsp; m·b &nbsp; m·c ; &nbsp; n·a &nbsp; n·b &nbsp; n·c | &nbsp; (Shown)</div>","Semicolons separate the rows.")])],
 V+arms([(2,0,'wire','l, a'),(0,2,'good','m, b'),(-1.4,-1.4,'red','n, c')]))
A('dependent-r4','Q6(a)','Vectors','Linear dependence of four vectors in R⁴','One vector is the sum of the other three.','Redundant sensor readings are dependent in this way.',
 [('Add','Add the first three vectors.',[("v₁ + v₂ + v₃ = (2+3−1, 1−2+3, −1+4+2, 1+5+6)","v₁ to v₄ are in the given order."),("= (4, 2, 5, 12) = v₄","")]),('Result','So there is a non-zero relation.',[("<div class='box'>v₁ + v₂ + v₃ − v₄ = 0, so the set is linearly dependent. (Shown)</div>","")])],
 L2+"ln2(0,0,2,1,wire,4);ln2(2,1,3,3,good,4);ln2(3,3,5,4,red,4);ln2(0,0,5,4,ink,2,true);pt(5,4,ink,false,'v4');")
A('reciprocal-vectors','Q6(b)','Vectors','Reciprocal set of three vectors','Schematic: each reciprocal vector is normal to two originals.','Crystallography uses reciprocal vectors.',
 [('Box','Find the box product.',[("b × c = (8, −3, 7), [a b c] = a · (b × c) = −3","")]),('Crosses','Find the other two.',[("c × a = (−2, 0, −1), a × b = (7, −3, 5)","")]),('Result','Divide by the box product.',[("<div class='box'>a′ = −${f('1','3')}(8, −3, 7), b′ = ${f('1','3')}(2, 0, 1), c′ = −${f('1','3')}(7, −3, 5) &nbsp; (Ans.)</div>","")])],
 V+arms([(2,0,'wire','b'),(1,1.5,'wire','c'),(0,-2,'good','a′')]))
A('shortest-distance-line','Q6(c)','3D geometry','Length and equation of the shortest distance','Schematic: the shortest segment is normal to both lines.','Crossing pipes need a known clearance.',
 [('Normal','Find the common perpendicular.',[("(2, 3, 4) × (3, 4, 5) = (−1, 2, −1)","")]),('Length','Project the joining vector (1, 1, 0).',[("d = ${f('|−1 + 2|','√6')} = ${f('1','√6')}","")]),('Equation','Take the plane through each line containing the normal.',[("Normals: (2, 3, 4) × (−1, 2, −1) = (−11, −2, 7), (3, 4, 5) × (−1, 2, −1) = (−14, −2, 10)",""),("<div class='box'>11x + 2y − 7z + 13 = 0 = 7x + y − 5z + 3 &nbsp; (Ans.)</div>","Through (1, 2, 4) and (2, 3, 4).")])],
 L2+"ln2(0,0,6,1,wire,4);ln2(1,5,5,2.5,good,4);ln2(3,0.5,3,3.75,red,3,true);pt(3,3.75,red,false,'d');",
 note='Scan unclear: the signs between the fractions are read as =. Check the hard copy.')
A('plane-through-intersection','Q7(a)','3D geometry','Plane through a line of intersection, normal to a plane','Schematic: the new plane turns about the common line.','A hinged panel turns about one line in the same way.',
 [('Family','Write the family of planes.',[("(2x − y) + k(2z − y) = 0","")]),('Condition','Normals are perpendicular.',[("(2, −1 − k, 2k) · (4, 5, −3) = 0 ⇒ 3 − 11k = 0 ⇒ k = ${f('3','11')}","")]),('Result','Substitute k.',[("<div class='box'>11x − 7y + 3z = 0 &nbsp; (Ans.)</div>","")])],
 V+"const t=Math.sin(k);ln2(-2.5*Math.cos(t),-2.5*Math.sin(t),2.5*Math.cos(t),2.5*Math.sin(t),good,4);pt(0,0,red,false,'line');")
A('direction-cosines-two-points','Q7(b)','3D geometry','Direction cosines of the line through two points','Schematic of the line from P to Q.','A cable direction is set from its two end points.',
 [('Ratios','Subtract the points.',[("PQ = (3, −2, 8)","")]),('Length','Find the length.',[("|PQ| = √(9 + 4 + 64) = √77","")]),('Result','Divide.',[("<div class='box'>l, m, n = ${f('3','√77')}, −${f('2','√77')}, ${f('8','√77')} &nbsp; (Ans.)</div>","The reverse direction changes all signs.")])],
 L2+"ln2(0,0,5,4,wire,4);pt(0,0,ink,false,'P');pt(5,4,good,false,'Q');")
A('cartesian-to-polar','Q7(c)','3D geometry','Convert the equation into polar coordinates','Put x = r cos θ and y = r sin θ.','Radar data are handled in polar coordinates.',
 [('Substitute','Use polar coordinates.',[("x = r cos θ, y = r sin θ, x² + y² = r²","")]),('Replace','Substitute in the equation.',[("${f('7r sin θ','r² − 8r cos θ')} = 9 + r² sin²θ","")]),('Result','Cancel r.',[("<div class='box'>7 sin θ = (r − 8 cos θ)(9 + r² sin²θ) &nbsp; (Ans.)</div>","r ≠ 0.")])],
 V+"const x=2*Math.cos(k),y=2*Math.sin(k);ln2(0,0,x,y,good,3);pt(x,y,red,false,'(r, θ)');")
tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Nov 2021").replace("April 2023","November 2021").replace("[['apr2023', d['q']","[['nov2021', d['q']")
exec(tail)
