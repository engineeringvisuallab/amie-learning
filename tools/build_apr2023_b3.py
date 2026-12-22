# Math-I Apr 2023, batch 3: Q5(c) to Q7(b). Reuses the machinery of build_apr2023_b2.py.
# Run from repo root:  python3 tools/build_apr2023_b3.py
src = open('tools/build_apr2023_b2.py', encoding='utf-8').read()
head, tail = src[:src.index("lesson(folder=")], src[src.index("def q(s): return"):]
exec(head)
V = lambda s: '<span style="text-decoration:overline">%s</span>' % s

lesson(folder='y23-law-of-cosines', q='Q5(c)', topic='Vectors', title='Law of cosines by the dot product', also=[],
 real='Surveyors use this law to find a distance that cannot be measured directly, from two sides and the angle between them.',
 hint='c is the third side: c = b &minus; a.',
 steps=[
 ('Triangle', 'Take two sides of a triangle as vectors a and b.',
  [("Let two sides of a triangle be the vectors <b>a</b> and <b>b</b>, with angle &theta; between them", "Both vectors start at the same vertex."),
   ("&there4; third side <b>c</b> = <b>b</b> &minus; <b>a</b>", "Triangle law: a + c = b.")], "g2(4,2.5)", 'side c'),
 ('Dot product', 'Take the dot product of c with itself.',
  [("c<sup>2</sup> = <b>c</b> &middot; <b>c</b> = (<b>b</b> &minus; <b>a</b>) &middot; (<b>b</b> &minus; <b>a</b>)", "For any vector, v &middot; v = |v|<sup>2</sup>.")], "g2(4,2.5)", 'c.c'),
 ('Expand', 'Expand using the distributive and commutative laws.',
  [("= <b>b</b>&middot;<b>b</b> &minus; <b>b</b>&middot;<b>a</b> &minus; <b>a</b>&middot;<b>b</b> + <b>a</b>&middot;<b>a</b>", "Distributive law."),
   ("= a<sup>2</sup> + b<sup>2</sup> &minus; 2 <b>a</b>&middot;<b>b</b>", "Commutative law: a &middot; b = b &middot; a.")], "g2(3,0)", 'side a'),
 ('Geometry', 'Use the geometric meaning of the dot product.',
  [("But <b>a</b>&middot;<b>b</b> = ab cos &theta;", "Dot product = product of lengths times cosine of the angle."),
   ("<div class='box'>c<sup>2</sup> = a<sup>2</sup> + b<sup>2</sup> &minus; 2ab cos &theta; &nbsp; (Proved)</div>", "For &theta; = 90&deg; it becomes Pythagoras theorem.")], "g2(1,0.4)", 'angle'),
 ],
 draw="""win(-4,9,-1.5,8.39);frame();clipOn();const th=1.3+0.6*Math.sin(performance.now()/2000),A=[6,0],B=[5*Math.cos(th),5*Math.sin(th)];
ln2(0,0,A[0],A[1],wire,4);ln2(0,0,B[0],B[1],good,4);ln2(A[0],A[1],B[0],B[1],red,4);pt(0,0,ink,false,'O');pt(A[0],A[1],wire,false,'a');pt(B[0],B[1],good,false,'b');c.restore();
const C=Math.sqrt(61-60*Math.cos(th));tx('a = 6, b = 5, theta = '+(th*180/Math.PI).toFixed(0)+'°',14,28,ink,14);tx('c = '+C.toFixed(2),14,50,red,14);""")

