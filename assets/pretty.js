/* Stacked fractions (numerator over denominator) and a tidier look for every lesson. */
(function(){
 var css=document.createElement('style');css.textContent=[
 '.vf{display:inline-flex;flex-direction:column;align-items:center;vertical-align:middle;margin:2px 3px;line-height:1.3;white-space:nowrap;text-indent:0}.vf>span{padding:0 4px}.vf>span+span{border-top:1.5px solid currentColor}',
 '#sol .ln{padding:9px 14px;margin:6px 0;border-radius:10px;line-height:1.9;overflow-x:auto}',
 '#sol .why{border-radius:12px!important;border:1px solid rgba(59,130,246,.35);border-left:4px solid #3b82f6!important;margin:2px 0 14px 18px!important;padding:4px 14px!important;line-height:1.7!important}',
 '#sol .why .row{display:block;padding:5px 0;overflow-x:auto}#sol .why .row+.row{border-top:1px dashed rgba(59,130,246,.3)}',
 'body .voice,body .nav{display:flex;flex-wrap:wrap;gap:8px;align-items:center}',
 'body .voice button,body .nav button,body .voice select,#dbtn{border-radius:999px!important;padding:8px 18px!important;font:600 14px system-ui,sans-serif!important;border:1.5px solid rgba(217,98,43,.55);cursor:pointer;transition:transform .15s,box-shadow .15s}',
 'body .voice button:hover,body .nav button:hover,#dbtn:hover{transform:translateY(-1px);box-shadow:0 5px 14px rgba(0,0,0,.2)}',
 '#dbtn{border-color:#3b82f6!important;margin-bottom:10px!important}',
 '#solcard h3{display:flex;flex-wrap:wrap;gap:8px;align-items:center}#solcard h3 .tag{border:1px solid rgba(128,128,128,.4);border-radius:999px;padding:3px 12px;font:600 12px system-ui,sans-serif}',
 'main .card{border-radius:16px}main h1{line-height:1.5}#nextLesson a{box-shadow:0 5px 16px rgba(0,0,0,.14)}'].join('');
 document.head.appendChild(css);
 var STOP=/^[\s=+\-−×·,;:<>⇒→∴÷|?!"“”]$/,OPEN={')':'(',']':'['},CLOSE={'(':')','[':']'};
 function ch(t){return typeof t==='string'?t:''}
 function match(a,i,d){var from=ch(a[i]),to=d<0?OPEN[from]:CLOSE[from],n=0,j;for(j=i;j>=0&&j<a.length;j+=d){if(a[j]===from)n++;else if(a[j]===to&&!--n)return j}return -1}
 function left(a,i){while(i>=0){var t=ch(a[i]);if(OPEN[t]){var j=match(a,i,-1);if(j<0)break;i=j-1}else if(t&&(STOP.test(t)||CLOSE[t]||t==='/'))break;else i--}return i+1}
 function right(a,i){while(i<a.length){var t=ch(a[i]);if(CLOSE[t]){var j=match(a,i,1);if(j<0)break;i=j+1}else if(t&&(STOP.test(t)||OPEN[t]||t==='/'))break;else i++}return i}
 function trim(x){while(x.length&&/^\s$/.test(ch(x[x.length-1])))x.pop();while(x.length&&/^\s$/.test(ch(x[0])))x.shift();if(x.length>1&&CLOSE[ch(x[0])]&&match(x,0,1)===x.length-1)x=x.slice(1,-1);return x}
 function text(x){return x.map(function(t){return typeof t==='string'?t:t.textContent}).join('')}
 function node(t){return typeof t==='string'?document.createTextNode(t):t}
 function fix(el){
  if(el.matches('.fr,.vf,.det,sup,sub,svg,canvas,script,style,button,select'))return;
  Array.prototype.slice.call(el.children).forEach(fix);
  if(![].some.call(el.childNodes,function(n){return n.nodeType===3&&n.data.indexOf('/')>=0}))return;
  var a=[];[].forEach.call(el.childNodes,function(n){if(n.nodeType===3)a.push.apply(a,Array.from(n.data));else a.push(n)});
  for(var i=0;i<a.length;i++){if(a[i]!=='/')continue;
   var l=i-1;while(l>=0&&a[l]===' ')l--;var r=i+1;while(r<a.length&&a[r]===' ')r++;
   var s=left(a,l),e=right(a,r),num=trim(a.slice(s,i)),den=trim(a.slice(i+1,e));
   while(den.length&&ch(den[den.length-1])==='.'){den.pop();e--}
   if(!num.length||!den.length||(/^[A-Za-z]{3,}$/.test(text(num))&&/^[A-Za-z]{2,}$/.test(text(den))))continue;
   var v=document.createElement('span');v.className='vf';[num,den].forEach(function(p){var q=document.createElement('span');p.forEach(function(t){q.appendChild(node(t))});fix(q);v.appendChild(q)});
   a.splice(s,e-s,v);i=s}
  el.textContent='';a.forEach(function(t){el.appendChild(node(t))})}
 function rows(w){if(w.dataset.rows)return;w.dataset.rows=1;w.innerHTML=w.innerHTML.split(/<br\s*\/?>/i).map(function(h){return '<span class="row">'+h+'</span>'}).join('')}
 var main=document.querySelector('main');if(!main)return;
 var mo=new MutationObserver(run);
 function run(){mo.disconnect();main.querySelectorAll('#sol .why').forEach(rows);main.querySelectorAll('#sol,.card.exq,h1,.rl').forEach(fix);mo.observe(main,{childList:true,subtree:true})}
 run();
})();
