/* Motion-graphics background: drifting sine waves, graph-paper grid, floating maths symbols, a rotating wire cube and a tracer dot with its tangent. */
(function(){
 var cv=document.getElementById('bg');if(!cv)return;var c=cv.getContext('2d');var dpr=1,W=0,H=0;
 var reduce=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
 function size(){dpr=Math.min(window.devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*dpr;cv.height=H*dpr;cv.style.width=W+'px';cv.style.height=H+'px';c.setTransform(dpr,0,0,dpr,0,0)}
 size();addEventListener('resize',size);
 var G=['\u222b','\u03a3','\u03c0','\u221a','\u2202','\u2207','\u03b8','\u03bb','\u221e','\u0394','x\u00b2','dy/dx','sin x','e\u02e3'];
 var P=[];for(var i=0;i<20;i++)P.push({x:Math.random(),y:Math.random(),s:14+Math.random()*24,v:.00003+Math.random()*.00007,g:G[i%G.length],p:Math.random()*6});
 var V=[[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]],E=[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]];
function path(p){c.beginPath();p.forEach(function(q,i){i?c.lineTo(q[0],q[1]):c.moveTo(q[0],q[1])});c.stroke()}
function dot(x,y,r){c.beginPath();c.arc(x,y,r,0,7);c.fill()}
function gear(x,y,r,n,a){c.beginPath();for(var i=0;i<=n*4;i++){var t=a+i*Math.PI/(n*2),q=(i%4<2)?r:r*.82;c.lineTo(x+q*Math.cos(t),y+q*Math.sin(t))}c.stroke();c.beginPath();c.arc(x,y,r*.3,0,7);c.stroke()}
var item=[
 function(t){var i,x;path([[-90,30],[90,30]]);path([[-90,30],[-60,-15],[60,-15],[90,30]]);for(i=0;i<4;i++){x=-60+i*30;path([[x,-15],[x+15,30],[x+30,-15]])}c.fillRect(-90+(t*.03)%180-7,23,14,6)},
 function(t){path([[-90,-14],[90,-14]]);path([[-90,14],[90,14]]);for(var i=0;i<12;i++){var y=(i%3-1)*7;dot(-90+(t*(y?.025:.045)+i*31)%180,y,2.2)}},
 function(t){gear(-22,0,34,10,t*.0006);gear(34,22,24,7,-t*.00086+.2)},
 function(t){path([[-70,0],[-70,-35],[-20,-35],[-12,-45],[-2,-25],[8,-45],[18,-25],[24,-35],[70,-35],[70,35],[-70,35],[-70,8]]);path([[-82,0],[-58,0]]);path([[-76,8],[-64,8]]);var p=(t*.05)%420;dot(p<140?-70+p:p<210?70:p<350?70-(p-210):-70,p<140?-35:p<210?-35+(p-140):p<350?35:35-(p-350),3.5)},
 function(t){var k=14*(1+Math.sin(t*.0012))/2,p=[],i;for(i=0;i<=20;i++){var u=i/20;p.push([-80+160*u,k*4*u*(1-u)])}path(p);path([[0,k-36],[0,k-3]]);path([[-6,k-12],[0,k-3],[6,k-12]]);path([[-80,0],[-90,18],[-70,18],[-80,0]]);path([[80,0],[70,18],[90,18],[80,0]])},
 function(t){path([[-10,-40],[-10,-12],[-36,34],[36,34],[10,-12],[10,-40]]);for(var i=0;i<6;i++){var y=30-(t*.02+i*13)%45;dot(Math.sin(i*2.4)*9,y,2.5)}},
 function(t){c.font='15px Consolas,monospace';var s=['for (i=0; i<n; i++)','  load += w[i];','return load;'],n=(t*.012)%70;s.forEach(function(l,i){c.fillText(l.slice(0,Math.max(0,n-i*19)),-70,i*20-20)})},
 function(){c.font='italic 30px Georgia';c.fillText('\u222b f(x) dx',-55,8)}];
var at=[[.08,.2],[.9,.16],[.86,.52],[.09,.56],[.14,.87],[.92,.84],[.55,.93],[.5,.11]];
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
  c.lineWidth=1.6;c.strokeStyle=c.fillStyle='rgba(160,200,245,.24)';
  item.forEach(function(f,i){c.save();c.translate(at[i][0]*W,at[i][1]*H+6*Math.sin(t*.0006+i*2));f(t);c.restore()});
 }
 if(reduce){frame(0);return}
 (function loop(t){frame(t);requestAnimationFrame(loop)})(0);
})();
