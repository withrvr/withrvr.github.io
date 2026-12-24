# Theme B: Sketchbook. A spiral-bound book you flip through: cover, about, experience, work, contact.
TITLE = f"{NAME} · sketchbook"

CSS = """
:root{--ink:#3a2a18;--paper:#fbf8f0;--card:#c6a374;--red:#d4574a}
body{font:16px/1.6 "Segoe Print","Bradley Hand",Georgia,serif;color:var(--ink);background:#ddd5c6;
  height:100vh;height:100dvh;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px;padding:10px;overflow:hidden}
.note{font-size:.85rem;opacity:.7;text-align:center;transform:rotate(-1deg)}
.book{position:relative;width:min(880px,100% - 34px);flex:1;max-height:700px;perspective:2000px;margin-left:14px}
.rings{position:absolute;left:-16px;top:14px;bottom:14px;width:34px;z-index:20;pointer-events:none;
  background:repeating-linear-gradient(180deg,transparent 0 16px,#777 16px 19px,#ddd 19px 21px,transparent 21px 28px)}
.page{position:absolute;inset:0;background:var(--paper) repeating-linear-gradient(180deg,transparent 0 31px,#b9cfe066 31px 32px) local;
  border-radius:4px 14px 14px 4px;box-shadow:0 8px 24px #0003;transform-origin:left center;backface-visibility:hidden;
  transition:transform .55s ease,visibility 0s linear .55s;overflow-y:auto;padding:30px clamp(20px,5vw,56px)}
.page{transition:transform .55s ease}
.page.turned{transform:rotateY(-105deg);opacity:0;visibility:hidden;transition:transform .55s ease,opacity .2s .35s,visibility 0s .55s}
.cover{background:var(--card) radial-gradient(#0000000f 1px,transparent 1px) 0 0/7px 7px;display:flex;flex-direction:column;
  align-items:center;justify-content:center;text-align:center;gap:14px}
.photo{background:#fff;padding:10px 10px 30px;box-shadow:0 6px 16px #0004;transform:rotate(-4deg);position:relative;width:170px;flex:none}
.photo::before,.wide::before{content:"";position:absolute;top:-12px;left:50%;width:80px;height:24px;margin-left:-40px;background:#fff3a6cc;transform:rotate(3deg)}
.label{background:var(--paper);padding:14px 24px;transform:rotate(1deg);box-shadow:0 3px 8px #0003;max-width:460px}
h1{font-size:clamp(2rem,8vw,3.2rem);font-weight:400;line-height:1.15}
h2{font-weight:400;font-size:1.8rem;display:inline-block;margin-bottom:14px;border-bottom:3px solid var(--red);border-radius:0 0 60% 40%/0 0 8px 6px}
h2+h2{display:block}
.wide{position:relative;background:#fff;padding:8px;box-shadow:0 5px 14px #0003;transform:rotate(1.2deg);margin:6px 0 22px;flex:none}
.wide img{width:100%;height:clamp(110px,22vh,190px);object-fit:cover;object-position:35% 65%}
.row{margin-bottom:14px}
.row p{margin:0}
.row small{font:.8rem "Courier New",monospace}
.cols{display:grid;grid-template-columns:1fr 1fr;gap:0 30px}
.proj{display:block;text-decoration:none;background:#fff4a8;padding:12px 16px;margin:0 0 14px;box-shadow:2px 4px 8px #0002;transform:rotate(-1deg);transition:transform .15s}
.proj:nth-of-type(2n){background:#f8d9d3;transform:rotate(1deg)}
.proj:nth-of-type(3n){background:#dae8f5}
.proj:hover{transform:rotate(0) scale(1.02)}
.proj p{margin:0}
.social{display:flex;flex-direction:column;gap:14px;max-width:360px}
.social a{display:flex;align-items:center;gap:14px;text-decoration:none;background:#fff;border:2px solid var(--ink);padding:10px 16px;
  border-radius:255px 15px 225px 15px/15px 225px 15px 255px;transition:transform .15s}
.social a:hover{transform:rotate(-2deg)}
.social span{display:flex;flex-direction:column;line-height:1.3}
.tabs,.ctrl{display:flex;gap:6px;flex-wrap:wrap;justify-content:center;align-items:center}
button{font:inherit;color:inherit;cursor:pointer;border:1.5px solid var(--ink);background:var(--paper);padding:2px 12px;border-radius:10px 10px 2px 2px}
.tabs button[aria-current=true]{background:#fff3a6}
.ctrl button{border-radius:50%;width:42px;height:42px;font-size:1.3rem}
button:disabled{opacity:.3;cursor:default}
@media (max-width:640px){.cols{grid-template-columns:1fr}.note{display:none}}
"""

