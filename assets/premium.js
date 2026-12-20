/* AMIE Visual Learning - premium behaviour: reading progress, glass header, mobile menu, search palette (Ctrl+K), stats, reveal, spotlight, WhatsApp. */
(function(){
 var A=window.AMIE||{subjects:{}},base=window.AMIEBASE||'',d=document,H=d.documentElement;
 function el(t,c,x){var e=d.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 /* favicon */
 if(!d.querySelector('link[rel~="icon"]')){var ic=d.createElement('link');ic.rel='icon';ic.type='image/svg+xml';ic.href=base+'assets/favicon.svg';d.head.appendChild(ic)}
 if(!d.querySelector('meta[name="theme-color"]')){var tc=d.createElement('meta');tc.name='theme-color';tc.content='#0a1424';d.head.appendChild(tc)}
 /* progress bar + header shadow */
 var pb=el('div','pbar');pb.setAttribute('aria-hidden','true');d.body.appendChild(pb);
 var head=d.querySelector('.site-head');
 function onScroll(){var h=H.scrollHeight-H.clientHeight;pb.style.width=(h>0?Math.min(100,H.scrollTop/h*100):0)+'%';if(head)head.classList.toggle('scrolled',H.scrollTop>6)}
 addEventListener('scroll',onScroll,{passive:true});onScroll();
 /* search palette */
 var items=[];Object.keys(A.subjects||{}).forEach(function(id){var S=A.subjects[id];if(S.status!=='live'||!S.href)return;items.push({t:S.name,s:'Subject book',u:S.href,k:(S.name+' subject book').toLowerCase()});var M=A[id];if(!M||!M.lessons)return;var ps={};(M.papers||[]).forEach(function(p){ps[p.id]=p.short});M.lessons.forEach(function(l){var q=l.qs&&l.qs[0]?(ps[l.qs[0][0]]||l.qs[0][0])+' '+l.qs[0][1]:'';items.push({t:l.title,s:S.name+(l.topic?' \u00b7 '+l.topic:'')+(q?' \u00b7 '+q:''),u:'lessons/'+id+'/'+l.folder+'/lesson.html',k:(l.title+' '+S.name+' '+(l.topic||'')+' '+q).toLowerCase()})})});
 var ov=el('div','cmdk'),box=el('div','box'),inp=el('input'),ul=el('ul'),hint=el('div','hint'),hd=el('div','hd','Saved lessons'),mode='all';hd.style.display='none';inp.type='search';inp.placeholder='Search a lesson, topic or subject';inp.setAttribute('aria-label','Search lessons');hint.innerHTML='<span>\u2191 \u2193 to move</span><span>Enter to open</span><span>Esc to close</span>';
 box.appendChild(hd);box.appendChild(inp);box.appendChild(ul);box.appendChild(hint);ov.appendChild(box);d.body.appendChild(ov);
 var sel=0,shown=[];
 function draw(){var q=inp.value.trim().toLowerCase().split(/\s+/).filter(Boolean);shown=pool().filter(function(i){return q.every(function(w){return i.k.indexOf(w)>-1})}).slice(0,30);ul.innerHTML='';if(!shown.length){ul.appendChild(el('div','none',mode==='saved'&&!pool().length?'Nothing saved yet. Open a lesson and press the star to save it in this browser.':'No match. Try a shorter word.'));return}sel=Math.min(sel,shown.length-1);shown.forEach(function(i,n){var li=el('li',n===sel?'on':''),a=el('a');a.href=base+i.u;a.appendChild(el('b',null,i.t));a.appendChild(el('small',null,i.s));li.appendChild(a);li.onmousemove=function(){sel=n;mark()};ul.appendChild(li)})}
 function mark(){[].forEach.call(ul.children,function(li,n){li.classList.toggle('on',n===sel)});var on=ul.children[sel];if(on&&on.scrollIntoView)on.scrollIntoView({block:'nearest'})}
 function pool(){return mode==='saved'?savedItems():items}
 function open(m){mode=m==='saved'?'saved':'all';hd.style.display=mode==='saved'?'block':'none';inp.placeholder=mode==='saved'?'Search your saved lessons':'Search a lesson, topic or subject';ov.classList.add('open');inp.value='';sel=0;draw();setTimeout(function(){inp.focus()},30)}
 function close(){ov.classList.remove('open')}
 inp.oninput=function(){sel=0;draw()};
 inp.onkeydown=function(e){if(e.key==='ArrowDown'){sel=Math.min(sel+1,shown.length-1);mark();e.preventDefault()}else if(e.key==='ArrowUp'){sel=Math.max(sel-1,0);mark();e.preventDefault()}else if(e.key==='Enter'&&shown[sel]){location.href=base+shown[sel].u}};
 ov.onclick=function(e){if(e.target===ov)close()};
 addEventListener('keydown',function(e){var tg=(e.target.tagName||'').toLowerCase();if(e.key==='Escape')close();else if((e.key==='k'&&(e.ctrlKey||e.metaKey))||(e.key==='/'&&tg!=='input'&&tg!=='textarea'&&tg!=='select')){e.preventDefault();open()}});
 /* header buttons */
 if(head){var inn=head.querySelector('.in');if(inn){var sb=el('button','sbtn');sb.type='button';sb.setAttribute('aria-label','Search lessons');sb.innerHTML='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/></svg><span>Search</span><kbd>Ctrl K</kbd>';sb.onclick=open;inn.appendChild(sb);
  var mb=el('button','menubtn');mb.type='button';mb.setAttribute('aria-label','Browse subjects');mb.setAttribute('aria-expanded','false');mb.innerHTML='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M4 7h16M4 12h16M4 17h16"/></svg>';mb.onclick=function(){var o=head.classList.toggle('open');mb.setAttribute('aria-expanded',o)};inn.appendChild(mb)}}
 /* home: stats, reveal, spotlight */
 if(d.body.classList.contains('home')){
  var live=Object.keys(A.subjects).filter(function(i){return A.subjects[i].status==='live'}),les=0,pap=0;live.forEach(function(i){var M=A[i];if(M){les+=(M.lessons||[]).length;pap+=(M.papers||[]).filter(function(p){return p.id!=='book'}).length}});
  var data=[[(A.departments||[]).length,'Departments'],[live.length,'Subjects live'],[les,'Lessons with voice teacher'],[pap,'Exam papers covered']];
  var tabs=d.getElementById('depts');if(tabs){var st=el('section','kpis');st.setAttribute('aria-label','Site at a glance');data.forEach(function(x,i){var c=el('div','kpi rv'),b=el('b',null,'0');c.style.setProperty('--d',(i*.08)+'s');c.appendChild(b);c.appendChild(el('span',null,x[1]));c.dataset.n=x[0];st.appendChild(c)});tabs.parentNode.insertBefore(st,tabs)}
  [].forEach.call(d.querySelectorAll('.how div'),function(x,i){x.classList.add('rv');x.style.setProperty('--d',(i*.1)+'s')});
  H.classList.add('rv-on');
  var reduce=matchMedia('(prefers-reduced-motion:reduce)').matches;
  function count(c){var n=+c.dataset.n,b=c.querySelector('b');if(reduce||!n){b.textContent=n;return}var t0=performance.now();(function f(t){var p=Math.min(1,(t-t0)/1100);b.textContent=Math.round(n*(1-Math.pow(1-p,3)));if(p<1)requestAnimationFrame(f)})(t0)}
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('seen');if(e.target.classList.contains('kpi'))count(e.target);io.unobserve(e.target)}})},{threshold:.15}):null;
  [].forEach.call(d.querySelectorAll('.rv'),function(x){if(io)io.observe(x);else{x.classList.add('seen');if(x.classList.contains('kpi'))count(x)}});
  d.addEventListener('pointermove',function(e){var t=e.target.closest&&e.target.closest('.kpi,.how div');if(!t)return;var r=t.getBoundingClientRect();t.style.setProperty('--mx',(e.clientX-r.left)+'px');t.style.setProperty('--my',(e.clientY-r.top)+'px')},{passive:true})}

 /* storage: bookmarks and "continue" live only in this browser */
 function lsGet(k,df){try{var v=JSON.parse(localStorage.getItem(k));return v==null?df:v}catch(e){return df}}
 function lsSet(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
 function savedList(){var l=lsGet('amieSaved',[]);return Array.isArray(l)?l:[]}
 function savedItems(){return savedList().map(function(x){return {t:x.t,s:x.s,u:x.u,k:((x.t||'')+' '+(x.s||'')).toLowerCase()}})}
 var depth=(base.match(/\.\.\//g)||[]).length;
 function relPath(){var p=location.pathname.split('/'),r=p.slice(p.length-1-depth).join('/');if(r==='index.html'&&depth===0)r='';return r+location.search+location.hash}
 /* more header buttons: language, saved, share */
 if(head){var inn2=head.querySelector('.in'),sb0=head.querySelector('.sbtn');
  if(inn2&&sb0){
   var lb=el('button','sbtn lbtn');lb.type='button';lb.setAttribute('aria-label','Language');
   function syncLang(){lb.textContent=window.AMIEI18N&&AMIEI18N.get()==='bn'?'EN':'\u09ac\u09be\u0982\u09b2\u09be'}
   lb.onclick=function(){if(window.AMIEI18N){AMIEI18N.set(AMIEI18N.get()==='bn'?'en':'bn');syncLang()}};syncLang();document.addEventListener('amielang',syncLang);
   var sv=el('button','sbtn svbtn');sv.type='button';sv.setAttribute('aria-label','Saved lessons');function svCount(){var n=savedList().length;sv.innerHTML='<span aria-hidden="true">\u2605</span>'+(n?'<b>'+n+'</b>':'')}svCount();sv.onclick=function(){open('saved')};
   var sh=el('button','sbtn shbtn');sh.type='button';sh.setAttribute('data-share','1');sh.setAttribute('aria-label','Share');sh.innerHTML='<svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><circle cx="18" cy="5" r="3"/><circle cx="6" cy="12" r="3"/><circle cx="18" cy="19" r="3"/><path d="M8.6 13.5l6.8 4M15.4 6.5l-6.8 4"/></svg>';
   sh.onclick=function(){if(window.AMIEShare)AMIEShare.open(sh,{title:(d.title||'').replace(/\s*\|\s*AMIE Visual Learning.*/,''),rel:relPath()})};
   inn2.insertBefore(lb,sb0);inn2.insertBefore(sv,sb0);inn2.insertBefore(sh,sb0);
   addEventListener('storage',svCount);document.addEventListener('amiesaved',svCount)}}
 /* remember where the student stopped (subject pages) */
 var sid=d.body.getAttribute('data-subject');
 if(sid&&/\/subjects\//.test(location.pathname)&&A.subjects[sid]){var recT=0;function rec(){var S=A.subjects[sid],h2=d.querySelector('.rp h2');lsSet('amieLast',{u:S.href+location.hash,t:S.name,s:h2?h2.textContent.trim():'',ts:Date.now()})}setTimeout(rec,1200);addEventListener('hashchange',function(){clearTimeout(recT);recT=setTimeout(rec,400)})}
 /* home: continue card, saved strip, feedback form */
 if(d.body.classList.contains('home')){
  var kp=d.querySelector('.kpis'),last=lsGet('amieLast',null),sl=savedList();
  if(kp){
   if(last&&last.u){var rc=el('a','resume');rc.href=base+last.u;rc.innerHTML='<span class="rl"></span><b></b><small></small><em>Open \u203a</em>';rc.querySelector('.rl').textContent='Continue where you left off';rc.querySelector('b').textContent=last.t;rc.querySelector('small').textContent=last.s||'';kp.parentNode.insertBefore(rc,kp)}
   if(sl.length){var sr=el('section','savedrow');sr.appendChild(el('h3',null,'Your saved lessons'));var cw=el('div','chips');sl.slice(0,8).forEach(function(x){var a=el('a','chip');a.href=base+x.u;a.appendChild(el('b',null,x.t));a.appendChild(el('small',null,x.s||''));cw.appendChild(a)});sr.appendChild(cw);kp.parentNode.insertBefore(sr,kp)}}
  function buildFeedback(){
   var how=d.querySelector('.how');if(!how||d.getElementById('feedback'))return;
   var sec=el('section','fbk');sec.id='feedback';
   var T=window.AMIETESTI||[];
   if(T.length){var th=el('div','tst');th.appendChild(el('h3',null,'What students say'));T.slice(0,6).forEach(function(x){var c=el('blockquote');c.appendChild(el('p',null,x.text));c.appendChild(el('cite',null,x.name+(x.note?' \u00b7 '+x.note:'')));th.appendChild(c)});sec.appendChild(th)}
   var box=el('div','fbk-in'),left=el('div'),form=el('div','fbk-form');
   left.appendChild(el('h2',null,'Tell us what you think'));left.appendChild(el('p',null,'Your advice helps us make the lessons better for every student. Write it here and send it on WhatsApp in a few seconds.'));
   var rate=0,stars=el('div','stars'),sbs=[];stars.setAttribute('role','group');stars.setAttribute('aria-label','Rating');
   for(var i=1;i<=5;i++)(function(n){var b=el('button',null,'\u2605');b.type='button';b.setAttribute('aria-label',n+' of 5');b.onclick=function(){rate=n;sbs.forEach(function(x,k){x.classList.toggle('on',k<n)})};sbs.push(b);stars.appendChild(b)})(i);
   var lab=el('label',null,'How useful is the site?');lab.appendChild(stars);
   var nm=el('input');nm.type='text';nm.placeholder='Your name (optional)';nm.maxLength=60;nm.setAttribute('aria-label','Your name (optional)');
   var sel=el('select');sel.setAttribute('aria-label','What is it about?');['Suggestion','Mistake found','Request a lesson','Thank you note'].forEach(function(o){var op=el('option',null,o);op.value=o;sel.appendChild(op)});
   var ta=el('textarea');ta.rows=4;ta.maxLength=900;ta.placeholder='Your message';ta.setAttribute('aria-label','Your message');
   var go=el('button','fgo','Send on WhatsApp');go.type='button';var er=el('div','ferr');
   go.onclick=function(){var m=ta.value.trim();if(!m){er.textContent=window.AMIEI18N?AMIEI18N.t('Please write a short message first.'):'Please write a short message first.';ta.focus();return}er.textContent='';
    var txt='Assalamu alaikum! AMIE Visual Learning feedback\nType: '+sel.value+(rate?'\nRating: '+rate+'/5':'')+(nm.value.trim()?'\nName: '+nm.value.trim():'')+'\nMessage: '+m;
    if(window.AMIEWA&&AMIEWA.send)AMIEWA.send(txt);else if(window.AMIEWA)AMIEWA.open(go)};
   form.appendChild(lab);form.appendChild(nm);form.appendChild(sel);form.appendChild(ta);form.appendChild(go);form.appendChild(er);
   box.appendChild(left);box.appendChild(form);sec.appendChild(box);how.parentNode.insertBefore(sec,how.nextSibling);
   if(window.AMIEI18N)AMIEI18N.apply();if(location.hash==='#feedback')sec.scrollIntoView()}
  var tsc=d.createElement('script');tsc.src=base+'assets/testimonials.js';tsc.onload=tsc.onerror=buildFeedback;d.head.appendChild(tsc)}
 /* language + share helpers */
 var s1=d.createElement('script');s1.src=base+'assets/share.js';d.head.appendChild(s1);
 var s0=d.createElement('script');s0.src=base+'assets/i18n.js';s0.onload=function(){var b=d.querySelector('.lbtn');if(b)b.textContent=AMIEI18N.get()==='bn'?'EN':'\u09ac\u09be\u0982\u09b2\u09be'};d.head.appendChild(s0);
 /* WhatsApp button */
 var s=d.createElement('script');s.src=base+'assets/wa.js';d.head.appendChild(s);
})();
