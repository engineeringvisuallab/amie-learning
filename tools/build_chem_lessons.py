#!/usr/bin/env python3
"""Builds the Chemistry lessons (one folder each under lessons/chem/) from tools/lesson_template.html.
Run from the repository root:  python3 tools/build_chem_lessons.py && python3 tools/build_catalog.py
Same idea as tools/build_fluid_lessons.py: each lesson = data (SOL exam-script lines, N narration, T step titles) + draw() code.
Pointer targets (teacher's pointer) live in tools/chem_pointers.py (PTR_CHEM). Do not run tools/add_ui.py directly."""
import os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import add_ui
from chem_pointers import PTR_CHEM
from chem_data import LESSONS as CL, Q as CQ, PAPERS as CP
SHORT = {x['id']: x['short'] for x in CP}

TPL = open(os.path.join(ROOT, 'tools', 'lesson_template.html')).read()
SUBJ, SUBJ_NAME = 'chem', 'Chemistry'
HEAD = "const ink=css('--ink'),mute=css('--mute'),wire=css('--wire'),good=css('--good'),red=css('--red'),line=css('--line');c.clearRect(0,0,520,520);\n"
# shared little drawing helpers, pasted at the top of every draw()
HELP = r'''const t=performance.now()/1000,cd=css('--card');
const Tx=(s,x,y,col,sz,b)=>{c.fillStyle=col;c.font=(b?'bold ':'')+(sz||12)+'px system-ui,sans-serif';c.fillText(s,x,y)};
const Ln=(x0,y0,x1,y1,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||1.5;c.setLineDash(dash?[5,4]:[]);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])};
const Dt=(x,y,col,r)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,r||5,0,7);c.fill()};
const Bx=(x,y,w,h,col,a)=>{c.globalAlpha=a==null?.5:a;c.fillStyle=col;c.fillRect(x,y,w,h);c.globalAlpha=1;c.strokeStyle=col;c.lineWidth=2;c.strokeRect(x,y,w,h)};
'''
L = []

def lesson(**k):
    L.append(k)

# ================================================================ LESSON A
lesson(folder='pcl5-kp-derivation', tag='AMIE Oct 2024 Q1(b); Apr 2022 Q2(b), Q2(c)', marks='9 marks (Oct 2024 Q1(b)); 6 + 4 marks (Apr 2022 Q2(b), Q2(c))', topic='Chemical equilibrium',
 title='Kp of PCl5 dissociation: deduce the expression and the effect of pressure (voice lesson with exam script)',
 meta='Interactive 2D lesson: PCl5 splits into PCl3 and Cl2 in a closed flask. Deduce Kp = alpha squared P over (1 minus alpha squared), and see why more pressure pushes the equilibrium back to PCl5. Hear an English teacher while the exam answer is written. Based on AMIE Chemistry Oct 2024 Q1(b) and Apr 2022 Q2(b), Q2(c).',
 h1='PCl\u2085 \u21cc PCl\u2083 + Cl\u2082: Kp in terms of pressure, and what pressure does',
 real='<b>PCl\u2085</b> is used in factories to put chlorine into other compounds (for example to make acid chlorides). Heated in a closed vessel it splits into PCl\u2083 and Cl\u2082, but the pieces also join back. A chemical engineer must know <b>how much PCl\u2085 survives</b> at a given pressure, and Kp is the number that tells it.',
 hint="Watch the flask: molecules split and re-join. Follow the teacher's pointer: the flask, the table of moles, then the graph of how much splits at each pressure.",
 aria='Flask with PCl5, PCl3 and Cl2 molecules, a bar table of moles, and a graph of degree of dissociation against pressure',
 card='PCl5 equilibrium: Kp and the effect of pressure',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1(b), 2(b) and 2(c)</div>","<u>Given:</u> PCl<sub>5</sub>(g) &#8652; PCl<sub>3</sub>(g) + Cl<sub>2</sub>(g)","<u>To deduce:</u> K<sub>p</sub> in terms of the total pressure P and the degree of dissociation &alpha;; and the effect of pressure on the equilibrium."],
["<u>Solution:</u> By the law of mass action, in terms of partial pressures,",eq("K<sub>p</sub> = "+f("p<sub>PCl3</sub> &middot; p<sub>Cl2</sub>","p<sub>PCl5</sub>"),1)],
["Let 1 mole of PCl<sub>5</sub> be taken, &alpha; = degree of dissociation, P = total pressure at equilibrium.","At equilibrium: &nbsp; PCl<sub>5</sub> = 1 &minus; &alpha;, &nbsp; PCl<sub>3</sub> = &alpha;, &nbsp; Cl<sub>2</sub> = &alpha;",eq("total moles = (1 &minus; &alpha;) + &alpha; + &alpha; = 1 + &alpha;",2)],
["Partial pressure = mole fraction &times; total pressure. From (2),",eq("p<sub>PCl5</sub> = "+f("1 &minus; &alpha;","1 + &alpha;")+" P",3),eq("p<sub>PCl3</sub> = p<sub>Cl2</sub> = "+f("&alpha;","1 + &alpha;")+" P",4)],
["Putting (3) and (4) in (1),",eq("K<sub>p</sub> = "+f("[&alpha;/(1 + &alpha;)]&sup2; P&sup2;","[(1 &minus; &alpha;)/(1 + &alpha;)] P")+" = "+f("&alpha;&sup2; P","(1 + &alpha;)(1 &minus; &alpha;)")),"<div class='box'>K<sub>p</sub> = "+f("&alpha;&sup2; P","1 &minus; &alpha;&sup2;")+"</div>"],
["<u>Effect of pressure:</u> K<sub>p</sub> depends only on temperature, so it is constant. For small &alpha;, 1 &minus; &alpha;&sup2; &asymp; 1, so",eq("&alpha; &asymp; &radic;(K<sub>p</sub>/P)",5),"As P increases, &alpha; decreases. <div class='box'>Increase of pressure shifts the equilibrium to the LEFT (towards PCl<sub>5</sub>: 1 mole), since the forward reaction increases the number of moles (&Delta;n = +1). This is Le Chatelier&rsquo;s principle.</div>"],
["<u>Illustration:</u> if &alpha; = 0.5 at P = 1 atm, K<sub>p</sub> = "+f("0.25 &times; 1","0.75")+" = 0.333 atm. At P = 4 atm, &alpha;&sup2; = "+f("K<sub>p</sub>","K<sub>p</sub> + P")+" = "+f("0.333","4.333")+" = 0.0769, so &alpha; = 0.277.",TH+" &alpha; falls from 0.50 to 0.28 when the pressure rises four times &nbsp;&#10003;"]];
const N=[
"Welcome. Imagine a closed flask holding PCl five. When heated, each PCl five molecule can split into a PCl three molecule and a chlorine molecule. But the pieces also bump into each other and join back. Splitting and joining go on together, and the flask settles into a balance called equilibrium. The question asks us to deduce an expression for the equilibrium constant in terms of pressure, called K p, and to explain what pressure does. Watch the flask: you can see molecules splitting and joining at the same time.",
"Step one. Write K p. The law of mass action says: products on the top, reactants at the bottom, each as a partial pressure. So K p equals the partial pressure of PCl three, times the partial pressure of chlorine, divided by the partial pressure of PCl five. Here is a way to remember it: K p is the score of a tug of war. A big K p means the products are winning.",
"Step two. Now we need these pressures, so we count moles. Take exactly one mole of PCl five at the start, and let alpha be the fraction that splits. That is called the degree of dissociation. So one minus alpha moles of PCl five are left, and alpha moles each of PCl three and chlorine are made. The total number of moles is one plus alpha. Look at the bars: PCl five shrinks, the two products grow, and the total grows, because one molecule became two.",
"Step three. Partial pressure of a gas is its mole fraction times the total pressure P. Mole fraction means its moles divided by the total moles. So PCl five has one minus alpha over one plus alpha, times P. Each product has alpha over one plus alpha, times P. These two fractions are the heart of the whole derivation.",
"Step four. Put them into K p. The top is alpha over one plus alpha, all squared, times P squared. The bottom is one minus alpha over one plus alpha, times P. One plus alpha cancels once, and one P cancels. One plus alpha times one minus alpha is one minus alpha squared. So K p equals alpha squared P, over one minus alpha squared. This is the result the examiner wants, boxed.",
"Step five. Now the effect of pressure. K p changes only with temperature, so here it stays fixed. If alpha is small, one minus alpha squared is nearly one, so alpha is about the square root of K p over P. A bigger P means a smaller alpha. Look at the graph: the curve falls as pressure rises. In words, more pressure pushes the balance to the side with fewer moles. The left side has one mole, the right side has two. So the equilibrium shifts to the left. This is Le Chatelier's principle.",
"Step six. Check with numbers. Suppose half dissociates at one atmosphere. Then K p is zero point two five over zero point seven five, which is zero point three three three atmospheres. Now raise the pressure to four atmospheres. Alpha squared equals K p over K p plus P, which is zero point zero seven six nine, so alpha is zero point two seven seven. Only about three in ten molecules split now, instead of five. Exam tip: always write that K p depends only on temperature, and always state delta n, because that is where the marks are."];
const KK=1/3,alf=P=>Math.sqrt(KK/(KK+P)),GX0=64,GX1=490,GY0=486,GY1=290,PX=P=>GX0+P/5*(GX1-GX0),PY=a=>GY0-a*(GY0-GY1);
const T=["Welcome: a flask of PCl5","Part 1: write Kp","Part 2: count the moles","Part 3: partial pressures","Part 4: put them in Kp","Part 5: the effect of pressure","Part 6: check with numbers"];''',
 draw=HELP + r'''const nS=st<=1?0:(st==6?3:5);
// flask
c.strokeStyle=ink;c.lineWidth=4;c.lineJoin='round';c.beginPath();c.moveTo(24,50);c.lineTo(24,240);c.lineTo(244,240);c.lineTo(244,50);c.stroke();
Tx('closed flask, fixed temperature',26,36,mute,12,true);
for(let i=0;i<10;i++){const bx=44+((i*83)%170),by=70+((i*57)%125),x=bx+11*Math.sin(t*.9+i*1.7),y=by+11*Math.cos(t*1.1+i*2.3);
 if(i<10-nS){Dt(x,y,wire,9);c.fillStyle=cd;c.font='bold 9px system-ui';c.fillText('P',x-3,y+3)}
 else{Dt(x-8,y,good,6);Dt(x+9,y+7,red,5);Dt(x+19,y+7,red,5);Ln(x+9,y+7,x+19,y+7,red,2)}}
if(st>=1){Tx('PCl\u2085',150,258,wire,12,true);Tx('PCl\u2083',24,258,good,12,true);Tx('Cl\u2082',90,258,red,12,true)}
// legend (right of flask)
const LG=[[1,'Kp = pPCl3 \u00b7 pCl2 / pPCl5',ink],[2,'moles: 1\u2212\u03b1 , \u03b1 , \u03b1',wire],[2,'total = 1 + \u03b1',wire],[3,'p = (moles / total) \u00d7 P',good],[4,'Kp = \u03b1\u00b2P / (1 \u2212 \u03b1\u00b2)',red],[5,'P up \u2192 \u03b1 down',ink],[5,'shifts LEFT (\u0394n = +1)',red],[6,'\u03b1 = 0.50 at 1 atm',ink],[6,'\u03b1 = 0.28 at 4 atm',ink]];
let k=0;LG.forEach(e=>{if(st>=e[0]){Tx(e[1],268,70+k*21,e[2],13,true);k++}});
// moles bars (steps 2-4)
if(st>=2&&st<=4){const a=.5,rows=[['PCl\u2085  (1 \u2212 \u03b1)',1-a,wire],['PCl\u2083  (\u03b1)',a,good],['Cl\u2082  (\u03b1)',a,red],['total  (1 + \u03b1)',1+a,ink]];
 Tx('moles at equilibrium, for \u03b1 = 0.5 (start: 1 mol PCl\u2085)',24,300,mute,12,true);
 rows.forEach((r,i)=>{Tx(r[0],24,332+i*44,r[2],12,true);Bx(150,318+i*44,r[1]*230,22,r[2],.5)});
 if(st>=3){Tx('mole fraction x total P  =  partial pressure',24,508,good,12,true)}}
// graph alpha vs P (steps 5-6)
if(st>=5){const X0=GX0,X1=GX1,Y0=GY0,Y1=GY1,gX=PX,gY=PY;
 Ln(X0,Y1-10,X0,Y0,mute,1.5);Ln(X0,Y0,X1,Y0,mute,1.5);
 [0,1,2,3,4,5].forEach(P=>{Ln(gX(P),Y0,gX(P),Y0+4,mute,1);Tx(String(P),gX(P)-4,Y0+17,mute,11)});[0,.5,1].forEach(a=>{Ln(X0-4,gY(a),X0,gY(a),mute,1);Tx(String(a),28,gY(a)+4,mute,11)});
 Tx('P (atm)',452,Y0+32,mute,12);Tx('degree of dissociation \u03b1',10,Y1-16,mute,12);
 c.strokeStyle=wire;c.lineWidth=3.5;c.beginPath();for(let i=0;i<=100;i++){const P=.02+4.98*i/100;i?c.lineTo(gX(P),gY(alf(P))):c.moveTo(gX(P),gY(alf(P)))}c.stroke();
 const pp=1+3*(.5+.5*Math.sin(t*.8));Dt(gX(pp),gY(alf(pp)),red,6);Tx('\u03b1 = '+alf(pp).toFixed(2)+'  at  P = '+pp.toFixed(1)+' atm',gX(2.2),gY(.9),red,12,true);
 if(st>=6){Dt(gX(1),gY(.5),good,6);Tx('1 atm: 0.50',gX(1)+8,gY(.5)-8,good,12,true);Dt(gX(4),gY(alf(4)),good,6);Tx('4 atm: 0.28',gX(4)-30,gY(alf(4))-12,good,12,true)}}