NAMES = ["cover", "about", "experience", "work", "contact"]
TABS = "".join(f'<button type="button" data-go="{i}">{n}</button>' for i, n in enumerate(NAMES))
BODY = f"""
<p class="note">flip the pages: tabs, arrows, ← → keys or swipe</p>
<nav class="tabs" aria-label="Pages">{TABS}</nav>
<main class="book">
  <div class="rings" aria-hidden="true"></div>
  <section class="page cover">
    <div class="photo"><img src="{AV}" alt="{NAME}'s profile picture"></div>
    <div class="label"><h1>{NAME}</h1><p>{ALIAS}</p><p><small>{TAG}</small></p></div>
    <button type="button" data-go="1">open me →</button>
  </section>
  <section class="page">
    <div class="wide"><img src="{BN}" alt="Kame House on a tiny island"></div>
    <h2>about me</h2>{about()}
  </section>
  <section class="page">
    <h2>experience</h2>{experience()}
    <h2>education</h2><div class="cols">{education()}</div>
    <h2>achievements</h2><div class="cols">{achievements()}</div>
  </section>
  <section class="page"><h2>things I made</h2>{projects()}</section>
  <section class="page"><h2>say hi</h2>{social()}<p>Daily posting lives on X, the long version of me on LinkedIn, the code on GitHub.</p></section>
</main>
<div class="ctrl"><button type="button" id="prev" aria-label="Previous page">‹</button><span id="where" aria-live="polite"></span><button type="button" id="next" aria-label="Next page">›</button></div>
"""

JS = """
var P=[].slice.call(document.querySelectorAll('.page')),N=['cover','about','experience','work','contact'],cur=0;
function go(i){
  cur=Math.max(0,Math.min(P.length-1,i));
  P.forEach(function(p,k){p.style.zIndex=P.length-k;p.classList.toggle('turned',k<cur);p.inert=k!==cur});
  document.querySelectorAll('.tabs button').forEach(function(b,k){b.setAttribute('aria-current',k===cur)});
  document.getElementById('where').textContent=N[cur]+' '+(cur+1)+'/'+P.length;
  document.getElementById('prev').disabled=!cur;document.getElementById('next').disabled=cur===P.length-1;
}
document.querySelectorAll('[data-go]').forEach(function(b){b.onclick=function(){go(+b.dataset.go)}});
document.getElementById('prev').onclick=function(){go(cur-1)};
document.getElementById('next').onclick=function(){go(cur+1)};
addEventListener('keydown',function(e){if(e.key==='ArrowRight')go(cur+1);if(e.key==='ArrowLeft')go(cur-1)});
var x,y;addEventListener('touchstart',function(e){x=e.touches[0].clientX;y=e.touches[0].clientY},{passive:true});
addEventListener('touchend',function(e){var dx=e.changedTouches[0].clientX-x,dy=e.changedTouches[0].clientY-y;
  if(Math.abs(dx)>60&&Math.abs(dx)>2*Math.abs(dy))go(cur+(dx<0?1:-1))},{passive:true});
go(0);
"""
