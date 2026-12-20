/* AMIE Visual Learning - premium behaviour: reading progress, glass header, mobile menu, search palette (Ctrl+K), stats, reveal, spotlight, WhatsApp. */
(function(){
 var A=window.AMIE||{subjects:{}},base=window.AMIEBASE||'',d=document,H=d.documentElement;
 function el(t,c,x){var e=d.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
 /* favicon */
 if(!d.querySelector('link[rel~="icon"]')){var ic=d.createElement('link');ic.rel='icon';ic.href="data:image/svg+xml,"+encodeURIComponent("<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'><rect width='64' height='64' rx='16' fill='#10213a'/><path d='M10 20c8-3 16-2 22 3v26c-6-5-14-6-22-3zM54 20c-8-3-16-2-22 3v26c6-5 14-6 22-3z' fill='#e29a6b'/></svg>");d.head.appendChild(ic)}
 if(!d.querySelector('meta[name="theme-color"]')){var tc=d.createElement('meta');tc.name='theme-color';tc.content='#0a1424';d.head.appendChild(tc)}
 /* progress bar + header shadow */
 var pb=el('div','pbar');pb.setAttribute('aria-hidden','true');d.body.appendChild(pb);
 var head=d.querySelector('.site-head');
 function onScroll(){var h=H.scrollHeight-H.clientHeight;pb.style.width=(h>0?Math.min(100,H.scrollTop/h*100):0)+'%';if(head)head.classList.toggle('scrolled',H.scrollTop>6)}
 addEventListener('scroll',onScroll,{passive:true});onScroll();
 /* search palette */
 var items=[];Object.keys(A.subjects||{}).forEach(function(id){var S=A.subjects[id];if(S.status!=='live'||!S.href)return;items.push({t:S.name,s:'Subject book',u:S.href,k:(S.name+' subject book').toLowerCase()});var M=A[id];if(!M||!M.lessons)return;var ps={};(M.papers||[]).forEach(function(p){ps[p.id]=p.short});M.lessons.forEach(function(l){var q=l.qs&&l.qs[0]?(ps[l.qs[0][0]]||l.qs[0][0])+' '+l.qs[0][1]:'';items.push({t:l.title,s:S.name+(l.topic?' \u00b7 '+l.topic:'')+(q?' \u00b7 '+q:''),u:'lessons/'+id+'/'+l.folder+'/lesson.html',k:(l.title+' '+S.name+' '+(l.topic||'')+' '+q).toLowerCase()})})});
 var ov=el('div','cmdk'),box=el('div','box'),inp=el('input'),ul=el('ul'),hint=el('div','hint');inp.type='search';inp.placeholder='Search a lesson, topic or subject';inp.setAttribute('aria-label','Search lessons');hint.innerHTML='<span>\u2191 \u2193 to move</span><span>Enter to open</span><span>Esc to close</span>';
 box.appendChild(inp);box.appendChild(ul);box.appendChild(hint);ov.appendChild(box);d.body.appendChild(ov);
 var sel=0,shown=[];
 function draw(){var q=inp.value.trim().toLowerCase().split(/\s+/).filter(Boolean);shown=items.filter(function(i){return q.every(function(w){return i.k.indexOf(w)>-1})}).slice(0,30);ul.innerHTML='';if(!shown.length){ul.appendChild(el('div','none','No match. Try a shorter word.'));return}sel=Math.min(sel,shown.length-1);shown.forEach(function(i,n){var li=el('li',n===sel?'on':''),a=el('a');a.href=base+i.u;a.appendChild(el('b',null,i.t));a.appendChild(el('small',null,i.s));li.appendChild(a);li.onmousemove=function(){sel=n;mark()};ul.appendChild(li)})}
 function mark(){[].forEach.call(ul.children,function(li,n){li.classList.toggle('on',n===sel)});var on=ul.children[sel];if(on&&on.scrollIntoView)on.scrollIntoView({block:'nearest'})}
 function open(){ov.classList.add('open');inp.value='';sel=0;draw();setTimeout(function(){inp.focus()},30)}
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
 /* WhatsApp button */
 var s=d.createElement('script');s.src=base+'assets/wa.js';d.head.appendChild(s);
})();