lesson(folder='y23-point-line-distance', q='Q6(a)', topic='3D geometry', title='Shortest distance of a point from a line', also=[],
 real='The shortest connection pipe from a house to a straight main meets the main at a right angle.',
 hint='The red segment PF is perpendicular to the line AB. Drag to rotate.',
 steps=[
 ('Vectors', 'Form the vector along the line and the vector from A to P.',
  [("%s = B &minus; A = &minus;3<b>i</b> &minus; 4<b>j</b>" % V('AB'), "B(&minus;1, 0, 1) minus A(2, 4, 1)."),
   ("%s = P &minus; A = &minus;<b>i</b> &minus; 6<b>j</b> &minus; 2<b>k</b>" % V('AP'), "P(1, &minus;2, &minus;1) minus A.")], "g3([2,4,1])", 'A'),
 ('Formula', 'The distance is the size of the cross product divided by the length of AB.',
  [("d = AP sin &theta; = ${f('|%s &times; %s|','|%s|')}" % (V('AP'), V('AB'), V('AB')), "&theta; is the angle between AP and the line.")], "g3([1,-2,-1])", 'P'),
 ('Cross product', 'Work out the cross product.',
  [("%s &times; %s = ${det([-1,-6,-2],[-3,-4,0])}" % (V('AP'), V('AB')), "Second row AP, third row AB."),
   ("= &minus;8<b>i</b> + 6<b>j</b> &minus; 14<b>k</b>", "i: 0 &minus; 8. j: 6 &minus; 0. k: 4 &minus; 18.")], "g3([-1,0,1])", 'B'),
 ('Magnitudes', 'Find both magnitudes.',
  [("|%s &times; %s| = &radic;(64 + 36 + 196) = &radic;296" % (V('AP'), V('AB')), ""),
   ("|%s| = &radic;(9 + 16) = 5" % V('AB'), "")], "g3([0.5,2,1])", 'line AB'),
 ('Result', 'So the shortest distance is about three point four four.',
  [("<div class='box'>d = ${f('&radic;296','5')} &asymp; 3.44 units &nbsp; (Ans.)</div>", "Check: the foot is F(&minus;1.24, &minus;0.32, 1) and PF &middot; AB = 0.")], "g3([-1.24,-0.32,1])", 'foot F'),
 ],
 draw="""arrow(O,[5,0,0],line,1,false,'x');arrow(O,[0,5,0],line,1,false,'y');arrow(O,[0,0,5],line,1,false,'z');
const A=[2,4,1],B=[-1,0,1],P=[1,-2,-1],F=[-1.24,-0.32,1];seg([3.5,6,1],[-2.5,-2,1],wire,4);seg(A,P,mute,2,true);seg(P,F,red,4);
dot(A,ink,'A');dot(B,ink,'B');dot(P,red,'P');dot(F,good,'F');tx('d = PF = 3.44',14,28,ink,14);""")

lesson(folder='y23-plane-wind', q='Q6(b)', topic='Vectors', title='Velocity of a plane flying in a wind', also=[],
 real='A pilot, or a boatman crossing a river, must aim partly against the flow to travel straight.',
 hint='air velocity (green) + wind (red) = ground velocity (orange).',
 steps=[
 ('Axes', 'Take i towards east and j towards north.',
  [("Let <b>i</b> = unit vector to the east, <b>j</b> = unit vector to the north", "This choice of axes is our own."),
   ("Required ground velocity: <b>v</b><sub>g</sub> = 200<b>j</b> mph", "Due north at 200 mph as seen from the ground.")], "g2(0,100)", 'ground velocity'),
 ('Wind', 'A wind from the northwest blows towards the southeast.',
  [("Wind from north west blows towards south east", "A wind is named after the direction it comes from."),
   ("<b>v</b><sub>w</sub> = 50(cos 45&deg; <b>i</b> &minus; sin 45&deg; <b>j</b>) = 25&radic;2 (<b>i</b> &minus; <b>j</b>)", "25&radic;2 = 35.36.")], "g2(-18,218)", 'wind'),
 ('Relation', 'Ground velocity equals air velocity plus wind velocity.',
  [("<b>v</b><sub>g</sub> = <b>v</b><sub>a</sub> + <b>v</b><sub>w</sub> &rArr; <b>v</b><sub>a</sub> = <b>v</b><sub>g</sub> &minus; <b>v</b><sub>w</sub>", "v<sub>a</sub> is the velocity of the plane in the air.")], "g2(-18,118)", 'air velocity'),
 ('Result', 'Subtract to get the air velocity.',
  [("<b>v</b><sub>a</sub> = 200<b>j</b> &minus; 35.36<b>i</b> + 35.36<b>j</b>", ""),
   ("<div class='box'><b>v</b><sub>a</sub> = &minus;35.36<b>i</b> + 235.36<b>j</b> mph &nbsp; (Ans.)</div>", "Speed = 238.0 mph, heading about 8.5&deg; west of north.")], "g2(-35.36,235.36)", 'aim here'),
 ],
 draw="""win(-184,184,-20,260);frame();clipOn();const A=[-35.36,235.36],G=[0,200];
ln2(0,0,G[0],G[1],wire,4);ln2(0,0,A[0],A[1],good,4);ln2(A[0],A[1],G[0],G[1],red,4);
const u=(performance.now()/3000)%1;pt(0,200*u,ink,false,'plane');pt(0,0,ink,false,'start');pt(G[0],G[1],wire,false,'200j');pt(A[0],A[1],good,false,'');c.restore();
tx('air: -35.36 i + 235.36 j',14,28,good,14);tx('wind: 35.36 i - 35.36 j',14,50,red,14);tx('ground: 200 j',14,72,wire,14);""")

