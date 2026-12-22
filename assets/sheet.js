/* Formula, Abbreviation and Units sheet. URL: sheets/index.html?sub=<subject id>
   Data: assets/sheets/<id>.js (window.AMIESHEETS[id]), made by tools/build_sheets.py */
(function(){
var m=location.search.match(/sub=([\w-]+)/),id=m?m[1]:'',A=window.AMIE||{subjects:{}},S=A.subjects[id],root=document.getElementById('sheet');
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
/* stacked fractions: build markers  \u27e6numerator\u00a6denominator\u27e7  (tools/fraction.py) become a numerator over a bar over a denominator */
function plain(s){return s.replace(/[\u27e6\u27e7]/g,'').replace(/\u00a6/g,'/')}
function rich(node,s){
 var i=0,buf='';
 function flush(){if(!buf)return;var re=/([^\s_\u27e6\u27e7\u00a6]*[A-Za-z\u0370-\u03ff\u2032\u0304])_([A-Za-z0-9\u0370-\u03ff,\u2032]+)/g,last=0,m;while((m=re.exec(buf))){if(m.index>last)node.appendChild(document.createTextNode(buf.slice(last,m.index)));node.appendChild(document.createTextNode(m[1]));var sb=document.createElement('sub');sb.textContent=m[2];node.appendChild(sb);last=m.index+m[0].length}if(last<buf.length)node.appendChild(document.createTextNode(buf.slice(last)));buf=''}
 while(i<s.length){
  var c=s.charAt(i);
  if(c==='\u27e6'){
   var d=1,j=i+1,sep=-1;
   while(j<s.length&&d>0){var k=s.charAt(j);if(k==='\u27e6')d++;else if(k==='\u27e7')d--;else if(k==='\u00a6'&&d===1&&sep<0)sep=j;j++}
   if(d===0&&sep>0){flush();var f=el('span','fr'),nu=el('span','nu'),de=el('span','de');rich(nu,s.slice(i+1,sep));rich(de,s.slice(sep+1,j-1));f.appendChild(nu);f.appendChild(de);node.appendChild(f);i=j;continue}
  }
  buf+=c;i++;
 }
 flush();return node
}
function msg(t,u){root.innerHTML='';root.appendChild(el('h1',null,'Formula, Abbreviation and Units'));var p=el('p','none',t);root.appendChild(p);var a=el('a',null,'Back to home');a.href=u||'../index.html';a.style.color='#8a4a2f';root.appendChild(a)}
if(!S){msg('Choose a subject from the home page to see its sheet.');return}
var base=S.status==='live'&&S.href?'../'+S.href:'../index.html';
function show(D){
 document.title='Formula, Abbreviation and Units: '+D.title+' | AMIE Visual Learning';
 root.innerHTML='';
 root.appendChild(el('h1',null,D.title));root.appendChild(el('p','sub','Formula, Abbreviation and Units sheet'));root.appendChild(el('p','intro',D.intro));
 var bar=el('div','bar'),back=el('a',null,'\u2039 Back to '+(S.status==='live'?'the book':'home'));back.href=base;bar.appendChild(back);
 var parts=[['formulas','Formulas'],['abbr','Abbreviations'],['units','Units and how they come'],['conv','Conversions']];
 parts.forEach(function(p){if(p[0]==='conv'&&!(D.conv&&D.conv.length))return;var a=el('a',null,p[1]);a.href='#'+p[0];bar.appendChild(a)});
 var q=el('input');q.type='search';q.placeholder='Search this sheet';q.setAttribute('aria-label','Search this sheet');bar.appendChild(q);
 var sm=el('button',null,'Symbol meanings: on');sm.onclick=function(){var off=root.classList.toggle('nowh');sm.textContent='Symbol meanings: '+(off?'off':'on')};bar.appendChild(sm);
 var pr=el('button','pri','Print / Save as PDF');pr.onclick=function(){window.print()};bar.appendChild(pr);root.appendChild(bar);
 var blocks=[];function reg(node,text){node._t=text.toLowerCase();blocks.push(node)}
 var h=el('h2',null,'1. Important formulas');h.id='formulas';root.appendChild(h);
 D.formulas.forEach(function(g){var wrap=el('div'),t=el('h3',null,g[0]);wrap.appendChild(t);var tw=el('div','tw'),tb=el('table'),hd=el('tr');['Topic','Formula'].forEach(function(x){hd.appendChild(el('th',null,x))});tb.appendChild(hd);
  g[1].forEach(function(r){var tr=el('tr');tr.appendChild(el('td','n',r[0]));var fd=rich(el('td','f'),r[1]);if(r[2]&&r[2].length){var wh=el('div','wh');r[2].forEach(function(w){var sp=el('span','wi'),kb=el('b');rich(kb,w[0]);sp.appendChild(kb);sp.appendChild(document.createTextNode(' = '+w[1]));wh.appendChild(sp)});fd.appendChild(wh)}tr.appendChild(fd);reg(tr,g[0]+' '+r[0]+' '+plain(r[1])+' '+(r[2]||[]).map(function(w){return w.join(' ')}).join(' '));tb.appendChild(tr)});tw.appendChild(tb);wrap.appendChild(tw);root.appendChild(wrap);wrap._g=1});
 h=el('h2',null,'2. Abbreviations and symbols');h.id='abbr';root.appendChild(h);
 var ab=el('div','abbr');D.abbr.forEach(function(r){var d=el('div');d.appendChild(el('b',null,r[0]));d.appendChild(document.createTextNode(' = '+r[1]));reg(d,r.join(' '));ab.appendChild(d)});root.appendChild(ab);
 h=el('h2',null,'3. Units, and how each unit comes from the base units');h.id='units';root.appendChild(h);
 root.appendChild(el('p','intro','SI base units: metre (m), kilogram (kg), second (s), ampere (A), kelvin (K), mole (mol). Every other unit is built from these, step by step, as shown in the last column.'));
 var tw=el('div','tw'),tb=el('table'),hd=el('tr');['Quantity','Symbol','Unit','In base units','How it comes (step by step)'].forEach(function(x){hd.appendChild(el('th',null,x))});tb.appendChild(hd);
 D.units.forEach(function(r){var tr=el('tr');tr.appendChild(el('td','n',r[0]));tr.appendChild(el('td',null,r[1]));tr.appendChild(el('td','u',r[2]));tr.appendChild(rich(el('td','f'),r[3]));tr.appendChild(el('td','f',r[4]));reg(tr,plain(r.join(' ')));tb.appendChild(tr)});tw.appendChild(tb);root.appendChild(tw);
 if(D.conv&&D.conv.length){h=el('h2',null,'4. Common conversions');h.id='conv';root.appendChild(h);var cv=el('div','conv');D.conv.forEach(function(r){var d=el('div');d.appendChild(el('b',null,r[0]));d.appendChild(document.createTextNode(' = '+r[1]));reg(d,r.join(' '));cv.appendChild(d)});root.appendChild(cv)}
 root.appendChild(el('p','note','Standard values for this subject, written from common textbook coverage. Always use the constants and units given in your exam question.'));
 var empty=el('p','none','Nothing on this sheet matches. Try a shorter word.');empty.hidden=true;root.insertBefore(empty,root.querySelector('h2'));
 q.oninput=function(){var f=q.value.trim().toLowerCase(),n=0;blocks.forEach(function(b){var on=!f||b._t.indexOf(f)>-1;b.hidden=!on;if(on)n++});
  [].forEach.call(root.querySelectorAll('h3'),function(t){var w=t.parentNode;w.hidden=f&&![].some.call(w.querySelectorAll('tr'),function(r){return !r.hidden&&r.querySelector('td')})});
  empty.hidden=n>0}
}
var s=document.createElement('script');s.src='../assets/sheets/'+id+'.js';s.onload=function(){var D=(window.AMIESHEETS||{})[id];D?show(D):msg('This sheet is being written.',base)};s.onerror=function(){msg('The sheet for '+S.name+' is being written. It will appear here soon.',base)};document.head.appendChild(s);
})();
