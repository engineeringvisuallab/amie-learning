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
 var qcs=main.querySelectorAll('.card.exq');if(qcs.length){var qt=document.createElement('div');qt.className='qtop';var qin=document.createElement('div');qin.className='qin';Array.prototype.forEach.call(qcs,function(c){c.style.margin='';qin.appendChild(c)});qt.appendChild(qin);var qh=document.createElement('button');qh.type='button';qh.className='qhint';qh.textContent='Tap to read the full question';qt.appendChild(qh);var qtog=function(){qt.classList.toggle('open');qh.textContent=qt.classList.contains('open')?'Tap to close':'Tap to read the full question'};qh.addEventListener('click',qtog);qin.addEventListener('click',function(){if(window.innerWidth<860)qtog()});stage.appendChild(qt)}
 var home=document.createElement('a');home.href='../../../index.html';home.textContent='\u2302 AMIE Home';home.className='home';head.insertBefore(home,head.firstChild);
 var ft=document.createElement('footer');ft.className='lfoot';ft.innerHTML='<div class="tip">To score good marks in the exam, you must practise a lot, at least 5 times.</div><div class="note">Our website is made to help you in your studies. So please do not stop coaching, and do not reduce your regular study because of it. It is built to help increase your study even more.</div><a href="../../../index.html">\u2302 Home</a><span>AMIE Visual Learning. Free and open source. &middot; Developed by <a href="https://engineeringvisuallab.github.io/evlab/engineers/ayatullah-imani" target="_blank" rel="noopener">AYATULLAH</a></span>';document.body.appendChild(ft);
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

