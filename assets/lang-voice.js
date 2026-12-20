/* English / Bangla teacher voice for a lesson (opt-in, default English).
   A lesson that has a Bangla version loads, before this file, its own narration_bn.js which sets window.AMIEBN (one string per step,
   same number of steps as N). OWNER RULE: the Bangla text is PURE Bangla script (no Latin letters, no digits); English mode is English only.
   How it works: in Bangla mode N[] is replaced by the Bangla text (captions + timing), and speechSynthesis.speak() is wrapped:
   the Bangla text is spoken sentence by sentence with a Bangla voice (long text is cut at the Bangla full stop so the browser does not stop early).
   The answer board (exam script), step titles and pointer labels stay English. */
(function(){
 var ss=window.speechSynthesis;
 if(!ss||typeof N==='undefined'||!window.AMIEBN||window.AMIEBN.length!==N.length)return;
 var BN=window.AMIEBN.slice(),EN=N.slice(),capEl=document.getElementById('cap'),hintEN=capEl?capEl.textContent:'',
  hintBN='প্লে চাপো। একজন শিক্ষক প্রতিটি ধাপ বাংলায় বুঝিয়ে দেবেন, সাথে ছবি আর সমাধান ধাপে ধাপে আসবে।',
  mode='en',gen=0,origSpeak=ss.speak.bind(ss),origCancel=ss.cancel.bind(ss);
 var BNRE=/[\u0980-\u09FF\u0964\u0965]/;
 ss.cancel=function(){gen++;return origCancel()};
 function bnVoice(){var v=ss.getVoices().filter(function(x){return /^bn/i.test(x.lang)});return v.find(function(x){return /bn[-_]BD/i.test(x.lang)})||v[0]||null}
 function split(t){var runs=[],cur=null,i,c,k;
  for(i=0;i<t.length;i++){c=t[i];k=BNRE.test(c)?'bn':/[A-Za-z0-9]/.test(c)?'en':null;
   if(!cur){cur={l:k||'en',t:''};runs.push(cur)}
   else if(k&&k!==cur.l){cur={l:k,t:''};runs.push(cur)}
   cur.t+=c}
  var out=[];runs.forEach(function(r){if(r.l==='bn'){r.t.split(/(?<=[\u0964?!:])\s*/).forEach(function(x){out.push({l:'bn',t:x})})}else out.push(r)});return out.filter(function(r){return /[A-Za-z0-9\u0980-\u09FF]/.test(r.t)})}
 ss.speak=function(u){
  if(mode!=='bn'||!BNRE.test(u.text))return origSpeak(u);
  var g=gen,parts=split(u.text),i=0,bv=bnVoice();
  function next(){
   if(g!==gen)return;
   if(i>=parts.length){if(typeof u.onend==='function')u.onend({});return}
   var p=parts[i++],x=new SpeechSynthesisUtterance(p.t);x.rate=u.rate;
   if(p.l==='bn'){x.lang='bn-BD';if(bv)x.voice=bv}else{x.lang=u.lang||'en-US';if(u.voice)x.voice=u.voice}
   x.onend=next;x.onerror=function(e){if(e&&(e.error==='canceled'||e.error==='interrupted'))return;next()};
   origSpeak(x)}
  next()};
 function setMode(m){
  if(m===mode)return;
  if(typeof playing!=='undefined'&&playing&&typeof pause==='function')pause();else gen++;
  mode=m;N.splice.apply(N,[0,N.length].concat(m==='bn'?BN:EN));
  if(capEl)capEl.textContent=m==='bn'?hintBN:hintEN;
  try{localStorage.setItem('amieLessonLang',m)}catch(e){}
  paint()}
 var bE,bB;
 function paint(){if(!bE)return;bE.setAttribute('aria-pressed',mode==='en');bB.setAttribute('aria-pressed',mode==='bn')}
 function build(){
  var host=document.querySelector('.voice');if(!host||document.getElementById('lgsw'))return;
  var st=document.createElement('style');
  st.textContent='#lgsw{display:inline-flex;border:1px solid var(--line);border-radius:8px;overflow:hidden;margin-left:10px;vertical-align:middle}#lgsw button{border:0;border-radius:0;margin:0;padding:7px 12px;background:var(--card);color:var(--ink);font:600 13px system-ui,sans-serif;cursor:pointer}#lgsw button[aria-pressed=true]{background:var(--wire);color:#fff}';
  document.head.appendChild(st);
  var w=document.createElement('span');w.id='lgsw';w.setAttribute('role','group');w.setAttribute('aria-label','Teacher language');
  bE=document.createElement('button');bE.type='button';bE.textContent='English';
  bB=document.createElement('button');bB.type='button';bB.textContent='\u09ac\u09be\u0982\u09b2\u09be';
  bE.onclick=function(){setMode('en')};bB.onclick=function(){setMode('bn')};
  w.appendChild(bE);w.appendChild(bB);host.appendChild(w);paint();
  var saved='en';try{saved=localStorage.getItem('amieLessonLang')||'en'}catch(e){}
  if(saved==='bn')setMode('bn')}
 setTimeout(build,0);
 if(document.readyState!=='complete')addEventListener('load',build)
})();
