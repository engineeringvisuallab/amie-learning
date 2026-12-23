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

def rows(spec):
    out=[]
    for l in spec.strip().split('\n'):
        k,m,t,f=(l.split('|')+[''])[:4]
        fig=(f.split(':')[0],k[1:]) if f else None
        if fig:fig=(f,k[1:])
        out.append((f'Q{k}',int(m),t,fig))
    return out
paraboloid='What is relative equilibrium? Show that when a liquid in a container is rotated about the vertical axis with constant angular velocity'
papers={}
papers['apr2024']=rows("""
1(a)|4|Draw the rheological diagrams of different materials and explain their behavior. Give example of each type of materials.
1(b)|8|A shaft of diameter 72 mm rotates concentrically inside a fixed bearing of diameter 74 mm and length 0.8 m, respectively as shown in Fig. for Q. No. 1(b). Find the rmp of the shaft if the space between the bearing and shaft is filled with lubricating oil of viscosity 2.5 poise and a torque of 1.4 N-m is applied. Also find the loss of power to rotate the shaft due to friction.|a24_1b
1(c)|8|For a gage pressure at A of -0.15 kg/cm<sup>2</sup>, determine the specific gravity of liquid B as shown in Fig. for Q. No. 1(c).|a24_1c
2(a)|8|From the fundamental concept of fluid flow, derive the most generalized differential form of the continuity equation in Cartesian coordinate system. Reduce it for (i) steady flow, and (ii) incompressible 2D flow.
2(b)|12|Water in a large tank is under pressure of 35 kPa gage at the free surface as shown in Fig. for Q. No. 2(b). It is pumped through a pipe and issues out a nozzle to form a free jet. For the data given, find the power required by the pump if its efficiency is 70%.|f25_2a
3(a)|10|Calculate the force P necessary to hold the 4-m wide gate in the position as shown in Fig. for Q. No. 3(a) if H = 8 m.|a24_3a
3(b)|10|For the cylinder as shown in Fig. for Q. No. 3(b), determine the pressure at point A, center of bottom and point B for a rotational speed, &omega; = 12 rad/s. The radius of the cylinder is 60 cm.|a24_3b
4(a)|12|Derive an equation relating the rate of change of an extensive property of a system to the time variation of the property associated with a control volume. Write the physical significance of the terms.
4(b)|8|A Tee attached to a pipe end splits an incoming water stream into two free outgoing jets as shown in Fig. for Q. No. 4(b). For the given data, determine the x and y components of the force that the pipe exerts on the Tee of the Tee joints. Neglect viscous and gravity forces.|a24_4b
5(a)|10|Considering a steady laminar flow derive an expression for velocity in a circular pipe and hence show that f = 64/Re, where the symbols have their usual meaning.
5(b)|10|Petroleum oil is flowing through an inclined galvanized pipe at the rate of 0.25 m<sup>3</sup>/s. At point 1 shown in Fig. for Q. No. 5(b) the pressure is 2500 kPa gage and at point 2 the pressure is atmospheric. Neglecting minor losses, find the diameter of the pipe. Specific gravity of oil is 0.75 and its viscosity is 2.9 &times; 10<sup>-4</sup> Pa.s.|a24_5b
6(a)|4|What is dimensional analysis? Explain its benefits in engineering application.
6(b)|8|The velocity of flow V through a nozzle depends on head H, diameter of nozzle D, viscosity of fluid &mu;, density of fluid &rho; and acceleration due to gravity g. Using Buckingham &pi;-theorem find (i) the dimensionless groups that can be formed by the variables, and (ii) the relationship between V and the other variables.
6(c)|8|A 1:80 model of an aeroplane is tested in air at a velocity of 60 m/s. Find the velocity of the same model if it is tested in water. Also find the prototype drag in air corresponding to a drag of 10 N in water of the model. The kinematic viscosities of air and water are 14.4 &times; 10<sup>-6</sup> m<sup>2</sup>/s and 1.1 &times; 10<sup>-6</sup> m<sup>2</sup>/s, respectively.
7(a)|4|With proper schematic, differentiate between venturimeter and orificemeter.
7(b)|6|What is the critical flow in open channel? For steady and uniform flow in open channel derive an expression of velocity through the channel.
7(c)|10|Air at a pressure 3 &times; 10<sup>5</sup> N/m<sup>2</sup> absolute and temperature 550 K flows with a velocity of 210 m/s in a 310 mm diameter duct. Calculate the mass flow rate, stagnation temperature, Mach number and stagnation pressure assuming the flow as both compressible and incompressible, respectively. Take R = 0.287 kJ/(kgK), and k = 1.39.
""")
papers['oct2023']=rows("""
1(a)|8|A cylindrical shaft of 90 mm diameter rotates concentrically at 60 rpm inside a cylinder of 91.5 mm diameter as shown in Fig. for Q. No. 1(a). Both the shaft and the cylinder are 0.8 m long. If the torque required to rotate the shaft is 1.5 Nm, find the viscosity of the oil occupying the annular space.|o23_1a
1(b)|8|Find the difference in pressure between the chambers A and B as shown in Fig. for Q. No. 1(b).|o23_1b
1(c)|4|Define the followings: (i) specific weight, (ii) specific gravity, (iii) absolute pressure, and (iv) compressible flow.
2(a)|10|Applying Newton's second law of motion, derive Bernoulli's equation for flowing fluid. Why is it called energy equation as well as momentum equation?
2(b)|10|Compute the ideal flow rate through the piping system as shown in Fig. for Q. No. 2(b). Also calculate the static pressure difference between the two sections A and B.|f24_2b
3(a)|10|Obtain an equation of the hydrostatic force acting on an inclined submerged plane surface and hence show that the position of center of pressure is below the center of gravity.
3(b)|10|Find the resultant force and its location on a circular gate AB as shown in Fig. for Q. No. 3(b). Consider unit depth of the gate.|o23_3b
4(a)|10|If the timber weighs 670 N as shown in Fig. for Q. No. 4(a), calculate its angle of inclination. Above what depth will the timber stand vertically?|o23_4a
4(b)|10|Locate the vertical axis of rotation and the speed of rotation of the U tube shown in Fig. for Q. No. 4(b) so that the pressure of the U tube and at A are both zero. Also calculate the pressure at B.|o23_4b
5(a)|6|Why is control volume approach preferred to system approach? Relate system approach and control volume approach for a change of an extensive property and explain the terms.
5(b)|4|Mention the uses of pitot-static tube and explain the working principle of it.
5(c)|10|Water is issued through a circular orifice under a head of 12 m. The diameter of the orifice is 10 cm. Calculate the coefficient of discharge if the flow rate is 13.5 m<sup>3</sup> in 3 minutes. Derive the equation you need to use for this calculation.
6(a)|8|The discharge of a centrifugal pump depends on density of water &rho;, speed of impeller N, diameter of impeller D, pressure developed by the pump P, and the viscosity of water &mu;. Using Buckingham &pi;-theorem show (i) the dimensionless groups that can be formed by the variables, and (ii) the relationship between Q and other variables.
6(b)|12|Find the flow rate if water through a 110 mm diameter and 150 m long commercial steel pipe as shown in Fig. for Q. No. 6(b). In the pipeline there are two elbow (k = 0.9) and a globe valve (k = 10). The coefficient of viscosity of water is 1.02 &times; 10<sup>-3</sup> N-s/m<sup>2</sup>.|o23_6b
7(a)|10|What is meant by the most economical section of an open channel? Derive the conditions for the most economical section of a trapezoidal channel.
7(b)|10|Air at 690 kPa absolute and 38&deg;C in a large tank enters into a converging-diverging nozzle. The nozzle exit discharges the air into atmosphere. The nozzle exit diameter is 50 mm. Calculate the maximum mass flow rate and the throat diameter. Take R = 287 J/kg.K.
""")
papers['apr2023']=rows("""
1(a)|6|Oil of specific gravity 0.75 flows through the nozzle as shown in Fig. for Q. No. 1(a), and deflects the mercury in the U-tube gage. Determine the value of h if the pressure at A is 1.4 bar gage.|f25_2b
1(b)|8|For a gage pressure at A of -11 kPa, find the specific gravity of the manometric liquid B as shown in Fig. for Q. No. 1(b). The elevations are in meter.|a23_1b
1(c)|6|If atmospheric pressure at the ground is 101.3 kPa and temperature is 15&deg;C, calculate the pressure 7.6 km above the ground, assuming (i) isothermal variation of density with pressure, and (ii) adiabatic variation of density with pressure.
2(a)|8|Obtain an equation for the hydrostatic force acting on a plane submerged area and hence locate the position of centre of pressure.
2(b)|12|Calculate W &times; L and the exact position of the pointer as shown in Fig. for Q. No. 2(b) to hold the triangular gate in equilibrium.|a23_2b
3(a)|10|Define and explain Metacentre and Metacentric height. Analytically show how Metacentric height determines stable, unstable and neutral equilibrium of floating bodies.
3(b)|10|To what depth will a 2 m diameter and 5 m long wooden log and specific gravity 0.425 sink in fresh water?
4(a)|10|What is relative equilibrium? Show that when a liquid in a container is rotated about the vertical axis with constant angular velocity, the surface of equal pressure is a paraboloid of revolution.
4(b)|10|The velocity of a 55 mm diameter jet of water is 30 m/s. It strikes a flat plate inclined at an angle of 40&deg; with axis of the jet. If the plate moves away with a velocity of 18 m/s in the direction of jet, find the power developed and efficiency of the system.
5(a)|10|From the fundamental concept of fluid flow in pipe, derive the expressions for velocity and hence the location of mean velocity for the laminar flow through pipe. Mention the assumptions for this derivation.
5(b)|10|What is minor loss and why is it so called? Find the flow rate through the pipe as shown in Fig. for Q. No. 5(b). Take &nu; of water at 20&deg;C as 10<sup>-6</sup> m<sup>2</sup>/s. The loss coefficients are: screwed globe valve = 6, squared edge entrance = 0.7, and standard screwed elbow = 0.95. Sketch EGL and HGL for this piping system.|a23_5b
6(a)|4|Define and explain similarity laws as used in model study.
6(b)|6|Write the physical interpretation of Reynolds number, Froude number, Euler number, Weber number and derive their mathematical expressions.
6(c)|10|The power P to drive an axial flow pump depends on the following variables: density of the fluid &rho;, speed of rotor N, diameter of rotor D, head H, and volumetric flow rate Q. A model scaled to one third of the size of the prototype has the following characteristics: N<sub>m</sub> = 900 rpm, D<sub>m</sub> = 12 cm, H<sub>m</sub> = 3.5 m, Q<sub>m</sub> = 90 l/s, P<sub>m</sub> = 1.6 kW. If the full size pump is to run at 300 rpm, what is the power required to run this pump? What head and flow rate will the pump maintain? Determine the dimensionless groups to be used for the solution of the problem.
7(a)|10|What is shock wave and why does it occur? For a flow of air through a converging-diverging nozzle, find a relation of Mach number in downstream of a normal shock in terms of Mach number of upstream and gas index k.
7(b)|10|Water is flowing through a trapezoidal open channel having side slope of 1 horizontal to 2 vertical and bed slope is 1 in 1600. The area of flow is 45 m<sup>2</sup>. Find the dimensions of the channel and the discharge if it is the most economical. Take Chezy's constant C = 60.
""")
open('assets/questions_bfm.js','w',encoding='utf8').write('/* generated by tools/build_bfm_questions.py */\nwindow.AMIEQ=window.AMIEQ||{};window.AMIEQ.bfm='+json.dumps({'2026':build(o25),'2024':build(o24),**{k:build(v) for k,v in papers.items()}},ensure_ascii=False)+';\n')
