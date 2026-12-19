/* Shared header + footer for home and subject pages. */
(function(){var b=document.currentScript.getAttribute('data-base')||'',w=document.querySelector('.wrap');
var L=[['index.html','Home'],['subjects/math1/index.html','Mathematics-I'],['subjects/math2/index.html','Mathematics-II'],['subjects/bfm/index.html','Fluid Mechanics'],['subjects/som/index.html','Strength of Materials'],['subjects/chem/index.html','Chemistry'],['subjects/physics/index.html','Physics'],['subjects/engmat/index.html','Engineering Materials']];
var A=window.AMIE||{subjects:{},departments:[]},S=A.subjects||{},D=A.departments||[],sid=document.body.getAttribute('data-subject')||'';
function ids(d,sec){return sec==='B'?d.secB.map(function(x){return typeof x==='string'?{id:x}:x}):d.secA.map(function(x){return typeof x==='string'?{id:x}:x})}
function inDept(d,id){return ids(d,'A').concat(ids(d,'B')).some(function(x){return x.id===id})}
var saved='';try{saved=localStorage.getItem('amieDept')||''}catch(e){}
var dep=D.filter(function(d){return d.id===saved&&(!sid||inDept(d,sid))})[0]||D.filter(function(d){return !sid||inDept(d,sid)})[0]||D[0],sec='A';
if(dep&&sid&&!ids(dep,'A').some(function(x){return x.id===sid})&&ids(dep,'B').some(function(x){return x.id===sid}))sec='B';
var h=document.createElement('header');h.className='site-head';
h.innerHTML='<div class="in"><a class="logo" href="'+b+'index.html">AMIE<small>Visual Learning</small></a><nav class="pick"><a href="'+b+'index.html">Home</a><select id="pkD" aria-label="Department"></select><select id="pkS" aria-label="Section"><option value="A">Section A</option><option value="B">Section B</option></select><select id="pkJ" aria-label="Subject"></select></nav></div>';
var pD=h.querySelector('#pkD'),pS=h.querySelector('#pkS'),pJ=h.querySelector('#pkJ');
D.forEach(function(d){var o=document.createElement('option');o.value=d.id;o.textContent=d.name;pD.appendChild(o)});
function fillJ(){pJ.innerHTML='';var o0=document.createElement('option');o0.value='';o0.textContent='Choose a subject ('+ids(dep,sec).length+')';pJ.appendChild(o0);
 ids(dep,sec).forEach(function(x){var u=S[x.id];if(!u)return;var o=document.createElement('option'),live=u.status==='live'&&u.href;o.value=live?x.id:'';o.disabled=!live;o.textContent=u.name+(live?'':' (coming soon)')+(x.type?' \u00b7 '+x.type.replace(' (choose 2)',''):'');if(x.id===sid)o.selected=true;pJ.appendChild(o)})}
if(dep){pD.value=dep.id;pS.value=sec;fillJ()}
pD.onchange=function(){dep=D.filter(function(d){return d.id===pD.value})[0];try{localStorage.setItem('amieDept',dep.id)}catch(e){}fillJ()};
pS.onchange=function(){sec=pS.value;fillJ()};
pJ.onchange=function(){var u=S[pJ.value];if(u&&u.href)location.href=b+u.href};
var f=document.createElement('footer');f.className='site-foot';
f.innerHTML='<div class="in tip" style="display:block;text-align:center;font-weight:700;color:var(--ink);padding-bottom:14px;border-bottom:1px solid var(--line);margin-bottom:14px">To score good marks in the exam, you must practise a lot, at least 5 times.</div><div class=\"in note\" style=\"display:block;text-align:center;color:var(--ink);padding-bottom:14px;border-bottom:1px solid var(--line);margin-bottom:14px\">Our website is made to help you in your studies. So please do not stop coaching, and do not reduce your regular study because of it. It is built to help increase your study even more.</div><div class="in"><div><b>AMIE Visual Learning</b><p>Free and open source study help for students of The Institution of Engineers, Bangladesh.</p><p>Developed by <a href="https://engineeringvisuallab.github.io/evlab/engineers/ayatullah-imani" target="_blank" rel="noopener"><b>AYATULLAH</b></a></p></div><nav><a href="'+b+'index.html">Home</a><a href="#">Back to top</a></nav></div>';
document.body.insertBefore(h,w);document.body.appendChild(f)})();
