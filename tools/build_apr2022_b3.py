# Math-I Apr 2022, batch 3: Q7(b)(c). Run from repo root.
src=open('tools/build_apr2023_b2.py',encoding='utf-8').read()
exec(src[:src.index("lesson(folder=")].replace("['math1']['apr2023']","['math1']['apr2022']"))
def add(folder,q,topic,title,hint,real,steps,draw,**kw):
    lesson(folder=folder,q=q,topic=topic,title=title,also=[],hint=hint,real=real,
      steps=[(a,v,l,'g2(0,0)',a) for a,v,l in steps],draw="const k=performance.now()/1500;"+draw,**kw)

L2="win(-1,7,-2,6);frame();"
add('a22-parallel-plane-distance','Q7(b)','3D geometry','Parallel plane at distance 5 from the origin',
 'Two parallel planes lie on the two sides of the origin.','Parallel floors in a building are fixed by their distance.',
 [('Family','Write a parallel plane.',[("2x − 3y − 6z = k","Same normal as the given plane.")]),
  ('Distance','Use the distance from the origin.',[("${f('|k|','√(4 + 9 + 36)')} = 5 ⇒ |k| = 35","")]),
  ('Result','Two planes.',[("<div class='box'>2x − 3y − 6z = ±35 &nbsp; (Ans.)</div>","")])],
 L2+"ln2(-1,1,7,1,wire,4);ln2(-1,4,7,4,good,3);ln2(-1,-2,7,-2,good,3);ln2(3,1,3,4,mute,2,true);pt(3,1,ink,false,'O');")
add('a22-shortest-distance','Q7(c)','3D geometry','Shortest distance between two skew lines',
 'Schematic: the shortest segment is normal to both lines.','Pipe runs that cross need a known clearance.',
 [('Lines','Write point and direction.',[("x + 1 = 2y = −12z: point (−1, 0, 0), direction (12, 6, −1)",""),("x = y + 2 = 6z − 6: point (0, −2, 1), direction (6, 6, 1)","")]),
  ('Normal','Find the common perpendicular.',[("(12, 6, −1) × (6, 6, 1) = 6(2, −3, 6)",""),("Unit vector n = ${f('(2, −3, 6)','7')}","")]),
  ('Project','Project the joining vector.',[("Joining vector (1, −2, 1)",""),("<div class='box'>d = ${f('2 + 6 + 6','7')} = 2 units &nbsp; (Ans.)</div>","")])],
 L2+"ln2(0,0,6,1,wire,4);ln2(1,5,5,2.5,good,4);ln2(3,0.5,3,3.75,red,3,true);pt(3,0.5,red,false,'');pt(3,3.75,red,false,'d = 2');")
tail=src[src.index("def q(s): return"):]
tail=tail.replace("AMIE Apr 2023","AMIE Apr 2022").replace("April 2023","April 2022").replace("[['apr2023', d['q']","[['apr2022', d['q']")
exec(tail)
