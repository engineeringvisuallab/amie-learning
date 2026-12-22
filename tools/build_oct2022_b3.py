# Math-I Oct 2022, batch 3: Q5(a)(b)(c), Q6(a). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['oct2022']"))

lesson(folder='z22-perpendicular-bisectors', q='Q5(a)', topic='Vectors', title='Perpendicular bisectors of a triangle are concurrent', also=[],
 real='A single tower at equal distance from three villages sits at this meeting point.',
 hint='The green point is equally far from A, B and C.',
 steps=[
 ('Setup','Take position vectors of the vertices.',[("Let a, b, c be the position vectors of A, B, C. Midpoints of BC and CA are ${f('b + c','2')} and ${f('c + a','2')}","Midpoint formula.")],"g2(0,0)",'A'),
 ('Two bisectors','Let two bisectors meet at a point.',[("Let the bisectors of BC and CA meet at P (r). They meet since BC and CA are not parallel.",""),("(r − ${f('b + c','2')}) · (c − b) = 0 ⇒ r·(c − b) = ${f('c² − b²','2')} … (1)","Perpendicular means zero dot product. Here b² means b·b."),("r·(a − c) = ${f('a² − c²','2')} … (2)","Same for CA.")],"g2(3,1.5)",'P'),
 ('Add','Add the two equations.',[("(1) + (2): r·(a − b) = ${f('a² − b²','2')}","c terms cancel."),("⇒ (r − ${f('a + b','2')}) · (a − b) = 0","So P is on the perpendicular bisector of AB.")],"g2(3,0)",'mid AB'),
 ('Result','So all three pass through P.',[("<div class='box'>The three perpendicular bisectors are concurrent. (Proved)</div>","The point is the circumcentre.")],"g2(3,1.5)",'circumcentre'),
 ],
 draw="""win(-2,8,-3,7);frame();const A=[0,0],B=[6,0],C=[1+Math.sin(performance.now()/1800),4],y=(C[0]*C[0]+C[1]*C[1]-6*C[0])/(2*C[1]),O=[3,y];
for(const [P,Q] of [[A,B],[B,C],[C,A]]){ln2(P[0],P[1],Q[0],Q[1],wire,3);ln2((P[0]+Q[0])/2,(P[1]+Q[1])/2,O[0],O[1],good,2,true)}
pt(0,0,ink,false,'A');pt(6,0,ink,false,'B');pt(C[0],C[1],ink,false,'C');pt(O[0],O[1],good,false,'P');""")

lesson(folder='z22-linear-independence-uvw', q='Q5(b)', topic='Vectors', title='Test u + v − 2w, u − v − w, u + w for dependence', also=[],
 real='Independent directions are needed to fix a point in space, as in a three axis machine.',
 hint='A non-zero determinant of coefficients means independent.',
 steps=[
 ('Relation','Assume a linear relation.',[("Let x(u + v − 2w) + y(u − v − w) + z(u + w) = 0","x, y, z are scalars.")],"g2(0,0)",'relation'),
 ('Coefficients','Collect u, v and w.',[("(x + y + z)u + (x − y)v + (−2x − y + z)w = 0",""),("u, v, w are independent: x + y + z = 0, x − y = 0, −2x − y + z = 0","Each coefficient must vanish.")],"g2(1,1)",'equations'),
 ('Solve','Solve the three equations.',[("y = x, z = −2x","From the first two."),("−2x − x − 2x = −5x = 0 ⇒ x = y = z = 0","Third equation.")],"g2(0,0)",'only zero'),
 ('Result','Only the zero solution exists.',[("<div class='box'>The vectors are linearly independent. (Ans.)</div>","Check: the coefficient determinant is −5, not zero.")],"g2(2,2)",'independent'),
 ],
 draw="""win(-3,3,-3,3);frame();const k=Math.min(1,(performance.now()%4000)/2500);
for(const [X,Y,col,l] of [[1.8,1,wire,'u+v−2w'],[-1.6,1.4,good,'u−v−w'],[0.4,-2,red,'u+w']]){ln2(0,0,X*k,Y*k,col,4);pt(X*k,Y*k,col,false,l)}
tx('schematic: three independent directions',14,28,ink,14);""")

