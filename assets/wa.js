/* Always-visible WhatsApp button: visitors can send advice, feedback or a question. Used on every page (home, subjects, lessons, sheets). */
(function(){
 if(window.__amieWA)return;window.__amieWA=1;
 var NUM='8801786840952',SHOW='+880 1786-840952';
 var css='.amie-wa{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:9990;display:flex;align-items:center;gap:10px;flex-direction:row-reverse;text-decoration:none;font:600 14px system-ui,sans-serif}'
 +'.amie-wa .b{position:relative;width:56px;height:56px;border-radius:50%;display:grid;place-items:center;background:linear-gradient(145deg,#3ee27b,#128c4a);box-shadow:0 10px 28px rgba(18,140,74,.5),inset 0 1px 0 rgba(255,255,255,.4);transition:transform .25s cubic-bezier(.2,.8,.2,1),box-shadow .25s}'
 +'.amie-wa .b::before{content:"";position:absolute;inset:0;border-radius:50%;border:2px solid rgba(62,226,123,.7);animation:amiewa 2.6s ease-out infinite}'
 +'.amie-wa:hover .b,.amie-wa:focus-visible .b{transform:scale(1.08) rotate(-4deg);box-shadow:0 14px 34px rgba(18,140,74,.65)}'
 +'.amie-wa svg{width:30px;height:30px;fill:#fff;filter:drop-shadow(0 1px 1px rgba(0,0,0,.25))}'
 +'.amie-wa .t{max-width:0;opacity:0;overflow:hidden;white-space:nowrap;padding:0;border-radius:999px;background:rgba(10,20,36,.92);color:#e8f0fb;border:1px solid rgba(143,180,227,.3);box-shadow:0 10px 26px rgba(0,0,0,.35);transition:max-width .35s,opacity .25s,padding .25s}'
 +'.amie-wa:hover .t,.amie-wa:focus-visible .t,.amie-wa.show .t{max-width:300px;opacity:1;padding:10px 16px}'
 +'.amie-wa .t small{display:block;font-weight:500;font-size:11px;color:#93a9c6}'
 +'@keyframes amiewa{0%{transform:scale(1);opacity:.9}80%,100%{transform:scale(1.7);opacity:0}}'
 +'@media(prefers-reduced-motion:reduce){.amie-wa .b::before{animation:none}}'
 +'@media print{.amie-wa{display:none}}';
 var st=document.createElement('style');st.textContent=css;document.head.appendChild(st);
 var a=document.createElement('a');a.className='amie-wa';a.target='_blank';a.rel='noopener noreferrer';
 a.setAttribute('aria-label','Chat on WhatsApp for advice or feedback');
 function href(){return 'https://wa.me/'+NUM+'?text='+encodeURIComponent('Assalamu alaikum! I am using AMIE Visual Learning ('+(document.title||'').replace(/\s+/g,' ').slice(0,80)+').\nMy advice / feedback: ')}
 a.href=href();a.addEventListener('click',function(){a.href=href()});
 a.innerHTML='<span class="b"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm0 1.67c2.2 0 4.26.86 5.82 2.42a8.2 8.2 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.19 8.19 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24zM8.53 7.33c-.16 0-.43.06-.66.31-.22.25-.87.86-.87 2.07 0 1.22.89 2.39 1 2.56.14.17 1.76 2.67 4.25 3.73.59.27 1.05.42 1.41.53.59.19 1.13.16 1.56.1.48-.07 1.46-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.07-.1-.23-.17-.48-.3-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.16.25-.64.81-.78.97-.15.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.01-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48z"/></svg></span><span class="t">Advice or feedback? Chat with us<small>WhatsApp '+SHOW+'</small></span>';
 document.body.appendChild(a);
 try{if(!sessionStorage.getItem('amieWAtip')){sessionStorage.setItem('amieWAtip','1');setTimeout(function(){a.classList.add('show');setTimeout(function(){a.classList.remove('show')},6000)},5000)}}catch(e){}
})();