''')


# ================================================================ LESSON B
lesson(folder='n2o4-kp-numerical', tag='AMIE Apr 2024 Q2(b), Q2(c); Apr 2022 Q2(d)', marks='9 + 5 marks (Apr 2024); 4 marks (Apr 2022)', topic='Chemical equilibrium',
 title='N2O4 = 2NO2: deduce Kp, effect of an inert gas, and the 50% dissociation numerical (voice lesson with exam script)',
 meta='Interactive 2D lesson: brown NO2 gas and colourless N2O4 in a tube. Deduce Kp = 4 alpha squared P over (1 minus alpha squared), explain the effect of an inert gas, and calculate Kp = 1.33 atm when N2O4 is 50 percent dissociated at 1 atm. Hear an English teacher while the exam answer is written. Based on AMIE Chemistry Apr 2024 Q2(b), Q2(c) and Apr 2022 Q2(d).',
 h1='N\u2082O\u2084 \u21cc 2NO\u2082: Kp, the inert gas, and the 50% numerical',
 real='A sealed tube of <b>nitrogen dioxide</b> is a famous classroom picture: warm it and the gas turns <b>dark brown</b> (more NO\u2082); cool it and it fades to <b>pale</b> (more N\u2082O\u2084). The colour is a window into the equilibrium. The same Kp idea is used for flue gases and for nitric-acid plants.',
 hint="The brown colour deepens as more NO\u2082 forms. Follow the teacher's pointer: the tube, the table of moles, then the pressure bar split into two parts.",
 aria='A tube with brown NO2 and colourless N2O4 molecules, a mole table and a pressure bar split into partial pressures',
 card='N2O4 equilibrium: Kp and the 50% numerical',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(b), 2(c) (Apr 2024) and 2(d) (Apr 2022)</div>","<u>Given (numerical):</u> N<sub>2</sub>O<sub>4</sub>(g) &#8652; 2NO<sub>2</sub>(g); T = 60&deg;C; total pressure P = 1 atm; degree of dissociation &alpha; = 50% = 0.5.","<u>To find:</u> (i) expression of K<sub>p</sub> in terms of pressure; (ii) effect of an inert gas; (iii) K<sub>p</sub> at 60&deg;C."],
["<u>(i) Derivation:</u> Take 1 mol N<sub>2</sub>O<sub>4</sub>, degree of dissociation &alpha;. At equilibrium,","N<sub>2</sub>O<sub>4</sub> = 1 &minus; &alpha;, &nbsp; NO<sub>2</sub> = 2&alpha;",eq("total moles = 1 &minus; &alpha; + 2&alpha; = 1 + &alpha;",1)],
["Partial pressures (mole fraction &times; P):",eq("p<sub>N2O4</sub> = "+f("1 &minus; &alpha;","1 + &alpha;")+" P, &nbsp; p<sub>NO2</sub> = "+f("2&alpha;","1 + &alpha;")+" P",2),eq("K<sub>p</sub> = "+f("(p<sub>NO2</sub>)&sup2;","p<sub>N2O4</sub>")+" = "+f("4&alpha;&sup2; P&sup2;/(1 + &alpha;)&sup2;","(1 &minus; &alpha;)P/(1 + &alpha;)"),3),"<div class='box'>K<sub>p</sub> = "+f("4&alpha;&sup2; P","1 &minus; &alpha;&sup2;")+"</div>"],
["<u>(ii) Effect of an inert gas:</u> inert gas takes no part in the reaction.","<b>At constant volume</b> the partial pressures of N<sub>2</sub>O<sub>4</sub> and NO<sub>2</sub> do not change, so Q = K<sub>p</sub> and there is <b>no effect</b>.","<b>At constant total pressure</b> the volume increases, the partial pressures fall; as &Delta;n = +1 the equilibrium shifts <b>to the right</b> (more NO<sub>2</sub>), &alpha; increases."],
["<u>(iii) Numerical:</u> &alpha; = 0.5, P = 1 atm.","N<sub>2</sub>O<sub>4</sub> = 1 &minus; 0.5 = 0.5 mol; &nbsp; NO<sub>2</sub> = 2 &times; 0.5 = 1 mol; &nbsp; total = 1.5 mol",eq("p<sub>N2O4</sub> = "+f("0.5","1.5")+" &times; 1 = "+f("1","3")+" atm, &nbsp; p<sub>NO2</sub> = "+f("1","1.5")+" &times; 1 = "+f("2","3")+" atm",4)],
["From (3),",eq("K<sub>p</sub> = "+f("(2/3)&sup2;","1/3")+" = "+f("4/9","1/3")+" = "+f("4","3"),5),"<div class='box'><b>Ans.</b> &nbsp; K<sub>p</sub> = 1.33 atm</div>"],
["<u>Check</u> by the formula: K<sub>p</sub> = "+f("4(0.5)&sup2;(1)","1 &minus; 0.25")+" = "+f("1","0.75")+" = 1.33 atm &nbsp;&#10003;",TH+" at 60&deg;C, K<sub>p</sub> = 4/3 atm (unit: atm, since &Delta;n = +1)."]];
const N=[
"Welcome. Look at the tube. Brown gas is nitrogen dioxide, N O two. Colourless gas is N two O four. Two N O two molecules can join into one N two O four, and one N two O four can split into two N O two. In the tube, both happen together. The more brown you see, the more N O two there is. Today we deduce K p for this reaction, say what an inert gas does, and solve the classic numerical: fifty percent dissociated at one atmosphere.",
"Step one. Take one mole of N two O four, and let alpha be the fraction that splits. Each N two O four that splits makes two N O two. So at equilibrium we have one minus alpha moles of N two O four, and two alpha moles of N O two. Add them: one plus alpha. Notice the two in front of alpha. Students often forget it, and it is the most common mistake in this question.",
"Step two. Partial pressure is mole fraction times total pressure. N two O four has one minus alpha over one plus alpha, times P. N O two has two alpha over one plus alpha, times P. Now K p is the pressure of N O two, squared, divided by the pressure of N two O four. The square comes from the two in the balanced equation. Put in the fractions, cancel one plus alpha and one P, and we get K p equals four alpha squared P over one minus alpha squared. That is the boxed result.",
"Step three. What does an inert gas do? Inert means it does not react, like argon. If we add it at constant volume, the molecules of N two O four and N O two have the same space as before, so their partial pressures do not change, and the equilibrium does not move. But if we add it at constant total pressure, the container must expand. Then every partial pressure falls, like a crowd spreading out. The side with more moles, N O two, is favoured. So the equilibrium moves right and the gas becomes browner. Write both cases in the exam.",
"Step four. Now the numbers. Alpha is zero point five and P is one atmosphere. Out of one mole of N two O four, half a mole is left, and one mole of N O two is formed. The total is one and a half moles. So the partial pressure of N two O four is one third of an atmosphere, and of N O two is two thirds. Look at the bar: the one atmosphere is split into a short piece and a longer piece.",
"Step five. K p is two thirds squared, divided by one third. Two thirds squared is four ninths. Four ninths divided by one third is four ninths times three, which is four thirds. So K p is one point three three atmospheres. Do not forget the unit, atmospheres, because delta n is plus one.",
"Step six. Check with the formula. Four times zero point two five times one, over one minus zero point two five, is one over zero point seven five, which is one point three three. Same answer. Exam tip: always write the table of moles first, then the partial pressures. Even if you make an arithmetic slip, the examiner gives marks for the method."];
const T=["Welcome: brown gas, pale gas","Part 1: count the moles","Part 2: Kp in terms of P","Part 3: the inert gas","Part 4: the numbers (50%)","Part 5: calculate Kp","Part 6: check by formula"];''',
 draw=HELP + r'''const aa=st==0?.1+.4*(.5+.5*Math.sin(t*.8)):.5;
c.fillStyle='rgba(139,69,19,'+(0.06+0.55*aa)+')';c.fillRect(24,60,190,240);
c.strokeStyle=ink;c.lineWidth=4;c.lineJoin='round';c.beginPath();c.moveTo(24,50);c.lineTo(24,300);c.lineTo(214,300);c.lineTo(214,50);c.stroke();
Tx('NO\u2082 = brown,  N\u2082O\u2084 = colourless',24,36,mute,12,true);
const nNO2=Math.round(20*aa),nN2O4=10-Math.round(10*aa);
for(let i=0;i<nN2O4;i++){const x=44+((i*71)%150)+10*Math.sin(t*.9+i*1.7),y=80+((i*53)%195)+10*Math.cos(t*1.1+i*2.3);Dt(x,y,mute,6);Dt(x+11,y,mute,6);Ln(x,y,x+11,y,mute,2)}
for(let i=0;i<nNO2;i++){const x=40+((i*37+11)%160)+10*Math.sin(t*1.3+i*2.1),y=76+((i*61+7)%200)+10*Math.cos(t*1.0+i*1.3);Dt(x,y,'#8b4513',6)}
if(st==3){for(let i=0;i<6;i++){const x=50+((i*67)%140)+8*Math.sin(t+i),y=90+((i*91)%180)+8*Math.cos(t*1.2+i);Dt(x,y,'#7aa7d9',4)}Tx('Ar (inert)',140,292,'#5b8fc9',11,true)}
Tx('N\u2082O\u2084',24,318,mute,12,true);Tx('NO\u2082',100,318,'#8b4513',12,true);
const LG=[[1,'moles: N\u2082O\u2084 = 1\u2212\u03b1 ; NO\u2082 = 2\u03b1',wire],[1,'total = 1 + \u03b1',wire],[2,'Kp = (pNO\u2082)\u00b2 / pN\u2082O\u2084',ink],[2,'Kp = 4\u03b1\u00b2P / (1 \u2212 \u03b1\u00b2)',red],[3,'inert gas, constant V: no shift',mute],[3,'inert gas, constant P: shifts RIGHT',red],[4,'\u03b1 = 0.5 , P = 1 atm',ink],[4,'0.5 + 1 = 1.5 mol total',ink],[5,'Kp = (2/3)\u00b2 / (1/3) = 4/3',red],[5,'Kp = 1.33 atm',red]];
let k=0;LG.forEach(e=>{if(st>=e[0]){Tx(e[1],236,72+k*21,e[2],12,true);k++}});
if(st>=1&&st<=2){const rows=[['N\u2082O\u2084  (1 \u2212 \u03b1)',.5,mute],['NO\u2082  (2\u03b1)',1,'#8b4513'],['total  (1 + \u03b1)',1.5,ink]];Tx('moles at equilibrium, for \u03b1 = 0.5 (start: 1 mol N\u2082O\u2084)',24,350,mute,12,true);
 rows.forEach((r,i)=>{Tx(r[0],24,384+i*42,r[2],12,true);Bx(160,368+i*42,r[1]*220,22,r[2],.5)})}
if(st==3){Tx('constant volume: same space, same partial pressures',24,360,mute,12,true);Tx('constant pressure: container grows, pressures fall',24,392,red,12,true);Tx('\u2192 equilibrium moves to the side with MORE moles',24,424,red,12,true);Tx('\u2192 more brown NO\u2082',24,448,'#8b4513',12,true)}
if(st>=4){Tx('total pressure 1 atm is shared:',24,350,mute,12,true);const X=40,W=440;
 Bx(X,368,W/3,34,mute,.45);Bx(X+W/3,368,W*2/3,34,'#8b4513',.45);
 Tx('N\u2082O\u2084  1/3 atm',X+6,390,ink,12,true);Tx('NO\u2082  2/3 atm',X+W/3+80,390,ink,12,true);
 Tx('1 atm',X+W-34,424,mute,12);Ln(X,408,X+W,408,mute,1.5);
 if(st>=5){Tx('Kp = (2/3)\u00b2 / (1/3) = 4/3 = 1.33 atm',60,470,red,16,true)}
 if(st>=6){Tx('formula check: 4(0.25)(1)/(1\u22120.25) = 1.33  \u2713',60,498,good,13,true)}}
''')


# ================================================================ LESSON C
lesson(folder='first-order-kinetics', tag='AMIE Apr 2024 Q1(a), Q1(b), Q1(c); Apr 2022 Q1(a), Q1(b), Q1(c), Q1(d)', marks='6 + 9 + 5 marks (Apr 2024); 6 + 6 + 4 + 4 marks (Apr 2022)', topic='Chemical kinetics',
 title='First order reaction: rate constant, half-life and two numericals (voice lesson with exam script)',
 meta='Interactive 2D lesson on first order kinetics: define rate, order and half-life, find the order by the differential method, derive k = (2.303/t) log a/(a-x), show that half-life is independent of initial concentration, and solve k for a reaction 40 percent complete in 50 minutes and the half-life for k = 0.450 per second. Based on AMIE Chemistry Apr 2024 Q1 and Apr 2022 Q1.',
 h1='First order reaction: k, half-life, and why half-life never depends on how much you start with',
 real='<b>Medicine leaving your blood</b>, <b>radioactive decay</b> and the breakdown of many chemicals all follow first order kinetics. A doctor uses the half-life to decide how often to repeat a dose, and an engineer uses it to decide how long a reactor or a waste tank must hold material.',
 hint="The curve is the amount left. Follow the teacher's pointer: the starting amount, each half-life, then the two numerical points.",
 aria='Graph of amount remaining against time for a first order reaction with half-life markers',
 card='First order kinetics: k and half-life',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 1 (Apr 2024) and Q. No. 1 (Apr 2022)</div>","<u>(a) Rate of reaction:</u> the change in concentration of a reactant (or product) per unit time. Rate = &minus;d[R]/dt = +d[P]/dt.","<u>Order of reaction:</u> the sum of the powers of the concentration terms in the rate law. Rate = k[A]<sup>m</sup>[B]<sup>n</sup>, order = m + n (found by experiment).","<u>Half-life (t&frac12;):</u> the time in which the concentration of the reactant falls to half of its initial value."],
["<u>Differential method:</u> rate = &minus;dc/dt = kc<sup>n</sup>. Measuring the rates r<sub>1</sub>, r<sub>2</sub> at concentrations c<sub>1</sub>, c<sub>2</sub> and taking logs,",eq("n = "+f("log r<sub>1</sub> &minus; log r<sub>2</sub>","log c<sub>1</sub> &minus; log c<sub>2</sub>"),1),"(or the slope of the graph of log rate against log c)."],
["<u>(b) Derivation:</u> A &rarr; products. Let initial concentration = a, and x reacts in time t. Rate law for first order:",eq(f("dx","dt")+" = k(a &minus; x)",2),"Separating variables and integrating,",eq("&int; "+f("dx","a &minus; x")+" = k &int; dt &nbsp;&nbsp;&rarr;&nbsp;&nbsp; &minus;ln(a &minus; x) = kt + C",3),"At t = 0, x = 0, so C = &minus;ln a. Hence"],
[eq("ln "+f("a","a &minus; x")+" = kt",4),"<div class='box'>k = "+f("2.303","t")+" log "+f("a","a &minus; x")+"</div>"],
["<u>Half-life:</u> when t = t&frac12;, x = a/2, so a &minus; x = a/2. From (4),",eq("k = "+f("2.303","t&frac12;")+" log 2 = "+f("0.693","t&frac12;"),5),"<div class='box'>t&frac12; = "+f("0.693","k")+"</div>","The initial concentration a has disappeared from (5), so the half-life of a first order reaction is <b>independent of the initial concentration</b>."],
["<u>(c) Numerical 1:</u> 40% complete in 50 min. a = 100, x = 40, a &minus; x = 60, t = 50 min.",eq("k = "+f("2.303","50")+" log "+f("100","60")+" = 0.04606 &times; 0.2218",6),"<div class='box'><b>Ans.</b> &nbsp; k = 1.02 &times; 10<sup>&minus;2</sup> min<sup>&minus;1</sup> &nbsp;(= 1.70 &times; 10<sup>&minus;4</sup> s<sup>&minus;1</sup>)</div>"],
["<u>(d) Numerical 2:</u> k = 0.450 s<sup>&minus;1</sup> (first order).",eq("t&frac12; = "+f("0.693","k")+" = "+f("0.693","0.450 s<sup>&minus;1</sup>"),7),"<div class='box'><b>Ans.</b> &nbsp; t&frac12; = 1.54 s</div>"],
["<u>Check 1:</u> t&frac12; for k = 1.02 &times; 10<sup>&minus;2</sup> is 0.693/0.0102 = 67.9 min. In 50 min (less than one half-life) more than half is left: 100e<sup>&minus;0.0102&times;50</sup> = 60 &nbsp;&#10003;","<u>Check 2:</u> after 1.54 s, c = 100e<sup>&minus;0.450&times;1.54</sup> = 50 &nbsp;&#10003;"]];
const N=[
"Welcome. Think of medicine in your blood. Every few hours, half of it is gone. Then half of what remains is gone, and so on. That is a first order process. Today's questions ask us to define rate, order and half life, to derive the rate constant, to show that the half life does not depend on the starting amount, and to solve two numericals. Look at the curve: the amount falls fast at first, and slowly later.",
"Step one. The definitions. Rate of reaction is how fast the concentration changes, per unit time. Order is the sum of the powers in the rate law, and it comes from experiment, not from the equation. Half life is the time for the concentration to fall to half. For the differential method, we measure the rate at two different concentrations. Taking logs gives a straight line: log rate against log concentration, and its slope is the order n.",
"Step two. The derivation. In a first order reaction, the rate is proportional to the amount left: d x by d t equals k times a minus x. Separate the variables, putting x on one side and t on the other, and integrate. The integral of one over a minus x is minus the natural log of a minus x. At the start, t is zero and x is zero, which fixes the constant as minus log a.",
"Step three. Combine the two logs: natural log of a over a minus x equals k t. Changing to ordinary logs multiplies by two point three oh three. So k equals two point three oh three over t, times log of a over a minus x. This is the formula to box. Notice how it works: you only need the starting amount and the amount left at one time.",
"Step four. The half life. After one half life, x is a over two, so a minus x is a over two. Then a over a minus x is two. So k equals two point three oh three over t half, times log two, which is zero point six nine three over t half. Look: the letter a has vanished. So the half life depends only on k, not on how much you started with. In the graph, start with one hundred or start with sixty. Each curve halves in exactly the same time.",
"Step five. First numerical. Forty percent complete means a is one hundred, x is forty, and a minus x is sixty. Put them in: two point three oh three over fifty, times log of one hundred over sixty. Log of one point six six seven is zero point two two one eight. Multiply by zero point zero four six oh six: k is one point zero two times ten to the minus two per minute. Always write the unit, per minute, because k has the unit of one over time.",
"Step six. Second numerical. K is zero point four five zero per second. Half life is zero point six nine three over k, which is one point five four seconds. Trap to avoid: do not use this formula for a second order reaction. Here the unit of k, per second, tells us it is first order.",
"Step seven. Check both. For the first one, the half life would be about sixty eight minutes. Fifty minutes is less than one half life, so more than half remains. Indeed sixty percent remains. For the second, after one point five four seconds, exactly half is left. Exam tip: write the formula first, then substitute, then the unit. Those three lines carry most of the marks."];
const T=["Welcome: medicine in the blood","Part 1: definitions and order","Part 2: derive k","Part 3: the formula for k","Part 4: half-life","Part 5: numerical, 40% in 50 min","Part 6: numerical, k = 0.450 per s","Part 7: check both"];
const GK1=Math.log(100/60)/50,GK2=.45;''',
 draw=HELP + r'''let mode=st>=5?(st==5||st==7?'min':'sec'):'hl';
const X0=60,X1=490,Y0=440,Y1=80,YP=v=>Y0-v/100*(Y0-Y1);
let tmax=mode=='hl'?4:mode=='min'?150:6,unit=mode=='hl'?'time (in half-lives)':mode=='min'?'time (min)':'time (s)';
const XP=v=>X0+v/tmax*(X1-X0);
Ln(X0,Y1-10,X0,Y0,mute,1.5);Ln(X0,Y0,X1,Y0,mute,1.5);
for(let i=0;i<=tmax;i+=mode=='min'?50:1){Ln(XP(i),Y0,XP(i),Y0+4,mute,1);Tx(String(i),XP(i)-4,Y0+17,mute,11)}
[0,25,50,75,100].forEach(v=>{Ln(X0-4,YP(v),X0,YP(v),mute,1);Tx(String(v),24,YP(v)+4,mute,11)});
Tx(unit,300,Y0+36,mute,12);Tx('amount left (%)',8,Y1-26,mute,12);
const curve=(a,col,w,dash,kk)=>{c.strokeStyle=col;c.lineWidth=w;c.setLineDash(dash?[6,5]:[]);c.beginPath();for(let i=0;i<=120;i++){const u=tmax*i/120,v=a*Math.exp(-kk*u);i?c.lineTo(XP(u),YP(v)):c.moveTo(XP(u),YP(v))}c.stroke();c.setLineDash([])};
const kk=mode=='hl'?Math.LN2:mode=='min'?GK1:GK2;
curve(100,wire,3.5,false,kk);
if(mode=='hl'&&st>=0){Tx('start: a = 100',XP(0)+10,YP(100)+4,wire,12,true)}
if(mode=='hl'&&st>=4){[1,2,3].forEach(n=>{const v=100/Math.pow(2,n);Ln(X0,YP(v),XP(n),YP(v),good,1.2,true);Ln(XP(n),YP(v),XP(n),Y0,good,1.2,true);Dt(XP(n),YP(v),good,5);Tx(v.toFixed(v<20?1:0).replace(/\.0$/,''),XP(n)+8,YP(v)-8,good,12,true)});
 Tx('each step = one half-life: 100 \u2192 50 \u2192 25 \u2192 12.5',70,44,good,13,true);
 curve(60,red,3,true,kk);Tx('start 60: also halves in the SAME time',XP(1.2),YP(60)-10,red,12,true);
 [30,15,7.5].forEach((v,i)=>Dt(XP(i+1),YP(v),red,4))}
if(mode=='hl'&&st==3){Tx('k = 2.303 / t \u00b7 log a/(a\u2212x)',100,100,red,15,true)}
if(mode=='min'){const tt=50,v=60;Ln(X0,YP(v),XP(tt),YP(v),red,1.3,true);Ln(XP(tt),YP(v),XP(tt),Y0,red,1.3,true);Dt(XP(tt),YP(v),red,6);Tx('t = 50 min, 60% left',XP(tt)+10,YP(v)-10,red,13,true);
 Tx('k = 2.303/50 \u00d7 log(100/60) = 1.02\u00d710\u207b\u00b2 min\u207b\u00b9',70,70,ink,14,true);if(st>=7){const th=Math.LN2/GK1;Dt(XP(th),YP(50),good,6);Tx('t\u00bd = 67.9 min',XP(th)-20,YP(50)-12,good,13,true)}}
