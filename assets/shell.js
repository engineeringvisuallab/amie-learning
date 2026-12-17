/* Shared header + footer for home and subject pages. */
(function(){var b=document.currentScript.getAttribute('data-base')||'',w=document.querySelector('.wrap');
var L=[['index.html','Home'],['subjects/math1/index.html','Mathematics-I'],['subjects/bfm/index.html','Fluid Mechanics'],['subjects/som/index.html','Strength of Materials'],['subjects/chem/index.html','Chemistry']];
var here=location.pathname,h=document.createElement('header');h.className='site-head';
h.innerHTML='<div class="in"><a class="logo" href="'+b+'index.html">AMIE<small>Visual Learning</small></a><nav>'+L.map(function(l){var on=here.indexOf(l[0])>-1&&l[1]!=='Home';return '<a href="'+b+l[0]+'"'+(on?' aria-current="page"':'')+'>'+l[1]+'</a>'}).join('')+'</nav></div>';
var f=document.createElement('footer');f.className='site-foot';
f.innerHTML='<div class="in"><div><b>AMIE Visual Learning</b><p>Free and open source study help for students of The Institution of Engineers, Bangladesh.</p></div><nav>'+L.map(function(l){return '<a href="'+b+l[0]+'">'+l[1]+'</a>'}).join('')+'<a href="#">Back to top</a></nav></div>';
document.body.insertBefore(h,w);document.body.appendChild(f)})();
