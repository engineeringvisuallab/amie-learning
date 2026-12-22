# Math-I Apr 2022, batch 2: Q4(b), Q5, Q6(a)(b), Q7(a). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['apr2022']"))
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

L2="win(-1,7,-2,6);frame();"
add('a22-rectangle-in-ellipse','Q4(b)','Maxima & minima','Largest rectangle inside an ellipse',
 'Move the corner and watch the area.','Cutting the largest rectangular plate from an oval blank saves material.',
 [('Corner','Take a corner on the ellipse.',[("Corner (4 cos θ, 3 sin θ), sides parallel to the axes, 0 < θ < π/2","The point satisfies the ellipse.")]),
  ('Area','Write the area.',[("A = (8 cos θ)(6 sin θ) = 24 sin 2θ","2 sin θ cos θ = sin 2θ.")]),
  ('Maximum','Area is largest when sine is one.',[("${f('dA','dθ')} = 48 cos 2θ = 0 ⇒ θ = 45°",""),("${f('d²A','dθ²')} = −96 sin 2θ < 0, maximum",""),("<div class='box'>Sides 4√2 and 3√2, area 24 &nbsp; (Ans.)</div>","")])],
 "win(-5,5,-5,5);frame();const t=0.785+0.6*Math.sin(k),x=4*Math.cos(t),y=3*Math.sin(t);for(let i=0;i<80;i++){const a=i*Math.PI/40,b=(i+1)*Math.PI/40;ln2(4*Math.cos(a),3*Math.sin(a),4*Math.cos(b),3*Math.sin(b),wire,3)}for(const [p,q,r,u] of [[x,y,-x,y],[-x,y,-x,-y],[-x,-y,x,-y],[x,-y,x,y]])ln2(p,q,r,u,good,3);pt(x,y,red,false,'P');tx('area = '+(4*x*y).toFixed(2),14,28,ink,14);")
add('a22-midpoint-parallelogram','Q5(a)','Vectors','Midpoints of a quadrilateral form a parallelogram',
 'The green figure stays a parallelogram.','Linkage mechanisms use this fact to keep parts parallel.',
 [('Midpoints','Write the midpoints.',[("Vertices a, b, c, d. Midpoints: P = ${f('a + b','2')}, Q = ${f('b + c','2')}, R = ${f('c + d','2')}, S = ${f('d + a','2')}","")]),
  ('Sides','Compare opposite sides.',[("PQ = Q − P = ${f('c − a','2')}",""),("SR = R − S = ${f('c − a','2')}","")]),
  ('Result','Opposite sides are equal and parallel.',[("<div class='box'>PQ = SR, so PQRS is a parallelogram. (Proved)</div>","One pair of equal and parallel sides is enough.")])],
 L2+"const V=[[0,0],[6,0],[5,4+Math.sin(k)],[1,3]],M=V.map((p,i)=>[(p[0]+V[(i+1)%4][0])/2,(p[1]+V[(i+1)%4][1])/2]);for(let i=0;i<4;i++){const j=(i+1)%4;ln2(...V[i],...V[j],wire,3);ln2(...M[i],...M[j],good,3);pt(...M[i],good,false,'PQRS'[i])}")
add('a22-collinear-coplanar','Q5(b)','Vectors','Are the four terminal points collinear or coplanar?',
 'Schematic: four points on one flat sheet.','Surveyors check whether four marks lie on one flat surface.',
 [('Differences','Take vectors from the first point.',[("b − a = (1, −3, 0), c − a = (−1, 1, −2), d − a = (−1, 5, 2)","")]),
  ('Collinear','Check for parallel vectors.',[("b − a and c − a are not scalar multiples, so not collinear","")]),
  ('Coplanar','Find the triple product.',[("(c − a) × (d − a) = (12, 4, −4)",""),("(b − a) · (12, 4, −4) = 12 − 12 + 0 = 0","")]),
  ('Result','Coplanar only.',[("<div class='box'>(ii) The points are coplanar, not collinear. (Ans.)</div>","")])],
 L2+"const P=[[0,0],[5,0],[6,3],[1,3]];for(let i=0;i<4;i++){ln2(...P[i],...P[(i+1)%4],mute,2,true);pt(...P[i],i==Math.floor(k)%4?red:wire,false,'abcd'[i])}")
