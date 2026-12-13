/* Shared lesson interface. Runs after the lesson's own script.
   1) Layout: controls + captions on top, figure (left) and answer board (right) always on screen.
   2) Answer board: new lines appear at the bottom; older lines scroll up and out of sight (the page never grows).
   3) Teacher's pointer: a cursor + label moves over the figure while the voice speaks (targets come from the lesson's PTR(step)). */
var qa=function(a,b){return a.map(function(v,i){return v+b[i]})},qs=function(a,k){return a.map(function(v){return v*k})};
var g2=function(x,y){return[GX(x),GY(y)]},g3=function(p){return pr(p)};
(function(){
 var split=document.querySelector('.split'),story=document.getElementById('story'),cv0=document.getElementById('cv'),main=document.querySelector('main');
 if(!split||!story||!cv0||!main)return;
 var back=main.querySelector('a[href*="subjects/"]'),tag=main.querySelector('.tag'),h1=main.querySelector('h1'),rl=main.querySelector('.rl');
 var fig=split.children[0];fig.classList.add('figure');
 var stage=document.createElement('div');stage.className='stage';main.insertBefore(stage,main.firstChild);
 var head=document.createElement('div');head.className='head';if(back)head.appendChild(back);if(tag)head.appendChild(tag);stage.appendChild(head);
 if(h1){h1.classList.add('mini');stage.appendChild(h1)}
 var home=document.createElement('a');home.href='../../../index.html';home.textContent='\u2302 AMIE Home';home.className='home';head.insertBefore(home,head.firstChild);
 var ft=document.createElement('footer');ft.className='lfoot';ft.innerHTML='<a href="../../../index.html">\u2302 Home</a><span>AMIE Visual Learning. Free and open source.</span>';document.body.appendChild(ft);
 var bar=document.createElement('div');bar.className='bar';
 var voice=story.querySelector('.voice'),nav=story.querySelector('.nav'),cap=document.getElementById('cap');
 bar.appendChild(voice);bar.appendChild(nav);
 var lab=document.createElement('label');lab.id='ptrLbl';lab.innerHTML='<input type="checkbox" id="ptrOn" checked> Teacher\u2019s pointer';bar.appendChild(lab);
 stage.appendChild(bar);stage.appendChild(cap);stage.appendChild(split);
 var sl=document.getElementById('sl');if(sl){var cs=sl.closest('.card');if(cs)fig.appendChild(cs)}
 if(rl){stage.parentNode.insertBefore(rl,stage.nextSibling);rl.style.marginTop='14px'}
 if(!story.textContent.trim())story.remove();
 // ---- answer board: lines rise and hide, figure and board stay put
 renderSol=function(upto,anim,D,my){var el=document.getElementById('sol');el.innerHTML='';
  SOL.forEach(function(ls,i){if(i>upto)return;ls.forEach(function(t,j){var d=document.createElement('div');d.className='ln'+(i==upto?' cur':'');d.innerHTML=t;el.appendChild(d);
   if(anim&&i==upto){d.classList.add('hide');setTimeout(function(){if(my===tok){d.classList.remove('hide');d.classList.add('in');el.scrollTop=el.scrollHeight}},500+j*D*0.5/ls.length)}})});
  el.scrollTop=el.scrollHeight};
 // ---- teacher's pointer
 var T0=0,DUR=4000,pp=null,lastT=performance.now();
 var _run=runStep;runStep=function(){T0=performance.now();DUR=Math.max(3500,N[st].split(' ').length*380/rate);_run()};
 var _draw=draw;draw=function(){_draw();try{ptr()}catch(e){window.__perr=e}};
 function ptr(){
  var on=document.getElementById('ptrOn');if(!on||!on.checked||typeof PTR!=='function')return;
  var k=PTR(st);if(!k||!k.length)return;var now=performance.now(),s=playing?Math.min(1,(now-T0)/DUR):1,cur=k[0];
  k.forEach(function(e){if(e[0]<=s)cur=e});
  if(playing&&cap&&cap.scrollHeight>cap.clientHeight)cap.scrollTop=(cap.scrollHeight-cap.clientHeight)*s;
  var tg=cur[1];if(!tg||!isFinite(tg[0])||!isFinite(tg[1]))return;
  if(!pp)pp=[tg[0],tg[1]];var dt=Math.min(80,now-lastT);lastT=now;var a=1-Math.exp(-dt/150);pp[0]+=(tg[0]-pp[0])*a;pp[1]+=(tg[1]-pp[1])*a;
  var x=pp[0],y=pp[1],pul=(now/450)%1,Wd=cv0.width,Hd=cv0.height;
  c.save();c.setLineDash([]);c.lineJoin='round';
  c.beginPath();c.moveTo(x,y);c.lineTo(x,y+22);c.lineTo(x+5.2,y+17.2);c.lineTo(x+8.8,y+25.5);c.lineTo(x+12.2,y+24);c.lineTo(x+8.7,y+15.9);c.lineTo(x+15.4,y+15.9);c.closePath();
  c.shadowColor='rgba(0,0,0,.35)';c.shadowBlur=5;c.shadowOffsetY=2;c.strokeStyle='#fff';c.lineWidth=3;c.stroke();c.shadowColor='transparent';
  var gr=c.createLinearGradient(x,y,x+15,y+25);gr.addColorStop(0,'#ffb27a');gr.addColorStop(1,'#d9622b');c.fillStyle=gr;c.fill();
  c.lineWidth=1;c.strokeStyle='rgba(60,25,5,.6)';c.stroke();
  if(cur[2]){c.font='bold 14px system-ui,sans-serif';var tw=c.measureText(cur[2]).width+20,bx=Math.max(6,Math.min(Wd-tw-6,x+26)),by=Math.max(6,Math.min(Hd-32,y-40)),r=9;
   c.beginPath();c.moveTo(bx+r,by);c.arcTo(bx+tw,by,bx+tw,by+28,r);c.arcTo(bx+tw,by+28,bx,by+28,r);c.arcTo(bx,by+28,bx,by,r);c.arcTo(bx,by,bx+tw,by,r);c.closePath();
   c.fillStyle='rgba(22,12,5,.9)';c.fill();c.strokeStyle='#ffb27a';c.lineWidth=1.5;c.stroke();c.fillStyle='#fff3e8';c.fillText(cur[2],bx+10,by+19)}
  c.restore()}
 var sp0=document.getElementById('spd');if(sp0){sp0.value='0.85';rate=0.85}
 show();
})();
