#!/usr/bin/env python3
"""Draws Section B-B of the given two-storey plan (Engineering Drawing (Civil), paper plan1) as SVG.
Usage: python3 tools/draw_section_bb.py lessons/draw-civil/section-bb/section_BB.svg   (called by tools/build_drawing.py)"""
S=22; X0=150; Y0=626
def X(f): return X0+f*S
def Y(l): return Y0-l*S
def fi(v):
    v=round(v*12); f,i=divmod(v,12); return ("%d'-%d\"" % (f,i)) if f else ('%d"' % i)
W=10/12
LW=(0,W); W1=(13.3333,13.3333+W); W2=(W1[1]+7+11/12,W1[1]+7+11/12+W); RW=(W2[1]+13+4/12,W2[1]+13+4/12+W)
L=RW[1]; WALLS=[LW,W1,W2,RW]
o=[]
a=o.append
a('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1240 1010" width="1240" height="1010" font-family="Arial, Helvetica, sans-serif">')
a('''<defs>
<pattern id="brick" width="8" height="8" patternUnits="userSpaceOnUse" patternTransform="rotate(45)"><line x1="0" y1="0" x2="0" y2="8" stroke="#222" stroke-width="1"/></pattern>
<pattern id="rcc" width="9" height="9" patternUnits="userSpaceOnUse"><rect width="9" height="9" fill="#d9d9d9"/><circle cx="2" cy="2" r="0.9" fill="#222"/><circle cx="6.5" cy="6" r="0.9" fill="#222"/><path d="M4 8l1.5 0" stroke="#222" stroke-width=".8"/></pattern>
<pattern id="pcc" width="7" height="7" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="0.8" fill="#444"/><circle cx="5.5" cy="5" r="0.8" fill="#444"/></pattern>
<pattern id="sand" width="10" height="6" patternUnits="userSpaceOnUse"><path d="M0 3h4M6 5h3" stroke="#777" stroke-width=".8"/></pattern>
<pattern id="earth" width="9" height="9" patternUnits="userSpaceOnUse" patternTransform="rotate(-45)"><line x1="0" y1="0" x2="0" y2="9" stroke="#555" stroke-width=".9"/></pattern>
</defs>
<rect width="1240" height="1010" fill="#fff"/>
<style>text{fill:#111}.d{font-size:12px}.l{font-size:13px;font-weight:700}.r{font-size:15px;letter-spacing:1px}.n{font-size:11.5px}.m{font-size:12px}</style>''')
def rect(x1,y1,x2,y2,fill,stroke='#111',sw=1.2):
    a('<rect x="%.1f" y="%.1f" width="%.1f" height="%.1f" fill="%s" stroke="%s" stroke-width="%s"/>'%(X(x1),Y(y2),(x2-x1)*S,(y2-y1)*S,fill,stroke,sw))
def line(x1,y1,x2,y2,sw=1,col='#111',dash=''):
    a('<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" stroke="%s" stroke-width="%s" %s/>'%(x1,y1,x2,y2,col,sw,('stroke-dasharray="%s"'%dash) if dash else ''))
def text(x,y,t,cls='d',anchor='middle',extra=''):
    a('<text x="%.1f" y="%.1f" class="%s" text-anchor="%s" %s>%s</text>'%(x,y,cls,anchor,extra,t))
# earth + ground line
GL=-1.5; FB=-4.5
rect(-3.2,-5.3,L+3.2,GL,'url(#earth)','none',0)
rect(-3.2,GL,L+3.2,GL+0.0001,'none','#111',0)   # placeholder
# clear earth inside building footprint above footing zone later by drawing fill
rect(-1.2,-5.0,L+1.2,-3.5,'#fff','none',0)
# inner space between footings: white
rect(W,-3.5,L-W,0,'#fff','none',0)
for (x1,x2) in [(0,W),(W1[1],W2[0]),(W2[1],RW[0])]:
    pass
