/* Previous / Next lesson buttons at the bottom of each lesson page. Order = assets/catalog.js. */
(function(){
 var m=location.pathname.match(/\/lessons\/([^\/]+)\/([^\/]+)\//);if(!m)return;
 var root=location.href.split('/lessons/')[0]+'/';
 function build(){
  var A=window.AMIE,M=A&&A[m[1]];if(!M||document.getElementById('nextLesson'))return;
  var list=M.lessons,i=list.map(function(l){return l.folder}).indexOf(decodeURIComponent(m[2]));if(i<0)return;
  var box=document.createElement('nav');box.id='nextLesson';
  box.style.cssText='display:flex;flex-wrap:wrap;gap:12px;justify-content:space-between;max-width:1100px;margin:24px auto;padding:0 14px;font:600 16px/1.35 system-ui,sans-serif';
  function btn(href,small,title,main){
   var a=document.createElement('a'),t=document.createElement('small');a.href=href;t.textContent=small;
   t.style.cssText='display:block;font-weight:400;opacity:.85';a.appendChild(t);a.appendChild(document.createTextNode(title));
   a.style.cssText='flex:1 1 240px;padding:14px 18px;border-radius:12px;text-decoration:none;border:2px solid #d9622b;'+(main?'background:#d9622b;color:#fff;text-align:right':'color:inherit');
   box.appendChild(a)}
  function url(l){return root+'lessons/'+m[1]+'/'+l.folder+'/lesson.html'}
  if(i>0)btn(url(list[i-1]),'\u2190 Previous lesson',list[i-1].title);
  if(i<list.length-1)btn(url(list[i+1]),'Next lesson ('+(i+2)+' of '+list.length+') \u2192',list[i+1].title,true);
  else btn(root+'subjects/'+m[1]+'/index.html','Last lesson done \u2192','Back to all lessons',true);
  var f=document.querySelector('.lfoot');if(f)f.parentNode.insertBefore(box,f);else document.body.appendChild(box)}
 if(window.AMIE)return build();
 var s=document.createElement('script');s.src=root+'assets/catalog.js';s.onload=build;document.head.appendChild(s);
})();
