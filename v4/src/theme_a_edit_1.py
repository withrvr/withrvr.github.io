# Theme A, edit 1: Kame House as a wide, loose grid. Little scrolling, cards sit up and down, mouse tilt and sparks.
TITLE = f"{NAME} · RiVeR"

CSS = """
:root{--sun:#ffc93c;--orange:#f26b1d;--ink:#14224a;--paper:#fff8ea}
body{font:15px/1.55 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);min-height:100vh;overflow-x:hidden;
  background:#12306e;padding:clamp(10px,1.6vw,24px)}
body::before{content:"";position:fixed;inset:0;z-index:-1;background:linear-gradient(180deg,#2450a8,#ef9668 38%,#ffd9a0 58%,#3a78c4 85%,#12306e)}
.grid{max-width:1560px;margin:0 auto;display:grid;grid-template-columns:repeat(12,minmax(0,1fr));gap:clamp(12px,1.4vw,20px);align-items:start}
.c{background:var(--paper);border:2px solid var(--ink);border-radius:20px;box-shadow:0 6px 0 var(--ink);padding:16px 18px;position:relative;min-width:0;
  transform:perspective(900px) rotateX(var(--rx,0deg)) rotateY(var(--ry,0deg)) rotate(var(--r,0deg));transition:transform .18s,box-shadow .18s;animation:pop .4s both}
.c::after{content:"";position:absolute;inset:0;border-radius:18px;pointer-events:none;opacity:0;transition:opacity .25s;
  background:radial-gradient(260px circle at var(--mx,50%) var(--my,50%),#ffc93c45,transparent 60%)}
.c:hover{box-shadow:0 14px 26px #14224a66;z-index:2}.c:hover::after{opacity:1}
@keyframes pop{from{opacity:0;translate:0 22px}}
h2{font-size:.95rem;text-transform:uppercase;letter-spacing:.1em;display:flex;align-items:center;gap:8px;margin-bottom:6px}
h2::before{content:"";width:14px;height:14px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff6c0,var(--sun) 40%,var(--orange));animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{50%{transform:scale(1.3);box-shadow:0 0 12px var(--sun)}}

.hero{grid-column:1/-1;display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);padding:0;overflow:hidden;min-height:330px}
.who{padding:22px;text-align:center;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:10px}
.aura{width:112px;height:112px;border-radius:50%;position:relative}
.aura::before{content:"";position:absolute;inset:-8px;border-radius:50%;background:conic-gradient(var(--sun),var(--orange),#fff27a,var(--sun));filter:blur(6px);animation:spin 3s linear infinite}
.aura img{position:relative;width:100%;height:100%;border-radius:50%;border:4px solid var(--paper)}
@keyframes spin{to{transform:rotate(360deg)}}
h1{font-size:clamp(2.1rem,4.4vw,3.6rem);font-weight:900;line-height:1.05;color:var(--ink);text-shadow:3px 3px 0 var(--sun)}
.alias{background:var(--ink);color:var(--sun);padding:2px 14px;border-radius:99px;font-weight:700}
.tag{display:flex;flex-direction:column;align-items:center;gap:2px;font-weight:800;text-wrap:balance}
.tag span:first-child{font-size:1.15rem;color:var(--orange)}
.social{display:flex;gap:10px;flex-wrap:wrap;justify-content:center}
.social a{width:46px;height:46px;display:grid;place-items:center;border:2px solid var(--ink);border-radius:14px;background:#fff;box-shadow:0 3px 0 var(--ink);transition:transform .15s,background .15s}
.social a:hover{transform:translateY(-5px) rotate(-6deg);background:var(--sun)}
.social span{display:none}
.scene{position:relative;min-height:240px;overflow:hidden}
.scene img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:38% 65%;scale:1.06;translate:var(--px,0) var(--py,0);transition:translate .2s}
.trail{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.trail path{fill:none;stroke:#fff27a;stroke-width:5;stroke-linecap:round;stroke-dasharray:140 900;filter:drop-shadow(0 0 8px #ffc400);animation:fly 3s cubic-bezier(.4,0,.3,1) infinite}
@keyframes fly{from{stroke-dashoffset:140}to{stroke-dashoffset:-1040}}

.about{grid-column:1/-1;--r:-.3deg}
.two{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:0 36px}
.about p{margin:4px 0}.about .day li{padding-top:0;padding-bottom:0}
.sec{grid-column:1/-1;margin-top:4px}
.sec>h2{color:#fff;text-shadow:0 2px 0 var(--ink)}
.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr));gap:clamp(12px,1.4vw,20px);align-items:start}
.cols .c:nth-child(1){--r:-1.2deg}.cols .c:nth-child(2){--r:.9deg;margin-top:18px}.cols .c:nth-child(3){--r:-.5deg;margin-top:6px}
a.c{display:block;text-decoration:none}
a.c small{display:inline-block;background:var(--ink);color:var(--sun);border-radius:99px;padding:0 10px;margin:4px 0;font-weight:700;font-size:.72rem}
.c p{margin:4px 0 0}
.exp{grid-column:span 8;--r:.3deg}.edu{grid-column:span 4;--r:-.8deg;margin-top:22px}
.line{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;margin-top:24px}
.line li{position:relative;border-top:4px solid var(--sun);padding-top:24px}
.line i{position:absolute;top:-18px;left:0;width:34px;height:34px;border-radius:50%;background:var(--ink);color:var(--sun);display:grid;place-items:center;font:800 .72rem system-ui;border:2px solid var(--paper)}
.line h3{line-height:1.25}.line p{margin:2px 0}.line small{display:block;opacity:.7}
.row{padding:6px 0}.row p{margin:0}.row small{opacity:.7}
.spark{position:fixed;width:8px;height:8px;border-radius:50%;pointer-events:none;background:#fff27a;box-shadow:0 0 10px 3px #ffb300;z-index:9;animation:fade .6s forwards}
@keyframes fade{to{opacity:0;transform:translateY(14px) scale(.2)}}
@media (max-width:1100px){.exp,.edu{grid-column:1/-1}.edu{margin-top:0}}
@media (max-width:760px){.hero{grid-template-columns:minmax(0,1fr)}.scene{order:-1;min-height:190px}.line{grid-template-columns:minmax(0,1fr);gap:18px;margin-top:20px}
  .c{--r:0deg!important}.cols .c{margin-top:0!important}}
"""