# sand fill between walls
inner=[(W,W1[0]),(W1[1],W2[0]),(W2[1],RW[0])]
for (x1,x2) in inner:
    rect(x1,-3.5,x2,-0.5,'url(#sand)','none',0)
    rect(x1,-0.5,x2,-1/6,'url(#pcc)','#111',1)
    rect(x1,-1/6,x2,0,'#bbb','#111',1)
# footings and foundation walls
for (w1,w2) in WALLS:
    c=(w1+w2)/2
    rect(c-1.5,FB,c+1.5,FB+0.25,'url(#pcc)','#111',1.2)      # PCC bed 3"
    rect(c-1.5,FB+0.25,c+1.5,FB+1.25,'url(#rcc)','#111',1.4)  # footing 12"
    rect(c-5/6,-3.5,c+5/6,-2.5,'url(#brick)','#111',1.2)     # step 20"
    rect(w1,-2.5,w2,-1.0,'url(#brick)','#111',1.2)
    rect(w1,-1.0,w2,0,'url(#rcc)','#111',1.4)                # plinth beam
# ground line over earth
line(X(-3.2),Y(GL),X(-1.083),Y(GL),2.2)
line(X(L+1.083+0.0),Y(GL),X(L+3.2),Y(GL),2.2)
line(X(-1.083),Y(GL),X(L+1.083),Y(GL),0.6,'#777','4 3')
# slab polygon with beams
def slab(top,bt,bb):
    p=[(0,top),(L,top),(L,bb)]
    for (w1,w2) in reversed(WALLS):
        if (w1,w2)!=RW: p.append((w2,bb) if False else (w2,bt))
        # right edge of this wall
        if (w1,w2)==RW: p+= [(w1,bb),(w1,bt)]
        else: p+= [(w2,bt),(w2,bb),(w1,bb),(w1,bt)]
    # fix duplicate; rebuild cleanly
    pts=[(0,top),(L,top),(L,bb),(RW[0],bb),(RW[0],bt),(W2[1],bt),(W2[1],bb),(W2[0],bb),(W2[0],bt),(W1[1],bt),(W1[1],bb),(W1[0],bb),(W1[0],bt),(LW[1],bt),(LW[1],bb),(0,bb)]
    a('<polygon points="%s" fill="url(#rcc)" stroke="#111" stroke-width="1.5"/>'%' '.join('%.1f,%.1f'%(X(x),Y(y)) for x,y in pts))
SL=5/12
for lvl in (10,20): pass
# brick walls
for (w1,w2) in WALLS:
    rect(w1,0,w2,8.5,'url(#brick)','#111',1.2)
    rect(w1,10,w2,18.5,'url(#brick)','#111',1.2)
slab(10,10-SL,8.5)
slab(20,20-SL,18.5)
# terrace finish + parapet
rect(5/12,20,L-5/12,20.25,'#bbb','#111',1)
rect(0,20,5/12,23,'url(#brick)','#111',1.2); rect(L-5/12,20,L,23,'url(#brick)','#111',1.2)
rect(-0.1,22.8,5/12+0.1,23.1,'url(#rcc)','#111',1.1); rect(L-5/12-0.1,22.8,L+0.1,23.1,'url(#rcc)','#111',1.1)
# room labels
rooms=[((W+W1[0])/2,'DRAWING CUM DINING','GUEST... '),]
def lab(xc,y,t): text(X(xc),Y(y),t,'r')
lab((W+W1[0])/2,4.6,'DRAWING CUM DINING'); lab((W1[1]+W2[0])/2,4.6,'PASSAGE / STAIR'); lab((W2[1]+RW[0])/2,4.6,'GUEST BED')
lab((W+W1[0])/2,14.6,'BED-2'); lab((W1[1]+W2[0])/2,14.6,'PASSAGE / STAIR'); lab((W2[1]+RW[0])/2,14.6,'MASTER BED')
for yy in (4.0,14.0):
    for (x1,x2) in inner:
        pass
