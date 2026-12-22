# Math-I Oct 2022, batch 2: Q3(c), Q4(a)(b)(c). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['oct2022']"))

lesson(folder='z22-euler-function', q='Q3(c)', topic='Partial derivatives', title='Euler theorem for u = φ(Hₙ)', also=[],
 real='Scaling laws in engineering often give a quantity as a function of a homogeneous expression.',
 hint='Example: F(u) = e^u = x² + y². Scaling x, y by t scales F by t².',
 steps=[
 ('Given','First write what is given.',[("u = φ(H<sub>n</sub>), and F(u) = H<sub>n</sub>","F is the inverse of φ."),("∴ F(u) is homogeneous of degree n in x, y, z","")],"g2(1,1)",'H has degree n'),
 ('Euler','Apply Euler theorem to F.',[("x ${f('∂F','∂x')} + y ${f('∂F','∂y')} + z ${f('∂F','∂z')} = nF","Euler theorem for a homogeneous function of degree n.")],"g2(1.4,1.4)",'Euler'),
 ('Chain rule','F depends on x, y, z only through u.',[("${f('∂F','∂x')} = F′(u) ${f('∂u','∂x')}, similarly for y and z","Chain rule."),("F′(u) [x ${f('∂u','∂x')} + y ${f('∂u','∂y')} + z ${f('∂u','∂z')}] = nF(u)","F′(u) is common.")],"g2(1.8,1.8)",'chain rule'),
 ('Result','Divide by F dash u.',[("<div class='box'>x ${f('∂u','∂x')} + y ${f('∂u','∂y')} + z ${f('∂u','∂z')} = ${f('n F(u)','F′(u)')} &nbsp; (Proved)</div>","Valid where F′(u) ≠ 0.")],"g2(2,2)",'proved'),
 ],
 draw="""win(-3,3,-3,3);frame();const t=1+0.6*Math.sin(performance.now()/1500);
for(const [k,col] of [[1,wire],[t,good]]){c.strokeStyle=col;c.lineWidth=3;c.beginPath();c.arc(GX(0),GY(0),k*(GX(1.5)-GX(0)),0,7);c.stroke()}
tx('F = x² + y², scale t = '+t.toFixed(2)+' gives F × '+(t*t).toFixed(2),14,28,ink,14);""")

lesson(folder='z22-evolute-parabola', q='Q4(a)', topic='Curvature & pedal equations', title='Evolute of the parabola y² = 4ax', also=[],
 real='Gear tooth and cam profiles are designed using evolutes, the path of the centre of curvature.',
 hint='The centre of curvature (green) traces the evolute as P moves.',
 steps=[
 ('Point','Take a parametric point on the parabola.',[("Any point: x = at², y = 2at","It satisfies y² = 4ax."),("y<sub>1</sub> = ${f('1','t')}, &nbsp; y<sub>2</sub> = −${f('1','2at³')}","y₁ = (dy/dt)/(dx/dt).")],"g2(1,2)",'P'),
 ('X of centre','Find the x coordinate of the centre of curvature.',[("X = x − ${f('y<sub>1</sub>(1 + y<sub>1</sub>²)','y<sub>2</sub>')} = 2a + 3at²","Formula for the centre of curvature.")],"g2(5,-2)",'X'),
 ('Y of centre','Now the y coordinate.',[("Y = y + ${f('1 + y<sub>1</sub>²','y<sub>2</sub>')} = −2at³","")],"g2(5,-2)",'Y'),
 ('Eliminate','Eliminate the parameter t.',[("t² = ${f('X − 2a','3a')}","From X."),("Y² = 4a²t⁶ = 4a² (${f('X − 2a','3a')})³","Put into Y².")],"g2(2,0)",'cusp at 2a'),
 ('Result','Replace capital letters.',[("<div class='box'>27ay² = 4(x − 2a)³ &nbsp; (Ans.)</div>","A semi cubical parabola with its cusp at (2a, 0).")],"g2(8,5.66)",'evolute'),
 ],
 draw="""win(-1,11,-7,7);frame();clipOn();for(let i=-60;i<60;i++){const s=i/20,n=s+0.05;ln2(s*s,2*s,n*n,2*n,wire,3);ln2(2+3*s*s,-2*s**3,2+3*n*n,-2*n**3,good,3)}
const t=1.4*Math.sin(performance.now()/2000),X=2+3*t*t,Y=-2*t**3;ln2(t*t,2*t,X,Y,mute,2,true);pt(t*t,2*t,red,false,'P');pt(X,Y,good,false,'C');c.restore();tx('a = 1',14,28,ink,14);""")

