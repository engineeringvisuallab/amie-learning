/* Motion-graphics background: drifting sine waves, graph-paper grid, floating maths symbols, a rotating wire cube and a tracer dot with its tangent. */
(function(){
 var cv=document.getElementById('bg');if(!cv)return;var c=cv.getContext('2d');var dpr=1,W=0,H=0;
 var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
 function size(){dpr=Math.min(window.devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+'px';cv.style.height=H+'px';c.setTransform(dpr,0,0,dpr,0,0)}
 size();addEventListener('resize',size);
 var G=['\u222b','\u03a3','\u03c0','\u221a','\u2202','\u2207','\u03b8','\u03bb','\u221e','\u0394','x\u00b2','dy/dx','sin x','e\u02e3'];
 var P=[];for(var i=0;i<20;i++)P.push({x:Math.random(),y:Math.random(),s:14+Math.random()*24,v:.00003+Math.random()*.00007,g:G[i%G.length],p:Math.random()*6});
 var V=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],E=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
 function frame(t){
  c.clearRect(0,0,W,H);
  // grid
  c.lineWidth=1;c.strokeStyle='rgba(120,160,210,.07)';var g=44,ox=(t*.01)%g;c.beginPath();
  for(var x=-ox;x<W;x+=g){c.moveTo(x,0);c.lineTo(x,H)}for(var y=0;y<H;y+=g){c.moveTo(0,y);c.lineTo(W,y)}c.stroke();
  // waves
  for(var k=0;k<5;k++){c.beginPath();c.lineWidth=k==1?2.4:1.4;c.strokeStyle=k%2?'rgba(111,207,159,'+(.14+k*.02)+')':'rgba(226,154,111,'+(.16+k*.02)+')';
   var A=30+k*14,f=.006+k*.0018,sp=.0006*(1+k*.4),base=H*(.2+k*.16);
   for(var x2=0;x2<=W;x2+=6){var y2=base+A*Math.sin(x2*f+t*sp+k*1.7)+A*.35*Math.sin(x2*f*2.3-t*sp*1.3);x2?c.lineTo(x2,y2):c.moveTo(x2,y2)}c.stroke()}
  // tracer dot + tangent on wave 1
  (function(){var k=1,A=30+k*14,f=.006+k*.0018,sp=.0006*(1+k*.4),base=H*(.2+k*.16),x=(t*.06)%(W+80)-40;
   function Y(x){return base+A*Math.sin(x*f+t*sp+k*1.7)+A*.35*Math.sin(x*f*2.3-t*sp*1.3)}
   var y=Y(x),m=(Y(x+1)-Y(x-1))/2;c.strokeStyle='rgba(255,210,170,.55)';c.lineWidth=1.6;c.beginPath();c.moveTo(x-40,y-40*m);c.lineTo(x+40,y+40*m);c.stroke();
   c.fillStyle='#ffd2b1';c.beginPath();c.arc(x,y,4.5,0,7);c.fill()})();
  // symbols
  c.textAlign='center';for(var i=0;i<P.length;i++){var p=P[i];var yy=((p.y-t*p.v)%1+1)%1;c.globalAlpha=.07+.1*Math.sin(yy*Math.PI);c.fillStyle='#bcd3f0';c.font=p.s+'px Georgia,serif';c.fillText(p.g,p.x*W+12*Math.sin(t*.0004+p.p),yy*H)}
  c.globalAlpha=1;c.textAlign='start';
  // wire cube
  var cx=W>760?W*.82:W*.8,cy=H*.3,s=Math.min(W,H)*.09,a=t*.0004,b=t*.0003,pts=V.map(function(v){var x=v[0],y=v[1],z=v[2],x1=x*Math.cos(a)-z*Math.sin(a),z1=x*Math.sin(a)+z*Math.cos(a),y1=y*Math.cos(b)-z1*Math.sin(b),z2=y*Math.sin(b)+z1*Math.cos(b),q=1/(1+z2*.18);return[cx+x1*s*q,cy+y1*s*q]});
  c.strokeStyle='rgba(190,215,245,.28)';c.lineWidth=1.4;c.beginPath();E.forEach(function(e){c.moveTo(pts[e[0]][0],pts[e[0]][1]);c.lineTo(pts[e[1]][0],pts[e[1]][1])});c.stroke();
 }
 if(reduce){frame(0);return}
 (function loop(t){frame(t);requestAnimationFrame(loop)})(0);
})();
