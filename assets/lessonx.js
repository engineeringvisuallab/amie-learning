/* Lesson page extras: save (star) in this browser, share, dark/light switch, and "continue where you left off". Nothing leaves the browser. */
(function(){
 var m=location.pathname.match(/\/lessons\/([^\/]+)\/([^\/]+)\//);if(!m)return;
 var base='../../../',sub=m[1],rel='lessons/'+sub+'/'+m[2]+'/lesson.html',root=document.documentElement;
 function get(k,d){try{var v=JSON.parse(localStorage.getItem(k));return v==null?d:v}catch(e){return d}}
 function set(k,v){try{localStorage.setItem(k,JSON.stringify(v))}catch(e){}}
 var st=document.createElement('style');
 st.textContent='html[data-theme="dark"]{color-scheme:dark;--bg:#14202e;--ink:#e6edf7;--mute:#9bb0cc;--wire:#e29a6b;--card:#1b2b3d;--line:#2d4157;--good:#6fcf9f}'
 +'.lx{display:inline-flex;gap:6px;margin-left:auto;align-items:center;flex-wrap:wrap}.lx button{font:600 13px system-ui,sans-serif;padding:5px 11px;border:1px solid var(--line);border-radius:999px;background:var(--card);color:var(--ink)!important;opacity:1!important;cursor:pointer;transition:border-color .2s,color .2s}.lx button:hover{border-color:var(--wire)}.lx button.on{color:var(--wire)!important;border-color:var(--wire)}';
 document.head.appendChild(st);
 var theme=get('amieTheme','');if(theme==='dark'||theme==='light')root.setAttribute('data-theme',theme);
 function isDark(){var t=root.getAttribute('data-theme');return t?t==='dark':matchMedia('(prefers-color-scheme:dark)').matches}
 function title(){var h=document.querySelector('.stage h1.mini')||document.querySelector('h1');return h?h.textContent.replace(/\s+/g,' ').trim():document.title}
 var subName=sub;
 function saved(){var l=get('amieSaved',[]);return Array.isArray(l)?l:[]}
 function isSaved(){return saved().some(function(x){return x.u===rel})}
 function rememberLast(){set('amieLast',{u:rel,t:title(),s:subName,ts:Date.now()})}
 function build(){
  if(document.querySelector('.lx'))return;
  var box=document.createElement('div');box.className='lx';
  var sv=document.createElement('button');sv.type='button';
  function paintSv(){var on=isSaved();sv.classList.toggle('on',on);sv.textContent=on?'\u2605 Saved':'\u2606 Save';sv.title=on?'Remove from your saved lessons (kept in this browser)':'Save this lesson in this browser'}
  sv.onclick=function(){var l=saved();if(isSaved())l=l.filter(function(x){return x.u!==rel});else l.unshift({u:rel,t:title(),s:subName,ts:Date.now()});set('amieSaved',l.slice(0,60));paintSv();document.dispatchEvent(new CustomEvent('amiesaved'))};paintSv();
  var sh=document.createElement('button');sh.type='button';sh.setAttribute('data-share','1');sh.textContent='\u21AA Share';sh.onclick=function(){if(window.AMIEShare)AMIEShare.open(sh,{title:title(),rel:rel})};
  var th=document.createElement('button');th.type='button';
  function paintTh(){th.textContent=isDark()?'\u2600 Light':'\u263E Dark';th.title='Switch between light and dark'}
  th.onclick=function(){var next=isDark()?'light':'dark';root.setAttribute('data-theme',next);set('amieTheme',next);paintTh();setTimeout(function(){dispatchEvent(new Event('resize'))},50)};paintTh();
  box.appendChild(sv);box.appendChild(sh);box.appendChild(th);
  var head=document.querySelector('.stage .head');if(head)head.appendChild(box);else{box.style.cssText='position:fixed;top:8px;right:8px;z-index:50';document.body.appendChild(box)}
 }
 function init(){
  var s=document.createElement('script');s.src=base+'assets/share.js';document.head.appendChild(s);
  var c=document.createElement('script');c.src=base+'assets/catalog.js';c.onload=function(){try{subName=window.AMIE.subjects[sub].name}catch(e){}rememberLast()};c.onerror=rememberLast;document.head.appendChild(c);
  var tries=0,iv=setInterval(function(){tries++;if(document.querySelector('.stage .head .pdfbtn')||tries>20){clearInterval(iv);build()}},250);
 }
 if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init);else init();
})();