if(mode=='sec'){const th=Math.LN2/GK2;Ln(X0,YP(50),XP(th),YP(50),good,1.3,true);Ln(XP(th),YP(50),XP(th),Y0,good,1.3,true);Dt(XP(th),YP(50),good,6);Tx('t\u00bd = 0.693/0.450 = 1.54 s',XP(th)+10,YP(50)-12,good,14,true);Tx('k = 0.450 s\u207b\u00b9',70,70,ink,14,true)}
''')

# ================================================================ LESSON D
lesson(folder='raoult-vapour-pressure', tag='AMIE Oct 2024 Q3(b), Q3(c); Apr 2022 Q3(a), Q3(b), Q3(c)', marks='9 + 5 marks (Oct 2024); 6 + 6 + 4 marks (Apr 2022)', topic='Solutions',
 title='Lowering of vapour pressure: Raoult law, molar mass, and the 5% urea numerical (voice lesson with exam script)',
 meta='Interactive 2D lesson: why a non-volatile solute lowers the vapour pressure of a solvent, the definitions of lowering and relative lowering, Raoult law, the derivation of the molar mass relation, and the numerical for a 5 percent urea solution at 298 K with vapour pressure of water 23.75 mm Hg. Based on AMIE Chemistry Oct 2024 Q3 and Apr 2022 Q3.',
 h1='Why salty water evaporates less: lowering of vapour pressure and the molar mass of the solute',
 real='Why does <b>salt water</b> dry slower than fresh water, and why does <b>antifreeze</b> keep a car engine from boiling over? A dissolved solute that cannot evaporate <b>takes up room at the surface</b>, so fewer solvent molecules escape and the vapour pressure falls. The size of this fall lets a chemist <b>weigh a molecule</b> without seeing it.',
 hint="Left beaker: pure water. Right beaker: water with urea. Follow the teacher's pointer: the surface, the two pressure bars, then the mole fractions.",
 aria='Two beakers, pure solvent and solution, with escaping molecules and bars showing vapour pressure, then mole bars of urea and water',
 card='Raoult law: lowering of vapour pressure and molar mass',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3(b), 3(c) (Oct 2024) and 3(a), (b), (c) (Apr 2022)</div>","<u>Why vapour pressure is lowered:</u> in a solution of a non-volatile solute, solute particles occupy part of the surface. Fewer solvent molecules can escape, so the vapour pressure of the solution (P) is less than that of the pure solvent (P&deg;).","<u>Lowering of vapour pressure</u> = P&deg; &minus; P. &nbsp; <u>Relative lowering</u> = "+f("P&deg; &minus; P","P&deg;")+"."],
["<u>Raoult&rsquo;s law:</u> the relative lowering of vapour pressure of a solution containing a non-volatile solute is equal to the mole fraction of the solute.",eq(f("P&deg; &minus; P","P&deg;")+" = x<sub>2</sub> = "+f("n<sub>2</sub>","n<sub>1</sub> + n<sub>2</sub>"),1)],
["<u>Derivation:</u> the vapour pressure is due to the solvent only, so P = P&deg;x<sub>1</sub>. Since x<sub>1</sub> + x<sub>2</sub> = 1,",eq("P&deg; &minus; P = P&deg;(1 &minus; x<sub>1</sub>) = P&deg;x<sub>2</sub>",2),"which gives (1)."],
["<u>Relation with molar mass:</u> let w g of solute (molar mass m) be dissolved in W g of solvent (molar mass M<sub>1</sub>). Then n<sub>2</sub> = w/m, n<sub>1</sub> = W/M<sub>1</sub>.",eq(f("P&deg; &minus; P","P&deg;")+" = "+f("w/m","w/m + W/M<sub>1</sub>"),3),"For a dilute solution, n<sub>2</sub> is very small compared with n<sub>1</sub>, so n<sub>1</sub> + n<sub>2</sub> &asymp; n<sub>1</sub>:",eq(f("P&deg; &minus; P","P&deg;")+" = "+f("w M<sub>1</sub>","m W"),4)],
["From (4),","<div class='box'>m = "+f("w &middot; M<sub>1</sub> &middot; P&deg;","W (P&deg; &minus; P)")+"</div>","So the molar mass of the solute can be found by measuring the lowering of vapour pressure."],
["<u>(c) Numerical:</u> P&deg; = 23.75 mm Hg at 298 K; 5% urea solution. Take 100 g of solution: urea = 5 g (M = 60), water = 95 g (M = 18).",eq("n<sub>urea</sub> = "+f("5","60")+" = 0.0833 mol, &nbsp; n<sub>water</sub> = "+f("95","18")+" = 5.278 mol",5),eq("x<sub>water</sub> = "+f("5.278","5.278 + 0.0833")+" = 0.9845",6)],
["By Raoult&rsquo;s law, P = P&deg;x<sub>1</sub>:",eq("P = 23.75 &times; 0.9845 = 23.38 mm Hg",7),"<div class='box'><b>Ans.</b> &nbsp; Vapour pressure of the solution = 23.38 mm Hg</div>"],
["<u>Check:</u> x<sub>urea</sub> = 0.0833/5.361 = 0.01554; lowering = 23.75 &times; 0.01554 = 0.369 mm Hg; 23.75 &minus; 0.369 = 23.38 &nbsp;&#10003;",TH+" 5% urea lowers the vapour pressure of water by only about 1.6%."]];
const N=[
"Welcome. Water in an open beaker slowly evaporates, because water molecules keep escaping from the surface into the air. The pressure of this vapour, in a closed space, is the vapour pressure. Now dissolve something that cannot evaporate, like urea or salt. Does the water evaporate more, or less? Look at the two beakers. On the left is pure water. On the right is water with urea. See which one has more molecules escaping.",
"Step one. The reason is simple. In the solution, some of the surface is taken by solute molecules, shown in red. They do not leave. So fewer water molecules escape, and the vapour pressure is lower. The drop, P zero minus P, is called the lowering of vapour pressure. The drop divided by P zero is the relative lowering. Raoult's law says: the relative lowering equals the mole fraction of the solute, not of the solvent. Remember this twist.",
"Step two. The proof is two lines. The vapour comes only from the solvent, so P equals P zero times the solvent mole fraction x one. Now x one plus x two equals one, so P zero minus P is P zero times one minus x one, which is P zero times x two. Divide by P zero and you get Raoult's law.",
"Step three. Now connect it to the molar mass. Dissolve w grams of solute, with molar mass m, in W grams of solvent, with molar mass M one. The moles are w over m, and W over M one. Put into the mole fraction. If the solution is dilute, the solute moles are tiny compared with the solvent moles, so we drop them from the bottom. The relative lowering becomes w M one over m W.",
"Step four. Rearrange to get m. Molar mass equals w times M one times P zero, divided by W times P zero minus P. All the quantities on the right can be measured: weights, and the two pressures. So by measuring a pressure drop, we have weighed a molecule. That is the answer to the question on how to find molar mass from the lowering of vapour pressure.",
"Step five. Now the numerical. Five percent urea means five grams urea in a hundred grams of solution, so ninety five grams of water. Urea is sixty grams per mole, so zero point zero eight three three moles. Water is eighteen, so five point two seven eight moles. Look at the bars: urea is a tiny sliver. The mole fraction of water is five point two seven eight over five point three six one, which is zero point nine eight four five.",
"Step six. Raoult's law for the solvent: P equals P zero times x one. Twenty three point seven five times zero point nine eight four five is twenty three point three eight millimetres of mercury. Look at the two pressure bars. They are nearly equal. The drop is small, but it is real, and it is the thing we measure.",
"Step seven. Check using the solute side. The mole fraction of urea is zero point zero one five five four. Multiply by twenty three point seven five to get the lowering, zero point three six nine. Subtract from twenty three point seven five, and we get twenty three point three eight again. Exam tip: write Raoult's law with the words mole fraction of the solute for the relative lowering, and of the solvent for P itself. Mixing them up is the commonest loss of marks."];
const T=["Welcome: two beakers","Part 1: why it drops; definitions; Raoult","Part 2: the proof","Part 3: link to molar mass","Part 4: the formula for m","Part 5: moles and mole fraction","Part 6: vapour pressure","Part 7: check"];''',
 draw=HELP + r'''const beaker=(x,w,sol)=>{c.strokeStyle=ink;c.lineWidth=4;c.lineJoin='round';c.beginPath();c.moveTo(x,60);c.lineTo(x,200);c.lineTo(x+w,200);c.lineTo(x+w,60);c.stroke();c.fillStyle='rgba(70,140,210,.35)';c.fillRect(x+2,110,w-4,88);Ln(x+2,110,x+w-2,110,'rgb(70,140,210)',2.5);
 const n=sol?4:9;for(let i=0;i<n;i++){const u=(t*.5+i/n)%1,xx=x+14+((i*29+(sol?8:0))%(w-28)),yy=104-u*40;c.globalAlpha=1-u;Dt(xx,yy,'rgb(70,140,210)',3.5);c.globalAlpha=1}
 if(sol){for(let i=0;i<5;i++){Dt(x+16+i*((w-32)/4),110+(i%2)*3,red,6)}for(let i=0;i<3;i++){Dt(x+30+i*28+8*Math.sin(t+i),150+((i*17)%30),red,5)}}};
beaker(30,150,false);beaker(250,150,true);Tx('pure water',60,222,'rgb(70,140,210)',13,true);Tx('water + urea (non-volatile)',226,222,red,13,true);
Tx('molecules escaping:  many',30,246,mute,12,true);Tx('fewer: solute blocks the surface',230,246,red,12,true);
if(st>=1&&st<=4){Tx('vapour pressure (mm Hg, axis starts at 20):',30,278,mute,12,true);
 const a=[['P\u00b0 = 23.75',23.75,'rgb(70,140,210)'],['P = 23.38',23.38,red]];a.forEach((r,i)=>{Bx(60,296+i*52,(r[1]-20)/4.5*300,30,r[2],.45);Tx(r[0],68,316+i*52,ink,13,true)});
 Tx('lowering = P\u00b0 \u2212 P = 0.37',290,392,good,13,true)}
if(st>=1&&st<=4){const LG=[[1,'relative lowering = (P\u00b0\u2212P)/P\u00b0 = x\u2082 (solute!)',ink],[2,'P = P\u00b0x\u2081 ; P\u00b0\u2212P = P\u00b0x\u2082',wire],[3,'(P\u00b0\u2212P)/P\u00b0 \u2248 wM\u2081/(mW)  (dilute)',wire],[4,'m = w M\u2081 P\u00b0 / [W(P\u00b0\u2212P)]',red]];let k=0;LG.forEach(e=>{if(st>=e[0]){Tx(e[1],30,430+k*22,e[2],13,true);k++}})}
if(st>=5){Tx('5 g urea (60) and 95 g water (18), in 100 g solution',30,278,mute,12,true);
 Tx('urea  0.0833 mol',30,312,red,13,true);Bx(190,298,.0833/5.361*290,22,red,.6);
 Tx('water  5.278 mol',30,352,'rgb(70,140,210)',13,true);Bx(190,338,5.278/5.361*290,22,'rgb(70,140,210)',.5);
 Tx('x(water) = 5.278 / 5.361 = 0.9845',30,392,ink,14,true);
 if(st>=6)Tx('P = 23.75 \u00d7 0.9845 = 23.38 mm Hg',30,430,red,16,true);
 if(st>=7)Tx('check: 23.75 \u2212 23.75\u00d70.01554 = 23.38  \u2713',30,462,good,14,true)}
''')


# ================================================================ LESSON E
lesson(folder='second-order-kinetics', tag='AMIE Oct 2024 Q2(a), Q2(b), Q2(c)', marks='6 + 9 + 5 marks',  topic='Chemical kinetics',
 title='Second order reaction: rate constant, half-life, and the 25% to 75% numerical (voice lesson with exam script)',
 meta='Interactive 2D lesson on second order kinetics: definitions of rate, half-life and activation energy, derivation of k = x/[t a (a - x)], proof that half-life is inversely proportional to initial concentration, and the numerical where 25 percent completion takes 600 s so 75 percent takes 5400 s. Based on AMIE Chemistry Oct 2024 Q2.',
 h1='Second order reaction: why a crowded reaction finishes its first half faster',
 real='When two molecules must <b>meet</b> to react (like two people needing to find each other in a crowd), the reaction is second order. A <b>crowded</b> mixture reacts fast at first, then slows down sharply as it thins out. That is why chemists say the half-life <b>depends on how much you start with</b>.',
 hint="Solid curve: start with a. Dashed curve: start with 2a. The crowded one halves faster. Follow the teacher's pointer to the half-life points and the two numerical points.",
 aria='Graph of percent of reactant left against time for a second order reaction with two different starting concentrations',
 card='Second order kinetics',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 2(a), 2(b) and 2(c)</div>","<u>Given (c):</u> second order reaction, both reactants at the same initial concentration a; 25% complete in 600 s.","<u>To find:</u> the rate constant expression, the half-life, and the time for 75% completion."],
["<u>(a) Definitions:</u>","<b>Rate of reaction</b> = change of concentration of a reactant (or product) per unit time, &minus;d[R]/dt = +d[P]/dt.","<b>Half-life (t&frac12;)</b> = time in which the concentration of the reactant falls to half of its initial value.","<b>Activation energy (E<sub>a</sub>)</b> = the minimum extra energy the reactant molecules must have (above the average) to react; k = A e<sup>&minus;E<sub>a</sub>/RT</sup>."],
["<u>(b) Derivation:</u> A + B &rarr; products, with [A] = [B] = a at the start; x reacts in time t. Then",eq(f("dx","dt")+" = k(a &minus; x)&sup2;",1),"Separating variables and integrating,",eq("&int; "+f("dx","(a &minus; x)&sup2;")+" = k &int; dt &nbsp;&rarr;&nbsp; "+f("1","a &minus; x")+" = kt + C",2),"At t = 0, x = 0, so C = 1/a. Therefore "+f("1","a &minus; x")+" &minus; "+f("1","a")+" = kt."],
[eq("kt = "+f("x","a(a &minus; x)"),3),"<div class='box'>k = "+f("1","t")+" &middot; "+f("x","a(a &minus; x)")+"</div>","<u>Half-life:</u> at t = t&frac12;, x = a/2, so a &minus; x = a/2. Putting in (3),",eq("k t&frac12; = "+f("a/2","a &middot; a/2")+" = "+f("1","a")+" &nbsp;&rarr;&nbsp; t&frac12; = "+f("1","k a"),4),"<div class='box'>t&frac12; &prop; "+f("1","a")+"</div> The half-life is <b>inversely proportional to the initial concentration</b>."],
["<u>(c) Numerical:</u> x = 0.25a at t = 600 s. From (3),",eq("k = "+f("1","600")+" &middot; "+f("0.25a","a &times; 0.75a")+" = "+f("1","600")+" &times; "+f("1","3a")+" = "+f("1","1800 a"),5),"So k a = 1/1800 s<sup>&minus;1</sup> = 5.56 &times; 10<sup>&minus;4</sup> s<sup>&minus;1</sup>."],
["For 75% completion, x = 0.75a. From (3),",eq("t = "+f("1","k")+" &middot; "+f("0.75a","a &times; 0.25a")+" = "+f("1","k a")+" &times; 3 = 1800 &times; 3",6),"<div class='box'><b>Ans.</b> &nbsp; t = 5400 s = 90 min</div>"],
["<u>Check:</u> from (4), t&frac12; = 1/(ka) = 1800 s: 50% is left after 1800 s. The next half-life is twice as long (3600 s), so 25% is left after 1800 + 3600 = 5400 s &nbsp;&#10003;",TH+" each half-life of a second order reaction is twice the previous one."]];
const N=[
"Welcome. In a first order reaction, each molecule reacts on its own. In a second order reaction, two molecules must meet, like two people finding each other in a crowd. So a crowded mixture reacts fast, and a thin mixture reacts slowly. Look at the two curves. The solid one starts with concentration a. The dashed one starts with twice as much, and it falls faster. This single idea explains the whole question.",
"Step one. The definitions. Rate of reaction is how fast concentration changes, per unit time. Half life is the time for the concentration to fall to half its starting value. Activation energy is the minimum extra energy the molecules need before a collision can react. It sits in the Arrhenius equation, k equals A times e to the minus E a over R T. Three clear sentences earn the six marks.",
"Step two. The derivation. Let both reactants start at concentration a, and let x be used up after time t. Each needs to meet the other, so the rate is k times a minus x, squared. Separate the variables and integrate. The integral of one over a minus x squared is one over a minus x. At the start, x is zero, which fixes the constant as one over a.",
"Step three. Subtract: one over a minus x, minus one over a, equals k t. Put the left side over a common denominator, and it becomes x over a times a minus x. So k equals one over t, times x over a times a minus x. For the half life, put x equal to a over two. The right side simplifies to one over a, so t half equals one over k a. Now a is in the bottom, so the half life is inversely proportional to the starting concentration. Double a, and the half life halves, exactly as the dashed curve showed.",
"Step four. The numerical. The reaction is twenty five percent complete in six hundred seconds, so x is zero point two five a. Put into the formula, the a's combine: k equals one over six hundred, times zero point two five over zero point seven five a. That is one over eighteen hundred a. So k a is one over eighteen hundred per second. Keep k a together. We never need a on its own.",
"Step five. For seventy five percent, x is zero point seven five a. Then x over a minus x is three, divided by a. So t equals three over k a, which is three times eighteen hundred, which is five thousand four hundred seconds, or ninety minutes. On the graph, the curve passes through seventy five percent left at six hundred seconds, and twenty five percent left at five thousand four hundred.",
"Step six. A quick check. Half life is one over k a, which is eighteen hundred seconds. After one half life, fifty percent is left. The next half life is twice as long, thirty six hundred seconds. So twenty five percent is left at eighteen hundred plus thirty six hundred, which is fifty four hundred. It matches. Exam tip: if the question says both concentrations are the same, say so, and use a minus x squared. And remember: for second order, the half life changes as the reaction proceeds."];
const T=["Welcome: a crowded reaction","Part 1: definitions","Part 2: derive k","Part 3: k and half-life","Part 4: numerical, 25% in 600 s","Part 5: time for 75%","Part 6: check with half-lives"];
const KA=1/1800,SX0=60,SX1=490,SY0=440,SY1=80,SXP=tt=>SX0+tt/6000*(SX1-SX0),SYP=v=>SY0-v/100*(SY0-SY1);''',
 draw=HELP + r'''const X0=SX0,X1=SX1,Y0=SY0,Y1=SY1;
