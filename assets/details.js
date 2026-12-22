/* One button: full exam script (normal colour) with explanation (blue) under each step. Lesson sets window.DETAILS, one entry per SOL step. */
(function(){
 if(!window.DETAILS||typeof SOL==='undefined')return;
 var s=document.createElement('style');s.textContent='#dbox{max-width:900px;margin:18px auto;padding:0 14px}#dbtn{font:600 16px system-ui,sans-serif;padding:12px 20px;border-radius:10px;border:2px solid #1d5fd1;background:#1d5fd1;color:#fff;cursor:pointer}#dpan .ex{margin:14px 0 6px;overflow-x:auto}#dpan .why{color:#1d4ed8;background:rgba(37,99,235,.09);border-left:4px solid #2563eb;padding:10px 14px;border-radius:8px;font:16px/1.65 system-ui,sans-serif;overflow-x:auto}[data-theme="dark"] #dpan .why{color:#93c5fd}@media(prefers-color-scheme:dark){:root:not([data-theme="light"]) #dpan .why{color:#93c5fd}}';document.head.appendChild(s);
 var box=document.createElement('section');box.id='dbox';
 box.innerHTML='<button id="dbtn" aria-expanded="false">Show details</button><div id="dpan" hidden><p><b>Black text:</b> write this in the exam. <span style="color:#2563eb"><b>Blue text:</b> only for understanding, do not write it.</span></p>'+SOL.map(function(ls,i){return '<div class="ex">'+ls.map(function(t){return '<div>'+t+'</div>'}).join('')+'</div><div class="why">'+DETAILS[i]+'</div>'}).join('')+'</div>';
 var main=document.querySelector('main');main.parentNode.insertBefore(box,main.nextSibling);
 var b=box.querySelector('#dbtn'),p=box.querySelector('#dpan');b.onclick=function(){p.hidden=!p.hidden;b.textContent=p.hidden?'Show details':'Hide details';b.setAttribute('aria-expanded',String(!p.hidden))};
})();
