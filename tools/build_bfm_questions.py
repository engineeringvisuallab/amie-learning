#!/usr/bin/env python3
"""Printed Basic Fluid Mechanics questions (Oct 2025 = paper '2026', Oct 2024 = '2024'). Run from repo root."""
import json,sys
sys.path.insert(0,'tools')
from bfm_figs import F as FIGS
img=FIGS.__getitem__
def build(rows):
    out={}
    for key,m,text,fig in rows:
        n,p=key[1],key[3]
        lab=f'{n}. (a)' if p=='a' else f'({p})'
        f=''
        if fig:
            name,cap=fig;f=f'<div style="text-align:center;margin:8px 0;line-height:1.3">{img(name)}<div style="font-size:14px">Fig. for Q. No. {cap}</div></div>'
        out[key]=[m,f'<div class="exr"><div class="exb"><b class="exl">{lab}</b>{text}</div><span class="exm">({m})</span></div>{f}']
    return out
pascal_tail='has the same magnitude in all directions.'
para='What is relative equilibrium? Show that when a liquid in a container is rotated about the vertical axis with constant angular velocity, the surface of equal '
o25=[
('Q1(a)',6,'Show that the pressure at a point in a static fluid '+pascal_tail,None),
('Q1(b)',6,'Define and explain the following:<br>(i) Ideal fluid, (ii) Steady flow, (iii) Uniform flow, (iv) Turbulent flow.',None),
('Q1(c)',8,'Neglecting the friction between the piston A and the gas tank shown in Fig. for Q. No. 1(c), find the gage pressure reading at B in meters of water. Assume gas density is constant as 0.56 kg/m<sup>3</sup>. Also find the absolute pressure of gas at B if the gas tank is under standard atmospheric pressure.',('f25_1c','1(c)')),
('Q2(a)',12,'Water in a large tank is under a pressure of 35 kPa gage at the free surface as shown in Fig. for Q. No. 2(a). It is pumped through a pipe and issues out a nozzle to form a free jet. For the data given, what is the power required by the pump if its efficiency is 70%?',('f25_2a','2(a)')),
('Q2(b)',8,"Oil of specific gravity 0.75 flows through the nozzle as shown in Fig. for Q. No. 2(b) and deflects the mercury in the U-tube gage. Determine the value of 'h' if the pressure at A is 1.38 bar gage.",('f25_2b','2(b)')),
('Q3(a)',10,para+'pressure is a paraboloid of revolution.',None),
('Q3(b)',10,'A closed cylindrical vessel 210 mm diameter and 1.1 m high is filled with water upto a height of 0.7 m from the bottom. If the vessel is rotated about its vertical axis, find the speed of rotation when the point at the center of the base is just exposed.',None),
('Q4(a)',8,"The gate shown in Fig. for Q. No. 4(a) is in equilibrium. Compute the weight 'w' for this equilibrium per meter width of the gate. Neglect the weight of the gate. Is the gate in stable equilibrium?",('f25_4a','4(a)')),
('Q4(b)',12,'A jet of water of 25 mm diameter and making an angle of 45&deg; with the horizontal strikes a curved vane moving with a velocity of 12 m/s. If the velocity of jet is 24 m/s, calculate (i) the inlet angle of the vane, (ii) the force acting on the vane, and (iii) the efficiency of the system. Take the vane angle at outlet as 15&deg;. The loss of relative velocity through the vane is 5%.',None),
('Q5(a)',8,'Water is issued through a circular orifice under a head of 12 m. The diameter of the orifice is 10 cm. Calculate the coefficient of discharge if the flow rate is 13.5 m<sup>3</sup> in 3 minutes. Derive the equation you need to use for this calculation.',None),
('Q5(b)',12,'Water is flowing from a large reservoir through a 145 mm diameter and 150 m long commercial steel pipe as shown in Fig. for Q. No. 5(b) and discharges into the atmosphere. Find the head loss and flow rate of water through the pipe. The kinematic viscosity of water is 1.14 &times; 10<sup>-6</sup> m<sup>2</sup>/s.',('f25_5b','5(b)')),
('Q6(a)',3,'Draw a pitot-static tube and explain its working principle.',None),
('Q6(b)',7,'Write the names of six fluid discharge measuring devices. Deduce an expression for flow rate of water through a triangular notch.',None),
('Q6(c)',10,'What are the advantages of dimensional analysis? The power P to drive an axial flow pump depends on the following variables: Density of the fluid &rho;, Angular speed of the rotor <i>N</i>, Diameter of rotor <i>D</i>, Head &Delta;<i>H</i>, and Volumetric flow <i>Q</i>. Find the dimensionless groups that can be formed from these variables related to pump characteristics.',None),
('Q7(a)',10,"What is meant by the most economical section of an open channel? Water is flowing through a trapezoidal open channel having a side slope of 1.0 horizontal to 2.0 vertical and bed slope of 1 in 1600. The area of flow is 45 m<sup>2</sup>. Find the dimensions of the channel and the discharge if it is the most economical. Take Chezy's constant, C = 60.",None),
('Q7(b)',10,'Find an expression for mass flow rate of compressible fluid through a converging nozzle from a large reservoir and hence show the condition for the maximum mass flow rate of air.',None)]
o24=[
('Q1(a)',6,'Show that the pressure at a point in fluid '+pascal_tail,None),
('Q1(b)',6,'Define and explain the following:<br>(i) Ideal fluid, (ii) Steady flow, (iii) Uniform flow, (iv) Stream line, (v) Critical flow.',None),
('Q1(c)',8,'As shown in Fig. for Q. No. 1(c), the pipe and connection B are full of oil of sp. gr. 0.9 under pressure. If the U-tube contains mercury, find the elevation of point A in meters.',('f24_1c','1(c)')),
('Q2(a)',10,"With the basic concept of fluid flow, derive Euler equation and hence, find the Bernoulli's equation with the explanation of different terms of it.",None),
('Q2(b)',10,'Compute the ideal flow rate through the piping system as shown in Fig. for Q. 2(b). Also calculate the static pressure difference between the two sections A and B.',('f24_2b','2(b)')),
('Q3(a)',10,'Define and explain Metacenter and Metacentric height. Analytically show how the Metacentric height determines stable, unstable and neutral equilibrium of floating bodies.',None),
('Q3(b)',10,'Determine the horizontal and vertical components of force acting on the radial gate shown in Fig. for Q. No. 3(b) and their line of action. Also determine the moment about an axis normal to the paper through point O.',('f24_3b','3(b)')),
('Q4(a)',10,para+'pressures is a paraboloid of revolution.',None),
('Q4(b)',10,'A 90&deg; V-notch is used for measuring a discharge of 34 l/s. An error of 2 mm was made while measuring the head over the notch. Calculate the percentage error in discharge. Consider that C<sub>d</sub> = 0.6.',None),
('Q5(a)',10,'With the fundamental concept of fluid flow, derive an expression of velocity distribution for a steady laminar flow through circular pipe and show that the average velocity is half of the maximum local velocity.',None),
('Q5(b)',10,'Water is flowing from a large reservoir through a 150 mm diameter and 160 m long commercial steel pipe and discharges into the atmosphere as shown in Fig. for Q. No. 5(b). Find the head loss and flow rate of water through the pipe. The kinematic viscosity of water is 1.15&times;10<sup>-6</sup> m<sup>2</sup>/s.',('f24_5b','5(b)')),
('Q6(a)',4,'What is dimensional analysis? Discuss the benefits of dimensional analysis.',None),
('Q6(b)',6,'Write the physical significance of the following dimensionless numbers:<br>(i) Reynolds number, (ii) Froude number, (iii) Euler number, (iv) Mach number, (v) Weber number.',None),
('Q6(c)',10,'Water is flowing at the rate of 0.3 m<sup>3</sup>/s through a reducer bend as shown in Fig. for Q. No. 6(c). The inlet diameter is 280 mm and the outlet diameter is 140 mm. The center of the outlet section is 1.6 m below the center of the outlet section. If the inlet pressure is 160 kPa, find the force exerted by water on the bend.',('f24_6c','6(c)')),
('Q7(a)',10,'What is meant by the most economical section of open channel? Derive the condition for the most economical section of a circular open channel.',None),
('Q7(b)',10,'Air at 690 kPa absolute and 38&deg;C in a large tank enters a converging-diverging nozzle. The exit flow from the nozzle discharges into the atmosphere. The nozzle exit diameter is 50 mm. Calculate the maximum mass flow rate and throat diameter.',None)]
open('assets/questions_bfm.js','w',encoding='utf8').write('/* generated by tools/build_bfm_questions.py */\nwindow.AMIEQ=window.AMIEQ||{};window.AMIEQ.bfm='+json.dumps({'2026':build(o25),'2024':build(o24)},ensure_ascii=False)+';\n')