lesson(folder='z22-sin-sum-vector', q='Q5(c)', topic='Vectors', title='sin(α + β) by vectors', also=[],
 real='Adding two rotations, as in a robot arm with two joints, uses this formula.',
 hint='The angle between the two unit vectors is α + β.',
 steps=[
 ('Unit vectors','Take two unit vectors on opposite sides of the x axis.',[("Let a = cos α i + sin α j","Unit vector at angle α above OX."),("b = cos β i − sin β j","Unit vector at angle β below OX.")],"g2(0.77,0.64)",'a'),
 ('Definition','Use the definition of the cross product.',[("b × a = |b||a| sin(α + β) k = sin(α + β) k … (1)","Rotation from b to a is anticlockwise, so the direction is +k.")],"g2(0.87,-0.5)",'b'),
 ('Components','Now expand in components.',[("b × a = (cos β i − sin β j) × (cos α i + sin α j)",""),("= (sin α cos β + cos α sin β) k … (2)","i × j = k, j × i = −k.")],"g2(0,0)",'O'),
 ('Result','Compare the two results.',[("<div class='box'>sin(α + β) = sin α cos β + cos α sin β &nbsp; (Proved)</div>","From (1) and (2).")],"g2(0.5,0)",'α + β'),
 ],
 draw="""win(-1.3,1.3,-1.3,1.3);frame();const A=0.7+0.3*Math.sin(performance.now()/1700),B=0.52;
ln2(-1.2,0,1.2,0,mute,1);ln2(0,0,Math.cos(A),Math.sin(A),wire,4);ln2(0,0,Math.cos(B),-Math.sin(B),good,4);pt(Math.cos(A),Math.sin(A),wire,false,'a');pt(Math.cos(B),-Math.sin(B),good,false,'b');
tx('sin(α+β) = '+Math.sin(A+B).toFixed(3),14,28,ink,14);""")

lesson(folder='z22-box-product-cross', q='Q6(a)', topic='Vectors', title='Box product of b×c, c×a, a×b', also=[],
 real='Crystal studies use these cross product vectors to build the reciprocal lattice.',
 hint='The box product is the volume of the parallelepiped.',
 steps=[
 ('Definition','Write the box product as dot and cross.',[("LHS = (b × c) · [(c × a) × (a × b)]","Definition of scalar triple product.")],"g2(0,0)",'start'),
 ('Expand','Expand the vector triple product.',[("(c × a) × (a × b) = [c a b] a − [c a a] b","Treat c × a as one vector."),("= [a b c] a","[c a a] = 0, and cyclic order keeps [c a b] = [a b c].")],"g2(2,0)",'a'),
 ('Result','Take the dot product.',[("LHS = [a b c] {(b × c) · a} = [a b c][a b c]",""),("<div class='box'>[b × c &nbsp; c × a &nbsp; a × b] = [a b c]² &nbsp; (Proved)</div>","")],"g2(3,3)",'volume'),
 ],
 draw="""win(-0.5,4.5,-0.5,4.5);frame();const h=1.2+0.3*Math.sin(performance.now()/1600),V=[[0,0],[2.4,0],[3.4,1],[1,1]];
for(let i=0;i<4;i++){const P=V[i],Q=V[(i+1)%4];ln2(P[0],P[1],Q[0],Q[1],wire,3);ln2(P[0]+0.6,P[1]+h*1.6,Q[0]+0.6,Q[1]+h*1.6,wire,3);ln2(P[0],P[1],P[0]+0.6,P[1]+h*1.6,good,3)}
pt(2.4,0,ink,false,'a');pt(1,1,ink,false,'b');pt(0.6,h*1.6,ink,false,'c');""")

tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Oct 2022").replace("April 2023","October 2022").replace("[['apr2023', d['q']","[['oct2022', d['q']")
exec(tail)
