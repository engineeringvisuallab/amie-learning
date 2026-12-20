/* Always-visible WhatsApp button: visitors can send advice, feedback or a question. Used on every page (home, subjects, lessons, sheets). */
(function(){
 if(window.__amieWA)return;window.__amieWA=1;
 var NUM=['880','1786','840952'].join('');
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
 var a=document.createElement('a');a.className='amie-wa';a.href='#';a.setAttribute('role','button');
 a.setAttribute('aria-label','Write your opinion or problem and send it on WhatsApp');

 a.innerHTML='<span class="b"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12.04 2C6.58 2 2.13 6.45 2.13 11.91c0 1.75.46 3.45 1.32 4.95L2.05 22l5.25-1.38a9.9 9.9 0 0 0 4.74 1.21h.01c5.46 0 9.91-4.45 9.91-9.91 0-2.65-1.03-5.14-2.9-7.01A9.82 9.82 0 0 0 12.04 2zm0 1.67c2.2 0 4.26.86 5.82 2.42a8.2 8.2 0 0 1 2.41 5.83c0 4.54-3.7 8.23-8.24 8.23a8.2 8.2 0 0 1-4.19-1.15l-.3-.18-3.12.82.83-3.04-.2-.31a8.19 8.19 0 0 1-1.26-4.38c0-4.54 3.7-8.24 8.25-8.24zM8.53 7.33c-.16 0-.43.06-.66.31-.22.25-.87.86-.87 2.07 0 1.22.89 2.39 1 2.56.14.17 1.76 2.67 4.25 3.73.59.27 1.05.42 1.41.53.59.19 1.13.16 1.56.1.48-.07 1.46-.6 1.67-1.18.21-.58.21-1.07.15-1.18-.07-.1-.23-.17-.48-.3-.25-.12-1.47-.72-1.69-.81-.23-.08-.39-.12-.56.12-.16.25-.64.81-.78.97-.15.17-.29.19-.54.06-.25-.12-1.05-.39-1.99-1.23-.74-.66-1.23-1.47-1.38-1.72-.14-.25-.01-.38.11-.5.11-.11.25-.29.37-.43.13-.15.17-.25.25-.41.08-.17.04-.31-.02-.43-.06-.12-.56-1.34-.76-1.84-.2-.48-.4-.42-.56-.43h-.48z"/></svg></span><span class="t">Advice or feedback? Write to us<small>WhatsApp</small></span>';
 document.body.appendChild(a);
 try{if(!sessionStorage.getItem('amieWAtip')){sessionStorage.setItem('amieWAtip','1');setTimeout(function(){a.classList.add('show');setTimeout(function(){a.classList.remove('show')},6000)},5000)}}catch(e){}

 /* Writing box: click the WhatsApp button, write your opinion or problem, then send it on WhatsApp. */
 var TX={en:{ttl:'Tell us your opinion or problem',sub:'Write it here, then tap Send. WhatsApp will open with your message ready.',nm:'Your name (optional)',ty:'What is it about?',types:['Opinion / suggestion','Problem','Mistake found','Request a lesson','Thank you note'],ph:'Write your message here...',go:'Send on WhatsApp',x:'Close',er:'Please write a short message first.',hi:'Assalamu alaikum! AMIE Visual Learning',l1:'Type',l2:'Name',l3:'Page',l4:'Message'},
  bn:{ttl:'আপনার মতামত বা সমস্যা লিখুন',sub:'এখানে লিখুন, তারপর পাঠান চাপুন। আপনার বার্তাসহ হোয়াটসঅ্যাপ খুলবে।',nm:'আপনার নাম (ঐচ্ছিক)',ty:'কী বিষয়ে?',types:['মতামত / পরামর্শ','সমস্যা','ভুল পেয়েছি','লেসনের অনুরোধ','ধন্যবাদ বার্তা'],ph:'আপনার বার্তা এখানে লিখুন...',go:'হোয়াটসঅ্যাপে পাঠান',x:'বন্ধ করুন',er:'আগে একটি ছোট বার্তা লিখুন।',hi:'আসসালামু আলাইকুম! AMIE Visual Learning',l1:'বিষয়',l2:'নাম',l3:'পেজ',l4:'বার্তা'}};
 function lang(){try{return localStorage.getItem('amieLang')==='bn'?'bn':'en'}catch(e){return 'en'}}
 var mcss='.amie-wm{position:fixed;inset:0;z-index:10000;display:none;align-items:center;justify-content:center;padding:16px;background:rgba(4,10,20,.7);backdrop-filter:blur(4px);font-family:system-ui,"Noto Sans Bengali","Nirmala UI",sans-serif}.amie-wm.open{display:flex}'
 +'.amie-wm .bx{width:min(460px,100%);max-height:100%;overflow:auto;padding:22px;border-radius:20px;background:#0e1c32;color:#e8f0fb;border:1px solid rgba(143,180,227,.3);box-shadow:0 30px 80px rgba(0,0,0,.6)}'
 +'.amie-wm h2{margin:0 0 6px;font-size:20px;line-height:1.3}.amie-wm p{margin:0 0 14px;color:#93a9c6;font-size:14px}'
 +'.amie-wm input,.amie-wm select,.amie-wm textarea{display:block;width:100%;box-sizing:border-box;margin:0 0 10px;padding:11px 13px;border-radius:12px;border:1px solid rgba(143,180,227,.3);background:rgba(8,17,32,.8);color:#fff;font:15px system-ui,"Noto Sans Bengali","Nirmala UI",sans-serif;resize:vertical}.amie-wm select option{color:#111}'
 +'.amie-wm input:focus,.amie-wm select:focus,.amie-wm textarea:focus{outline:2px solid #e29a6b;outline-offset:1px}'
 +'.amie-wm .row{display:flex;gap:10px;align-items:center;flex-wrap:wrap}.amie-wm .go{padding:12px 22px;border:0;border-radius:999px;background:linear-gradient(145deg,#3ee27b,#128c4a);color:#fff;font:700 15px system-ui,"Noto Sans Bengali",sans-serif;cursor:pointer}.amie-wm .cl{padding:12px 18px;border:1px solid rgba(143,180,227,.3);border-radius:999px;background:none;color:#e8f0fb;font:600 14px system-ui,"Noto Sans Bengali",sans-serif;cursor:pointer}'
 +'.amie-wm .bx h2{margin:0 0 6px!important;font:700 20px/1.3 system-ui,"Noto Sans Bengali","Nirmala UI",sans-serif!important;letter-spacing:0!important;text-transform:none!important;color:#e8f0fb!important}.amie-wm .bx p{letter-spacing:0!important;text-transform:none!important}.amie-wm .bx .go{background:linear-gradient(145deg,#3ee27b,#128c4a)!important;color:#fff!important;box-shadow:0 8px 22px rgba(18,140,74,.4)!important;letter-spacing:0!important;text-transform:none!important}.amie-wm .bx .cl{letter-spacing:0!important;text-transform:none!important}'
 +'.amie-wm .er{min-height:18px;margin:0 0 6px;color:#ffb3a1;font-size:13px}@media print{.amie-wm{display:none!important}}';
 var ms=document.createElement('style');ms.textContent=mcss;document.head.appendChild(ms);
 var ov=document.createElement('div');ov.className='amie-wm';ov.setAttribute('role','dialog');ov.setAttribute('aria-modal','true');
 var bx=document.createElement('div');bx.className='bx';
 var h2=document.createElement('h2'),sp=document.createElement('p'),nm=document.createElement('input'),sel=document.createElement('select'),ta=document.createElement('textarea'),er=document.createElement('div'),row=document.createElement('div'),go=document.createElement('button'),cl=document.createElement('button'),opener=null;
 nm.type='text';nm.maxLength=60;sel.setAttribute('aria-label','type');ta.rows=5;ta.maxLength=1000;er.className='er';row.className='row';go.type='button';go.className='go';cl.type='button';cl.className='cl';
 [h2,sp,nm,sel,ta,er,row].forEach(function(n){bx.appendChild(n)});row.appendChild(go);row.appendChild(cl);ov.appendChild(bx);document.body.appendChild(ov);
 function paint(){var t=TX[lang()];h2.textContent=t.ttl;sp.textContent=t.sub;nm.placeholder=t.nm;nm.setAttribute('aria-label',t.nm);sel.setAttribute('aria-label',t.ty);var v=sel.selectedIndex;sel.textContent='';t.types.forEach(function(o){var op=document.createElement('option');op.textContent=o;sel.appendChild(op)});sel.selectedIndex=v<0?0:v;ta.placeholder=t.ph;ta.setAttribute('aria-label',t.ph);go.textContent=t.go;cl.textContent=t.x;ov.setAttribute('aria-label',t.ttl)}
 function openBox(from){opener=from||null;paint();er.textContent='';ov.classList.add('open');setTimeout(function(){ta.focus()},30)}
 function closeBox(){ov.classList.remove('open');if(opener&&opener.focus)try{opener.focus()}catch(e){}}
 go.onclick=function(){var t=TX[lang()],m=ta.value.trim();if(!m){er.textContent=t.er;ta.focus();return}er.textContent='';
  var pg=(document.title||'').replace(/\s+/g,' ').slice(0,80);
  var txt=t.hi+'\n'+t.l1+': '+sel.value+(nm.value.trim()?'\n'+t.l2+': '+nm.value.trim():'')+'\n'+t.l3+': '+pg+'\n'+t.l4+': '+m;
  window.open('https://wa.me/'+NUM+'?text='+encodeURIComponent(txt),'_blank','noopener');ta.value='';closeBox()};
 cl.onclick=closeBox;ov.addEventListener('click',function(e){if(e.target===ov)closeBox()});
 document.addEventListener('keydown',function(e){if(e.key==='Escape'&&ov.classList.contains('open'))closeBox()});
 a.addEventListener('click',function(e){e.preventDefault();openBox(a)});
 /* footer "Chat on WhatsApp" buttons open the same box */
 document.addEventListener('click',function(e){var b=e.target.closest&&e.target.closest('.wabtn');if(b){e.preventDefault();openBox(b)}});
 document.addEventListener('amielang',function(){if(ov.classList.contains('open'))paint()});
 window.AMIEWA={open:openBox,send:function(txt){window.open('https://wa.me/'+NUM+'?text='+encodeURIComponent(txt),'_blank','noopener')}};
})();