lesson(folder='y23-acceleration-tn', q='Q6(c)', topic='Vectors', title='Tangential and normal acceleration', also=[('apr2022', 'Q6(c)', 7)],
 real='On a road curve a vehicle feels two effects: speeding up or braking along the road, and a sideways pull v&sup2;/&rho;.',
 hint='Green: along T. Red: along N. Black: total acceleration.',
 steps=[
 ('Velocity', 'Velocity is along the unit tangent.',
  [("Velocity <b>v</b> = v <b>T</b>, where v = ${f('ds','dt')} and <b>T</b> = unit tangent", "v is the speed and s is the arc length.")], "g2(5,0)", 'tangent'),
 ('Differentiate', 'Differentiate with the product rule.',
  [("<b>a</b> = ${f('d<b>v</b>','dt')} = ${f('dv','dt')} <b>T</b> + v ${f('d<b>T</b>','dt')} &nbsp; &hellip; (1)", "Both the speed and the direction can change.")], "g2(3.5,2.1)", 'product rule'),
 ('Change of T', 'Use the chain rule and the Frenet formula.',
  [("${f('d<b>T</b>','dt')} = ${f('d<b>T</b>','ds')} ${f('ds','dt')} = v ${f('d<b>T</b>','ds')}", "Chain rule."),
   ("Frenet&ndash;Serret: ${f('d<b>T</b>','ds')} = &kappa;<b>N</b> = ${f('<b>N</b>','&rho;')}", "N = unit principal normal, &kappa; = curvature, &rho; = radius of curvature."),
   ("&there4; ${f('d<b>T</b>','dt')} = ${f('v','&rho;')} <b>N</b>", "")], "g2(0,3)", 'normal'),
 ('Result', 'Substitute in equation one.',
  [("Putting in (1):", ""),
   ("<div class='box'><b>a</b> = ${f('dv','dt')} <b>T</b> + ${f('v<sup>2</sup>','&rho;')} <b>N</b> &nbsp; (Shown)</div>", "First part: tangential acceleration. Second part: normal (centripetal) acceleration.")], "g2(-5,0)", 'two parts'),
 ],
 draw="""win(-9.2,9.2,-7,7);frame();clipOn();for(let i=0;i<120;i++){const a=i*6.2832/120,b=(i+1)*6.2832/120;ln2(5*Math.cos(a),3*Math.sin(a),5*Math.cos(b),3*Math.sin(b),wire,3)}
const s=performance.now()/2200,t=s+0.35*Math.sin(s),w=1+0.35*Math.cos(s),dw=-0.35*Math.sin(s),x=5*Math.cos(t),y=3*Math.sin(t);
const vx=-5*Math.sin(t)*w,vy=3*Math.cos(t)*w,ax=-5*Math.cos(t)*w*w-5*Math.sin(t)*dw,ay=-3*Math.sin(t)*w*w+3*Math.cos(t)*dw;
const m=Math.hypot(vx,vy),Tx=vx/m,Ty=vy/m,at=ax*Tx+ay*Ty,nx=ax-at*Tx,ny=ay-at*Ty,k=0.7;
ln2(x,y,x+at*Tx*k,y+at*Ty*k,good,4);ln2(x,y,x+nx*k,y+ny*k,red,4);ln2(x,y,x+ax*k,y+ay*k,ink,2);pt(x+ax*k,y+ay*k,ink,false,'a');pt(x,y,wire,false,'');c.restore();
tx('dv/dt = '+at.toFixed(2)+'    v²/rho = '+Math.hypot(nx,ny).toFixed(2),14,28,ink,14);""")

