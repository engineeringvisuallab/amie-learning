/* Share popover: WhatsApp, Facebook, Telegram, copy link, and the phone's own share sheet when available.
   AMIEShare.open(anchorElement,{title,rel}) where rel is the page path from the site root (for example lessons/math1/a24-cauchy-mvt/lesson.html). */
(function(){
 if(window.AMIEShare)return;
 var SITE='https://engineeringvisuallab.github.io/amie-learning/',pop=null;
 var css='.amie-share{position:fixed;z-index:10001;min-width:210px;padding:8px;border-radius:16px;background:rgba(14,28,50,.98);border:1px solid rgba(143,180,227,.28);box-shadow:0 24px 60px rgba(0,0,0,.55);font:600 14px system-ui,sans-serif;color:#e8f0fb}.amie-share a,.amie-share button{display:flex;align-items:center;gap:10px;width:100%;padding:10px 12px;border:0;border-radius:10px;background:none;color:inherit;font:inherit;text-align:left;text-decoration:none;cursor:pointer}.amie-share a:hover,.amie-share button:hover{background:rgba(226,154,111,.18)}.amie-share i{display:inline-grid;place-items:center;width:24px;height:24px;border-radius:7px;font-style:normal;font-weight:800;font-size:12px;color:#fff}.amie-share small{display:block;padding:4px 12px 6px;color:#93a9c6;font-weight:500;font-size:11px}';
 var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
 function close(){if(pop){pop.remove();pop=null}}
 document.addEventListener('click',function(e){if(pop&&!pop.contains(e.target)&&!e.target.closest('[data-share]'))close()});
 document.addEventListener('keydown',function(e){if(e.key==='Escape')close()});
 function open(anchor,o){close();var url=SITE+(o.rel||''),title=o.title||document.title,text=title+' - AMIE Visual Learning',en=encodeURIComponent;
  pop=document.createElement('div');pop.className='amie-share';pop.setAttribute('role','menu');
  var items=[['WhatsApp','#25D366','W','https://wa.me/?text='+en(text+'\n'+url)],['Facebook','#1877F2','f','https://www.facebook.com/sharer/sharer.php?u='+en(url)],['Telegram','#229ED9','T','https://t.me/share/url?url='+en(url)+'&text='+en(text)]];
  items.forEach(function(x){var a=document.createElement('a');a.href=x[3];a.target='_blank';a.rel='noopener noreferrer';a.innerHTML='<i style="background:'+x[1]+'">'+x[2]+'</i>'+x[0];pop.appendChild(a)});
  var cp=document.createElement('button');cp.type='button';cp.innerHTML='<i style="background:#5b6a85">&#9112;</i><span>Copy link</span>';cp.onclick=function(){function ok(){cp.querySelector('span').textContent='Link copied';setTimeout(close,900)}if(navigator.clipboard&&navigator.clipboard.writeText)navigator.clipboard.writeText(url).then(ok,function(){window.prompt('Copy this link',url)});else window.prompt('Copy this link',url)};pop.appendChild(cp);
  if(navigator.share){var ns=document.createElement('button');ns.type='button';ns.innerHTML='<i style="background:#e29a6b">&#8679;</i><span>More apps</span>';ns.onclick=function(){navigator.share({title:title,text:text,url:url}).catch(function(){});close()};pop.appendChild(ns)}
  var sm=document.createElement('small');sm.textContent=url.replace('https://','');pop.appendChild(sm);
  document.body.appendChild(pop);var r=anchor.getBoundingClientRect(),w=pop.offsetWidth,h=pop.offsetHeight;
  var left=Math.max(8,Math.min(innerWidth-w-8,r.right-w)),top=r.bottom+8;if(top+h>innerHeight-8)top=Math.max(8,r.top-h-8);pop.style.left=left+'px';pop.style.top=top+'px'}
 window.AMIEShare={open:open,site:SITE,close:close};
})();