text(X((W1[1]+W2[0])/2),Y(3.7),'stair flight runs normal to the section (not cut)','n','middle','font-style="italic"')
text(X((W1[1]+W2[0])/2),Y(13.7),'stair flight runs normal to the section (not cut)','n','middle','font-style="italic"')
# clear height dims inside rooms
def vdim(x,y1,y2,t,side=1):
    line(x,Y(y1),x,Y(y2),1)
    for yy in (y1,y2): line(x-4,Y(yy)+4,x+4,Y(yy)-4,1.6)
    a('<text x="%.1f" y="%.1f" class="d" text-anchor="middle" transform="rotate(-90 %.1f %.1f)">%s</text>'%(x-6,(Y(y1)+Y(y2))/2,x-6,(Y(y1)+Y(y2))/2,t))
cx=(X(W)+X(W1[0]))/2+150
vdim(X(W1[0])-18,0,10-SL,"9'-7\" clear")
vdim(X(RW[0])-18,10,20-SL,"9'-7\" clear")
# horizontal dimension chain (top)
def hchain(y,items,start=0):
    x=start; line(X(start),y,X(start+sum(items)),y,1)
    pts=[start]
    for it in items: x+=it; pts.append(x)
    for p in pts:
        line(X(p),y+12,X(p),y-12,0.7,'#555'); line(X(p)-4,y+4,X(p)+4,y-4,1.8)
    for i,it in enumerate(items):
        t=fi(it); cxm=X(pts[i]+it/2)
        if it<1.5: text(X(pts[i]+it/2)+ (0 if i%2==0 else 0),y-6,t,'d','middle','font-size="10.5px" transform="rotate(-90 %.1f %.1f)" dy="-8"'%(cxm,y-6)) if False else text(cxm,y-6,t,'d','middle','font-size="10px"')
        else: text(cxm,y-6,t,'d')
widths=[W,12.5,W,7+11/12,W,13+4/12,W]
hchain(95,widths); hchain(62,[L]); text(X(L/2),50,'',"d")
for p in (0,L): line(X(p),Y(23)-4,X(p),50,0.7,'#555')
# levels at right
levels=[(FB,'FOOTING BASE'),(GL,'G.L.'),(0,'G.F.L.'),(10,'F.F.L.'),(20,'ROOF SLAB TOP'),(23,'PARAPET TOP')]
lx=1040
for (lv,name) in levels:
    y=Y(lv); line(X(L+1.3) if lv<=-3 else X(L+0.2),y,lx,y,0.8,'#444','5 3')
    a('<polygon points="%.1f,%.1f %.1f,%.1f %.1f,%.1f" fill="#fff" stroke="#111" stroke-width="1.2"/>'%(lx-7,y-10,lx+7,y-10,lx,y))
    sign='+' if lv>0 else ('-' if lv<0 else '\u00b1')
    t="%s%s"%(sign,fi(abs(lv))) if lv else "\u00b10'-0\""
    text(lx+14,y-3,t,'d','start'); text(lx+14,y+11,name,'n','start')
# vertical dims between levels
vx=1000
line(vx,Y(0),vx,Y(23),1)
for lv in (0,10,20,23): line(vx-4,Y(lv)+4,vx+4,Y(lv)-4,1.8)
for (a1,a2,t) in [(0,10,"10'-0\""),(10,20,"10'-0\""),(20,23,"3'-0\"")]:
    a('<text x="%.1f" y="%.1f" class="d" text-anchor="middle" transform="rotate(-90 %.1f %.1f)">%s</text>'%(vx-6,(Y(a1)+Y(a2))/2,vx-6,(Y(a1)+Y(a2))/2,t))
# callouts
def call(x1,l1,tx,ty,t):
    line(X(x1),Y(l1),tx,ty,0.8,'#333'); text(tx+(4 if tx>X(x1) else -4),ty+4,t,'n','start' if tx>X(x1) else 'end')
