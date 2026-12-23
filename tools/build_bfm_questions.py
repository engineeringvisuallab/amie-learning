#!/usr/bin/env python3
"""Printed Basic Fluid Mechanics questions (Oct 2025 = paper '2026', Oct 2024 = '2024'). Run from repo root."""
import json,sys
sys.path.insert(0,'tools')
from bfm_figs import F as FIGS
img=FIGS.__getitem__
def build(rows):
    out={}
    for key,m,text,fig in rows:
        n=key[1];p=key[3] if len(key)>2 else ''
        lab=f'{n}.' if not p else (f'{n}. (a)' if p=='a' else f'({p})')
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
papers['oct2022']=rows("""
1(a)|4|Explain the shear stress vs. deformation diagram for different types of fluids.
1(b)|8|A plunger is moving through a cylinder as shown in Fig. for Q. No. 1(b) at speed of 6 m/s. The film of oil separating the plunger from the cylinder has a viscosity of 0.01 N-s/m<sup>2</sup>. What is the force required to maintain the motion?|o22_1b
1(c)|8|As shown in Fig. for Q. No. 1(c), the air pressure is -23 cm of mercury. Determine the elevation of gage liquid in the right hand column at A.|o22_1c
2(a)|10|Applying Newton's 2nd law of motion derive Bernoulli's equation for flowing fluid. Is it an energy equation? Give the reason of your answer.
2(b)|10|Find the flow rate of water if the pump develops 6 kW on the flow as shown in Fig. for Q. No. 2(b). The deflection in the mercury manometer is 1.2 m.|o22_2b
3(a)|10|A rectangular gate is hinged at the point O as shown in Fig. for Q. No. 3(a). Neglecting the weight of the gate, find the depth of water "h" so that the gate begins to rotate in clockwise direction. Consider unit width of the gate.|o22_3a
3(b)|10|A cylindrical container is of 0.4 m diameter and 0.72 m height and its two third of height is filled with oil of specific gravity 0.85. The container is rotated about its vertical axis. Find the speed of rotation when<br>(i) Oil is just spilling over<br>(ii) The point of center of the base is just exposed. How much oil is spilled out?<br>(iii) Also find the pressure on the bottom of container at radius 0.1 m and 0.2 m from axis for a speed of case (ii).
4(a)|10|Define the terms "system" and "control volume". Correlating these two, show that the time rate of increase of N (total property) within a system is equal to the summation of the rate of increase of the property within the control volume and the net rate of efflux of N across the control volume boundary.
4(b)|10|Water is moving steadily through a double-exit elbow as shown in Fig. for Q. No. 4(b). Find the forces in x and y directions from water on the elbow. Assume xy plane is horizontal.|o22_4b
5(a)|4|Draw a pitot-static tube and explain its working principle.
5(b)|8|Write the names of six fluid discharge measuring devices. Also deduce an expression of actual flow rate of water through a triangular notch.
5(c)|8|A 1 : 45 scale model of a ship is towed through sea water at a speed of 1.5 m/s and a force of 25 N is required to tow the model. Find the speed and propulsive force on prototype, if prototype is subjected to wave resistance only.
6(a)|10|Water is flowing through a 150 mm diameter horizontal galvanized iron pipe. If the pressure loss is 50 kPa for 110 m length of pipe including 3 elbow (k = 0.8 each) and one gate valve (k = 2), find the flow rate of water. Take kinematic viscosity of water as 1.02 &times; 10<sup>-6</sup> m<sup>2</sup>/s.
6(b)|10|Air is flowing at the rate of 2.5 kg/s from a reservoir to a receiver through a converging-diverging nozzle where pressure of 34 kPa vacuum is maintained. If the pressure and temperature in the reservoir are 340 kPa absolute and 38 &deg;C, respectively, what nozzle exit diameter must be provided for full expansion? Also calculate the diameter, pressure, temperature and velocity at the throat. Atmospheric pressure is 101.33 kPa absolute. Take R = 287 J/kg K.
7(a)|10|The velocity of a 50 mm diameter jet of water is 30 m/s. It strikes a flat plate inclined at an angle of 40&deg; with the axis of jet. Determine the force exerted on the plate (i) when the plate is stationary, (ii) when the plate moves with a velocity of 20 m/s in the direction of jet, and (iii) determine the power developed and efficiency for case (ii).
7(b)|10|What is meant by the most economical section of an open channel? Calculate the maximum discharge of water through a circular open channel of diameter 2.2 m, when the bed slope of the channel is 1 in 1500. Take Chezy's constant C = 60.
""")
papers['apr2022']=rows("""
1(a)|6|A shaft of 70 mm diameter rotates concentrically inside a fixed cylinder of 72 mm diameter as shown in Fig. for Q. No. 1(a). The length of the cylinder is L = 0.8 m. Find the rpm of the shaft if the space between the cylinder and the shaft is filled with a lubricant of viscosity 2.5 poise and a torque of 1.3 Nm is applied. Find also the power required to rotate the shaft.|a22_1a
1(b)|6|If atmospheric pressure at the ground is 101.3 kPa and temperature is 15&deg;C, calculate the pressure 7.6 km above the ground, assuming (i) no density variation, (ii) isothermal variation of density with pressure, and (iii) adiabatic variation of density with pressure.
1(c)|8|Determine the gage pressure of air in the tank as shown in Fig. for Q. No. 1(c).|a22_1c
2(a)|10|The gate as shown in Fig. for Q. No. 2(a) is in equilibrium. Compute the weight 'W' if the width of the gate is 1.2 m. Neglect the weight of the gate. Is the gate is stable equilibrium? - Explain.|f25_4a
2(b)|10|An open cylindrical tank as shown in Fig. for Q. No. 2(b) is of 2 m height and 1 m diameter and contains 1.5 m of water. If the cylinder rotates about its axis (i) what constant angular velocity can be attained without spilling any water?, and (ii) what is the pressure at the bottom of the tank at C and D when &omega; = 6 rad/sec?|a22_2b
3(a)|10|Mention the different types of energy of a flowing fluid with expressions. Derive the continuity equation for unsteady flow of a control volume.
3(b)|10|The velocity of a 55 mm diameter jet of water is 30 m/s. It strikes a flat plate inclined at an angle of 40&deg; with the axis of jet. If the plate moves away with a velocity of 20 m/s in the direction of jet, find the power developed and efficiency of the system.
4(a)|10|Compute the ideal flow rate through the pipe system as shown in Fig. for Q. No. 4(a).|f24_2b
4(b)|10|Briefly discuss the stability of floating and submerged body. To what depth will a 2 m diameter log of 5 m long and specific gravity 0.425 sink in fresh water?
5(a)|10|From the fundamental concept of fluid flow, derive an expression of discharge for steady laminar flow through a circular pipe. Indicate the assumptions you made for this derivation.
5(b)|10|Petroleum oil is flowing through an inclined galvanized pipe at the rate of 0.25 m<sup>3</sup>/s as shown in Fig. for Q. No. 5(b). At point (1) the pressure is 2400 kPa and at point (2) the pressure is atmospheric. The pipe line contains 3 elbow (K = 0.9), one swing check valve (K = 4) and one globe valve (K = 10). Find the diameter of the pipe. The specific gravity of oil is 0.72 and its absolute viscosity is 2.9&times;10<sup>-4</sup> Ns/m<sup>2</sup>.|a24_5b
6(a)|6|Explain the physical significance of (i) Froude number, (ii) Euler number and (iii) Weber number.
6(b)|8|A 1:60 model of an aeroplane is tested in air at a velocity of 55 m/s. Find the velocity of the same model if it is tested in water. Find also the prototype drag in air corresponding to a drag of 10 N in water of the model. The kinematic viscosities of air and water are 14.4&times;10<sup>-6</sup> m<sup>2</sup>/s and 1.1&times;10<sup>-6</sup> m<sup>2</sup>/s, respectively.
6(c)|6|A trapezoidal channel is to be excavated with the minimum cost. The flow rate of water is 18 m<sup>3</sup>/s and the bed slope is 1:2400. Find the dimension of the channel. Take Manning's constant, N = 0.019.
7(a)|10|Discuss the merits and demerits of orificemeter and venturimeter. Deduce an equation of actual flow rate through an orificemeter.
7(b)|10|The flow rate of gasoline at 20&deg;C (&rho; = 780 kg/m<sup>3</sup>) through a 4 cm diameter pipe is to be measured with a 3 cm diameter orificemeter equipped with a mercury manometer across the orifice plate. If the differential height of the manometric fluid is 10 cm, determine the flow rate of oil through the pipe. Take, C<sub>d</sub> = 0.65.
""")
papers['nov2021']=rows("""
1(a)|10|What do you mean by hydrostatic pressure? Derive an expression to determine the pressure variation in static isothermal compressible fluid. Use this expression to estimate the pressure difference at the peak of Mount Everest to the sea-level. Consider the peak height of Mount Everest as 8.8 km from the sea-level and the temperature at the peak is as same as sea-level of 30&deg;C.
1(b)|10|The apparatus shown in Fig. for Q. 1(b) is filled with air and the unknown pressure p<sub>x</sub> is measured by h = 20 cm high mercury column. Calculate the pressure difference p<sub>x</sub> - p<sub>a</sub>.|n21_1b
2(a)|10|A gate, 1 m square lies in a plane making an angle of 30&deg; with the vertical. Its upper edge is horizontal and is 1.6 m below the liquid of SG = 1.5. Find the resultant pressure force on the gate and the location of center of pressure (CP).
2(b)|10|An automatic gate is based on a heavy semi-cylindrical valve, which controls the water height in the reservoir. It is designed to open at the condition shown in Fig. for Q. 2(b). Estimate the horizontal and vertical forces, per unit width, on the cylindrical valve.|n21_2b
3(a)|10|A wooden block of rectangular cross-section, of sides a and b, and of length L has a specific gravity of S. If the block is to float in water with its longest axis horizontal and the length a vertical, find the ratio b/a to have a stable equilibrium.
3(b)|10|A 20-cm-diameter, 60-cm-high vertical cylindrical container is partially filled with 50-cm-high liquid whose SG = 0.85. Now the cylinder is rotated at a constant speed. Determine the rotational speed at which the liquid will start spilling from the edges of the container.
4(a)|10|A 5-m wide, 2-m deep irrigation water channel is simulated by a 1/10-scale model. To maintain smooth flow, without strong surface waves, the Froude number (Fr) must be kept below 1. Estimate the average speed and the water flow rate in Full-scale and for the small-scale model for Fr = 0.8.
4(b)|10|Derive the Bernoulli Equation in relation to fluid dynamics. Explain the limitations of using this equation.
5(a)|10|A pump is being used in a horizontal pipe line consists of 90 mm diameter pipe at the suction side and 30 mm diameter pipe at the delivery side. The suction side static pressure is 120 kPa whereas it is 400 kPa at the delivery side. If the pump flow rate is 57 m<sup>3</sup>/h, what power in kW is delivered to the hydraulic system by the pump? Neglect any losses.
5(b)|10|The flow rate of methanol at 20&deg;C (&rho; = 790 kg/m<sup>3</sup>) through a 4 cm diameter pipe is to be measured with a 3 cm diameter orificemeter equipped with a mercury manometer across the orifice place. If the differential height of the manometer is read to be 11 cm, determine the flow rate of methanol through the pipe. Take C<sub>d</sub> = 0.61.
6|20|Draw the typical velocity profile for laminar flow through a circular pipe. Also include the velocity profile for the case of turbulent flows and compare them. Derive a functional relation of friction factor with Reynolds number for laminar flow through a circular pipe using elementary approach. An oil has viscosity of 0.01 Pa.s and SG of 1.6 flows through a horizontal pipe of 10 cm diameter with a pressure drop of 6 kPa per meter length of pipe. Find (a) rate of flow, (b) shear stress at the pipe wall, (c) drag for 100 m length of pipe and (d) power to maintain the flow.
7(a)|10|A jet of water 50-mm in diameter with a velocity of 18 m/s strikes a flat plate inclined at an angle of 25&deg; to the axis of the jet. Determine the normal force exerted on the plate (i) when the plate is stationary, (ii) when the plate is moving at 4.5 m/s in the direction of jet, and (iii) determine the work done and the efficiency for case (ii).
7(b)|10|A channel 5-m wide at the top and 2-m deep has sides sloping 2 vertically in 1 horizontally. The bottom of the channel drops 1 m per 1 km of length. Find the volume rate of flow when the depth of water is constant at 1 m. Take Chezy's constant as 53 in SI units. What would be the depth of water if the flow were to be doubled?
""")
papers['oct2019']=rows("""
1(a)|10|Define fluid viscosity. How does the viscosity vary with temperature? A circular disk of radius R is kept at a small height above a fixed bed by means of a layer of oil of viscosity &mu;. If the disk is rotated at an angular velocity &Omega;, obtain an expression for viscous torque on the disk. Assume a linear velocity distribution inside the layer of oil.
1(b)|10|A certain fluid of specific gravity 0.8 flows upward through a vertical pipe. A and B are two points on the pipe, B being 0.3 m higher than A. A U-tube mercury manometer is connected at points A and B. If the difference in pressure between A and B is 5 kPa, find the difference in the heights of the mercury columns in the manometer.
2(a)|10|Consider a plane surface immersed in a liquid at an angle &theta; with the free-surface. Show that the center of pressure (CP) is always below the center of gravity (CG) of that plane surface except at &theta; = 90&deg;.
2(b)|10|The dam is a quarter circle and 50 m wide into the plane as shown in Fig. for Q. 2(b). Determine the horizontal and vertical components of the hydrostatic force against the dam and the point CP where the resultant strikes the dam.|n19_2b
3(a)|10|How can you differentiate between free vortex and forced vortex flows? Derive an expression for the difference of pressure between two points in a free vortex flow.
3(b)|10|An open cylindrical vessel of 20 cm diameter and 50 cm high contains water to a height of 30 cm. (i) If the cylinder is rotated at 180 rpm about its axis, calculate the pressures on the bottom at the center and at the edge of the vessel. (ii) What speed of rotation would cause the water surface to just touch the top rim of the vessel?
""")
open('assets/questions_bfm.js','w',encoding='utf8').write('/* generated by tools/build_bfm_questions.py */\nwindow.AMIEQ=window.AMIEQ||{};window.AMIEQ.bfm='+json.dumps({'2026':build(o25),'2024':build(o24),**{k:build(v) for k,v in papers.items()}},ensure_ascii=False)+';\n')