Ln(X0,Y1-10,X0,Y0,mute,1.5);Ln(X0,Y0,X1,Y0,mute,1.5);
for(let i=0;i<=6000;i+=1000){Ln(SXP(i),Y0,SXP(i),Y0+4,mute,1);Tx(String(i),SXP(i)-12,Y0+17,mute,11)}
[0,25,50,75,100].forEach(v=>{Ln(X0-4,SYP(v),X0,SYP(v),mute,1);Tx(String(v),24,SYP(v)+4,mute,11)});
Tx('time (s)',420,Y0+36,mute,12);Tx('amount left (%)',8,Y1-26,mute,12);
const cur=(f,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w;c.setLineDash(dash?[6,5]:[]);c.beginPath();for(let i=0;i<=120;i++){const u=6000*i/120,v=100/(1+f*KA*u);i?c.lineTo(SXP(u),SYP(v)):c.moveTo(SXP(u),SYP(v))}c.stroke();c.setLineDash([])};
cur(1,wire,3.5,false);
if(st==0||st==3){cur(2,red,3,true);Tx('start a',SXP(2200),SYP(100/(1+2200*KA))-10,wire,12,true);Tx('start 2a (crowded): halves faster',SXP(1700),SYP(100/(1+2*1700*KA))+26,red,12,true)}
if(st==3){const h1=1800,h2=900;Dt(SXP(h1),SYP(50),wire,6);Tx('t\u00bd = 1/(ka) = 1800 s',SXP(h1)+10,SYP(50)-8,wire,12,true);Dt(SXP(h2),SYP(50),red,6);Tx('900 s',SXP(h2)-48,SYP(50)-8,red,12,true);Tx('t\u00bd \u221d 1/a',100,120,ink,16,true)}
if(st==4||st==5||st==6){const a=[600,75],b=[5400,25];if(st>=4){Ln(X0,SYP(75),SXP(600),SYP(75),red,1.3,true);Ln(SXP(600),SYP(75),SXP(600),Y0,red,1.3,true);Dt(SXP(600),SYP(75),red,6);Tx('600 s: 75% left (25% done)',SXP(600)+8,SYP(75)-10,red,12,true);Tx('k a = 1/1800 s\u207b\u00b9',100,100,ink,14,true)}
 if(st>=5){Ln(X0,SYP(25),SXP(5400),SYP(25),good,1.3,true);Ln(SXP(5400),SYP(25),SXP(5400),Y0,good,1.3,true);Dt(SXP(5400),SYP(25),good,6);Tx('5400 s: 25% left (75% done)',SXP(5400)-170,SYP(25)-12,good,12,true);Tx('t = 3 / (k a) = 5400 s',100,122,good,15,true)}
 if(st>=6){[1800,5400].forEach((u,i)=>{Dt(SXP(u),SYP(100/(1+u*KA)),ink,5)});Tx('50% at 1800 s, 25% at 5400 s',210,330,ink,12,true);Tx('next half-life = 3600 s (twice as long)',210,348,mute,12,true)}}
''')


# ================================================================ LESSON F
lesson(folder='cell-potential-nernst', tag='AMIE Oct 2024 Q5(c); Apr 2024 Q4(b), Q4(c); Apr 2022 Q4(b), Q4(d)', marks='5 marks (Oct 2024); 9 + 5 marks (Apr 2024); 6 + 4 marks (Apr 2022)', topic='Electrochemistry',
 title='Cell potential: dG = -nFE, dH and dS, the Nernst equation for zinc, and feasibility (voice lesson with exam script)',
 meta='Interactive 2D lesson on electrochemistry: relation of free energy to cell potential, enthalpy and entropy from the temperature coefficient, the Nernst equation for a zinc half-cell in 0.01 M ZnSO4 (0.822 V), and the feasibility of 2Ag + Zn2+ giving 2Ag+ + Zn (E cell = -1.56 V). Based on AMIE Chemistry Oct 2024 Q5(c), Apr 2024 Q4 and Apr 2022 Q4.',
 h1='Cell potential: the voltage of a battery tells you how much work a reaction can do',
 real='A <b>battery</b> turns a chemical reaction into electric work. Its voltage tells an engineer <b>how much energy each mole of reaction can deliver</b> (dG = -nFE), and whether a proposed reaction will go on its own or needs a power supply. Corrosion and electroplating are decided by the same numbers.',
 hint="Left: zinc half-cell. Right: the hydrogen reference. The voltmeter reads the cell potential. Follow the teacher's pointer: the formulas, then the graph of E against concentration.",
 aria='A zinc half-cell joined to a hydrogen reference electrode by a salt bridge with a voltmeter, a graph of E against log concentration, and a potential ladder',
 card='Cell potential: dG = -nFE, Nernst equation, feasibility',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(c) (Oct 2024); 4(b), 4(c) (Apr 2024); 4(b), 4(d) (Apr 2022)</div>","<u>Given:</u> (i) E&deg;<sub>Zn|Zn2+</sub> = 0.763 V (oxidation), [Zn<sup>2+</sup>] = 0.01 M, 25&deg;C; (ii) E&deg;<sub>Ag+|Ag</sub> = +0.80 V, E&deg;<sub>Zn2+|Zn</sub> = &minus;0.76 V.","<u>To find:</u> relation of &Delta;G, &Delta;H, &Delta;S with E; potential of the zinc half-cell; feasibility of 2Ag + Zn<sup>2+</sup> &rarr; 2Ag<sup>+</sup> + Zn."],
["<u>Electrical energy and chemical energy:</u> in a reversible cell in which n moles of electrons flow, the charge is nF coulombs (F = 96500 C). Electrical work = charge &times; EMF = nFE. The maximum net work obtainable is equal to the decrease of free energy,",eq("&minus;&Delta;G = nFE &nbsp;&rarr;&nbsp; &Delta;G = &minus;nFE",1),"and in the standard state &Delta;G&deg; = &minus;nFE&deg;. If E is positive, &Delta;G is negative and the reaction is spontaneous."],
["<u>&Delta;S and &Delta;H:</u> from Gibbs&ndash;Helmholtz, &Delta;G = &Delta;H + T("+"&part;&Delta;G/&part;T)<sub>P</sub>, and from (1), (&part;&Delta;G/&part;T)<sub>P</sub> = &minus;nF(&part;E/&part;T)<sub>P</sub>. Since &Delta;S = &minus;(&part;&Delta;G/&part;T)<sub>P</sub>,",eq("&Delta;S = nF "+f("&part;E","&part;T")+"<sub>P</sub>",2),eq("&Delta;H = &Delta;G + T&Delta;S = &minus;nFE + nFT "+f("&part;E","&part;T")+"<sub>P</sub>",3),"(&part;E/&part;T)<sub>P</sub> is the temperature coefficient of the EMF."],
["<u>Nernst equation:</u> for the half-cell Zn &rarr; Zn<sup>2+</sup> + 2e<sup>&minus;</sup> (n = 2), at 25&deg;C, 2.303RT/F = 0.0591 V:",eq("E = E&deg; &minus; "+f("0.0591","n")+" log [Zn<sup>2+</sup>]",4)],
["<u>Numerical (zinc half-cell):</u> [Zn<sup>2+</sup>] = 0.01 M. From (4),",eq("E = 0.763 &minus; "+f("0.0591","2")+" log (0.01) = 0.763 &minus; 0.02955 &times; (&minus;2)",5),"<div class='box'><b>Ans.</b> &nbsp; E = 0.763 + 0.0591 = <b>+0.822 V</b> (oxidation potential)</div>","As a reduction potential, E<sub>red</sub> = &minus;0.822 V."],
["<u>Feasibility (Q4(d)):</u> the reaction is 2Ag + Zn<sup>2+</sup> &rarr; 2Ag<sup>+</sup> + Zn. Zn<sup>2+</sup> is reduced (cathode), Ag is oxidised (anode).",eq("E&deg;<sub>cell</sub> = E&deg;<sub>cathode</sub> &minus; E&deg;<sub>anode</sub> = (&minus;0.76) &minus; (+0.80) = &minus;1.56 V",6),eq("&Delta;G&deg; = &minus;nFE&deg; = &minus;2 &times; 96500 &times; (&minus;1.56) = +3.01 &times; 10<sup>5</sup> J",7),"<div class='box'>E&deg;<sub>cell</sub> negative, &Delta;G&deg; positive: the reaction is <b>NOT feasible</b>.</div>"],
["<u>Check:</u> the reverse reaction Zn + 2Ag<sup>+</sup> &rarr; Zn<sup>2+</sup> + 2Ag has E&deg; = +1.56 V and &Delta;G&deg; = &minus;3.01 &times; 10<sup>5</sup> J, so it is spontaneous. A more dilute Zn<sup>2+</sup> raises the zinc oxidation potential (0.822 V for 0.01 M against 0.763 V for 1 M) &nbsp;&#10003;"]];
const N=[
"Welcome. A battery is a chemical reaction that you can use to do electric work. The voltage of the battery tells us how much work each mole of reaction can deliver. Look at the picture: a zinc rod in zinc sulphate on the left, a hydrogen reference electrode on the right, a salt bridge joining them, and a voltmeter. Electrons leave the zinc and flow through the wire. Today we connect voltage to energy, find the potential of the zinc half cell, and decide whether a reaction can happen.",
"Step one. The relation between electrical energy and chemical energy. When n moles of electrons flow, the charge is n times F coulombs, where F is ninety six thousand five hundred. Work is charge times voltage, so the electrical work is n F E. The most useful work any reaction can give is the fall in free energy. So minus delta G equals n F E. Remember the sign: a positive voltage means a negative delta G, and the reaction goes by itself.",
"Step two. Now enthalpy and entropy. Entropy is minus the change of delta G with temperature. Because delta G is minus n F E, delta S becomes n F times the temperature coefficient of the voltage, that is the change of E with T at constant pressure. Then delta H equals delta G plus T delta S, which is minus n F E plus n F T times that same coefficient. So measuring voltage at two temperatures gives all three: delta G, delta S and delta H.",
"Step three. The Nernst equation tells us how the voltage changes with concentration. For zinc going to zinc ions, two electrons are involved, so n is two. At twenty five degrees, the constant is point zero five nine one volts. The formula: E equals E zero, minus point zero five nine one over n, times log of the zinc ion concentration. Look at the graph. When the zinc ion concentration falls, the oxidation potential rises. Zinc finds it easier to dissolve when there are few zinc ions around.",
"Step four. Put in the numbers. The concentration is point zero one, and log of point zero one is minus two. So E is point seven six three, minus point zero two nine five five times minus two, which is point seven six three plus point zero five nine one. The answer: point eight two two volts, as an oxidation potential. If your book asks for the reduction potential, write minus point eight two two. Mention both in the exam to be safe.",
"Step five. Feasibility. In the reaction, zinc ions are reduced and silver is oxidised. The cell potential is the cathode value minus the anode value: minus point seven six, minus plus point eight oh, which is minus one point five six volts. A negative voltage means a positive delta G, plus three point oh one times ten to the five joules. On the ladder, silver sits high and zinc low. Electrons will not climb up from silver to zinc ions. So this reaction is not feasible. The opposite reaction, zinc pushing silver ions out of solution, is feasible.",
"Step six. Check. The reverse reaction has a voltage of plus one point five six, and a negative delta G. That is why zinc displaces silver and not the other way round. And the Nernst result matches the graph: at point zero one molar, the potential is point eight two two, above the standard value of point seven six three. Exam tip: always write the sign of delta G, and always state your convention for E zero."];
const T=["Welcome: a battery in a beaker","Part 1: dG = -nFE","Part 2: entropy and enthalpy","Part 3: the Nernst equation","Part 4: zinc half-cell numerical","Part 5: is the reaction feasible?","Part 6: check"];
const FEX=lc=>60+(lc+4)/4*430,FEY=e=>480-(e-.74)/.16*180;''',
 draw=HELP + r'''// cell picture
const bk=(x,lab,col,w)=>{c.strokeStyle=ink;c.lineWidth=3.5;c.lineJoin='round';c.beginPath();c.moveTo(x,120);c.lineTo(x,210);c.lineTo(x+w,210);c.lineTo(x+w,120);c.stroke();c.globalAlpha=.25;c.fillStyle=col;c.fillRect(x+2,140,w-4,68);c.globalAlpha=1;Tx(lab,x,232,col,12,true)};
bk(30,'Zn | Zn\u00b2\u207a (0.01 M)',wire,130);bk(250,'H\u207a(1 M) | H\u2082 , Pt (SHE)',good,130);
c.fillStyle=mute;c.fillRect(80,92,16,112);Tx('Zn',78,86,mute,12,true);c.fillStyle=ink;c.fillRect(320,100,10,104);Tx('Pt',316,94,ink,12,true);
c.strokeStyle=mute;c.lineWidth=7;c.beginPath();c.moveTo(118,150);c.lineTo(118,118);c.lineTo(282,118);c.lineTo(282,150);c.stroke();Tx('salt bridge',160,112,mute,11);
Ln(88,92,88,60,ink,2);Ln(88,60,200,60,ink,2);Ln(325,100,325,60,ink,2);Ln(325,60,262,60,ink,2);
c.strokeStyle=ink;c.lineWidth=2.5;c.strokeRect(200,40,62,40);c.fillStyle=cd;c.fillRect(201,41,60,38);Tx(st>=4?'0.822 V':'? V',210,65,st>=4?red:mute,13,true);
for(let i=0;i<6;i++){const u=(t*.4+i/6)%1,x=88+(200-88)*u;Dt(x,60,'#f2c230',3.5)}
Tx('e\u207b',100,52,'#b78a00',12,true);
if(st==0||st>=1&&st<=2){Tx('\u0394G = \u2212nFE',24,282,red,20,true)}
if(st==1){Tx('work = charge \u00d7 voltage = nF \u00d7 E',24,314,ink,14,true);Tx('F = 96500 C per mole of electrons',24,338,mute,13,true);Tx('E positive  \u2192  \u0394G negative  \u2192  spontaneous',24,362,good,14,true)}
if(st==2){Tx('\u0394S = nF (\u2202E/\u2202T)',24,314,wire,16,true);Tx('\u0394H = \u2212nFE + nFT (\u2202E/\u2202T)',24,344,wire,16,true);Tx('measure E at two temperatures \u2192 \u0394G, \u0394S, \u0394H',24,376,mute,13,true)}
if(st==3||st==4){const X0=60,Y0=480;Ln(X0,300,X0,Y0,mute,1.5);Ln(X0,Y0,490,Y0,mute,1.5);
 [-4,-3,-2,-1,0].forEach(l=>{Ln(FEX(l),Y0,FEX(l),Y0+4,mute,1);Tx(String(l),FEX(l)-6,Y0+17,mute,11)});[.75,.80,.85,.90].forEach(e=>{Ln(X0-4,FEY(e),X0,FEY(e),mute,1);Tx(e.toFixed(2),20,FEY(e)+4,mute,11)});
 Tx('log [Zn\u00b2\u207a]',420,Y0+34,mute,12);Tx('E (V)',4,292,mute,12);
 c.strokeStyle=wire;c.lineWidth=3.5;c.beginPath();for(let i=0;i<=40;i++){const l=-4+4*i/40,e=.763-.02955*l;i?c.lineTo(FEX(l),FEY(e)):c.moveTo(FEX(l),FEY(e))}c.stroke();
 Dt(FEX(0),FEY(.763),mute,5);Tx('1 M: 0.763 V',FEX(0)-96,FEY(.763)-10,mute,12,true);
 if(st==4){Dt(FEX(-2),FEY(.822),red,7);Tx('0.01 M: 0.822 V',FEX(-2)+10,FEY(.822)-12,red,14,true);Ln(FEX(-2),FEY(.822),FEX(-2),Y0,red,1.3,true)}
 else{Tx('E = E\u00b0 \u2212 (0.0591/n) log [Zn\u00b2\u207a]',100,326,ink,14,true)}}
if(st>=5){const LX=300,LY=e=>380-e*72,lv=[[-.76,'Zn\u00b2\u207a/Zn  \u22120.76 V',wire],[0,'H\u207a/H\u2082  0.00 V',mute],[.8,'Ag\u207a/Ag  +0.80 V',good]];
 Tx('potential ladder (reduction potentials)',24,286,mute,12,true);Ln(LX,LY(-1),LX,LY(1),mute,1.5);
 lv.forEach(l=>{Ln(LX-30,LY(l[0]),LX+30,LY(l[0]),l[2],4);Tx(l[1],LX+40,LY(l[0])+4,l[2],13,true)});
 Tx('Ag\u207a is high: it wants electrons',24,LY(.8)+4,good,12,true);Tx('Zn\u00b2\u207a is low: it does not',24,LY(-.76)+4,wire,12,true);
 const up=(t*.5)%1;c.strokeStyle=red;c.lineWidth=3;c.setLineDash([5,4]);c.beginPath();c.moveTo(LX-60,LY(.8));c.lineTo(LX-60,LY(-.76));c.stroke();c.setLineDash([]);
 Tx('Ag \u2192 Zn\u00b2\u207a: uphill, NOT feasible',150,480,red,13,true);Tx('E\u00b0cell = \u22121.56 V ,  \u0394G\u00b0 = +3.01\u00d710\u2075 J',150,500,ink,12,true)}
''')