lesson(folder='y23-direction-cosines', q='Q7(a)', topic='3D geometry', title='Condition for three numbers to be direction cosines', also=[],
 real='A direction in space, such as the axis of a drill, needs three cosines, but only two of them are free.',
 hint='The unit vector (drawn 5 times longer) has components l, m, n. Drag to rotate.',
 steps=[
 ('Definition', 'Define the direction cosines of a vector.',
  [("<b>Only if part:</b> let l, m, n be the direction cosines of <b>r</b> = x<b>i</b> + y<b>j</b> + z<b>k</b>, r &ne; 0", "&ldquo;If and only if&rdquo; needs a proof in both directions."),
   ("l = cos &alpha; = ${f('x','r')}, m = cos &beta; = ${f('y','r')}, n = cos &gamma; = ${f('z','r')}", "&alpha;, &beta;, &gamma; are the angles with the x, y, z axes.")], "g3([2,3,3.46])", 'vector r'),
 ('Sum of squares', 'Square and add.',
  [("l<sup>2</sup> + m<sup>2</sup> + n<sup>2</sup> = ${f('x<sup>2</sup> + y<sup>2</sup> + z<sup>2</sup>','r<sup>2</sup>')}", ""),
   ("= ${f('r<sup>2</sup>','r<sup>2</sup>')} = 1", "Because r<sup>2</sup> = x<sup>2</sup> + y<sup>2</sup> + z<sup>2</sup>.")], "g3([2,0,0])", 'component l'),
 ('Converse', 'Now prove the converse.',
  [("<b>If part:</b> let l<sup>2</sup> + m<sup>2</sup> + n<sup>2</sup> = 1", ""),
   ("Take <b>u</b> = l<b>i</b> + m<b>j</b> + n<b>k</b>; then |<b>u</b>| = 1", "So such a vector always exists.")], "g3([2,3,0])", 'shadow'),
 ('Cosines', 'The cosines of this unit vector are exactly l, m and n.',
  [("cos &alpha; = ${f('<b>u</b> &middot; <b>i</b>','|<b>u</b>|')} = l; similarly cos &beta; = m, cos &gamma; = n", "u . i picks out the i component."),
   ("<div class='box'>l, m, n are direction cosines &hArr; l<sup>2</sup> + m<sup>2</sup> + n<sup>2</sup> = 1 &nbsp; (Proved)</div>", "")], "g3([2,3,3.46])", 'u'),
 ],
 draw="""arrow(O,[6,0,0],line,1,false,'x');arrow(O,[0,6,0],line,1,false,'y');arrow(O,[0,0,6],line,1,false,'z');
const P=[2,3,3.464];arrow(O,P,wire,4,false,'u');seg(O,[2,0,0],good,4);seg([2,0,0],[2,3,0],red,4);seg([2,3,0],P,ink,3);seg(O,[2,3,0],mute,1,true);
tx('l = 0.40, m = 0.60, n = 0.69',14,28,ink,14);tx('l² + m² + n² = 1',14,50,good,14);if(!drag)yaw+=0.0025;""")

lesson(folder='y23-plane-three-points', q='Q7(b)', topic='3D geometry', title='Plane containing three points', also=[],
 real='Three survey points fix one flat surface, for example a sloping roof or a graded ground.',
 hint='The normal n is perpendicular to the triangle ABC. Drag to rotate.',
 steps=[
 ('Two sides', 'Form two vectors lying in the plane.',
  [("Let A(1, 2, 3), B(3, 2, 1), C(&minus;1, 0, 2)", ""),
   ("%s = 2<b>i</b> &minus; 2<b>k</b>, &nbsp; %s = &minus;2<b>i</b> &minus; 2<b>j</b> &minus; <b>k</b>" % (V('AB'), V('AC')), "B &minus; A and C &minus; A.")], "g3([1,2,3])", 'A'),
 ('Normal', 'Their cross product is normal to the plane.',
  [("<b>n</b> = %s &times; %s = ${det([2,0,-2],[-2,-2,-1])}" % (V('AB'), V('AC')), "A cross product is perpendicular to both vectors."),
   ("= &minus;4<b>i</b> + 6<b>j</b> &minus; 4<b>k</b> = &minus;2(2<b>i</b> &minus; 3<b>j</b> + 2<b>k</b>)", "Only the direction of the normal matters.")], "g3([1,1.33,2])", 'plane ABC'),
 ('Equation', 'Write the plane through A with this normal.',
  [("2(x &minus; 1) &minus; 3(y &minus; 2) + 2(z &minus; 3) = 0", "a(x &minus; x<sub>1</sub>) + b(y &minus; y<sub>1</sub>) + c(z &minus; z<sub>1</sub>) = 0."),
   ("<div class='box'>2x &minus; 3y + 2z = 2 &nbsp; (Ans.)</div>", "")], "g3([3,2,1])", 'B'),
 ('Check', 'Check the other two points.',
  [("Check: B: 6 &minus; 6 + 2 = 2; &nbsp; C: &minus;2 &minus; 0 + 4 = 2", "Both points satisfy the equation.")], "g3([-1,0,2])", 'C'),
 ],
 draw="""arrow(O,[5,0,0],line,1,false,'x');arrow(O,[0,5,0],line,1,false,'y');arrow(O,[0,0,5],line,1,false,'z');
if(!window.__y){window.__y=1;yaw=2.4}
const A=[1,2,3],B=[3,2,1],C=[-1,0,2],G=[1,4/3,2];c.beginPath();[A,B,C].forEach((p,i)=>{const s=pr(p);i?c.lineTo(s[0],s[1]):c.moveTo(s[0],s[1])});c.closePath();
c.globalAlpha=.22;c.fillStyle=wire;c.fill();c.globalAlpha=1;c.strokeStyle=wire;c.lineWidth=3;c.stroke();arrow(G,[1+1.6,4/3-2.4,2+1.6],red,3,false,'n');
dot(A,ink,'A');dot(B,ink,'B');dot(C,ink,'C');tx('2x - 3y + 2z = 2',14,28,ink,14);if(!drag)yaw+=0.0025;""")

exec(tail)
