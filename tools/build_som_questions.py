#!/usr/bin/env python3
"""Writes assets/questions_som.js (printed SOM questions with drawn figures). Run from repo root."""
import json,math
K='#111';G='#d9d9d9'
def L(x1,y1,x2,y2,w=1.2,d=''):return f'<path d="M{x1} {y1}L{x2} {y2}" stroke="{K}" stroke-width="{w}" fill="none" stroke-dasharray="{d}"/>'
def H(x,y,a):
    p=[(x,y)]+[(x-9*math.cos(a+s),y-9*math.sin(a+s)) for s in(.4,-.4)]
    return '<polygon points="%s" fill="#111"/>'%' '.join(f'{u:.1f},{v:.1f}' for u,v in p)
def A(x1,y1,x2,y2,w=1.4):return L(x1,y1,x2,y2,w)+H(x2,y2,math.atan2(y2-y1,x2-x1))
def T(x,y,s,a='middle'):return f'<text x="{x}" y="{y}" text-anchor="{a}" font-family="Times New Roman,serif" font-size="15" fill="{K}">{s}</text>'
def P(pts,f=G):return f'<polygon points="{pts}" fill="{f}" stroke="{K}" stroke-width="1.2"/>'
def R(x,y,w,h,f=G):return P(f'{x},{y} {x+w},{y} {x+w},{y+h} {x},{y+h}',f)
def D(x1,x2,y,s):return A((x1+x2)/2,y,x1,y,1)+A((x1+x2)/2,y,x2,y,1)+L(x1,y-12,x1,y+8,1)+L(x2,y-12,x2,y+8,1)+R((x1+x2)/2-22,y-9,44,16,'#fff').replace('stroke="#111"','stroke="none"')+T((x1+x2)/2,y+5,s)
def V(x,y1,y2,s):return A(x,(y1+y2)/2,x,y1,1)+A(x,(y1+y2)/2,x,y2,1)+T(x-6,(y1+y2)/2+5,s,'end')
def pin(x,y):return P(f'{x},{y} {x-10},{y+18} {x+10},{y+18}','#fff')+L(x-18,y+18,x+18,y+18,2)+hat(x,y+18)
def rol(x,y):return f'<circle cx="{x}" cy="{y+8}" r="8" fill="#fff" stroke="#111"/>'+L(x-18,y+17,x+18,y+17,2)+hat(x,y+17)
def udl(x1,x2,y,h=34):
    n=int((x2-x1)//22);return L(x1,y-h,x2,y-h)+''.join(A(x1+i*(x2-x1)/n,y-h,x1+i*(x2-x1)/n,y) for i in range(n+1))
def S(w,h,b,cap):return f'<div class="qfig" style="text-align:center;margin:8px 0;line-height:1"><svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" style="max-width:100%;height:auto;background:#fff">{b}</svg><div style="font-size:14px">{cap}</div></div>'
def hat(x,y):return ''.join(L(x+i,y,x+i-6,y+7,1) for i in range(-12,20,6))
def beam(x1,x2,y):return R(x1,y,x2-x1,18,'#8fa3b8')+L(x1,y+4,x2,y+4,.8)+L(x1,y+14,x2,y+14,.8)

def stress(sx,sy,txy,lx,ly):
    """sx,sy: +1 tension, -1 compression. txy sign: +1 = up on right face."""
    b=R(135,80,100,100)
    for x0,x1 in((238,300),(132,70)): b+=A(x0,130,x1,130) if sx>0 else A(x1,130,x0,130)
    for y0,y1 in((77,20),(183,240)): b+=A(185,y0,185,y1) if sy>0 else A(185,y1,185,y0)
    if txy>0: b+=A(246,172,246,88)+A(124,88,124,172)+A(143,68,227,68)+A(227,192,143,192)
    else: b+=A(246,88,246,172)+A(124,172,124,88)+A(227,68,143,68)+A(143,192,227,192)
    return b+T(215,28,ly)+T(320,122,lx)
def cantilever():
    return beam(80,330,80)+L(330,50,330,130,3)+A(80,25,80,79)+T(80,18,'10 kN')+f'<path d="M72 62C40 70 40 108 72 118" fill="none" stroke="#111" stroke-width="1.5"/>'+H(72,118,.55)+T(50,140,'10 kN·m')+T(95,94,'A')+D(80,330,150,'3 m')
def box(M,three):
    b=P('120,95 230,25 370,75 260,145','#bbb')+P('260,145 370,75 370,235 260,305','#ccc')+R(120,95,140,0)
    b=P('120,95 230,25 370,75 260,135','#bbb')+P('260,135 370,75 370,220 260,280','#ccc')
    b+=P('120,95 260,135 260,280 120,240','#e8e8e8')+P('133,116 247,149 247,259 133,226','#fff')+L(133,99,133,236)+L(247,131,247,276)+L(133,116,247,149)+L(133,226,247,259)
    b+=L(100,160,290,216,1,'8 3')+L(190,65,190,295,1,'8 3')+f'<path d="M178 235C160 205 165 175 190 160" fill="none" stroke="#111" stroke-width="1.5"/>'+H(190,160,-.55)
    for x,y,n in [(150,110,'A'),(225,262,'B')]+([(250,143,'C')] if three else []):b+=f'<circle cx="{x}" cy="{y}" r="3.5"/>'+T(x+10,y-4,n)
    b+=V(70,104,222,'250 mm')+L(62,77,120,95,1)+L(62,195,133,218,1)+T(95,82,'25 mm')+T(95,262,'25 mm')
    b+=T(100,45,'20 mm')+L(115,50,127,97,1)+T(185,40,'160 mm')+L(185,45,190,118,1)+T(350,35,'20 mm')+L(325,35,253,133,1)
    return S(410,340,b+T(190,325,f'M = {M} kN·m'),'')
def tee():
    return R(150,0,100,20)+R(190,20,20,100)+D(150,250,-14,'150 mm')+V(130,20,120,'150 mm')+T(285,15,'30 mm')+A(170,120,190,120,1)+A(230,120,210,120,1)+T(268,125,'30 mm')+L(165,55,240,55,1,'6 3')+T(255,60,'N–A')
def rect(w,h):
    return R(100,30,220,90,'#bbb')+R(122,52,176,46,'#fff')+V(75,30,120,f'{h} mm')+D(100,320,145,f'{w} mm')+A(210,8,210,30)+A(210,74,210,52)+T(250,20,'10 mm')+A(276,75,298,75)+A(342,75,320,75)+T(375,80,'10 mm')
def boiler(d):
    b=f'<path d="M60 90Q40 40 95 25L350 175Q300 190 315 255L60 105Z" fill="#ccc" stroke="#111"/><path d="M350 175Q300 190 315 255" fill="none" stroke="#111" stroke-width="4"/>'
    b+=P('52,62 312,215 310,238 50,85','#eee')+L(30,60,345,246,1,'8 3')+''.join(f'<circle cx="{65+i*30}" cy="{81+i*17.7:.0f}" r="3.5"/>' for i in range(9))
    b+=T(20,58,'<tspan font-style="italic">a</tspan>')+T(358,258,'<tspan font-style="italic">a</tspan>')+T(300,170,'8 mm')+L(310,176,330,200,1)+A(385,235,350,178,1)+T(398,215,'0.75 m')
    b+=L(245,194,215,230,1)+L(275,212,245,248,1)+A(195,218,221,234,1)+A(281,270,251,252,1)+T(200,262,'50 mm')
    return S(430,285,b,'')
def F(n,s):return s.replace('<div style="font-size:14px"></div>',f'<div style="font-size:14px">Fig. {n}</div>')
def q(n,text,fig=''):
    return [12.5,f'<div class="exr"><div class="exb"><b class="exl">{n}.</b>{text}</div><span class="exm">(12&frac12;)</span></div>{fig}']

q2=lambda ref:f'Determine the equivalent state of stress on an element as shown in {ref} at the same point which represents (a) the principal stress, and (b) the maximum in-plane shear stress and the associated average normal stress. '
rivet=lambda d,f:f'A boiler is constructed of 8-mm thick steel plates that are fastened together at their ends using a butt joint consisting of two 8{"-" if d==10 else " "}mm cover plates and rivets having a diameter of {d} mm and spaced 50 mm apart as shown in {f}. If the steam pressure in the boiler is 1.35 MPa, determine'
parts="(a) the circumferential stress in the boiler's plate apart from the seam,<br>(b) the circumferential stress in the outer cover plate along the rivet line a-a,<br>(c) the shear stress in the rivets."
col=lambda m,e,f:f'A column, made with A992 steel (f<sub>y</sub> = 345 MPa){"," if m==5 else ""} has a length of {m} {"m" if m==5 else "meters"} and is fixed at {e}. If the cross-sectional area has the dimensions shown in {f}, determine the allowable axial load the column can support if F.S. = 2 is to be used against buckling.'
spring=lambda d,g:f'A steel helical spring with 22.3 mm diameter wire and 61.95 mm mean diameter coil was tested in the laboratory. The total shear stress was found to be 15.5 kg/mm<sup>2</sup>, corresponding deflection is {d} mm. {g} Determine,<br>(a) the number of turns required for such a result,<br>(b) spring constant,<br>(c) maximum torque (in kg-mm) acting on any section of the spring.'

o24={
1:q(1,'Draw the axial force, shear force and bending moment diagrams for the beam loaded as shown Fig. 1.',F(1,S(420,160,beam(50,370,80)+udl(50,263,80)+T(155,36,'20 kN/m')+A(370,25,370,80)+T(370,18,'20 kN')+pin(50,98)+rol(263,98)+T(32,95,'A')+T(285,112,'B')+T(388,95,'C')+D(50,263,142,'4 m')+D(263,370,142,'2 m'),''))),
2:q(2,q2('Fig. 2')+'Also, for each case, determine the corresponding orientation of the element with respect to the element shown and sketch the results on the element.',F(2,S(380,250,stress(1,-1,-1,'80 MPa','120 MPa')+T(280,200,'40 MPa'),''))),
3:q(3,'Determine the equation of elastic curve and then determine the slope and deflection of end A of the cantilever beam as shown in Fig. 3. E = 200 GPa, and I = 65.0 &times; 10<sup>6</sup> mm<sup>4</sup>.',F(3,S(370,165,cantilever(),''))),
4:q(4,'A box beam is constructed from four pieces of wood, glued together as shown in Fig. 4. If the moment acting on the cross-section is 20 kN-m, determine the stress at points A and B and show the results acting on volume elements located at these points.',F(4,box(20,False))),
5:q(5,'The beam shown in Fig. 5 is made from two boards. Determine the maximum shear stress in the glue necessary to hold the boards together along the seam where they are joined.',F(5,S(420,320,beam(60,360,55)+udl(210,360,55)+T(290,14,'6.5 kN/m')+rol(60,73)+pin(360,73)+D(60,210,112,'4 m')+D(210,360,112,'4 m')+'<g transform="translate(0 165)">'+tee()+L(175,55,175,120,1)+T(167,95,'ȳ')+'</g>',''))),
6:q(6,col(5,'both ends','Fig. 6'),F(6,S(420,160,rect(100,50),''))),
7:q(7,rivet(10,'Fig. 7')+' (a) the circumferential stress in the boiler\'s plate apart from the seam, (b) the circumferential stress in the outer cover plate along the rivet line a-a, (c) the shear stress in the rivets.',F(7,boiler(10))),
8:q(8,spring(27,'Given, the shear modulus of elasticity of metal 77 GPa.').replace('<br>',' ')),
9:q(9,'Discuss briefly the various possible defects in welds.'),
10:q(10,"A mild steel rod of 12 mm diameter was tested under axial tensile force. From the stress-strain curve, it was found that the modulus of resilience is 0.441 N-mm/mm<sup>3</sup>. Calculate the yield strength of the material used. If the gauge length is 8 cm, then calculate the elongation in the rod. What would be the diameter of the rod at yield strength if Poisson's ratio of the material is 0.3.")}

blk=P('100,735 295,640 485,740 295,848','#eee')+P('187,628 283,682 283,782 187,733','#bbb')+P('283,682 388,622 388,728 283,782','#ddd')+P('187,628 291,568 388,622 283,682','#ccc')
blk+=L(237,598,343,655,1)+L(337,595,232,655,1)+L(145,704,348,590,1)+L(232,595,440,708,1)+A(294,625,294,525)+T(294,520,'z')+T(135,705,'x')+T(440,710,'y')
blk+=A(237,570,237,633,2)+T(237,564,'300 kN')+A(353,545,353,621,2)+T(355,540,'600 kN')
for x,y,n in[(175,625,'A'),(284,670,'B'),(397,622,'C'),(280,565,'D')]:blk+=T(x,y,n)
for x,y,n in[(188,595,'100 mm'),(155,662,'150 mm'),(243,655,'50 mm'),(235,688,'150 mm'),(405,586,'100 mm'),(393,658,'100 mm'),(440,674,'150 mm'),(365,697,'150 mm')]:blk+=T(x,y,n)

tri=beam(60,360,80)+udl(60,210,80)+L(210,46,360,80)+''.join(A(x,46+(x-210)*34/150,x,80) for x in(235,260,285,310))+T(100,36,'10 kN/m')+pin(60,98)+rol(360,98)+T(40,94,'A')+T(380,94,'B')+'<circle cx="285" cy="89" r="3"/>'+T(285,112,'C')+D(60,210,142,'3 m')+D(210,285,142,'1.5 m')+D(285,360,142,'1.5 m')
o25={
1:q(1,'Draw the shear force diagram and bending moment diagram for the beam loaded as shown in Fig. for Q. No. 1.',S(440,165,beam(60,370,80)+udl(215,370,80)+A(215,22,215,80,2)+T(215,16,'15 kN')+T(350,36,'5 kN/m')+f'<path d="M38 100C28 60 55 45 75 58" fill="none" stroke="#111" stroke-width="1.5"/>'+H(75,58,.6)+T(55,35,'80 kN·m')+rol(60,98)+pin(370,98)+T(35,120,'A')+T(215,115,'B')+T(392,95,'C')+D(60,215,145,'5 m')+D(215,370,145,'5 m'),'Fig. for Q. No. 1')),
2:q(2,q2('Fig. for Q. No. 2')+'Also for each case, determine the corresponding orientation of the element with respect to the element shown, and sketch the results on the element.',S(380,250,stress(-1,1,1,'20 MPa','90 MPa')+T(280,62,'60 MPa'),'Fig. for Q. No. 2')),
3:q(3,'Determine the equation of elastic curve and then slope and deflection of end A on the beam as shown in Fig. for Q. No. 3. Given, E = 200 GPa and I = 65.0 &times; 10<sup>6</sup> mm<sup>4</sup>. Also, determine the deflection at mid span of the beam.',S(480,170,beam(60,360,60)+rol(60,78)+pin(360,78)+f'<path d="M50 80C28 55 40 35 68 35" fill="none" stroke="#111" stroke-width="1.5"/>'+H(68,35,0)+T(50,22,'M<tspan font-size="10" dy="3">0</tspan>')+T(32,82,'A')+T(380,75,'B')+D(60,130,120,'x')+D(60,360,150,'L')+T(392,120,'L = 10 meter','start')+T(392,140,'M₀ = 15 kN/m','start'),'Fig. for Q. No. 3')),
4:q(4,spring('09','Given that the shear modulus of elasticity of steel = 77 GPa.')),
5:q(5,"A mild steel rod of 12 mm diameter was tested under uniaxial tensile force. From the obtained stress-strain curve, it was found that the modulus of resilience is 0.441 N-mm/mm<sup>3</sup>. Calculate the yield strength of the material used. If the gauge length is 12 cm, then calculate the elongation of the rod. What would be the diameter of the rod at yield stress if Poisson's ratio of the material is 0.26."),
6:q(6,'Determine the normal stresses at points A, B, C and D for the loads shown in Fig. for Q. No. 6. Also, draw the line of zero stress if applicable.',S(400,340,f'<g transform="translate(-95 -510)">{blk}</g>','Fig. for Q. No. 6')),
7:q(7,col(6,'one end and pinned at the other end','Fig. for Q. No. 7'),S(420,160,rect(300,60),'Fig. for Q. No. 7')),
8:q(8,'A box beam is constructed from four pieces of wood, glued together as shown in Fig. for Q. No. 8. If the moment acting on the cross-section is 40 kN-m, determine the stresses at points A, B, and C and show the result acting on volume elements located at these points.',box(40,True).replace('<div style="font-size:14px"></div>','<div style="font-size:14px">Fig. for Q. No. 8</div>')),
9:q(9,'Determine the maximum shear stress in beam at section C, loaded as shown in Fig. for Q. No. 9. Show the results on a volume element at this point.',S(420,330,tri+'<g transform="translate(0 185)">'+tee()+'</g>','Fig. for Q. No. 9')),
10:q(10,rivet(12,'Fig. for Q. No. 10')+':<br>'+parts+'<br>The arrangement of the boiler is shown in Fig. for Q. No. 10.',boiler(12).replace('<div style="font-size:14px"></div>','<div style="font-size:14px">Fig. for Q. No. 10</div>'))}
data={'2024':{f'Q{k}':v for k,v in o24.items()},'2025':{f'Q{k}':v for k,v in o25.items()}}
open('assets/questions_som.js','w',encoding='utf8').write('/* generated by tools/build_som_questions.py */\nwindow.AMIEQ=window.AMIEQ||{};window.AMIEQ.som='+json.dumps(data,ensure_ascii=False)+';\n')