# ================================================================ LESSON G
lesson(folder='buffer-henderson', tag='AMIE Apr 2022 Q5(b), Q5(c), Q5(d); Oct 2024 Q7(c)', marks='6 + 4 + 4 marks (Apr 2022); 5 marks (Oct 2024)', topic='Acids, bases & buffers',
 title='Buffer solution: how it resists pH change, the Henderson equation, and the formic acid numerical (voice lesson with exam script)',
 meta='Interactive 2D lesson on buffer solutions: what a buffer is, how it neutralises small additions of strong acid or base, derivation of the Henderson equation pH = pKa + log salt/acid, and the numerical for 0.025 M formic acid with 0.01 M sodium formate giving pH 3.35. Based on AMIE Chemistry Apr 2022 Q5(b), (c), (d) and Oct 2024 Q7(iii).',
 h1='Buffer solution: a chemical shock absorber for pH',
 real='<b>Your blood</b> stays at pH 7.4 even after a sour drink or a hard run, because of buffers (carbonic acid and bicarbonate). Fermentation tanks, shampoos, and medicines also need a <b>steady pH</b>. A buffer is simply a weak acid and its partner base, ready to soak up any extra H&#8314; or OH&#8315;.',
 hint="Copper circles are the weak acid HA, teal circles are the partner A minus. Watch what happens to them when a red H+ or a blue OH- is added, and how little the pH changes.",
 aria='A beaker with weak acid and anion particles and a pH meter, then a graph of pH against log salt over acid',
 card='Buffer solution and Henderson equation',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(b), 5(c), 5(d) (Apr 2022) and 7(iii) (Oct 2024)</div>","<u>Given (d):</u> [HCOOH] = 0.025 M, [HCOONa] = 0.01 M, K<sub>a</sub> = 1.80 &times; 10<sup>&minus;4</sup>.","<u>To find:</u> how a buffer works, the Henderson equation, and the pH."],
["<u>Buffer solution:</u> a solution whose pH stays almost constant when a small amount of a strong acid or a strong base is added.","<b>Acidic buffer:</b> weak acid + its salt with a strong base, e.g. CH<sub>3</sub>COOH + CH<sub>3</sub>COONa. <b>Basic buffer:</b> weak base + its salt with a strong acid, e.g. NH<sub>4</sub>OH + NH<sub>4</sub>Cl.","<u>Working (acid buffer):</u> HA &#8652; H<sup>+</sup> + A<sup>&minus;</sup>. The salt is fully ionised and gives a large reserve of A<sup>&minus;</sup>; the weak acid HA is mostly un-ionised."],
["<u>On adding a small amount of strong acid (H<sup>+</sup>):</u> the extra H<sup>+</sup> combines with the A<sup>&minus;</sup> of the salt,",eq("H<sup>+</sup> + A<sup>&minus;</sup> &rarr; HA",1),"HA is a weak acid and stays mostly un-ionised, so [H<sup>+</sup>] hardly rises and the pH hardly changes."],
["<u>On adding a small amount of strong base (OH<sup>&minus;</sup>):</u> OH<sup>&minus;</sup> removes H<sup>+</sup> as water, and more HA ionises to replace it,",eq("OH<sup>&minus;</sup> + HA &rarr; A<sup>&minus;</sup> + H<sub>2</sub>O",2),"The ratio [A<sup>&minus;</sup>]/[HA] changes only a little, so the pH is almost unchanged."],
["<u>(c) Henderson equation:</u> for HA &#8652; H<sup>+</sup> + A<sup>&minus;</sup>,",eq("K<sub>a</sub> = "+f("[H<sup>+</sup>][A<sup>&minus;</sup>]","[HA]")+" &nbsp;&rarr;&nbsp; [H<sup>+</sup>] = K<sub>a</sub> "+f("[HA]","[A<sup>&minus;</sup>]"),3),"Taking &minus;log on both sides,",eq("pH = pK<sub>a</sub> + log "+f("[salt]","[acid]"),4),"<div class='box'>pH = pK<sub>a</sub> + log "+f("[salt]","[acid]")+"</div> (for a basic buffer, pOH = pK<sub>b</sub> + log [salt]/[base])."],
["<u>(d) Numerical:</u> pK<sub>a</sub> = &minus;log(1.80 &times; 10<sup>&minus;4</sup>) = 3.745. From (4),",eq("pH = 3.745 + log "+f("0.01","0.025")+" = 3.745 + log 0.4 = 3.745 &minus; 0.398",5),"<div class='box'><b>Ans.</b> &nbsp; pH = 3.35</div>"],
["<u>Check:</u> the salt is less than the acid, so pH is below pK<sub>a</sub> (3.745), and 3.35 is. When [salt] = [acid], pH = pK<sub>a</sub>. A buffer works best within pK<sub>a</sub> &plusmn; 1 &nbsp;&#10003;",TH+" pH of the formic acid / formate buffer = 3.35."]];
const N=[
"Welcome. Blood stays at about pH seven point four even after a sour drink. Why? Because it is a buffer. A buffer solution resists a change in pH when small amounts of strong acid or base are added. In the picture, the copper circles are a weak acid, H A. The teal circles are its partner, A minus, which comes from the salt. Together they make a shock absorber for pH.",
"Step one. What is in a buffer? An acid buffer has a weak acid and its salt with a strong base, for example acetic acid and sodium acetate. A basic buffer has a weak base and its salt, for example ammonium hydroxide and ammonium chloride. The weak acid is mostly un-ionised, so it holds a reserve of acid. The salt is fully ionised, so it holds a reserve of A minus. Two reserves, one for each danger.",
"Step two. Add a little strong acid. Look: a red H plus arrives. It finds a teal A minus and joins it, making copper H A. H A is a weak acid, so the hydrogen ion is trapped and hardly any is free. The pH moves only a little, from three point three five to three point one eight, in this illustration. Pure water would have jumped by several pH units.",
"Step three. Add a little strong base. A blue O H minus arrives. It takes a hydrogen from the weak acid, making water, and the acid turns into A minus. So we lose a little H A and gain a little A minus. The pH moves slightly up, to about three point four nine, and not far. Notice the pattern: the buffer uses up the intruder and changes its own ratio just a little.",
"Step four. The Henderson equation. Start from the acid constant: K a equals H plus times A minus, over H A. Rearrange to get H plus equals K a times acid over salt. Take minus log on both sides. Minus log of H plus is pH. Minus log of K a is p K a. And minus log of acid over salt is plus log of salt over acid. So pH equals p K a plus log of salt over acid. Look at the graph: it is a straight line with slope one.",
"Step five. The numerical. K a of formic acid is one point eight times ten to the minus four, so p K a is three point seven four five. The salt is zero point zero one, and the acid is zero point zero two five, so the ratio is zero point four. Log of zero point four is minus zero point three nine eight. So the pH is three point seven four five minus zero point three nine eight, which is three point three five. On the graph, that is the red point, to the left of the line where the ratio is one.",
"Step six. Check. The salt is less than the acid, so the pH should be below p K a. And it is: three point three five is below three point seven four five. If the salt and the acid were equal, the pH would be exactly p K a. Exam tip: write the Henderson equation first, with salt on top, then say which is the acid and which is the salt. A buffer works best when the ratio is between one tenth and ten, that is, within one pH unit of p K a."];
const T=["Welcome: a shock absorber for pH","Part 1: what is in a buffer","Part 2: add a little acid","Part 3: add a little base","Part 4: Henderson equation","Part 5: the numerical","Part 6: check"];
const BX=lr=>60+(lr+1)/2*430,BY=ph=>480-(ph-2.7)/2.1*180;''',
 draw=HELP + r'''const nHA=st==2?11:st==3?9:10,nA=st==2?3:st==3?5:4,ph=st==2?3.18:st==3?3.49:3.35;
c.strokeStyle=ink;c.lineWidth=4;c.lineJoin='round';c.beginPath();c.moveTo(30,70);c.lineTo(30,250);c.lineTo(250,250);c.lineTo(250,70);c.stroke();
c.globalAlpha=.2;c.fillStyle='rgb(70,140,210)';c.fillRect(32,100,216,148);c.globalAlpha=1;Ln(32,100,248,100,'rgb(70,140,210)',2.5);
for(let i=0;i<nHA;i++){const x=56+((i*47)%170)+8*Math.sin(t*.9+i*1.7),y=122+((i*61)%105)+8*Math.cos(t*1.1+i*2.3);Dt(x,y,wire,9);c.fillStyle=cd;c.font='bold 8px system-ui';c.fillText('HA',x-6,y+3)}
for(let i=0;i<nA;i++){const x=66+((i*83+30)%160)+8*Math.sin(t+i*2.1),y=130+((i*53+17)%95)+8*Math.cos(t*1.2+i);Dt(x,y,good,7)}
Tx('HA = weak acid',30,274,wire,12,true);Tx('A\u207b = from the salt',140,274,good,12,true);
if(st==2){const u=(t*.6)%1;Dt(80+u*40,70+u*60,red,6);Tx('H\u207a added',90,62,red,13,true)}
if(st==3){const u=(t*.6)%1;Dt(180-u*30,70+u*60,'#2a5db0',6);Tx('OH\u207b added',150,62,'#2a5db0',13,true)}
// pH meter
c.strokeStyle=ink;c.lineWidth=2.5;c.strokeRect(300,110,170,100);c.fillStyle=cd;c.fillRect(301,111,168,98);Tx('pH meter',340,132,mute,12,true);Tx(ph.toFixed(2),330,185,st==2||st==3?red:ink,38,true);
Tx(st==2||st==3?'illustration: 1 unit of strong':'buffer: [salt]/[acid] = 0.4',300,236,mute,11,true);if(st==2||st==3)Tx('acid/base; pure water jumps ~5 pH',300,252,mute,11,true);
if(st>=4){const Y0=480;Ln(60,300,60,Y0,mute,1.5);Ln(60,Y0,490,Y0,mute,1.5);
 [-1,-.5,0,.5,1].forEach(l=>{Ln(BX(l),Y0,BX(l),Y0+4,mute,1);Tx(String(l),BX(l)-8,Y0+17,mute,11)});[3,3.5,4,4.5].forEach(p=>{Ln(56,BY(p),60,BY(p),mute,1);Tx(String(p),22,BY(p)+4,mute,11)});
 Tx('log ([salt]/[acid])',390,Y0+34,mute,12);Tx('pH',28,294,mute,12);
 c.strokeStyle=wire;c.lineWidth=3.5;c.beginPath();c.moveTo(BX(-1),BY(3.745-1));c.lineTo(BX(1),BY(3.745+1));c.stroke();
 Dt(BX(0),BY(3.745),mute,5);Tx('pH = pKa when salt = acid (3.745)',BX(0)-20,BY(3.745)+22,mute,12,true);
 if(st>=5){Dt(BX(Math.log10(.4)),BY(3.35),red,7);Tx('0.4 \u2192 pH 3.35',BX(-.9),BY(3.35)-14,red,14,true);Ln(BX(Math.log10(.4)),BY(3.35),BX(Math.log10(.4)),Y0,red,1.3,true)}
 if(st==4)Tx('pH = pKa + log [salt]/[acid]',230,320,ink,15,true)}
''')


# ================================================================ LESSON H
lesson(folder='phase-rule-diagram', tag='AMIE Oct 2024 Q4(a), Q4(b), Q4(c); Apr 2024 Q7(e)', marks='6 + 9 + 5 marks (Oct 2024); 5 marks (Apr 2024)', topic='Phase rule',
 title='Phase rule: deduction, significance, the water phase diagram and the reduced phase rule (voice lesson with exam script)',
 meta='Interactive 2D lesson on the phase rule: counting variables and equations to deduce F = C - P + 2, its significance, the phase diagram of a one-component three-phase system (water) with the triple point, and why the reduced phase rule F = C - P + 1 is used for condensed systems. Based on AMIE Chemistry Oct 2024 Q4 and Apr 2024 Q7(v).',
 h1='Phase rule: how many things can you change before the system changes its phases?',
 real='Why can <b>ice, water and steam</b> sit together in one flask only at one exact temperature and pressure? And why can you change the temperature of boiling water only if you also change the pressure? The <b>phase rule</b> counts exactly how many conditions you are free to choose. Metallurgists use it to read alloy diagrams.',
 hint="Steps 1 to 3: count variables and equations. Step 4: the moving dot shows the freedom F in a region, on a curve, and at the triple point. Follow the teacher's pointer.",
 aria='Counting of variables and equations for two phases, then the pressure temperature phase diagram of water with a moving dot',
 card='Phase rule and the water phase diagram',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 4(a), 4(b), 4(c) (Oct 2024) and 7(v) (Apr 2024)</div>","<u>Terms:</u> <b>Phase (P)</b> = a physically distinct, homogeneous part of a system (ice, water, vapour = 3 phases). <b>Component (C)</b> = the smallest number of independent chemical species needed to describe the composition of every phase. <b>Degree of freedom (F)</b> = the number of variables (temperature, pressure, composition) that can be changed independently without changing the number of phases.","<u>Phase rule (Gibbs):</u> for a system in equilibrium, F = C &minus; P + 2."],
["<u>(a) Deduction:</u> take C components distributed among P phases.","<b>Variables:</b> the composition of each phase needs (C &minus; 1) concentrations (the last follows from the rest). For P phases this is P(C &minus; 1). Add temperature and pressure (2 more).",eq("total variables = P(C &minus; 1) + 2",1)],
["<b>Equations:</b> at equilibrium the chemical potential of each component is the same in every phase. For one component this gives (P &minus; 1) equations; for C components,",eq("number of equations = C(P &minus; 1)",2),"<u>Degrees of freedom</u> = variables &minus; equations:",eq("F = P(C &minus; 1) + 2 &minus; C(P &minus; 1) = PC &minus; P + 2 &minus; CP + C",3),"<div class='box'>F = C &minus; P + 2</div>"],
["<u>Significance:</u> (1) it tells how many variables must be fixed to define the state of the system; (2) the maximum number of phases that can coexist is P<sub>max</sub> = C + 2 (when F = 0); (3) it predicts whether a given set of phases can be in equilibrium; (4) it classifies systems: F = 0 invariant, F = 1 univariant, F = 2 bivariant; (5) it is the basis of all phase diagrams. It applies only to systems at equilibrium and says nothing about rates."],
["<u>(b) Water, a one-component system (C = 1):</u> F = 3 &minus; P. The P&ndash;T diagram has",
 "<b>Areas</b> (solid, liquid, vapour): P = 1, F = 2, bivariant (T and P can both be changed).","<b>Curves</b> OA (liquid&ndash;vapour), OB (solid&ndash;vapour, sublimation), OC (solid&ndash;liquid, melting): P = 2, F = 1, univariant (fix T and P follows).","<b>Triple point O</b> (0.0098&deg;C, 4.58 mm Hg): P = 3, F = 0, invariant. Curve OC slopes backwards for water, since ice is less dense than water."],
["<u>(c) Reduced phase rule:</u> in a <b>condensed system</b> (only solid and liquid, no gas) the pressure has almost no effect on the equilibrium, so it is held constant and is not counted as a variable. The &lsquo;2&rsquo; of the Gibbs rule becomes 1:",eq("F = C &minus; P + 1",4),"It is used for alloys such as the lead&ndash;silver system, where a temperature&ndash;composition diagram is drawn at constant (atmospheric) pressure."],
["<u>Check (water):</u> one phase: F = 1 &minus; 1 + 2 = 2; two phases: F = 1; three phases: F = 0. The maximum is P<sub>max</sub> = 1 + 2 = 3 phases, and 3 phases cannot exist anywhere except at the triple point &nbsp;&#10003;",TH+" F = C &minus; P + 2; reduced form F = C &minus; P + 1."]];
const N=[
"Welcome. The phase rule answers one question: how many things can you change, at the same time, without changing which phases are present? A phase is a distinct, uniform part of a system, like ice, water, or steam. A component is a chemical species we need to describe the system, and water is one component, even in three phases. The number we want is called the degrees of freedom, F. Gibbs found that F equals C minus P plus two.",
"Step one. Let me deduce it by counting. Take C components spread over P phases. To describe one phase, we need the composition, that is, C minus one concentrations, because the last one follows from the rest. Look: each box has one token, here for two components. For P phases, we have P times C minus one tokens. Add temperature and pressure, the two blue tokens. Total variables: P times C minus one, plus two.",
"Step two. At equilibrium, each component has the same chemical potential in every phase. That is one equation per extra phase, so P minus one equations for each component. The red links in the picture are those equations. For C components, we have C times P minus one equations. Free variables equal variables minus equations. Expand and cancel: P C cancels with minus C P. What is left is C minus P plus two. In the picture, four variables minus two equations leaves two degrees of freedom.",
"Step three. What is the use? First, it tells you how many conditions you must fix to describe the state of the system. Second, the most phases that can coexist is C plus two, when F is zero. Third, it tells you whether a certain combination of phases is possible at all. And it sorts systems into invariant, univariant, and bivariant. One warning for the exam: it only works at equilibrium, and it says nothing about how fast.",
"Step four. The phase diagram of water. One component, so F equals three minus P. Look at the three regions. Inside a region there is one phase, so F is two. You may change both temperature and pressure. Along a curve, two phases coexist, F is one. Pick a temperature and the pressure is fixed. At the triple point, three phases coexist and F is zero. No freedom at all: only zero point zero one degrees and four point five eight millimetres of mercury. Watch the moving dot as it visits a region, a curve, and the triple point.",
"Step five. The reduced phase rule. In a condensed system, there is no gas, just solids and liquids. Pressure has almost no effect on them, so we fix it, usually at one atmosphere, and do not count it. The two in the Gibbs rule becomes one. So F equals C minus P plus one. This is why alloy diagrams, like lead and silver, are drawn only as temperature against composition.",
"Step six. Check with water. One phase, F is two. Two phases, F is one. Three phases, F is zero. And the largest possible number of phases is C plus two, which is three. Exam tip: always define phase, component and degrees of freedom before you start, with one example each. Those definitions carry marks on their own."];
const T=["Welcome: phases, components, freedom","Part 1: count the variables","Part 2: count the equations","Part 3: significance","Part 4: phase diagram of water","Part 5: the reduced phase rule","Part 6: check with water"];
const PO=[200,360],PA=[455,110],PCc=[175,100],PBb=[70,450],bez=(a,k,b,u)=>[(1-u)*(1-u)*a[0]+2*(1-u)*u*k[0]+u*u*b[0],(1-u)*(1-u)*a[1]+2*(1-u)*u*k[1]+u*u*b[1]];''',
 draw=HELP + r'''if(st<=3||st==5){
 if(st>=1&&st<=3){[[40,'Phase 1'],[280,'Phase 2']].forEach((b,i)=>{c.strokeStyle=ink;c.lineWidth=2.5;c.strokeRect(b[0],80,180,110);Tx(b[1],b[0]+8,100,mute,13,true);Dt(b[0]+90,140,wire,16);c.fillStyle=cd;c.font='bold 13px system-ui';c.fillText('x',b[0]+86,145);Tx('composition',b[0]+40,178,wire,11)});
  Tx('(C \u2212 1) tokens in each phase  \u2192  P(C \u2212 1) = 2',40,222,wire,13,true);[[90,'T'],[150,'P']].forEach(q=>{Dt(q[0]+130,258,'#2a5db0',15);c.fillStyle=cd;c.font='bold 13px system-ui';c.fillText(q[1],q[0]+125,263)});Tx('+ 2 (temperature, pressure)',40,262,'#2a5db0',13,true);
  if(st>=1)Tx('variables = P(C \u2212 1) + 2 = 4   (for C = 2, P = 2)',40,310,ink,14,true);
  if(st>=2){c.strokeStyle=red;c.lineWidth=3;[[110,'\u03bc(A) equal in both'],[150,'\u03bc(B) equal in both']].forEach(l=>{Ln(220,l[0],280,l[0],red,3);Tx('=',244,l[0]-4,red,16,true)});Tx('equations = C(P \u2212 1) = 2',40,340,red,14,true);Tx('F = 4 \u2212 2 = 2   so   F = C \u2212 P + 2',40,376,red,16,true)}}
 if(st==0){Tx('Phase = a distinct, uniform part',40,110,ink,16,true);Tx('Component = independent chemical species',40,150,wire,16,true);Tx('F = freedom to change T, P, composition',40,190,red,16,true);Tx('Gibbs:  F = C \u2212 P + 2',40,260,ink,26,true)}
 if(st==3){const L=['1  how many variables to fix','2  max phases = C + 2','3  can these phases coexist?','4  invariant / univariant / bivariant'];Tx('Significance',40,300,ink,15,true);L.forEach((l,i)=>Tx(l,40,332+i*28,wire,14,true));Tx('only at equilibrium, no rates',40,456,mute,13,true)}
 if(st==5){[[40,110,'Gibbs rule','F = C \u2212 P + 2',wire,'T and P both vary'],[280,110,'Condensed system','F = C \u2212 P + 1',red,'no gas: P fixed (1 atm)']].forEach(b=>{c.strokeStyle=b[4];c.lineWidth=3;c.strokeRect(b[0],b[1],190,120);Tx(b[2],b[0]+12,b[1]+26,b[4],14,true);Tx(b[3],b[0]+12,b[1]+64,ink,20,true);Tx(b[5],b[0]+12,b[1]+98,mute,12,true)});Tx('example: lead\u2013silver alloy, T\u2013composition diagram',40,290,mute,13,true);Tx('solid + liquid only, pressure left out',40,314,mute,13,true)}
}else{
 Ln(60,70,60,460,mute,1.5);Ln(60,460,490,460,mute,1.5);Tx('T',478,478,mute,13,true);Tx('P',40,80,mute,13,true);
 const curve=(a,k,b,col,lab,lx,ly)=>{c.strokeStyle=col;c.lineWidth=3.5;c.beginPath();for(let i=0;i<=40;i++){const q=bez(a,k,b,i/40);i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])}c.stroke();Tx(lab,lx,ly,col,13,true)};
 curve(PO,[350,350],PA,wire,'OA  liquid\u2013vapour',360,270);curve(PO,[140,420],PBb,good,'OB  solid\u2013vapour',70,440);curve(PO,[190,230],PCc,red,'OC  solid\u2013liquid',112,84);
 Dt(PO[0],PO[1],ink,7);Tx('O  triple point',PO[0]+10,PO[1]+18,ink,13,true);Dt(PA[0],PA[1],mute,5);Tx('critical point',PA[0]-52,PA[1]-10,mute,12);
 Tx('SOLID',90,250,good,18,true);Tx('LIQUID',280,190,wire,18,true);Tx('VAPOUR',360,410,red,18,true);
 if(st==4||st==6){const k=Math.floor(t/2.2)%3,q=k==0?[290,235]:k==1?bez(PO,[350,350],PA,.5):PO,F=[2,1,0][k],Pn=[1,2,3][k];Dt(q[0],q[1],'#f2c230',9);c.strokeStyle=ink;c.lineWidth=2;c.beginPath();c.arc(q[0],q[1],9,0,7);c.stroke();
  Tx('P = '+Pn+' phase'+(Pn>1?'s':'')+',  F = 3 \u2212 '+Pn+' = '+F,200,50,ink,15,true);Tx(['bivariant: T and P free','univariant: fix T, P follows','invariant: 0.0098\u00b0C, 4.58 mm Hg'][k],200,70,mute,13,true)}
}
''')


