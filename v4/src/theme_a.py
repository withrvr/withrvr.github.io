# Theme A: Kame House. Sunset sky, sea, a golden trail that flies across, ki aura around the avatar.
TITLE = f"{NAME} · RiVeR"

CSS = """
:root{--sky:#1c3f8f;--sea:#12306e;--sun:#ffc93c;--orange:#f26b1d;--pink:#f7a8b8;--ink:#14224a;--paper:#fff8ea}
html{scroll-behavior:smooth}
body{font:16px/1.6 system-ui,-apple-system,"Segoe UI",sans-serif;color:var(--ink);
  background:linear-gradient(180deg,#2450a8 0,#f39a6b 520px,#ffd9a0 800px,#2a63b8 1300px,var(--sea) 100%);min-height:100vh}
.hero{position:relative;overflow:hidden}
.hero>img{width:100%;height:clamp(230px,56vw,600px);object-fit:cover;object-position:38% 65%;
  -webkit-mask-image:linear-gradient(#000 82%,transparent);mask-image:linear-gradient(#000 82%,transparent)}
.trail{position:absolute;inset:0;width:100%;height:100%;pointer-events:none}
.trail path{fill:none;stroke:#fff27a;stroke-width:5;stroke-linecap:round;stroke-dasharray:140 900;
  filter:drop-shadow(0 0 8px #ffc400);animation:fly 3.2s cubic-bezier(.4,0,.3,1) infinite}
@keyframes fly{from{stroke-dashoffset:140}to{stroke-dashoffset:-1040}}
main{max-width:760px;margin:0 auto;padding:0 16px 40px;position:relative}
header{text-align:center;margin-top:-72px}
.aura{width:144px;height:144px;margin:0 auto;border-radius:50%;position:relative}
.aura::before{content:"";position:absolute;inset:-9px;border-radius:50%;
  background:conic-gradient(var(--sun),var(--orange),#fff27a,var(--sun));filter:blur(7px);animation:spin 3s linear infinite}
.aura img{position:relative;width:100%;height:100%;border-radius:50%;border:4px solid var(--paper);animation:bob 3s ease-in-out infinite}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes bob{50%{transform:translateY(-6px)}}
h1{font-size:clamp(2.2rem,9vw,3.6rem);font-weight:900;letter-spacing:-.02em;color:#fff;line-height:1.1;margin-top:14px;
  text-shadow:3px 3px 0 var(--orange),6px 6px 0 var(--ink)}
.alias{display:inline-block;background:var(--ink);color:var(--sun);padding:2px 14px;border-radius:99px;font-weight:700;margin-top:14px}
.tag{font-weight:700;margin:10px auto;max-width:34ch}
.social{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:18px 0}
.social a{display:flex;align-items:center;justify-content:center;gap:10px;background:var(--paper);text-decoration:none;
  border:2px solid var(--ink);border-radius:14px;padding:10px;box-shadow:0 4px 0 var(--ink);transition:transform .12s,box-shadow .12s}
.social a:hover{transform:translateY(-4px);box-shadow:0 8px 0 var(--ink)}
.social span{display:flex;flex-direction:column;text-align:left;line-height:1.2}
.social small{font-size:.72rem;opacity:.7}
section{background:var(--paper);border:2px solid var(--ink);border-radius:18px;box-shadow:0 6px 0 var(--ink);padding:20px;margin:22px 0}
h2{font-size:1.15rem;text-transform:uppercase;letter-spacing:.08em;display:flex;align-items:center;gap:10px;margin-bottom:10px}
h2::before{content:"";width:16px;height:16px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#fff6c0,var(--sun) 40%,var(--orange));
  box-shadow:0 0 10px var(--sun);animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{50%{transform:scale(1.3)}}
.row{padding:8px 0;border-top:1px dashed #14224a40}
.row:first-of-type{border:0}
.row p{margin:0}
.row small{opacity:.7}
.proj{display:block;text-decoration:none;border:2px solid var(--ink);border-radius:12px;padding:12px;margin:10px 0;
  transition:transform .12s,background .12s}
.proj:hover{transform:translateX(6px);background:#ffefc2}
.proj p{margin:0;opacity:.8}
.js section{opacity:0;transform:translateY(24px);transition:opacity .35s,transform .35s}
.js section.in{opacity:1;transform:none}
footer{text-align:center;color:#fff;padding:10px 0 30px}
.waves{display:block;width:200%;height:40px;animation:drift 7s linear infinite}
@keyframes drift{to{transform:translateX(-50%)}}
.sea{overflow:hidden}
@media (max-width:560px){.social{grid-template-columns:1fr}.social a{justify-content:flex-start;padding:10px 18px}}
"""

WAVE = "M0 20" + "q75 -18 150 0t150 0" * 8 + "V40H0Z"
BODY = f"""
<div class="hero">
  <img src="{BN}" alt="Kame House on a tiny island under a sunset sky">
  <svg class="trail" viewBox="0 0 800 450" preserveAspectRatio="none" aria-hidden="true">
    <path d="M-60 190C120 130 420 70 600 110S700 210 500 260 300 330 860 300"/></svg>
</div>
<main>
  <header>
    <div class="aura"><img src="{AV}" alt="{NAME}'s profile picture"></div>
    <h1>{NAME}</h1>
    <div class="alias">{ALIAS}</div>
    <p class="tag">{TAG}</p>
    {social()}
  </header>
  <section><h2>About</h2>{about()}</section>
  <section><h2>Experience</h2>{experience()}</section>
  <section><h2>Education</h2>{education()}</section>
  <section><h2>Achievements</h2>{achievements()}</section>
  <section><h2>Projects</h2>{projects()}</section>
</main>
<div class="sea" aria-hidden="true"><svg class="waves" viewBox="0 0 2400 40" preserveAspectRatio="none"><path fill="#0d2458" d="{WAVE}"/></svg></div>
<footer>v4 · {ALIAS}</footer>
"""

JS = """
if('IntersectionObserver' in window){
  document.documentElement.classList.add('js');
  var io=new IntersectionObserver(function(es){es.forEach(function(x){if(x.isIntersecting){x.target.classList.add('in');io.unobserve(x.target)}})},{threshold:.05});
  document.querySelectorAll('section').forEach(function(s){io.observe(s)});
}
"""