a('<g class="m">')
text(X(-0.6),Y(15.5),'10" brick wall','n','end'); line(X(-0.55),Y(15.4),X(0.4),Y(15.0),0.8,'#333')
text(X(-0.6),Y(6.0),'10" brick wall','n','end'); line(X(-0.55),Y(5.9),X(0.4),Y(5.5),0.8,'#333')
text(X(-0.6),Y(19.1),'10"x18" RCC beam','n','end'); line(X(-0.55),Y(19.0),X(0.4),Y(18.9),0.8,'#333')
text(X(-0.6),Y(9.1),'5" slab + 10"x18" beam','n','end'); line(X(-0.55),Y(9.0),X(0.4),Y(8.9),0.8,'#333')
text(X(L+1.35),Y(-0.05),'','n')
text(X(-1.3),Y(-4.1),"Footing 3'-0\" x 12\"",'n','end'); line(X(-1.25),Y(-4.0),X(-0.4),Y(-3.9),0.8,'#333')
text(X(-1.3),Y(-5.0),'3" PCC bed','n','end'); line(X(-1.25),Y(-4.9),X(-0.4),Y(-4.4),0.8,'#333')
text(X(-0.6),Y(-0.6),'Plinth beam 10"x12"','n','end'); line(X(-0.55),Y(-0.65),X(0.4),Y(-0.5),0.8,'#333')
text(X(6.5),Y(-1.6),'Sand filling','n','middle'); text(X(6.5),Y(-0.62),'3" PCC + floor finish (below G.F.L.)','n','middle')
text(X(-0.6),Y(22.0),'5" parapet, 3\'-0" high','n','end'); line(X(-0.55),Y(21.9),X(0.1),Y(21.5),0.8,'#333')
a('</g>')
# cutting labels
line(X(-3.2),Y(-5.3),X(L+3.2),Y(-5.3),1.2)
text(X(L/2),Y(-5.9)+4,'SECTION B-B','l','middle','font-size="18px" font-weight="700"')
# title block
a('<rect x="40" y="800" width="1160" height="190" fill="none" stroke="#111" stroke-width="1.6"/><line x1="40" y1="840" x2="1200" y2="840" stroke="#111"/><line x1="700" y1="800" x2="700" y2="990" stroke="#111"/>')
text(60,826,'TWO-STOREY RESIDENTIAL BUILDING  -  SECTION B-B (from Fig-1: Ground Floor Plan and 1st Floor Plan)','l','start')
text(720,826,'Drawn to proportion, dimensions in feet and inches (not to scale)','d','start')
notes=['ASSUMPTIONS (not given on the plan; check against your question and class notes):',
 '1. Walls 10" brick, RCC slabs 5" thick, beams 10"x18" over the walls (size taken from the note on the plan).',
 '2. Floor to floor 10\'-0"; plinth 1\'-6" above G.L.; parapet 5" thick, 3\'-0" high; terrace finish 3".',
 '3. Strip footing 3\'-0" wide x 12" thick, 3\'-0" below G.L. (base at 4\'-6" below G.F.L.); plinth beam 10"x12".',
 '4. Section B-B cuts through no door or window. The stair flight in the passage runs normal to the cut and is not drawn.',
 '5. Rooms cut: Drawing cum Dining / Bed-2, Passage with stair, Guest Bed / Master Bed (widths 12\'-6", 7\'-11", 13\'-4").']
for i,t in enumerate(notes): text(60,866+i*20,t,'n' if i else 'm','start','font-weight="700"' if i==0 else '')
text(720,866,'MATERIALS',"m","start",'font-weight="700"')
for i,(pat,tt) in enumerate([('brick','Brick masonry'),('rcc','RCC'),('pcc','PCC'),('sand','Sand filling'),('earth','Earth')]):
    yy=880+i*20
    a('<rect x="720" y="%d" width="46" height="14" fill="url(#%s)" stroke="#111"/>'%(yy-2,pat)); text(778,yy+10,tt,'n','start')
a('</svg>')
import sys
open(sys.argv[1] if len(sys.argv)>1 else 'section_BB.svg','w').write('\n'.join(o))