_t1, _t2 = TAG.split(" ~~ ")
_ach = "".join(f'<a class="c" href="{u}" target="_blank" rel="noopener noreferrer"><h3>{t} ↗</h3><p>{d}</p></a>' for t, d, u in ACHIEVEMENTS)
_work = "".join(f'<a class="c" href="{u}" target="_blank" rel="noopener noreferrer"><h3>{n} ↗</h3><small>{tg}</small><p>{d}</p></a>' for _, n, tg, d, u in WORK)
BODY = f"""
<main class="grid">
  <header class="c hero">
    <div class="who">
      <div class="aura"><img src="{AV}" alt="{NAME}'s profile picture"></div>
      <h1>{NAME}</h1><div class="alias">{ALIAS}</div>
      <p class="tag"><span>{_t1} ~~</span><span>{_t2}</span></p>
      <nav class="social" aria-label="Contact">{icon_links()}</nav>
    </div>
    <div class="scene"><img src="{BN}" alt="Kame House on a tiny island">
      <svg class="trail" viewBox="0 0 800 450" preserveAspectRatio="none" aria-hidden="true"><path d="M-60 190C120 130 420 70 600 110S700 210 500 260 300 330 860 300"/></svg></div>
  </header>
  <section class="c about"><h2>About</h2><div class="two">
    <div><p><b>A normal day looks like</b></p><ul class="day">{"".join(f"<li>{linkify(d)}</li>" for d in DAY)}</ul></div>
    <div><p>{BY_TITLE}</p><p>{THANKS}</p></div></div></section>
  <section class="sec"><h2>Achievements</h2><div class="cols">{_ach}</div></section>
  <section class="sec"><h2>Projects</h2><div class="cols">{_work}</div></section>
  <section class="c exp"><h2>Experience</h2>{jobs()}</section>
  <section class="c edu"><h2>Education</h2>{education()}</section>
</main>
"""

JS = """
if(matchMedia('(hover:hover) and (pointer:fine)').matches&&!matchMedia('(prefers-reduced-motion:reduce)').matches){
  document.querySelectorAll('.c').forEach(function(c){
    c.addEventListener('pointermove',function(e){var r=c.getBoundingClientRect(),x=(e.clientX-r.left)/r.width,y=(e.clientY-r.top)/r.height,k=r.width>600?2:8;
      c.style.setProperty('--mx',x*100+'%');c.style.setProperty('--my',y*100+'%');c.style.setProperty('--ry',(x-.5)*k+'deg');c.style.setProperty('--rx',(.5-y)*k+'deg');
      if(c.classList.contains('hero')){c.style.setProperty('--px',(.5-x)*16+'px');c.style.setProperty('--py',(.5-y)*10+'px')}});
    c.addEventListener('pointerleave',function(){c.style.setProperty('--rx','0deg');c.style.setProperty('--ry','0deg')});
  });
  var last=0;addEventListener('pointermove',function(e){if(e.timeStamp-last<45)return;last=e.timeStamp;
    var s=document.createElement('i');s.className='spark';s.style.left=e.clientX+6+'px';s.style.top=e.clientY+8+'px';document.body.appendChild(s);setTimeout(function(){s.remove()},600)});
}
"""