/* Breadcrumb dropdowns: subject > year (or All topics) > question, plus the year-wise PDF download. */
(function(){
 var tag=document.querySelector('.stage .head .tag');if(!tag)return;
 var m=location.pathname.match(/\/lessons\/([^\/]+)\/([^\/]+)\//);if(!m)return;
 var sub=m[1],folder=m[2],root=location.href.split('/lessons/')[0]+'/';
 function load(src,cb){var s=document.createElement('script');s.src=root+src;s.onload=function(){cb(0)};s.onerror=function(){cb(1)};document.head.appendChild(s)}
 load('assets/catalog.js',function(e){if(e||!window.AMIE)return;load('assets/questions.js',function(){window.AMIEQ=window.AMIEQ||{};load('assets/questions_chem.js',function(){load('assets/questions_math2.js',function(){load('assets/questions_physics.js',function(){load('assets/questions_engmat.js',function(){try{build()}catch(x){window.__crumbErr=x}})})})})})});
 function build(){
  var A=window.AMIE,M=A[sub],S=A.subjects[sub],Q=(window.AMIEQ||{})[sub]||{};if(!M)return;
  function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
  var me=M.lessons.filter(function(l){return l.folder===folder})[0],qp=new URLSearchParams(location.search);
  var paper=qp.get('paper')||(me&&me.qs[0][0]),qkey=qp.get('q')||'';
  if(!M.papers.some(function(p){return p.id===paper}))paper=M.papers[0].id;
  if(!qkey&&me){me.qs.forEach(function(x){if(!qkey&&x[0]===paper)qkey=x[1]})}
  function lessonFor(pid,k){var r=null;M.lessons.forEach(function(l){l.qs.forEach(function(x){if(!r&&x[0]===pid&&x[1]===k)r=l})});return r}
  function keys(pid){var P=M.papers.filter(function(p){return p.id===pid})[0],cfg=(P&&P.parts)||M.parts,out=[];
   if(cfg&&pid!=='book'){Object.keys(cfg).forEach(function(n){cfg[n].split('').forEach(function(s){out.push(s==='-'?'Q'+n:'Q'+n+'('+s+')')})})}else out=Object.keys(Q[pid]||{});
   M.lessons.forEach(function(l){l.qs.forEach(function(x){if(x[0]===pid&&out.indexOf(x[1])<0)out.push(x[1])})});
   return out.filter(function(k){return lessonFor(pid,k)||(Q[pid]&&Q[pid][k])})}
  function go(l,pid,k){location.href='../'+l.folder+'/lesson.html?paper='+encodeURIComponent(pid)+'&q='+encodeURIComponent(k)}
  var box=el('span','crumb'),sel1=el('select'),sel2=el('select'),pdf=el('a','pdfbtn','\u2B07 PDF');
  sel1.setAttribute('aria-label','Year or all topics');sel2.setAttribute('aria-label','Question');
  M.papers.forEach(function(p){var o=el('option',null,p.label);o.value=p.id;sel1.appendChild(o)});
  var ot=el('option',null,'All topics');ot.value='__topic';sel1.appendChild(ot);
  sel1.value=paper;
  function fill(){sel2.innerHTML='';var v=sel1.value;
   if(v==='__topic'){var ph=el('option',null,'Choose a lesson\u2026');ph.value='';sel2.appendChild(ph);
    M.topics.forEach(function(t){var ls=M.lessons.filter(function(l){return l.topic===t});if(!ls.length)return;var g=el('optgroup');g.label=t;ls.forEach(function(l){var o=el('option',null,l.title);o.value=l.folder+'|'+l.qs[0][0]+'|'+l.qs[0][1];if(l.folder===folder)o.selected=true;g.appendChild(o)});sel2.appendChild(g)});
    pdf.style.display='none';return}
   var cur=false,ph2=el('option',null,'Choose a question\u2026');ph2.value='';sel2.appendChild(ph2);
   keys(v).forEach(function(k){var l=lessonFor(v,k),o=el('option',null,k+' \u00b7 '+(l?l.title:'lesson coming soon'));o.value=l?l.folder+'|'+v+'|'+k:'';if(!l)o.disabled=true;if(l&&l.folder===folder&&k===qkey&&v===paper){o.selected=true;cur=true}sel2.appendChild(o)});
   var P=M.papers.filter(function(p){return p.id===v})[0];
   pdf.href=root+'pdf.html?sub='+sub+'&paper='+encodeURIComponent(v);pdf.target='_blank';pdf.rel='noopener';pdf.title='Make a PDF of '+P.label+' questions with solutions';pdf.style.display=''}
  sel1.onchange=fill;
  sel2.onchange=function(){if(!sel2.value)return;var a=sel2.value.split('|'),l=M.lessons.filter(function(x){return x.folder===a[0]})[0];if(l)go(l,a[1],a[2])};
  tag.textContent='';tag.classList.add('crumbhost');
  box.appendChild(el('span',null,S.name));box.appendChild(el('span',null,'\u203A'));box.appendChild(sel1);box.appendChild(el('span',null,'\u203A'));box.appendChild(sel2);box.appendChild(pdf);
  tag.appendChild(box);fill()}
})();
/* WhatsApp advice / feedback button on every lesson */
(function(){['wa.js','lessonx.js'].forEach(function(f){var s=document.createElement('script');s.src='../../../assets/'+f;document.head.appendChild(s)})})();
/* Male voice first, for English and Bangla (owner request 2026-12-20). Runs before lang-voice.js, so it also covers the Bangla chunks.
   The browser decides which voices exist, so this picks the best male voice by name; if the device has none, the first voice is used with a lower pitch.
   The student can pick any voice in the two drop-downs; the choice is remembered (amieVoice_en, amieVoice_bn). */
(function(){
 var ss=window.speechSynthesis;if(!ss||ss.__amiePref)return;ss.__amiePref=1;
 var orig=ss.speak.bind(ss);
 var FEM=/Female|Zira|Hazel|Susan|Heera|Aria|Jenny|Samantha|Karen|Moira|Tessa|Victoria|Allison|Ava\b|Emma|Sonia|Libby|Natasha|Clara|Michelle|Ana\b|Nabanita|Tanishaa|Piya|Siri|Joanna|Kendra|Kimberly|Salli|Amy|Olivia|Catherine|Fiona|Veena|Zoe|Nora|Ayesha/i;
 var MALE=/\bMale\b|David|\bMark\b|\bGuy\b|Daniel|\bAlex\b|\bFred\b|Aaron|Arthur|Oliver|George|James|Ryan|Christopher|\bEric\b|Roger|Steffan|Brian|Andrew|Davis|Thomas|Rishi|Ravi|Prabhat|Liam|Connor|Pradeep|Bashkar|Bhaskar|Matthew|Joey|Justin|Kevin|Russell|Geraint/i;
 function isMale(v){return MALE.test(v.name)&&!FEM.test(v.name)}
 function list(k){return ss.getVoices().filter(function(v){return k==='bn'?/^bn/i.test(v.lang):/^en/i.test(v.lang)})}
 function score(v,k){var s=isMale(v)?10:0;if(/Natural|Online/i.test(v.name))s+=3;
  if(k==='bn'){if(/bn[-_]BD/i.test(v.lang))s+=1}else{if(/en[-_]US/i.test(v.lang))s+=2;else if(/en[-_](GB|IN)/i.test(v.lang))s+=1}return s}
 function saved(k){try{return localStorage.getItem('amieVoice_'+k)||''}catch(e){return''}}
 function pick(k){var l=list(k),n=saved(k),i,best=null,bs=-1,s;if(!l.length)return{v:null,pitch:1};
  if(n)for(i=0;i<l.length;i++)if(l[i].name===n)return{v:l[i],pitch:1};
  for(i=0;i<l.length;i++){s=score(l[i],k);if(s>bs){bs=s;best=l[i]}}
  return{v:best,pitch:isMale(best)?1:0.8}}
 ss.speak=function(u){var k=/^bn/i.test(u.lang||'')?'bn':'en',p=pick(k);if(p.v)u.voice=p.v;u.pitch=p.pitch;return orig(u)};
 function build(){var host=document.querySelector('.voice');if(!host)return;
  [].forEach.call(host.querySelectorAll('.vsel'),function(x){x.remove()});
  [['en','English voice'],['bn','Bangla voice']].forEach(function(a){var k=a[0],l=list(k);
   if(!l.length||(k==='bn'&&!window.AMIEBN))return;
   var w=document.createElement('label'),s=document.createElement('select'),o,cur=saved(k);
   w.className='vsel';w.style.cssText='display:inline-flex;align-items:center;gap:4px;font:600 13px system-ui,sans-serif';
   w.appendChild(document.createTextNode(a[1]+':'));s.style.cssText='max-width:170px;font:13px system-ui,sans-serif';
   o=document.createElement('option');o.value='';o.textContent='Auto (male first)';s.appendChild(o);
   l.forEach(function(v){o=document.createElement('option');o.value=v.name;o.textContent=v.name.replace(/^Microsoft /,'')+(isMale(v)?' (male)':'');s.appendChild(o)});
   s.value=cur;if(s.value!==cur)s.value='';
   s.onchange=function(){try{localStorage.setItem('amieVoice_'+k,s.value)}catch(e){}};
   w.appendChild(s);host.appendChild(w)})}
 var t;function later(){clearTimeout(t);t=setTimeout(build,50)}
 addEventListener('load',later);ss.addEventListener&&ss.addEventListener('voiceschanged',later);
})();

/* Next lesson button */
(function(){if(!document.querySelector('.stage'))return;var s=document.createElement('script');s.src=location.href.split('/lessons/')[0]+'/assets/next-lesson.js';document.body.appendChild(s)})();

/* Fractions and design */
(function(){if(!document.querySelector('.stage'))return;var s=document.createElement('script');s.src=location.href.split('/lessons/')[0]+'/assets/pretty.js';document.body.appendChild(s)})();
