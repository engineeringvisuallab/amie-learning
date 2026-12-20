/* English / Bangla teacher voice for a lesson (opt-in, default English).
   A lesson that has a Bangla version loads, before this file, its own narration_bn.js which sets window.AMIEBN (one string per step,
   same number of steps as N). Bangla text may contain English technical words in Latin letters.
   How it works: in Bangla mode N[] is replaced by the Bangla text (captions + timing), and speechSynthesis.speak() is wrapped:
   each Bangla part is spoken with a Bangla voice and each English part with the lesson's English voice, one after the other.
   The answer board (exam script) always stays English. */
(function(){
 var ss=window.speechSynthesis;
 if(!ss||typeof N==='undefined'||!window.AMIEBN||window.AMIEBN.length!==N.length)return;
 var BN=window.AMIEBN.slice(),EN=N.slice(),capEl=document.getElementById('cap'),hintEN=capEl?capEl.textContent:'',
  hintBN='Play \u099a\u09be\u09aa\u09cb\u0964 \u098f\u0995\u099c\u09a8 teacher \u09aa\u09cd\u09b0\u09a4\u09bf\u099f\u09bf step \u09ac\u09be\u0982\u09b2\u09be \u0986\u09b0 English \u09ae\u09bf\u09b2\u09bf\u09af\u09bc\u09c7 \u09ac\u09c1\u099d\u09bf\u09af\u09bc\u09c7 \u09a6\u09c7\u09ac\u09c7\u09a8, \u09b8\u09be\u09a5\u09c7 \u099b\u09ac\u09bf \u0986\u09b0 solution \u09a7\u09be\u09aa\u09c7 \u09a7\u09be\u09aa\u09c7 \u0986\u09b8\u09ac\u09c7\u0964',
  mode='en',gen=0,origSpeak=ss.speak.bind(ss),origCancel=ss.cancel.bind(ss);
 var BNRE=/[\u0980-\u09FF\u0964\u0965]/;
 ss.cancel=function(){gen++;return origCancel()};
 function bnVoice(){var v=ss.getVoices().filter(function(x){return /^bn/i.test(x.lang)});return v.find(function(x){return /bn[-_]BD/i.test(x.lang)})||v[0]||null}
 function split(t){var runs=[],cur=null,i,c,k;
  for(i=0;i<t.length;i++){c=t[i];k=BNRE.test(c)?'bn':/[A-Za-z0-9]/.test(c)?'en':null;
   if(!cur){cur={l:k||'en',t:''};runs.push(cur)}
   else if(k&&k!==cur.l){cur={l:k,t:''};runs.push(cur)}
   cur.t+=c}
  return runs.filter(function(r){return /[A-Za-z0-9\u0980-\u09FF]/.test(r.t)})}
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
