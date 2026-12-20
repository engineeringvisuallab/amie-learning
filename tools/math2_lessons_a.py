# -*- coding: utf-8 -*-
# Mathematics-II lessons A1.. (integration). Exec'd by tools/build_math2_lessons.py (names lesson, HELP, ... come from there).
# ================================================================ A1  (Oct 2024 Q1(a))
lesson(folder='integral-sqrt-quadratic', tag='AMIE Oct 2024 Q1(a)', marks='6 marks', topic='Integration',
 title='Integral of (x^3 + 6x^2 + 9x - 1) / sqrt(x^2 + 4x + 1): divide, substitute, standard form (voice lesson with exam script)',
 meta='Interactive 2D lesson with a voice teacher: split a cubic over the square root of a quadratic by division, integrate one piece by the substitution u = x^2 + 4x + 1 and the other by the standard logarithm form, then check by differentiating. Exam answer script included.',
 h1='Integrating a cubic over the square root of a quadratic',
 real='<b>Going backwards from a rate to a total:</b> an integral rebuilds the whole from its rate of change, like finding the length of a curved cable from how its slope changes, or the water collected from the flow rate. Square roots of quadratics appear again and again in such lengths and areas, so this exact method (divide, substitute, use the standard form) is one every engineer must know.',
 hint="Watch the graph: the dark curve is the fraction. The orange and red pieces add up to it. The green curves are the integrals, and the short line shows their slope. Follow the teacher's pointer.",
 aria='Graph of the fraction, its two pieces, and the integral curves with a moving point and a tangent line',
 data=r'''const sq=s=>`&radic;<span style="border-top:1px solid currentColor">${s}</span>`;
const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(a)</div>","<u>Given:</u> I = &int; "+f("x&sup3; + 6x&sup2; + 9x &minus; 1",sq("x&sup2; + 4x + 1"))+" dx","<u>To find:</u> the indefinite integral I."],
["<u>Solution:</u> divide the numerator by x&sup2; + 4x + 1. The quotient is (x + 2) and the remainder is &minus;3, so",eq("x&sup3; + 6x&sup2; + 9x &minus; 1 = (x + 2)(x&sup2; + 4x + 1) &minus; 3",1),"<i>Check:</i> (x + 2)(x&sup2; + 4x + 1) = x&sup3; + 6x&sup2; + 9x + 2, and 2 &minus; 3 = &minus;1.","Using (1),",eq("I = &int;(x + 2)"+sq("x&sup2; + 4x + 1")+" dx &minus; 3&int; "+f("dx",sq("x&sup2; + 4x + 1"))+" = I<sub>1</sub> &minus; 3I<sub>2</sub>",2)],
["<u>For I<sub>1</sub>:</u> put u = x&sup2; + 4x + 1. Then du = (2x + 4) dx = 2(x + 2) dx, so (x + 2) dx = "+f("1","2")+" du.",eq("I<sub>1</sub> = "+f("1","2")+"&int;u<sup>1/2</sup> du = "+f("1","2")+" &times; "+f("2","3")+" u<sup>3/2</sup> = "+f("1","3")+"(x&sup2; + 4x + 1)<sup>3/2</sup>",3)],
["<u>For I<sub>2</sub>:</u> complete the square, x&sup2; + 4x + 1 = (x + 2)&sup2; &minus; (&radic;3)&sup2;. Using the standard form &int; "+f("dX",sq("X&sup2; &minus; a&sup2;"))+" = ln|X + "+sq("X&sup2; &minus; a&sup2;")+"| with X = x + 2 and a = &radic;3,",eq("I<sub>2</sub> = &int; "+f("dx",sq("(x + 2)&sup2; &minus; (&radic;3)&sup2;"))+" = ln|x + 2 + "+sq("x&sup2; + 4x + 1")+"|",4)],
["Putting (3) and (4) in (2),","<div class='box'><b>Ans.</b> I = "+f("1","3")+"(x&sup2; + 4x + 1)<sup>3/2</sup> &minus; 3 ln|x + 2 + "+sq("x&sup2; + 4x + 1")+"| + C</div>","where C is the constant of integration."],
["<u>Check by differentiation:</u>",eq(f("d","dx")+"[ "+f("1","3")+"(x&sup2; + 4x + 1)<sup>3/2</sup> ] = (x + 2)"+sq("x&sup2; + 4x + 1"),5),eq(f("d","dx")+"[ &minus;3 ln|x + 2 + "+sq("x&sup2; + 4x + 1")+"| ] = "+f("&minus;3",sq("x&sup2; + 4x + 1")),6),"Adding (5) and (6) and using (1) gives back "+f("x&sup3; + 6x&sup2; + 9x &minus; 1",sq("x&sup2; + 4x + 1"))+". "+TH+" the answer is correct.","<i>Exam tip:</i> never forget + C. A quick differentiation check costs half a minute."]];
const N=[
"Welcome. The question gives us a fraction: x cubed plus six x squared plus nine x minus one, all over the square root of x squared plus four x plus one. We must integrate it. Look at the dark curve on the graph: that is this fraction. Integrating means finding a new curve whose slope, at every point, equals the height of the dark curve. The shaded area under the dark curve, from zero up to the moving point, is exactly the rise of that new curve. So our job is to find the formula of the new curve.",
"Step one. The top is a cubic and the bottom is a square root of a quadratic, so we first divide the numerator by the quadratic. The quotient is x plus two, and the remainder is minus three. So the numerator equals x plus two, times the quadratic, minus three. Check: x plus two times the quadratic gives x cubed plus six x squared plus nine x plus two, and two minus three is minus one. Correct. Now divide everything by the square root. The fraction splits into two simple pieces: x plus two times the square root of the quadratic, which is the orange curve, and minus three over the square root of the quadratic, which is the red curve. On the graph, the dark curve is exactly the orange curve plus the red curve. We call the two integrals I one and I two.",
"Step two. Integral I one: x plus two, times the square root of the quadratic. Look closely. The derivative of the quadratic is two x plus four, which is two times x plus two. So the factor x plus two is almost the derivative of what sits inside the root. This is the signal for a substitution. Put u equal to x squared plus four x plus one. Then du equals two times x plus two, dx. So x plus two, dx, equals one half du. The integral becomes one half, times the integral of u to the power one half. The power rule gives one half, times two thirds, u to the three halves, which is one third u to the three halves. Back in x, I one is one third, times the quadratic to the power three halves. On the graph the green curve is I one, and the short line shows that its slope equals the height of the orange curve.",
"Step three. Integral I two: one over the square root of the quadratic. Here we complete the square. x squared plus four x plus one equals x plus two, all squared, minus three, and three is the square of root three. Now it matches a standard form: the integral of one over the square root of X squared minus a squared is the natural log of X plus the square root of X squared minus a squared. Here X is x plus two and a is root three. So I two equals the natural log of, x plus two plus the square root of the quadratic. The green curve is minus three times this, and its slope matches the red curve.",
"Step four. Put the results into equation two. I equals I one minus three I two. So the integral equals one third, times the quadratic to the power three halves, minus three times the natural log of x plus two plus the square root of the quadratic, plus a constant C. Never forget the constant: the whole curve can slide up or down and its slope does not change. On the graph, the final green curve is the sum of the two dashed pieces. At the moving point, add their heights.",
"Step five. The check. Differentiate the answer. The first term gives x plus two, times the square root of the quadratic. The second term gives minus three over the square root of the quadratic. Their sum, using equation one, is exactly the original fraction. On the graph, the slope of the final green curve at the moving point equals the height of the dark curve, and the number is shown on the screen. So the integral is correct. In the exam, write the plus C, and if time allows, show this quick check."];
const T=["Part (a): what is asked","Step 1: divide the numerator","Step 2: I1 by substitution","Step 3: I2 by a standard form","Step 4: put the parts together","Step 5: check by differentiating"];
const q2=x=>x*x+4*x+1,sqq=x=>Math.sqrt(q2(x)),fF=x=>(x*x*x+6*x*x+9*x-1)/sqq(x),g1=x=>(x+2)*sqq(x),h1=x=>-3/sqq(x),
I1=x=>q2(x)**1.5/3,I2=x=>-3*Math.log(x+2+sqq(x)),FF=x=>I1(x)+I2(x),XM=()=>.3+3.4*(.5+.5*Math.sin(performance.now()/1000*.6));''',
 draw=HELP + r'''win(0,4,-10,66);frame();
for(let v=0;v<=4;v++){Ln(GX(v),gy+gh,GX(v),gy+gh+4,mute,1);Tx(String(v),GX(v)-3,gy+gh+17,mute,11)}
[0,20,40,60].forEach(v=>{Ln(gx-4,GY(v),gx,GY(v),mute,1);Tx(String(v),6,GY(v)+4,mute,11)});Tx('x',gx+gw-10,gy+gh+17,mute,12,true);
const xm=XM(),tg=(fn,sl,col)=>{Ln(GX(xm-.55),GY(fn(xm)-.55*sl),GX(xm+.55),GY(fn(xm)+.55*sl),col,4)};
clipOn();
if(st==0){c.beginPath();c.moveTo(GX(0),GY(0));for(let i=0;i<=60;i++){const x=xm*i/60;c.lineTo(GX(x),GY(fF(x)))}c.lineTo(GX(xm),GY(0));c.closePath();c.globalAlpha=.25;c.fillStyle=wire;c.fill();c.globalAlpha=1;
 plot(fF,ink,4)}
if(st==1){plot(fF,ink,4);plot(g1,wire,3);plot(h1,red,3)}
if(st==2){plot(g1,wire,3);plot(I1,good,4);tg(I1,g1(xm),good)}
if(st==3){plot(h1,red,3);plot(I2,good,4);tg(I2,h1(xm),good)}
if(st==4){plot(I1,wire,2.5,true);plot(I2,red,2.5,true);plot(FF,good,4)}
if(st==5){plot(fF,ink,3,true);plot(FF,good,4);tg(FF,fF(xm),good)}
c.restore();
const X=GX(xm);Ln(X,gy,X,gy+gh,mute,1,true);
if(st==0)Dt(X,GY(fF(xm)),ink,6);
if(st==1){Dt(X,GY(fF(xm)),ink,6);Dt(X,GY(g1(xm)),wire,5);Dt(X,GY(h1(xm)),red,5)}
if(st==2)Dt(X,GY(I1(xm)),good,6);
if(st==3)Dt(X,GY(I2(xm)),good,6);
if(st==4){Dt(X,GY(I1(xm)),wire,5);Dt(X,GY(I2(xm)),red,5);Dt(X,GY(FF(xm)),good,6)}
if(st==5)Dt(X,GY(FF(xm)),good,6);
const LG=[
 [['dark curve: f(x) = (x\u00b3+6x\u00b2+9x\u22121) / \u221a(x\u00b2+4x+1)',ink],['shaded area = rise of the integral',wire],['we need the curve whose slope is f(x)',mute]],
 [['dark: f(x)',ink],['orange: (x+2)\u221a(x\u00b2+4x+1)',wire],['red: \u22123 / \u221a(x\u00b2+4x+1)',red],['f = orange + red at every x',mute]],
 [['orange: (x+2)\u221a(x\u00b2+4x+1)',wire],['green: I\u2081 = (1/3)(x\u00b2+4x+1)^(3/2)',good],['slope of green = height of orange',mute]],
 [['red: \u22123 / \u221a(x\u00b2+4x+1)',red],['green: \u22123 ln(x+2+\u221a(x\u00b2+4x+1))',good],['slope of green = height of red',mute]],
 [['I = I\u2081 \u2212 3I\u2082  (green = orange + red)',good],['dashed: the two pieces',mute],['at the moving point add their heights',mute]],
 [['slope of the green curve at x = '+xm.toFixed(2)+' : '+((FF(xm+1e-5)-FF(xm-1e-5))/2e-5).toFixed(3),good],['height of the dark curve f('+xm.toFixed(2)+') = '+fF(xm).toFixed(3),ink],['they are equal: the answer is correct',mute]]];
LG[st].forEach((e,k)=>Tx(e[0],gx,36+k*24,e[1],13,true));
''')