# ================================================================ LESSON I
lesson(folder='boiling-point-elevation', tag='AMIE Apr 2024 Q3(a), Q3(b), Q3(c)', marks='6 + 9 + 5 marks', topic='Solutions',
 title='Elevation of boiling point: why it rises, the expression with molality, and the molar mass numerical (voice lesson with exam script)',
 meta='Interactive 2D lesson: why a non-volatile solute raises the boiling point of a liquid, derivation of the elevation of boiling point delta Tb = Kb m, and the numerical for 12.5 g of solute in 170 g of water with delta Tb 0.63 K giving molar mass 60.7 g per mole. Based on AMIE Chemistry Apr 2024 Q3.',
 h1='Why salty water boils hotter: elevation of boiling point and molar mass',
 real='Adding <b>salt to pasta water</b> or <b>antifreeze to a car radiator</b> makes the liquid boil at a higher temperature. A liquid boils when its vapour pressure reaches the outside pressure. A solute lowers the vapour pressure, so the liquid has to be <b>hotter</b> before it can boil. The size of the rise lets a chemist find the molar mass of the solute.',
 hint="Two curves: vapour pressure of the pure solvent and of the solution. The dashed line is the outside pressure. Follow the teacher's pointer to see where each curve meets it. The gap is the elevation of boiling point (shown larger than real, to be visible).",
 aria='Graph of vapour pressure against temperature for pure solvent and solution with the atmospheric pressure line and the boiling point elevation',
 card='Elevation of boiling point',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 3(a), 3(b) and 3(c)</div>","<u>Given (c):</u> w = 12.5 g solute, W = 170 g water, &Delta;T<sub>b</sub> = 0.63 K, K<sub>b</sub> = 0.52 K kg mol<sup>&minus;1</sup>.","<u>To find:</u> why the boiling point rises; the expression for &Delta;T<sub>b</sub>; the molar mass."],
["<u>(a) Why the boiling point rises:</u> a liquid boils when its vapour pressure becomes equal to the external (atmospheric) pressure. A non-volatile solute lowers the vapour pressure of the solvent at every temperature (Raoult&rsquo;s law). At the normal boiling point of the pure solvent the solution&rsquo;s vapour pressure is therefore still below 760 mm Hg, so the solution must be heated further until its vapour pressure reaches 760 mm Hg. Hence the boiling point of the solution is higher: &Delta;T<sub>b</sub> = T<sub>b</sub> &minus; T<sub>b</sub>&deg; &gt; 0."],
["<u>(b) Derivation:</u> let P&deg; = vapour pressure of the pure solvent and P = that of the solution at T<sub>b</sub>&deg;. Over the small range, the two vapour-pressure curves are nearly parallel straight lines, so the elevation is proportional to the lowering:",eq("&Delta;T<sub>b</sub> &prop; (P&deg; &minus; P)",1),"By Raoult&rsquo;s law (P&deg; &minus; P)/P&deg; = x<sub>2</sub>, and P&deg; is constant (it equals the atmospheric pressure), so",eq("&Delta;T<sub>b</sub> = K x<sub>2</sub> &approx; K "+f("n<sub>2</sub>","n<sub>1</sub>")+" = K "+f("w M<sub>1</sub>","m W"),2)],
["Molality m&prime; = "+f("1000 w","m W")+", so "+f("w","m W")+" = "+f("m&prime;","1000")+". Therefore",eq("&Delta;T<sub>b</sub> = "+f("K M<sub>1</sub>","1000")+" m&prime; = K<sub>b</sub> m&prime;",3),"<div class='box'>&Delta;T<sub>b</sub> = K<sub>b</sub> &times; molality</div>","K<sub>b</sub> (molal elevation constant) = &Delta;T<sub>b</sub> for a 1 molal solution = "+f("R T<sub>b</sub>&sup2; M<sub>1</sub>","1000 &Delta;H<sub>vap</sub>")+" (from the Clausius&ndash;Clapeyron equation); for water K<sub>b</sub> = 0.52 K kg mol<sup>&minus;1</sup>."],
["<u>(c) Numerical:</u> molality = "+f("w &times; 1000","M &times; W")+", so from (3),",eq("M = "+f("K<sub>b</sub> &times; w &times; 1000","&Delta;T<sub>b</sub> &times; W")+" = "+f("0.52 &times; 12.5 &times; 1000","0.63 &times; 170")+" = "+f("6500","107.1"),4),"<div class='box'><b>Ans.</b> &nbsp; M = 60.7 g mol<sup>&minus;1</sup></div>"],
["<u>Check:</u> molality = &Delta;T<sub>b</sub>/K<sub>b</sub> = 0.63/0.52 = 1.2115 mol kg<sup>&minus;1</sup>; moles in 0.170 kg water = 1.2115 &times; 0.170 = 0.2060 mol; molar mass = 12.5/0.2060 = 60.7 g mol<sup>&minus;1</sup> &nbsp;&#10003; (close to urea, 60).",TH+" M = 60.7 g mol<sup>&minus;1</sup>."]];
const N=[
"Welcome. A liquid boils when its vapour pressure reaches the pressure of the air above it. For water at sea level, that is seven hundred and sixty millimetres of mercury, at one hundred degrees. Look at the graph. The blue curve is the vapour pressure of pure water, rising with temperature. It meets the dashed line at one hundred degrees. That is the boiling point. Now dissolve a solute that does not evaporate, and watch the red curve.",
"Step one. Why does the boiling point rise? A non-volatile solute lowers the vapour pressure at every temperature, so the red curve sits below the blue curve. At one hundred degrees, the solution's vapour pressure is less than seven hundred and sixty, so it does not boil. We must heat it a little more, until its vapour pressure also reaches the dashed line. That extra heat is the elevation of boiling point, delta T b. In this picture it is exaggerated, so that you can see it.",
"Step two. Now the derivation. Near the boiling point, the two curves are almost parallel straight lines. So the shift in temperature is proportional to the drop in vapour pressure. By Raoult's law, the drop, divided by P zero, equals the mole fraction of the solute. P zero is fixed, so delta T b is proportional to x two. For a dilute solution, x two is about n two over n one, which is w M one over m W.",
"Step three. Now bring in molality. Molality is one thousand w over m W. So w over m W equals molality over one thousand. Put this in, and delta T b equals K, times M one, over one thousand, times molality. Combine the constants into one, K b. So delta T b equals K b times molality. K b is the rise for a one molal solution. For water it is zero point five two. This is the boxed result.",
"Step four. The numerical. Rearrange the formula to get the molar mass. M equals K b times w times one thousand, over delta T b times W. The numbers: zero point five two, times twelve point five, times one thousand, is six thousand five hundred. The bottom is zero point six three times one hundred and seventy, which is one hundred and seven point one. Six thousand five hundred over one hundred and seven point one is sixty point seven grams per mole.",
"Step five. Check by working forward. The molality is zero point six three over zero point five two, which is one point two one one five. In point one seven kilograms of water, that is point two oh six moles. Twelve point five grams divided by point two oh six moles is sixty point seven again. This is close to urea, sixty. Exam tip: write K b with its unit, and use the mass of the solvent in grams, or in kilograms, but never mix them up. One thousand is there to convert grams to kilograms."];
const T=["Welcome: where a liquid boils","Part 1: why the boiling point rises","Part 2: derive delta Tb","Part 3: delta Tb = Kb m","Part 4: molar mass","Part 5: check"];
const IXp=T0=>60+(T0-60)/50*430,IYp=Pr=>470-Pr*.34,PvP=T0=>760*Math.exp(.036*(T0-100)),PvS=T0=>.93*PvP(T0);''',
 draw=HELP + r'''Ln(60,60,60,470,mute,1.5);Ln(60,470,490,470,mute,1.5);
[60,70,80,90,100,110].forEach(x=>{Ln(IXp(x),470,IXp(x),474,mute,1);Tx(String(x),IXp(x)-8,488,mute,11)});[0,250,500,750,1000].forEach(y=>{Ln(56,IYp(y),60,IYp(y),mute,1);Tx(String(y),18,IYp(y)+4,mute,11)});
Tx('temperature (\u00b0C)',380,506,mute,12);Tx('vapour pressure (mm Hg)',8,50,mute,12);
const cv=(f,col,lab,lx)=>{c.strokeStyle=col;c.lineWidth=3.5;c.beginPath();for(let i=0;i<=50;i++){const T0=60+50*i/50;i?c.lineTo(IXp(T0),IYp(f(T0))):c.moveTo(IXp(T0),IYp(f(T0)))}c.stroke();Tx(lab,lx,IYp(f(60+(lx-60)/430*50))-8,col,13,true)};
cv(PvP,'rgb(70,140,210)','pure solvent',330);
if(st>=1)cv(PvS,red,'solution',250);
Ln(60,IYp(760),490,IYp(760),ink,1.5,true);Tx('external pressure 760 mm Hg',70,IYp(760)-8,ink,12,true);
Ln(IXp(100),IYp(760),IXp(100),470,'rgb(70,140,210)',1.3,true);Dt(IXp(100),IYp(760),'rgb(70,140,210)',6);Tx('100\u00b0C',IXp(100)-14,458,'rgb(70,140,210)',12,true);
if(st>=1){const Ts=100+Math.log(1/.93)/.036;Ln(IXp(Ts),IYp(760),IXp(Ts),470,red,1.3,true);Dt(IXp(Ts),IYp(760),red,6);Tx('T_b',IXp(Ts)-8,458,red,12,true);
 c.strokeStyle=good;c.lineWidth=3;c.beginPath();c.moveTo(IXp(100),IYp(760)+22);c.lineTo(IXp(Ts),IYp(760)+22);c.stroke();Tx('\u0394T_b (drawn bigger than real)',IXp(100)-10,IYp(760)+42,good,13,true)}
