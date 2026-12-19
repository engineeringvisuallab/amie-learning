/* Subject page shown as an open book. <body data-subject="id"> */
(function(){var id=document.body.dataset.subject,A=window.AMIE,M=A[id],S=A.subjects[id],base='../../lessons/'+id+'/';
function el(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x!=null)e.textContent=x;return e}
var book=document.querySelector('.book'),lp=el('div','lp'),rp=el('div','rp'),toc=el('div','toc'),q=el('input');book.appendChild(lp);book.appendChild(rp);
lp.appendChild(el('h1',null,S.name));lp.appendChild(el('p',null,M.lessons.length+' lessons. Choose a paper, then a question.'));lp.appendChild(toc);lp.appendChild(q);
q.type='search';q.placeholder='Search a topic or question';q.setAttribute('aria-label','Search lessons');
var short={},by={};M.papers.forEach(function(p){short[p.id]=p.short});M.lessons.forEach(function(l){l.qs.forEach(function(x){by[x[0]+'|'+x[1]]={l:l,m:x[2]}})});
var h=location.hash,cur=M.papers[0].id;if(h==='#topic')cur='topic';var m=h.match(/paper=(\w+)/);if(m&&short[m[1]])cur=m[1];
function row(no,title,note,l){var a=el(l?'a':'div','qa'+(l?'':' off'));if(l)a.href=base+l.folder+'/lesson.html';a.appendChild(el('b',null,no));a.appendChild(el('span',null,title));a.appendChild(el('em',null,note));rp.appendChild(a)}
function render(){rp.innerHTML='';toc.innerHTML='';
 M.papers.concat([{id:'topic',label:'All topics'}]).forEach(function(p){var b=el('button');b.appendChild(el('span',null,p.label));b.setAttribute('aria-pressed',p.id===cur);b.onclick=function(){if(cur===p.id&&!q.value)return;cur=p.id;q.value='';history.replaceState(null,'',p.id==='topic'?'#topic':'#paper='+p.id);render();leaf('')};toc.appendChild(b)});
 var f=q.value.trim().toLowerCase();
 if(f||cur==='topic'){rp.appendChild(el('h2',null,f?'Search results':'All topics'));var any=false;M.topics.forEach(function(t){var ls=M.lessons.filter(function(l){return l.topic===t&&(l.title+' '+t+' '+l.qs.map(function(x){return short[x[0]]+' '+x[1]}).join(' ')).toLowerCase().indexOf(f)>-1});if(!ls.length)return;any=true;rp.appendChild(el('h4',null,t));ls.forEach(function(l){row(l.qs[0][1],l.title,short[l.qs[0][0]],l)})});if(!any)rp.appendChild(el('p',null,'No lesson matches. Try a shorter word.'));return}
 var p=M.papers.filter(function(x){return x.id===cur})[0];rp.appendChild(el('h2',null,p.label));rp.appendChild(el('em',null,p.info));var dl=el('a',null,'\u2B07 Download '+p.label+' questions + solutions (PDF)');dl.href='../../pdf.html?sub='+id+'&paper='+encodeURIComponent(p.id);dl.target='_blank';dl.rel='noopener';dl.style.cssText='display:inline-block;margin:8px 0;padding:6px 12px;border-radius:8px;background:#e29a6b;color:#1a1005;font:700 14px system-ui,sans-serif;text-decoration:none';rp.appendChild(dl);
 if(cur==='book'){M.lessons.forEach(function(l){if(l.qs[0][0]==='book')row(l.qs[0][1],l.title,'Open',l)});return}
 var PP=p.parts||M.parts,nums=PP?Object.keys(PP):['1','2','3','4','5','6','7'];
 nums.forEach(function(n){var parts=(PP?PP[n]:'abc').split('');if(parts.length>1)rp.appendChild(el('h4',null,'Question '+n));parts.forEach(function(s){var key=s==='-'?'Q'+n:'Q'+n+'('+s+')',hit=by[cur+'|'+key];var x=((window.AMIEQ||{})[id]||{})[cur],qq=x&&x[key];if(!hit&&qq){var d=el('div','card');d.style.lineHeight='2';d.innerHTML='<b>'+key+' &middot; '+qq[0]+' marks</b><div>'+qq[1]+'</div>'+(qq[2]?'<details><summary>Show solution</summary><ol><li>'+qq[2].join('</li><li>')+'</li></ol></details>':'<em>Solution coming soon</em>');rp.appendChild(d);return}row(key,hit?hit.l.title:'Coming soon',hit?hit.m+' marks':'',hit&&hit.l)})})}
function leaf(c){var old=book.querySelector('.leaf');if(old)old.remove();var d=el('div','leaf '+c);d.onanimationend=function(){d.remove()};book.appendChild(d)}
q.oninput=render;render();leaf('cover')})();