add('a22-sin-difference-vector','Q5(c)','Vectors','sin(α − β) by vectors',
 'The angle between the unit vectors is α − β.','Phase differences of two signals use this formula.',
 [('Vectors','Take two unit vectors.',[("a = cos α i + sin α j, &nbsp; b = cos β i + sin β j, α > β","")]),
  ('Definition','Use the cross product.',[("b × a = sin(α − β) k … (1)","Both are unit vectors.")]),
  ('Components','Expand.',[("b × a = (sin α cos β − cos α sin β) k … (2)","")]),
  ('Result','Compare.',[("<div class='box'>sin(α − β) = sin α cos β − cos α sin β &nbsp; (Proved)</div>","")])],
 "win(-1.3,1.3,-1.3,1.3);frame();const A=1.2+0.3*Math.sin(k),B=0.4;ln2(0,0,Math.cos(A),Math.sin(A),wire,4);ln2(0,0,Math.cos(B),Math.sin(B),good,4);pt(Math.cos(A),Math.sin(A),wire,false,'a');pt(Math.cos(B),Math.sin(B),good,false,'b');tx('sin(α−β) = '+Math.sin(A-B).toFixed(3),14,28,ink,14);")
add('a22-point-plane-distance','Q6(a)','3D geometry','Distance of a point from the plane through three points',
 'Schematic: the shortest path is along the normal.','Machine inspection measures how far a point is from a flat face.',
 [('Sides','Two vectors in the plane.',[("AB = (−3, −4, 0), AC = (−3, 0, 1)","")]),
  ('Normal','Find the normal.',[("n = AB × AC = (−4, 3, −12), |n| = 13","")]),
  ('Project','Project AP on the normal.',[("AP = (−1, −6, −2), AP · n = 10",""),("<div class='box'>d = ${f('|AP · n|','|n|')} = ${f('10','13')} units &nbsp; (Ans.)</div>","")])],
 L2+"const x=3+2*Math.sin(k);ln2(0,0,6,0,wire,5);ln2(x,4,x,0,good,4);ln2(1,0,x,4,mute,2,true);pt(x,4,red,false,'P');pt(1,0,ink,false,'A');")
add('a22-angles-unit-vectors','Q6(b)','Vectors','Angles from a × (b × c) = ½b',
 'a is at 90° to b and 60° to c.','Force and motion directions are often found from vector conditions.',
 [('Expand','Expand the triple product.',[("(a · c) b − (a · b) c = ${f('1','2')} b","")]),
  ('Compare','b and c are not parallel.',[("a · c = ${f('1','2')}, &nbsp; a · b = 0","Coefficients of b and c must match.")]),
  ('Angles','Unit vectors give the cosines.',[("cos β = ${f('1','2')}, cos α = 0",""),("<div class='box'>α = 90°, β = 60° &nbsp; (Ans.)</div>","")])],
 "win(-1.3,1.3,-1.3,1.3);frame();ln2(0,0,1,0,red,4);ln2(0,0,0,1,wire,4);ln2(0,0,0.5,0.866,good,4);pt(1,0,red,false,'a');pt(0,1,wire,false,'b');pt(0.5,0.866,good,false,'c');tx('b schematic, β = 60° to c',14,28,ink,14);")
add('a22-perpendicular-direction-cosines','Q7(a)','3D geometry','Direction cosines of a line perpendicular to two lines',
 'Schematic: the green line stands on both lines.','A drill is set square to two edges in this way.',
 [('Cross','Take the cross product.',[("(1, −2, −2) × (0, 2, 1) = (2, −1, 2)","It is perpendicular to both lines.")]),
  ('Length','Find its length.',[("√(4 + 1 + 4) = 3","")]),
  ('Result','Divide by the length.',[("<div class='box'>Direction cosines: ±(${f('2','3')}, −${f('1','3')}, ${f('2','3')}) &nbsp; (Ans.)</div>","")])],
 L2+"ln2(3,0,6,0,wire,4);ln2(3,0,1,-1.5,wire,4);ln2(3,0,3,3+Math.sin(k),good,4);pt(3,0,ink,false,'O');")
tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Apr 2022").replace("April 2023","April 2022").replace("[['apr2023', d['q']","[['apr2022', d['q']")
exec(tail)