if(st==2)Tx('\u0394T_b \u221d (P\u00b0 \u2212 P) \u221d x\u2082',100,120,ink,16,true);
if(st==3){Tx('\u0394T_b = K_b \u00d7 molality',100,100,red,18,true);Tx('K_b (water) = 0.52 K kg mol\u207b\u00b9',100,124,mute,13,true)}
if(st>=4){Tx('M = K_b w 1000 / (\u0394T_b W)',100,100,ink,16,true);Tx('= 0.52 \u00d7 12.5 \u00d7 1000 / (0.63 \u00d7 170)',100,126,wire,14,true);Tx('= 60.7 g/mol',100,152,red,18,true)}
if(st==5)Tx('check: molality 1.2115, 0.206 mol, M = 12.5/0.206 = 60.7',100,178,good,13,true)
''')


# ================================================================ LESSON J
lesson(folder='vsepr-hydrogen-bond', tag='AMIE Oct 2024 Q6(a), Q6(b); Apr 2024 Q6(c); Apr 2022 Q6(c)', marks='6 + 9 marks (Oct 2024); 5 marks (Apr 2024); 4 marks (Apr 2022)', topic='Atomic structure & bonding',
 title='VSEPR shapes of CH4, NH3, H2O and PCl5, and why water is a liquid but H2S is a gas (voice lesson with exam script)',
 meta='Interactive 3D lesson (drag to rotate): shapes of CH4, NH3, H2O and PCl5 by the valence shell electron pair repulsion theory with Lewis structures and bond angles, then hydrogen bonding and why H2O is a liquid while H2S is a gas at room temperature. Based on AMIE Chemistry Oct 2024 Q6(a), (b), Apr 2024 Q6(c) and Apr 2022 Q6(c).',
 h1='Shapes of molecules (VSEPR) and the hydrogen bond',
 real='A water molecule is <b>bent</b>, not straight, and that bend is the reason water is a good solvent, why ice floats, and why <b>oceans do not boil away at room temperature</b>. The same few rules (electron pairs push each other apart) predict the shape of every small molecule.',
 hint="Drag the molecule to turn it. Grey balls are hydrogen, the dark ball is the central atom, red clouds are lone pairs. Follow the teacher's pointer.",
 aria='Rotating three dimensional models of CH4, NH3, H2O and PCl5 with lone pairs, then water molecules joined by hydrogen bonds compared with H2S',
 card='VSEPR shapes and the hydrogen bond',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6(a), 6(b) (Oct 2024); 6(c) (Apr 2024); 6(c) (Apr 2022)</div>","<u>VSEPR theory (postulates):</u> (1) the shape of a molecule depends on the number of electron pairs (bond pairs and lone pairs) in the valence shell of the central atom; (2) these pairs repel one another and arrange themselves as far apart as possible, to minimise repulsion; (3) the repulsion order is lone pair&ndash;lone pair &gt; lone pair&ndash;bond pair &gt; bond pair&ndash;bond pair, so lone pairs squeeze the bond angles."],
["<b>(i) CH<sub>4</sub>:</b> C has 4 valence electrons, forming 4 C&ndash;H bonds; 4 bond pairs, 0 lone pair. Lewis structure: H&ndash;C(&ndash;H)(&ndash;H)&ndash;H.","The four pairs go to the corners of a tetrahedron: <b>tetrahedral</b>, H&ndash;C&ndash;H = <b>109.5&deg;</b>."],
["<b>(ii) NH<sub>3</sub>:</b> N has 5 valence electrons; 3 N&ndash;H bonds and 1 lone pair (4 pairs, tetrahedral arrangement). Lewis structure: H&ndash;N(&ndash;H)&ndash;H with a lone pair on N.","The lone pair pushes the three bonds closer: <b>trigonal pyramidal</b>, H&ndash;N&ndash;H = <b>107&deg;</b>."],
["<b>(iii) H<sub>2</sub>O:</b> O has 6 valence electrons; 2 O&ndash;H bonds and 2 lone pairs (4 pairs, tetrahedral arrangement). Lewis structure: H&ndash;O&ndash;H with two lone pairs on O.","Two lone pairs squeeze the bond pairs more: <b>bent (V-shaped)</b>, H&ndash;O&ndash;H = <b>104.5&deg;</b>."],
["<b>PCl<sub>5</sub> (Apr 2022 6(c)):</b> P has 5 valence electrons; 5 P&ndash;Cl bonds, no lone pair. Five pairs are farthest apart in a <b>trigonal bipyramid</b>: three equatorial Cl at 120&deg; and two axial Cl at 90&deg; to the equatorial plane (axial bonds are longer).","So NH<sub>3</sub> is trigonal pyramidal and PCl<sub>5</sub> is trigonal bipyramidal."],
["<u>(b) Hydrogen bond:</u> the weak electrostatic attraction between a hydrogen atom covalently bonded to a highly electronegative atom (F, O or N) and the lone pair of another electronegative atom of a neighbouring molecule; written O&ndash;H&middot;&middot;&middot;O.","In H<sub>2</sub>O, O is very electronegative (3.5) and small, so the O&ndash;H bond is strongly polar: H is &delta;+ and O is &delta;&minus;. Each H<sub>2</sub>O molecule can form up to four H-bonds, joining the molecules into a network."],
["<u>H<sub>2</sub>O is a liquid but H<sub>2</sub>S is a gas:</u> to boil water, the H-bonds must be broken, which takes extra energy, so the boiling point is high (100&deg;C) and water is a liquid at room temperature.","S is less electronegative (2.5) and larger, so S&ndash;H is only slightly polar and the S lone pair is spread out: <b>no H-bond</b>. Only weak van der Waals forces act between H<sub>2</sub>S molecules, so its boiling point is low (&minus;60&deg;C) and it is a gas at room temperature."]];
const N=[
"Welcome. How do we know the shape of a molecule? Valence shell electron pair repulsion theory, VSEPR for short, says something simple. Electron pairs around a central atom are all negative, so they push each other apart, and settle as far from each other as they can. Lone pairs, which are not shared, take more room than bonding pairs. Drag the model to turn it. We begin with methane.",
"Step one. Methane, C H four. Carbon has four valence electrons, and makes four bonds to hydrogen. Four bonding pairs, no lone pair. The farthest apart four pairs can get is the corners of a tetrahedron. The angle between bonds is one hundred and nine point five degrees. Write: tetrahedral, one oh nine point five.",
"Step two. Ammonia, N H three. Nitrogen has five valence electrons. Three make bonds, and one pair is left over, a lone pair, shown as the red cloud. Four pairs again point to the corners of a tetrahedron, but the lone pair is invisible in the shape. The three hydrogens form a pyramid. The lone pair pushes them closer, so the angle is one hundred and seven degrees. Write: trigonal pyramidal.",
"Step three. Water, H two O. Oxygen has six valence electrons. Two make bonds, and two pairs are lone pairs. Again four pairs, tetrahedral, but only two atoms are visible. The two lone pairs squeeze the bonding pairs even more, so the angle is one hundred and four point five degrees. The shape is bent, or V shaped. Compare the three angles: one oh nine, one oh seven, one oh four point five. Each lone pair takes away about two and a half degrees.",
"Step four. Phosphorus pentachloride, P Cl five. Phosphorus has five valence electrons, making five bonds, no lone pair. Five pairs are farthest apart in a trigonal bipyramid. Three chlorines sit in a flat triangle, the equatorial ones, at one hundred and twenty degrees. Two sit above and below, the axial ones, at ninety degrees. In the exam, draw the Lewis structure and then this shape.",
"Step five. The hydrogen bond. Look at the water molecules. Oxygen is small and very electronegative, so it pulls the bonding electrons, and hydrogen becomes slightly positive. That positive hydrogen is attracted to the lone pair on the oxygen of its neighbour. The dotted line is the hydrogen bond. It is weak compared with a normal bond, but one molecule can make up to four, so together they form a network. On the right, H two S: sulphur is larger, less electronegative, and makes no hydrogen bonds.",
"Step six. The question: H two O is a liquid, but H two S is a gas. Why? To boil water, we must break the hydrogen bonds, and that takes extra energy, so water boils at one hundred degrees. H two S has only weak van der Waals forces, so it boils at minus sixty degrees, far below room temperature. Look at the two bars. Exam tip: use these three words: electronegativity, hydrogen bond, boiling point. And name the type of force in each case."];
const T=["Welcome: electron pairs push apart","Part 1: CH4, tetrahedral","Part 2: NH3, pyramidal","Part 3: H2O, bent","Part 4: PCl5, trigonal bipyramidal","Part 5: the hydrogen bond","Part 6: H2O liquid, H2S gas"];
const SC=p=>p.map(v=>v*1.6);
const A3=(r,k)=>[r*Math.cos(k*2.0944),r*Math.sin(k*2.0944)];
const MOLS=[
 {c:'C',h:[[1.27,1.27,1.27],[1.27,-1.27,-1.27],[-1.27,1.27,-1.27],[-1.27,-1.27,1.27]],lp:[],lig:'H',ang:'109.5\u00b0',name:'CH\u2084  tetrahedral'},
 {c:'N',h:[0,1,2].map(k=>[...A3(2.04,k),-.82]),lp:[[0,0,1.7]],lig:'H',ang:'107\u00b0',name:'NH\u2083  trigonal pyramidal'},
 {c:'O',h:[[1.74,0,-1.35],[-1.74,0,-1.35]],lp:[[0,1.4,1.1],[0,-1.4,1.1]],lig:'H',ang:'104.5\u00b0',name:'H\u2082O  bent'},
 {c:'P',h:[[0,0,2.6],[0,0,-2.6],...[0,1,2].map(k=>[...A3(2.6,k),0])],lp:[],lig:'Cl',ang:'90\u00b0 and 120\u00b0',name:'PCl\u2085  trigonal bipyramidal'}];''',
 draw=HELP + r'''if(!drag)yaw+=.006;
if(st<=4){const m=MOLS[Math.max(0,st-1)],ms=st==0?MOLS[0]:m,col=m.lig=='Cl'?good:'#9aa3ad';
 const ct=pr([0,0,0]);
 ms.h.forEach(h=>{seg([0,0,0],SC(h),ink,3.5)});
 const items=[];ms.h.forEach(h=>items.push({p:SC(h),k:'h'}));ms.lp.forEach(h=>items.push({p:SC(h),k:'l'}));
 items.sort((a,b)=>pr(b.p)[1]*0+(b.p[0]*Math.sin(yaw)+b.p[1]*Math.cos(yaw))-(a.p[0]*Math.sin(yaw)+a.p[1]*Math.cos(yaw)));
 items.forEach(it=>{const q=pr(it.p);if(it.k=='h'){Dt(q[0],q[1],col,ms.lig=='Cl'?14:9);if(ms.lig=='Cl'){c.fillStyle=cd;c.font='bold 11px system-ui';c.fillText('Cl',q[0]-7,q[1]+4)}}else{c.globalAlpha=.35;Dt(q[0],q[1],red,17);c.globalAlpha=1;Tx('lp',q[0]-7,q[1]+4,red,12,true)}});
 Dt(ct[0],ct[1],ink,15);c.fillStyle=cd;c.font='bold 13px system-ui';c.fillText(ms.c,ct[0]-5,ct[1]+5);
 Tx(st==0?'4 pairs: tetrahedron':ms.name,24,50,ink,18,true);if(st>=1)Tx('bond angle '+ms.ang,24,76,red,15,true);
 if(st>=1&&st<=3){Tx('bond pairs: '+ms.h.length+'   lone pairs: '+ms.lp.length,24,470,mute,14,true)}
 if(st==4)Tx('bond pairs: 5   lone pairs: 0',24,470,mute,14,true);
 if(st==2)Tx('lone pair pushes the H atoms closer',24,494,red,13,true);if(st==3)Tx('2 lone pairs squeeze even more',24,494,red,13,true)}
else{const wm=(x,y,ph)=>{Dt(x,y,red,13);Tx('O',x-5,y+5,cd,13,true);const a=[[-22,-16],[22,-16]];a.forEach(q=>{Ln(x,y,x+q[0],y+q[1],ink,2.5);Dt(x+q[0],y+q[1],'#9aa3ad',7)})};
 const W=[[70,120],[190,150],[120,230]];W.forEach(w=>wm(w[0],w[1]));
 const hb=(x1,y1,x2,y2)=>{c.strokeStyle='#2a5db0';c.lineWidth=2.5;c.setLineDash([4,4]);c.lineDashOffset=-t*10;c.beginPath();c.moveTo(x1,y1);c.lineTo(x2,y2);c.stroke();c.setLineDash([]);c.lineDashOffset=0};
 hb(92,104,182,148);hb(168,134,122,218);hb(98,224,78,134);
 Tx('H\u2082O: O\u2013H\u00b7\u00b7\u00b7O hydrogen bonds',30,300,'#2a5db0',13,true);Tx('network: molecules stick together',30,320,mute,12);
 const sm=(x,y,j)=>{const xx=x+12*Math.sin(t*1.3+j),yy=y+10*Math.cos(t*1.1+j*2);Dt(xx,yy,'#d4a017',13);Tx('S',xx-4,yy+5,cd,12,true);[[-20,-14],[20,-14]].forEach(q=>{Ln(xx,yy,xx+q[0],yy+q[1],ink,2);Dt(xx+q[0],yy+q[1],'#9aa3ad',6)})};
 sm(330,120,0);sm(450,150,2);sm(390,240,4);Tx('H\u2082S: no H-bond, free to fly apart',280,300,'#d4a017',13,true);Tx('only weak van der Waals forces',280,320,mute,12);
 Tx('S is larger, less electronegative',280,340,mute,12);
 if(st==6){Tx('boiling point (bar length counted from \u2212100\u00b0C)',30,372,ink,13,true);Bx(30,386,260,26,'#2a5db0',.5);Tx('H\u2082O  100\u00b0C: liquid at 25\u00b0C',300,404,ink,13,true);Bx(30,426,52,26,red,.5);Tx('H\u2082S  \u221260\u00b0C: gas at 25\u00b0C',94,444,ink,13,true);Tx('room temperature (25\u00b0C) is above \u221260\u00b0C and below 100\u00b0C',30,482,mute,12,true)}}
''')


# ================================================================ LESSON K
lesson(folder='bohr-radius', tag='AMIE Apr 2024 Q6(b); Oct 2024 Q7(e); Apr 2022 Q7(b)', marks='9 marks (Apr 2024); 5 marks (Oct 2024); 5 marks (Apr 2022)', topic='Atomic structure & bonding',
 title='Bohr atom model: radius of the Bohr orbit of hydrogen, energy levels and limitations (voice lesson with exam script)',
 meta='Interactive 2D lesson on the Bohr model: postulates, derivation of the radius of the nth Bohr orbit r = n squared h squared over 4 pi squared m e squared giving 0.529 angstrom for n = 1, the energy levels E = -13.6 over n squared eV, and the limitations of the model. Based on AMIE Chemistry Apr 2024 Q6(b), Oct 2024 Q7(v) and Apr 2022 Q7(b).',
 h1='Bohr orbit of hydrogen: why the radius grows as n squared',
 real='The <b>colours of a neon sign</b> or a hydrogen lamp come from electrons jumping between Bohr orbits. Bohr was the first to explain why atoms give out light only at certain colours. His simple rule, that the angular momentum is a whole-number multiple of h/2&pi;, fixes the size of each orbit.',
 hint="The electron circles the nucleus. Press through the steps to see orbits 1, 2 and 3. Their sizes grow as 1, 4 and 9. Follow the teacher's pointer.",
 aria='Concentric Bohr orbits of hydrogen with a moving electron and radius labels, and an energy level diagram',
 card='Bohr orbit radius of hydrogen',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 6(b) (Apr 2024); 7(v) (Oct 2024); 7(b) (Apr 2022)</div>","<u>Bohr&rsquo;s postulates:</u> (1) an electron revolves round the nucleus in certain fixed circular orbits (stationary states) without radiating energy; (2) only those orbits are allowed in which the angular momentum is a whole number multiple of h/2&pi;: mvr = nh/2&pi;; (3) energy is absorbed or emitted only when the electron jumps from one orbit to another: &Delta;E = E<sub>2</sub> &minus; E<sub>1</sub> = h&nu;."],
["<u>(b) Radius of the orbit:</u> an electron (mass m, charge e) moves with speed v in an orbit of radius r round a nucleus of charge +e (hydrogen, Z = 1). The electrostatic attraction provides the centripetal force:",eq(f("mv&sup2;","r")+" = "+f("e&sup2;","r&sup2;"),1),"(in CGS units; in SI replace e&sup2; by e&sup2;/4&pi;&epsilon;<sub>0</sub>)."],
["<u>Quantum condition</u> (postulate 2):",eq("mvr = "+f("nh","2&pi;")+" &nbsp;&rarr;&nbsp; v = "+f("nh","2&pi;mr"),2),"Putting v from (2) in (1),",eq(f("m","r")+" &middot; "+f("n&sup2;h&sup2;","4&pi;&sup2;m&sup2;r&sup2;")+" = "+f("e&sup2;","r&sup2;"),3)],
["Simplifying, "+f("n&sup2;h&sup2;","4&pi;&sup2;m r&sup3;")+" = "+f("e&sup2;","r&sup2;")+", hence",eq("r = "+f("n&sup2;h&sup2;","4&pi;&sup2;me&sup2;"),4),"<div class='box'>r<sub>n</sub> = "+f("n&sup2;h&sup2;","4&pi;&sup2;me&sup2;")+" &nbsp;&nbsp; (SI: "+f("n&sup2;h&sup2;&epsilon;<sub>0</sub>","&pi;me&sup2;")+")</div>"],
["<u>Putting the values</u> (h = 6.626 &times; 10<sup>&minus;34</sup> J s, m = 9.11 &times; 10<sup>&minus;31</sup> kg, e = 1.602 &times; 10<sup>&minus;19</sup> C): for n = 1,",eq("r<sub>1</sub> = 0.529 &Aring; = 5.29 &times; 10<sup>&minus;11</sup> m (Bohr radius)",5),"<div class='box'>r<sub>n</sub> = 0.529 n&sup2; &Aring; &nbsp;: &nbsp; r<sub>1</sub> = 0.529, r<sub>2</sub> = 2.116, r<sub>3</sub> = 4.76 &Aring;</div>","The radius is proportional to n&sup2;."],
["<u>Energy and spectrum (for the short note):</u> E<sub>n</sub> = &minus;13.6/n&sup2; eV (&minus;2.18 &times; 10<sup>&minus;18</sup>/n&sup2; J). On a jump from n<sub>2</sub> to n<sub>1</sub>, "+f("1","&lambda;")+" = R<sub>H</sub>("+f("1","n<sub>1</sub>&sup2;")+" &minus; "+f("1","n<sub>2</sub>&sup2;")+"), R<sub>H</sub> = 1.097 &times; 10<sup>7</sup> m<sup>&minus;1</sup>.","<b>Success:</b> explains the line spectrum of hydrogen and the stability of the atom."],
["<b>Limitations:</b> (1) it fails for atoms with more than one electron; (2) it cannot explain the fine structure of spectral lines or the Zeeman and Stark effects; (3) it treats the electron as a particle in a definite orbit, against Heisenberg&rsquo;s uncertainty principle and the wave nature of the electron; (4) it does not explain why angular momentum is quantised.",TH+" r<sub>n</sub> = 0.529 n&sup2; &Aring;."]];
const N=[
"Welcome. In nineteen thirteen, Niels Bohr pictured the hydrogen atom like a tiny solar system. A single electron circles a proton, but not in just any orbit. Only certain orbits are allowed. The question asks us to deduce the radius of those orbits. Look at the first orbit, the closest to the nucleus. The little ball is the electron.",
"Step one. Bohr's three postulates. First, the electron moves in fixed circular orbits and does not radiate energy there. Second, an orbit is allowed only if the angular momentum, m v r, is a whole number n times h over two pi. This is the quantum condition. Third, the electron absorbs or emits light only when it jumps between orbits, and the energy of the light is h nu.",
"Step two. Balance the forces. The electron stays in its circle because the electric attraction toward the nucleus is exactly the centripetal force needed. So m v squared over r equals e squared over r squared. This is equation one. Keep it in mind: it ties speed and radius together.",
"Step three. Bring in the quantum condition. From m v r equals n h over two pi, the speed is n h over two pi m r. Put this speed into equation one. The v squared gives n squared h squared, over four pi squared m squared r squared. Multiply by m over r. Now every r is on the bottom of the left side, and the right side has e squared over r squared.",
"Step four. Solve for r. Cancel one r from both sides. We get n squared h squared over four pi squared m r, equals e squared. Rearrange: r equals n squared h squared, over four pi squared m e squared. That is the answer to box. In S I units, e squared becomes e squared over four pi epsilon zero, so epsilon zero appears on top.",
"Step five. Put in numbers. For n equals one, the radius is point five two nine angstrom. This is the Bohr radius. Because r depends on n squared, the second orbit is four times bigger, two point one one six angstrom, and the third is nine times bigger. Look at the three circles: one, four, nine. The gaps grow quickly.",
"Step six. For the short note, we add the energy. E n equals minus thirteen point six over n squared electron volts. When the electron falls from one orbit to a lower one, it gives out light. The Rydberg formula gives its wavelength. That explains the line spectrum of hydrogen, which was the big success of the theory.",
"Step seven. Limitations. The model fails for atoms with more than one electron. It cannot explain the fine structure of spectral lines, or the Zeeman and Stark effects. And it pictures the electron as a particle on a track, which contradicts the uncertainty principle. Exam tip: in the short note, give the postulates, then the radius and energy, then the success and limitations. In the nine mark question, the derivation is what counts: force balance, quantum condition, substitution."];
const T=["Welcome: the hydrogen atom","Part 1: Bohr's postulates","Part 2: balance of forces","Part 3: quantum condition","Part 4: solve for r","Part 5: radius for n = 1, 2, 3","Part 6: energy and spectrum","Part 7: limitations"];
const BCX=150,BCY=270,BR=n=>14*n*n;''',
 draw=HELP + r'''const nOrb=st<=1?1:st>=5?3:1,n=st>=5?3:1;
