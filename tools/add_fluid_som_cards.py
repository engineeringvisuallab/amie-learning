# Adds the printed question card to BFM (Oct 2025) and SOM (Oct 2024) lessons. Run from repo root.
import json,re
F=lambda n:'Fig. for Q. No. %s'%n
BFM={
'Q1(a)':(6,'Show that the pressure at a point in a static fluid has the same magnitude in all directions.'),
'Q1(b)':(6,'Define and explain the following:<br>(i) Ideal fluid, (ii) Steady flow, (iii) Uniform flow, (iv) Turbulent flow.'),
'Q1(c)':(8,'Neglecting the friction between the piston A and the gas tank shown in Fig. for Q. No. 1(c), find the gage pressure reading at B in meters of water. Assume gas density is constant as 0.56 kg/m³. Also find the absolute pressure of gas at B if the gas tank is under standard atmospheric pressure.'),
'Q2(a)':(12,'Water in a large tank is under a pressure of 35 kPa gage at the free surface as shown in Fig. for Q. No. 2(a). It is pumped through a pipe and issues out a nozzle to form a free jet. For the data given, what is the power required by the pump if its efficiency is 70%?'),
'Q2(b)':(8,'Oil of specific gravity 0.75 flows through the nozzle as shown in Fig. for Q. No. 2(b) and deflects the mercury in the U-tube gage. Determine the value of ‘h’ if the pressure at A is 1.38 bar gage.'),
'Q3(a)':(10,'What is relative equilibrium? Show that when a liquid in a container is rotated about the vertical axis with constant angular velocity, the surface of equal pressure is a paraboloid of revolution.'),
'Q3(b)':(10,'A closed cylindrical vessel 210 mm diameter and 1.1 m high is filled with water upto a height of 0.7 m from the bottom. If the vessel is rotated about its vertical axis, find the speed of rotation when the point at the center of the base is just exposed.'),
'Q4(a)':(8,'The gate shown in Fig. for Q. No. 4(a) is in equilibrium. Compute the weight ‘w’ for this equilibrium per meter width of the gate. Neglect the weight of the gate. Is the gate in stable equilibrium?'),
'Q4(b)':(12,'A jet of water of 25 mm diameter and making an angle of 45° with the horizontal strikes a curved vane moving with a velocity of 12 m/s. If the velocity of jet is 24 m/s, calculate (i) the inlet angle of the vane, (ii) the force acting on the vane, and (iii) the efficiency of the system. Take the vane angle at outlet as 15°. The loss of relative velocity through the vane is 5%.'),
'Q5(a)':(8,'Water is issued through a circular orifice under a head of 12 m. The diameter of the orifice is 10 cm. Calculate the coefficient of discharge if the flow rate is 13.5 m³ in 3 minutes. Derive the equation you need to use for this calculation.'),
'Q5(b)':(12,'Water is flowing from a large reservoir through a 145 mm diameter and 150 m long commercial steel pipe as shown in Fig. for Q. No. 5(b) and discharges into the atmosphere. Find the head loss and flow rate of water through the pipe. The kinematic viscosity of water is 1.14 × 10<sup>−6</sup> m²/s.'),
'Q6(a)':(3,'Draw a pitot-static tube and explain its working principle.'),
'Q6(b)':(7,'Write the names of six fluid discharge measuring devices. Deduce an expression for flow rate of water through a triangular notch.'),
'Q6(c)':(10,'What are the advantages of dimensional analysis? The power P to drive an axial flow pump depends on the following variables: Density of the fluid ρ, Angular speed of the rotor N, Diameter of rotor D, Head ΔH, and Volumetric flow Q. Find the dimensionless groups that can be formed from these variables related to pump characteristics.'),
'Q7(a)':(10,'What is meant by the most economical section of an open channel? Water is flowing through a trapezoidal open channel having a side slope of 1.0 horizontal to 2.0 vertical and bed slope of 1 in 1600. The area of flow is 45 m². Find the dimensions of the channel and the discharge if it is the most economical. Take Chezy’s constant, C = 60.'),
'Q7(b)':(10,'Find an expression for mass flow rate of compressible fluid through a converging nozzle from a large reservoir and hence show the condition for the maximum mass flow rate of air.')}
SOM=['Draw the axial force, shear force and bending moment diagrams for the beam loaded as shown Fig. 1.',
'Determine the equivalent state of stress on an element as shown in Fig. 2 at the same point which represents (a) the principal stress, and (b) the maximum in-plane shear stress and the associated average normal stress. Also, for each case, determine the corresponding orientation of the element with respect to the element shown and sketch the results on the element.',
'Determine the equation of elastic curve and then determine the slope and deflection of end A of the cantilever beam as shown in Fig. 3. E = 200 GPa, and I = 65.0 × 10<sup>6</sup> mm<sup>4</sup>.',
'A box beam is constructed from four pieces of wood, glued together as shown in Fig. 4. If the moment acting on the cross-section is 20 kN-m, determine the stress at points A and B and show the results acting on volume elements located at these points.',
'The beam shown in Fig. 5 is made from two boards. Determine the maximum shear stress in the glue necessary to hold the boards together along the seam where they are joined.',
'A column, made with A992 steel (f<sub>y</sub> = 345 MPa), has a length of 5 m and is fixed at both ends. If the cross-sectional area has the dimensions shown in Fig. 6, determine the allowable axial load the column can support if F.S. = 2 is to be used against buckling.',
'A boiler is constructed of 8-mm thick steel plates that are fastened together at their ends using a butt joint consisting of two 8-mm cover plates and rivets having a diameter of 10 mm and spaced 50 mm apart as shown in Fig. 7. If the steam pressure in the boiler is 1.35 MPa, determine (a) the circumferential stress in the boiler’s plate apart from the seam, (b) the circumferential stress in the outer cover plate along the rivet line a-a, (c) the shear stress in the rivets.',
'A steel helical spring with 22.3 mm diameter wire and 61.95 mm mean diameter coil was tested in the laboratory. The total shear stress was found to be 15.5 kg/mm², corresponding deflection is 27 mm. Given, the shear modulus of elasticity of metal 77 GPa. Determine, (a) the number of turns required for such a result, (b) spring constant, (c) maximum torque (in kg-mm) acting on any section of the spring.',
'Discuss briefly the various possible defects in welds.',
'A mild steel rod of 12 mm diameter was tested under axial tensile force. From the stress-strain curve, it was found that the modulus of resilience is 0.441 N-mm/mm³. Calculate the yield strength of the material used. If the gauge length is 8 cm, then calculate the elongation in the rod. What would be the diameter of the rod at yield strength if Poisson’s ratio of the material is 0.3.']
raw=open('assets/catalog.js',encoding='utf-8').read()
C=json.JSONDecoder().raw_decode(raw[raw.index('window.AMIE = ')+14:])[0]
done=[]
for sub,year,paper in [('bfm','2026','AMIE Oct 2025'),('som','2024','AMIE Oct 2024')]:
    for l in C[sub]['lessons']:
        for q in l['qs']:
            if q[0]!=year: continue
            k=q[1]
            if sub=='bfm': m,t=BFM[k]; lab='(%s)'%k[3]
            else: m,t='12½',SOM[int(k[1:])-1]; lab=k[1:]+'.'
            p='lessons/%s/%s/lesson.html'%(sub,l['folder']); s=open(p,encoding='utf-8',newline='').read()
            if '<!--examq-->' in s: continue
            card='\n<!--examq--><div class="card exq" style="margin:12px 0"><span class="tag">Question - %s Q. No. %s - %s marks</span><div class="exr"><div class="exb"><b class="exl">%s</b>%s</div><span class="exm">(%s)</span></div></div><!--/examq-->'%(paper,k[1:],m,lab,t,m)
            assert '</h1>' in s and 'lesson-ui' in s,p
            open(p,'w',encoding='utf-8',newline='').write(s.replace('</h1>','</h1>'+card,1)); done.append(p)
print(len(done)); open('/tmp/done.txt','w').write('\n'.join(done))