lesson(folder='z22-tin-can', q='Q4(b)', topic='Maxima & minima', title='Least tin for a closed can', also=[],
 real='Can makers save metal on millions of cans by choosing good proportions.',
 hint='The curve shows tin area against radius. Its lowest point is where h = 2r.',
 steps=[
 ('Volume','Write the volume condition.',[("Let radius = r, height = h. πr²h = 64 ⇒ h = ${f('64','πr²')}","Capacity is fixed.")],"g2(1,134)",'thin can'),
 ('Area','Write the tin area in terms of r.',[("S = 2πr² + 2πrh = 2πr² + ${f('128','r')}, r > 0","Two ends and the curved surface.")],"g2(3,99)",'S(r)'),
 ('Derivative','Set the derivative to zero.',[("${f('dS','dr')} = 4πr − ${f('128','r²')} = 0 ⇒ πr³ = 32","Stationary value.")],"g2(2.17,88.6)",'stationary'),
 ('Test','Check the second derivative.',[("${f('d²S','dr²')} = 4π + ${f('256','r³')} > 0 ⇒ S is minimum","Positive second derivative.")],"g2(2.17,88.6)",'minimum'),
 ('Height','Now find the height.',[("h = ${f('64','πr²')} = ${f('64r','πr³')} = ${f('64r','32')} = 2r","Use πr³ = 32."),("<div class='box'>Tin is minimum when height = diameter. (Shown)</div>","")],"g2(2.17,88.6)",'h = 2r'),
 ],
 draw="""win(0,5,0,180);frame();clipOn();const S=r=>2*Math.PI*r*r+128/r;plot(S,wire,4,false,0.7,5);const r=2.17+1.2*Math.sin(performance.now()/1800);pt(r,S(r),red,false,'P');c.restore();
tx('r = '+r.toFixed(2)+'  h = '+(64/Math.PI/r/r).toFixed(2)+'  S = '+S(r).toFixed(1),14,28,ink,14);""")

lesson(folder='z22-envelope-intercepts', q='Q4(c)', topic='Tangent & normal', title='Envelope of x/a + y/b = 1 with a + b = c', also=[],
 real='A sliding ladder or a folding door sweeps out a curved boundary: the envelope of a family of lines.',
 hint='Every line touches one curve. The drawing shows a, b, c positive (c = 1).',
 steps=[
 ('Family','Reduce to one parameter.',[("b = c − a, so ${f('x','a')} + ${f('y','c − a')} = 1 … (1)","a is now the only parameter.")],"g2(0.25,0.25)",'family'),
 ('Differentiate','Differentiate partially with respect to a.',[("−${f('x','a²')} + ${f('y','(c − a)²')} = 0","x and y are held constant.")],"g2(0.36,0.16)",'contact point'),
 ('Solve','Solve for a and b.',[("${f('a','√x')} = ${f('b','√y')} = ${f('c','√x + √y')}","Take square roots and use a + b = c. Here a, b, x, y are positive.")],"g2(0.16,0.36)",'a and b'),
 ('Eliminate','Put a and b back into the line.',[("${f('x','a')} + ${f('y','b')} = ${f('(√x + √y)²','c')} = 1","")],"g2(0.25,0.25)",'on every line'),
 ('Result','This is a parabola.',[("<div class='box'>√x + √y = √c &nbsp; (Ans.)</div>","For all signs of a and b, squaring gives the parabola (x − y)² − 2c(x + y) + c² = 0.")],"g2(0.64,0.04)",'envelope'),
 ],
 draw="""win(0,1.05,0,1.05);frame();clipOn();for(let i=1;i<12;i++){const a=i/12;ln2(a,0,0,1-a,mute,1)}plot(x=>(1-Math.sqrt(x))**2,good,4,false,0,1);
const a=0.5+0.4*Math.sin(performance.now()/1800);ln2(a,0,0,1-a,wire,3);pt(a*a,(1-a)**2,red,false,'P');c.restore();""")

tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Oct 2022").replace("April 2023","October 2022").replace("[['apr2023', d['q']","[['oct2022', d['q']")
exec(tail)
