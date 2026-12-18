# Shared helpers for the second batch of Basic Fluid Mechanics lessons (draw() helper block + lesson list).
HELP = r'''const t=performance.now()/1000,cd=css('--card'),wc='rgba(70,140,210,.5)',wl='rgb(70,140,210)';
const Tx=(s,x,y,col,sz,b)=>{c.fillStyle=col;c.font=(b?'bold ':'')+(sz||12)+'px system-ui,sans-serif';c.fillText(s,x,y)};
const Ln=(x0,y0,x1,y1,col,w,dash)=>{c.strokeStyle=col;c.lineWidth=w||1.5;c.setLineDash(dash?[5,4]:[]);c.beginPath();c.moveTo(x0,y0);c.lineTo(x1,y1);c.stroke();c.setLineDash([])};
const Dm=(x,y0,y1,col)=>{Ln(x,y0,x,y1,col,2);Ln(x-5,y0,x+5,y0,col,2);Ln(x-5,y1,x+5,y1,col,2)};
const Dh=(y,x0,x1,col)=>{Ln(x0,y,x1,y,col,2);Ln(x0,y-5,x0,y+5,col,2);Ln(x1,y-5,x1,y+5,col,2)};
const Dt=(x,y,col)=>{c.fillStyle=col;c.beginPath();c.arc(x,y,5,0,7);c.fill()};
const Ar=(x0,y0,x1,y1,col,w)=>{Ln(x0,y0,x1,y1,col,w||2.5);const a=Math.atan2(y1-y0,x1-x0),h=9;c.fillStyle=col;c.beginPath();c.moveTo(x1,y1);c.lineTo(x1-h*Math.cos(a-.4),y1-h*Math.sin(a-.4));c.lineTo(x1-h*Math.cos(a+.4),y1-h*Math.sin(a+.4));c.closePath();c.fill()};
const Poly=(pts,fill,stroke,w)=>{c.beginPath();pts.forEach((p,i)=>i?c.lineTo(p[0],p[1]):c.moveTo(p[0],p[1]));c.closePath();if(fill){c.fillStyle=fill;c.fill()}if(stroke){c.strokeStyle=stroke;c.lineWidth=w||2;c.stroke()}};
const Cap=s=>Tx(s,24,508,ink,13,true);
'''
L = []
P = {}
def lesson(**k):
    L.append(k)