[1,2,3].forEach(k=>{if(k<=nOrb||st>=5){c.strokeStyle=k==1?wire:mute;c.lineWidth=k==1?3:1.5;c.setLineDash(k==1?[]:[5,4]);c.beginPath();c.arc(BCX,BCY,BR(k),0,7);c.stroke();c.setLineDash([])}});
Dt(BCX,BCY,red,8);Tx('+',BCX-4,BCY+4,cd,12,true);
const orb=st>=5?[1,2,3]:[1];orb.forEach(k=>{const ang=t*(1.8/k);Dt(BCX+BR(k)*Math.cos(ang),BCY+BR(k)*Math.sin(ang),'#2a5db0',k==1?6:5)});
Tx('proton',BCX-18,BCY+26,red,11,true);
if(st>=1&&st<=4){Tx('r',BCX+BR(1)/2-4,BCY-6,ink,13,true);Ln(BCX,BCY,BCX+BR(1),BCY,ink,1.5);Tx('n = 1',BCX+BR(1)+4,BCY+16,wire,12,true)}
if(st==2){Ln(BCX,BCY,BCX+BR(1)*Math.cos(t*1.8),BCY+BR(1)*Math.sin(t*1.8),good,2.5);Tx('force = e\u00b2/r\u00b2  towards the nucleus',290,80,good,13,true);Tx('m v\u00b2 / r = e\u00b2 / r\u00b2',290,108,ink,16,true)}
if(st==1){Tx('1  fixed orbits, no radiation',290,80,ink,13,true);Tx('2  m v r = n h / 2\u03c0',290,106,red,15,true);Tx('3  jump: \u0394E = h\u03bd',290,132,wire,14,true)}
if(st==3){Tx('m v r = n h / 2\u03c0',290,80,red,16,true);Tx('v = n h / (2\u03c0 m r)',290,108,ink,16,true);Tx('put v in  m v\u00b2/r = e\u00b2/r\u00b2',290,136,mute,13,true)}
if(st==4){Tx('n\u00b2h\u00b2 / (4\u03c0\u00b2 m r\u00b3) = e\u00b2 / r\u00b2',290,80,ink,14,true);Tx('r = n\u00b2 h\u00b2 / (4\u03c0\u00b2 m e\u00b2)',290,112,red,17,true)}
if(st>=5){[1,2,3].forEach(k=>{const y=70+k*28;Tx('n = '+k+':  r = '+(0.529*k*k).toFixed(3)+' \u00c5',290,y,k==1?wire:ink,14,true)});Tx('r \u221d n\u00b2  (1 : 4 : 9)',290,176,red,16,true)}
if(st>=6){const ex=330,ey=n0=>400-(-13.6/(n0*n0)+13.6)/13.6*120,levels=[1,2,3,4];Tx('energy levels  E = \u221213.6/n\u00b2 eV',290,262,mute,12,true);
 [1,2,3,4].forEach(k=>{const y=300+ (1-(-13.6/(k*k)+13.6)/13.6)*0;});
 const Y=e=>470-(e+13.6)/13.6*170;[[1,-13.6],[2,-3.4],[3,-1.51],[4,-.85]].forEach(l=>{Ln(300,Y(l[1]),420,Y(l[1]),wire,3);Tx('n='+l[0]+'  '+l[1]+' eV',428,Y(l[1])+4,ink,11,true)});
 const f=(t*.5)%1,y0=Y(-1.51),y1=Y(-13.6);c.strokeStyle=red;c.lineWidth=3;c.beginPath();c.moveTo(340,y0);c.lineTo(340,y0+(y1-y0)*Math.min(1,f*1.2));c.stroke();Tx('jump down: light h\u03bd',345,(y0+y1)/2,red,12,true)}
if(st==7){Tx('fails for many-electron atoms',290,460,red,12,true);Tx('no fine structure, Zeeman, Stark',290,478,red,12,true);Tx('breaks the uncertainty principle',290,496,red,12,true)}
''')


# ================================================================ LESSON L
lesson(folder='heat-of-reaction-kirchhoff', tag='AMIE Apr 2024 Q5(a), Q5(b), Q5(c)', marks='6 + 9 + 5 marks', topic='Thermochemistry',
 title='Heat of reaction: Qp and Qv, Kirchhoff equation, and the methane numerical (voice lesson with exam script)',
 meta='Interactive 2D lesson on thermochemistry: heat of reaction, the relation delta H = delta U + delta n RT between constant pressure and constant volume, the Kirchhoff equation for the variation of heat of reaction with temperature, and the numerical for methane with delta H = -17.89 kcal giving delta U = -17.30 kcal. Based on AMIE Chemistry Apr 2024 Q5.',
 h1='Heat of reaction at constant pressure and at constant volume, and how it changes with temperature',
 real='A <b>bomb calorimeter</b> measures the heat of burning a fuel at constant <b>volume</b>, but a boiler or an engine burns it at constant <b>pressure</b>. The two heats differ slightly because gas is made or used up and pushes the piston. The Kirchhoff equation then moves the answer to another temperature.',
 hint="Left: a cylinder with a movable piston at constant pressure. When gas molecules are used up, the piston is pushed down and work is done on the system. Follow the teacher's pointer.",
 aria='A cylinder with a piston showing hydrogen gas turning into methane, then a graph of heat of reaction against temperature',
 card='Heat of reaction, Qp and Qv, Kirchhoff equation',
 data=r'''const SOL=[
["<div class='ttl'>Ans. to the Q. No. 5(a), 5(b) and 5(c) (Apr 2024)</div>","<u>Given (c):</u> C(s) + 2H<sub>2</sub>(g) &rarr; CH<sub>4</sub>(g); &Delta;H = &minus;17.89 kcal at 298 K (constant pressure); R = 1.987 cal K<sup>&minus;1</sup> mol<sup>&minus;1</sup>.","<u>To find:</u> heat of reaction; relation between q<sub>p</sub> and q<sub>v</sub>; the variation with temperature; &Delta;U for methane."],
["<u>(a) Heat of reaction:</u> the heat absorbed or evolved when the number of moles of the reactants shown in the balanced equation react completely, at a given temperature. At constant pressure it equals the enthalpy change, q<sub>p</sub> = &Delta;H; at constant volume it equals the internal energy change, q<sub>v</sub> = &Delta;U.","<u>Relation:</u> &Delta;H = &Delta;U + P&Delta;V. For ideal gases at constant pressure, P&Delta;V = &Delta;nRT,",eq("&Delta;H = &Delta;U + &Delta;nRT &nbsp;&rarr;&nbsp; q<sub>p</sub> = q<sub>v</sub> + &Delta;nRT",1),"where &Delta;n = (moles of gaseous products) &minus; (moles of gaseous reactants). If &Delta;n = 0, q<sub>p</sub> = q<sub>v</sub>; for solids and liquids P&Delta;V is negligible."],
["<u>(c) Numerical:</u> in C(s) + 2H<sub>2</sub>(g) &rarr; CH<sub>4</sub>(g), only gases count (carbon is a solid):",eq("&Delta;n = 1 &minus; 2 = &minus;1",2),"From (1), &Delta;U = &Delta;H &minus; &Delta;nRT:",eq("&Delta;U = &minus;17.89 &minus; (&minus;1)(1.987 &times; 10<sup>&minus;3</sup>)(298) = &minus;17.89 + 0.592",3)],
["<div class='box'><b>Ans.</b> &nbsp; &Delta;U = &minus;17.30 kcal (heat of formation at constant volume)</div>","<u>Check on the sign:</u> gas moles decrease (&Delta;n &lt; 0), so the surroundings do work on the system at constant pressure, and the heat released at constant pressure (&minus;17.89) is larger than at constant volume (&minus;17.30) &nbsp;&#10003;"],
["<u>(b) Kirchhoff&rsquo;s equation:</u> &Delta;H = H<sub>products</sub> &minus; H<sub>reactants</sub>. Differentiating with respect to T at constant pressure, and using (&part;H/&part;T)<sub>P</sub> = C<sub>p</sub>,",eq("&part;&Delta;H"+"/&part;T = C<sub>p</sub>(products) &minus; C<sub>p</sub>(reactants) = &Delta;C<sub>p</sub>",4),"<div class='box'>(&part;&Delta;H/&part;T)<sub>P</sub> = &Delta;C<sub>p</sub></div>"],
["Integrating between T<sub>1</sub> and T<sub>2</sub> (&Delta;C<sub>p</sub> taken as constant),",eq("&Delta;H<sub>2</sub> &minus; &Delta;H<sub>1</sub> = &Delta;C<sub>p</sub> (T<sub>2</sub> &minus; T<sub>1</sub>)",5),"<div class='box'>&Delta;H<sub>2</sub> = &Delta;H<sub>1</sub> + &Delta;C<sub>p</sub>(T<sub>2</sub> &minus; T<sub>1</sub>)</div>","At constant volume, in the same way, &Delta;U<sub>2</sub> &minus; &Delta;U<sub>1</sub> = &Delta;C<sub>v</sub>(T<sub>2</sub> &minus; T<sub>1</sub>). This is Kirchhoff&rsquo;s equation: the heat of reaction changes with temperature by the difference of the heat capacities of products and reactants."],
["<u>Summary:</u> &Delta;n = &minus;1, &Delta;nRT = &minus;0.592 kcal, so &Delta;U = &minus;17.89 + 0.592 = &minus;17.30 kcal. Kirchhoff: slope of &Delta;H against T is &Delta;C<sub>p</sub> &nbsp;&#10003;",TH+" &Delta;U = &minus;17.30 kcal."]];
const N=[
"Welcome. When a reaction happens, heat goes in or comes out. That heat is called the heat of reaction. But there is a catch. The heat you measure depends on how you do the experiment. In a rigid steel bomb, the volume is fixed. In an open flask, or a cylinder with a piston, the pressure is fixed, and the volume can change. Look at the cylinder. We will form methane from carbon and hydrogen.",
"Step one. Heat of reaction is the heat absorbed or given out when the moles in the balanced equation react completely. At constant pressure, it is the change in enthalpy, delta H, also called q p. At constant volume, it is the change in internal energy, delta U, also called q v. Now relate them. Enthalpy is U plus P V, so delta H equals delta U plus P delta V. For an ideal gas, P delta V equals delta n R T. So delta H equals delta U plus delta n R T.",
"Step two. What is delta n? Count only gases, products minus reactants. In our reaction, carbon is a solid, so it does not count. Two moles of hydrogen go in, and one mole of methane comes out. So delta n is one minus two, minus one. Look at the piston: fewer gas molecules, so the piston is pushed down by the atmosphere. The surroundings do work on the system. Remember: delta n is minus one, not minus two.",
"Step three. The numerical. We want delta U. From the relation, delta U equals delta H minus delta n R T. Delta H is minus seventeen point eight nine kilocalories. Delta n R T is minus one, times one point nine eight seven times ten to the minus three, times two hundred and ninety eight, which is minus zero point five nine two. Careful with the signs: minus, minus, makes plus. Delta U is minus seventeen point eight nine plus zero point five nine two, which is minus seventeen point three oh kilocalories.",
"Step four. How does the heat of reaction change with temperature? Delta H is the enthalpy of the products minus the enthalpy of the reactants. Differentiate with respect to temperature at constant pressure. The rate of change of enthalpy with temperature is the heat capacity C p. So the rate of change of delta H with temperature equals C p of products minus C p of reactants, which we call delta C p. This is Kirchhoff's equation.",
"Step five. Integrate between two temperatures, T one and T two, treating delta C p as constant. Delta H two minus delta H one equals delta C p times T two minus T one. On the graph, delta H against temperature is a straight line, and its slope is delta C p. If the products have larger heat capacity, the line rises. At constant volume, the same argument gives delta U with delta C v.",
"Step six. A summary. At constant pressure, methane's heat of formation is minus seventeen point eight nine. At constant volume it is minus seventeen point three oh, less negative, because the gas used up lets the surroundings help. Exam tip: say clearly that only gaseous species count in delta n, and write the sign of delta n before you substitute. For Kirchhoff, write the derivation in three lines: differentiate, name delta C p, integrate."];
const T=["Welcome: heat depends on the experiment","Part 1: q_p, q_v and their relation","Part 2: what is delta n?","Part 3: methane numerical","Part 4: Kirchhoff, differentiate","Part 5: integrate and graph","Part 6: summary"];
const HX=T0=>60+T0*430,HY=v=>420-v*220;''',
 draw=HELP + r'''if(st<=3||st==6){
 const pis=st==1?150:st==2?150+90*(.5+.5*Math.sin(t*.9)):st>=3?240:150;
 c.strokeStyle=ink;c.lineWidth=4;c.lineJoin='round';c.beginPath();c.moveTo(40,70);c.lineTo(40,340);c.lineTo(200,340);c.lineTo(200,70);c.stroke();
 c.fillStyle=mute;c.fillRect(42,pis,156,12);Ln(120,pis,120,pis-40,mute,4);Tx('piston',130,pis-18,mute,12,true);
 for(let i=0;i<4;i++){Ln(70+i*40,pis-70+0*i,70+i*40,pis-36,red,2);}Tx('constant pressure',46,pis-78+0,red,12,true);
 c.fillStyle='#555';c.fillRect(54,326,54,14);Tx('C(s)',60,322,ink,11,true);
 const gy=(pis+12+338)/2;
 if(st<=2||st==0){[[0,0],[1,1]].forEach((q,i)=>{const x=120+i*50+10*Math.sin(t+i*3),y=gy-6+8*Math.cos(t*1.2+i);Dt(x,y,'#9aa3ad',7);Dt(x+13,y,'#9aa3ad',7);Ln(x,y,x+13,y,ink,2)});Tx('2 H\u2082 (gas)',130,gy+34,mute,12,true)}
 if(st>=3||st==2&&((t*.9)%6.28)>3.14){}
 if(st>=3){const x=140+10*Math.sin(t),y=gy-2+6*Math.cos(t*1.2);Dt(x,y,ink,9);[[-10,-8],[10,-8],[-10,8],[10,8]].forEach(q=>Dt(x+q[0],y+q[1],'#9aa3ad',5));Tx('CH\u2084 (gas)',116,gy+30,mute,12,true)}
 if(st==2){const pr2=(pis-150)/90;Tx('2 mol gas  \u2192  1 mol gas',236,100,ink,15,true);Tx('\u0394n = 1 \u2212 2 = \u22121',236,130,red,18,true);Tx('only gases are counted',236,158,mute,13);Tx('piston moves down:',236,196,wire,13,true);Tx('surroundings do work on the system',236,216,wire,13,true)}
 if(st==1){Tx('q_p = \u0394H     (constant pressure)',236,100,ink,14,true);Tx('q_v = \u0394U     (constant volume)',236,126,ink,14,true);Tx('\u0394H = \u0394U + P\u0394V',236,170,red,17,true);Tx('P\u0394V = \u0394nRT',236,198,red,17,true);Tx('\u0394H = \u0394U + \u0394nRT',236,232,red,18,true)}
 if(st==3){Tx('\u0394U = \u0394H \u2212 \u0394nRT',236,100,ink,16,true);Tx('\u0394nRT = \u22121 \u00d7 0.001987 \u00d7 298',236,128,wire,13,true);Tx('= \u22120.592 kcal',236,150,wire,14,true);Tx('\u0394U = \u221217.89 + 0.592',236,186,ink,15,true);Tx('\u0394U = \u221217.30 kcal',236,218,red,20,true)}
 if(st==6||st==0){if(st==6){const bh=v=>Math.abs(v)*7;Tx('constant P: \u0394H = \u221217.89',236,100,wire,13,true);Bx(236,110,bh(17.89),22,wire,.5);Tx('constant V: \u0394U = \u221217.30',236,168,red,13,true);Bx(236,178,bh(17.30),22,red,.5);Tx('difference = 0.59 kcal = |\u0394n|RT',236,230,ink,13,true)}
  if(st==0){Tx('same reaction,',236,100,ink,15,true);Tx('two ways to measure the heat',236,124,ink,15,true);Tx('rigid bomb: volume fixed',236,168,wire,13,true);Tx('piston: pressure fixed',236,190,red,13,true)}}
}else{
 Ln(60,80,60,430,mute,1.5);Ln(60,430,490,430,mute,1.5);Tx('T',478,448,mute,13,true);Tx('\u0394H',24,76,mute,14,true);
 c.strokeStyle=wire;c.lineWidth=3.5;c.beginPath();c.moveTo(HX(0.05),HY(.15));c.lineTo(HX(.95),HY(.85));c.stroke();
 Tx('slope = \u0394C_p',HX(.5)-20,HY(.5)-24,red,16,true);
 if(st>=5){[[.2,'T\u2081'],[.75,'T\u2082']].forEach(q=>{const y=.15+(q[0]-.05)/.9*.7;Dt(HX(q[0]),HY(y),red,6);Ln(HX(q[0]),HY(y),HX(q[0]),430,red,1.2,true);Tx(q[1],HX(q[0])-6,448,red,13,true)});
  Tx('\u0394H\u2082 \u2212 \u0394H\u2081 = \u0394C_p (T\u2082 \u2212 T\u2081)',90,110,ink,16,true)}
 if(st==4)Tx('(\u2202\u0394H/\u2202T)_P = C_p(products) \u2212 C_p(reactants) = \u0394C_p',70,110,ink,14,true)}
''')

# ================================================================ assemble
def build(k):
    s = TPL
    s = s.replace('../../../subjects/math1/index.html', '../../../subjects/%s/index.html' % SUBJ).replace('&larr; Mathematics-I lessons', '&larr; %s lessons' % SUBJ_NAME)
    s = s.replace('{{TITLE}}', k['title']).replace('{{META}}', k['meta'].replace('"', "'"))
    s = s.replace('{{TAGMARKS}}', '%s &middot; %s' % (k['tag'], k['marks']))
    s = s.replace('{{TOPLINE}}', '%s &middot; %s &middot; %s' % (SUBJ_NAME, k['topic'].replace('&', '&amp;'), k['tag']))
    s = s.replace('{{H1}}', k['h1']).replace('{{REAL}}', k['real']).replace('{{HINT}}', k['hint']).replace('{{ARIA}}', k['aria'])
    s = s.replace('{{DATA}}', k['data']).replace('{{DRAW}}', 'function draw(){' + HEAD + k['draw'] + '}\n')
    cards = ''.join('<div class="card examq" style="margin:12px 0;line-height:2"><span class="tag">Question &middot; AMIE %s %s &middot; %d marks</span><div>%s</div></div>' % (SHORT[p], kk, CQ[p][kk][0], CQ[p][kk][1]) for f, _, _, qs in CL if f == k['folder'] for p, kk, m in qs)
    s = s.replace('</h1>', '</h1>\n<!--examq-->' + cards + '<!--/examq-->', 1)
    assert '{{' not in s, k['folder']
    d = os.path.join(ROOT, 'lessons', SUBJ, k['folder'])
    os.makedirs(d, exist_ok=True)
    open(os.path.join(d, 'lesson.html'), 'w').write(s)
    add_ui.patch(k['folder'], PTR_CHEM[k['folder']], SUBJ)

for k in L:
    build(k)
print(len(L), 'chemistry lessons built')
