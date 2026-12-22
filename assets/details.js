/* Small button on the answer script. Explanation (blue) appears inside the script under each step. Lesson sets window.DETAILS, DETAILS[step][line], same shape as SOL. */
(function(){
 var card=document.getElementById('solcard'),el=document.getElementById('sol');
 if(!window.DETAILS||!card||!el||typeof SOL==='undefined')return;
 var s=document.createElement('style');s.textContent='#dbtn{display:inline-block;align-self:flex-start;width:auto;align-self:flex-start;font:600 12.5px system-ui,sans-serif;padding:4px 11px;border-radius:999px;border:1.5px solid #3b82f6;background:transparent;color:#3b82f6;cursor:pointer;margin:0 0 8px}#dbtn[aria-pressed="true"]{background:#2563eb;color:#fff}#sol .why{color:#1d4ed8;background:rgba(59,130,246,.12);border-left:3px solid #3b82f6;border-radius:6px;padding:8px 11px;margin:4px 0 12px 14px;font:14.5px/1.6 system-ui,sans-serif}#sol.dk .why{color:#93c5fd}';document.head.appendChild(s);
 var b=document.createElement('button'),on=false;b.id='dbtn';b.type='button';b.textContent='Show details';b.setAttribute('aria-pressed','false');
 card.insertBefore(b,card.firstChild);
 function dark(){var m=getComputedStyle(document.body).color.match(/\d+/g);return m&&(+m[0]+ +m[1]+ +m[2])>380}
 var base=renderSol;
 renderSol=function(upto,anim,D,my){
  base(upto,anim,D,my);if(!on)return;
  el.classList.toggle('dk',dark());
  var lines=Array.prototype.slice.call(el.children),n=0;
  SOL.forEach(function(ls,i){if(i>upto)return;ls.forEach(function(t,j){var h=(DETAILS[i]||[])[j],next=lines[++n]||null;if(!h)return;var w=document.createElement('div');w.className='why';w.innerHTML=h;el.insertBefore(w,next)})});
  if(!anim)el.scrollTop=0};
 b.onclick=function(){on=!on;b.textContent=on?'Hide details':'Show details';b.setAttribute('aria-pressed',String(on));
  if(playing)renderSol(st,false);else renderSol(on?SOL.length-1:st,false)};
})();
