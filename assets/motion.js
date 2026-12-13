/* Engineering background: truss bridge, pipe flow, gears, circuit, beam, flask, code and a little maths. */
(function(){var cv=document.getElementById('bg');if(!cv)return;var c=cv.getContext('2d'),W,H;
var still=matchMedia('(prefers-reduced-motion: reduce)').matches;
function size(){var d=Math.min(devicePixelRatio||1,2);W=innerWidth;H=innerHeight;cv.width=W*d;cv.height=H*d;cv.style.width=W+'px';cv.style.height=H+'px';c.setTransform(d,0,0,d,0,0)}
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
function frame(t){c.clearRect(0,0,W,H);c.lineWidth=1;c.strokeStyle='rgba(130,170,220,.07)';c.beginPath();for(var x=0;x<W;x+=40){c.moveTo(x,0);c.lineTo(x,H)}for(var y=0;y<H;y+=40){c.moveTo(0,y);c.lineTo(W,y)}c.stroke();
 c.lineWidth=1.6;c.strokeStyle=c.fillStyle='rgba(150,190,240,.22)';var s=Math.max(.6,Math.min(1.2,W/1600));
 item.forEach(function(f,i){c.save();c.translate(at[i][0]*W,at[i][1]*H+6*Math.sin(t*.0006+i*2));c.scale(s,s);f(t);c.restore()})}
size();addEventListener('resize',function(){size();frame(0)});
if(still){frame(4000);return}(function loop(t){frame(t);requestAnimationFrame(loop)})(0)})();
