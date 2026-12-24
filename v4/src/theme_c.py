# Theme C: Glitch / Signal. Black, RGB-split name, live hex rail, numbered sections, stabilize switch.
TITLE = f"RiVeR // {NAME}"

CSS = """
:root{--r:#ff003c;--g:#00ff9c;--b:#0075ff;--line:#262626;--dim:#8d8d8d}
html{scroll-behavior:smooth}
body{background:#000;color:#e8e8e8;font:15px/1.7 "SFMono-Regular",Consolas,Menlo,"Courier New",monospace}
.rail{position:fixed;inset:0 auto 0 0;width:190px;border-right:1px solid var(--line);padding:12px;font-size:11px;line-height:16px;color:#555;overflow:hidden;white-space:pre}
.wrap{margin-left:190px}
.bar{position:sticky;top:0;z-index:5;display:flex;gap:18px;align-items:center;padding:10px 30px;background:#000e;border-bottom:1px solid var(--line);font-size:12px;letter-spacing:.08em}
.bar a{text-decoration:none;color:var(--dim)}.bar a:hover{color:#fff}
.bar button{margin-left:auto;font:inherit;background:none;color:#fff;border:1px solid var(--line);padding:5px 12px;cursor:pointer}
main{padding:0 30px 30px;max-width:1100px}
.live{color:var(--dim);font-size:12px;letter-spacing:.15em;margin-top:40px;text-transform:uppercase}
.live::before{content:"";display:inline-block;width:8px;height:8px;background:var(--r);margin-right:8px;animation:blink 1s steps(2) infinite}
@keyframes blink{50%{opacity:0}}
h1,h2{font-family:"Arial Black",Impact,system-ui,sans-serif;font-weight:900;text-transform:uppercase;line-height:.95}
h1{font-size:clamp(3.4rem,13vw,9.5rem);letter-spacing:-.03em;margin:20px 0;position:relative;text-shadow:-2px 0 var(--r),2px 0 var(--b)}
h1 span{display:block}h1 span+span{text-align:right}
h1::before,h1::after{content:attr(data-text);position:absolute;inset:0;opacity:0;white-space:pre;text-align:left;pointer-events:none}
h1::before{color:var(--r);animation:slice 3s steps(1) infinite}
h1::after{color:var(--g);animation:slice 2.3s .7s steps(1) infinite}
@keyframes slice{0%,90%{opacity:0}91%{opacity:.8;transform:translate(-8px);clip-path:inset(12% 0 68% 0)}
  94%{opacity:.8;transform:translate(9px);clip-path:inset(56% 0 20% 0)}97%{opacity:0}}
.id{display:flex;gap:18px;align-items:center;flex-wrap:wrap}
.id img{width:110px;height:110px;border:1px solid var(--line);box-shadow:-4px 0 var(--r),4px 0 var(--b)}
.id p{max-width:46ch}
.banner{position:relative;margin:30px 0;border:1px solid var(--line);overflow:hidden}
.banner img{width:100%;height:clamp(180px,36vw,380px);object-fit:cover;object-position:38% 65%;filter:saturate(1.3) contrast(1.1)}
.banner::after{content:"";position:absolute;inset:0;background:repeating-linear-gradient(transparent 0 2px,#0008 2px 4px)}
.banner:hover img{animation:shake .25s steps(2) infinite}
@keyframes shake{25%{transform:translate(-5px);filter:hue-rotate(90deg)}75%{transform:translate(5px);filter:hue-rotate(-60deg)}}
.social{display:grid;grid-template-columns:repeat(3,1fr);border-block:1px solid var(--line)}
.social a{display:flex;gap:12px;align-items:center;padding:16px 8px;text-decoration:none}
.social a:hover{background:#111;box-shadow:inset 3px 0 var(--g)}
.social span{display:flex;flex-direction:column;line-height:1.3}.social small{color:var(--dim)}
section{padding-top:70px;scroll-margin-top:30px}
h2{font-size:clamp(2rem,7vw,3.6rem);display:flex;align-items:baseline;gap:18px;border-bottom:1px solid var(--line);padding-bottom:14px;margin-bottom:18px}
h2 i{font:normal 12px monospace;color:var(--g)}
.day li::before{color:var(--g)}
.day a{color:var(--g)}
.row{display:grid;grid-template-columns:1.2fr 1.5fr 1fr;gap:6px 18px;border-bottom:1px solid var(--line);padding:14px 0}
.row p{margin:0;color:var(--dim)}.row small{text-align:right;color:var(--g)}
.files{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.proj{display:block;text-decoration:none;border:1px solid var(--line);padding:18px}
.proj:hover{border-color:var(--g);box-shadow:-3px 0 var(--r),3px 0 var(--b)}
.proj p{color:var(--dim)}
footer{color:var(--dim);font-size:12px;padding:60px 0 10px}
.stable *,.stable *::before,.stable *::after{animation:none!important;text-shadow:none!important}
@media (max-width:820px){.rail{display:none}.wrap{margin:0}.bar{padding:10px 16px;gap:10px;font-size:11px}.bar .opt{display:none}main{padding:0 16px 20px}
  .social,.files,.row{grid-template-columns:1fr}.row small{text-align:left}}
"""


def head(n, t):
    return f"<h2><i>{n}</i>{t}</h2>"


BODY = f"""
<aside class="rail" id="hex" aria-hidden="true"></aside>
<div class="wrap">
  <nav class="bar" aria-label="Sections"><b>RiVeR</b><a href="#about">ABOUT</a><a href="#exp">EXPERIENCE</a><a href="#work">WORK</a><a class="opt" href="#links">LINKS</a>
    <button type="button" id="stab" aria-pressed="false">STABILIZE</button></nav>
  <main>
    <p class="live">live feed · {ALIAS}</p>
    <h1 data-text="Raghav&#10;Rathi"><span>Raghav</span><span>Rathi</span></h1>
    <div class="id"><img src="{AV}" alt="{NAME}'s profile picture"><p>{TAG}</p></div>
    <div class="banner"><img src="{BN}" alt="Kame House on a tiny island"></div>
    <div id="links">{social()}</div>
    <section id="about">{head("01", "About")}{about()}</section>
    <section id="exp">{head("02", "Experience")}{experience()}</section>
    <section>{head("03", "Education")}{education()}</section>
    <section>{head("04", "Awards")}{achievements()}</section>
    <section id="work">{head("05", "Projects")}<div class="files">{projects()}</div></section>
    <footer>END OF SIGNAL · v4</footer>
  </main>
</div>
"""

JS = """
var hex=document.getElementById('hex'),lines=[],addr=0x4a000,still=matchMedia('(prefers-reduced-motion:reduce)').matches,paused=still;
function row(){var s=(addr+=8).toString(16).padStart(7,'0')+' ';for(var i=0;i<6;i++)s+=' '+(Math.random()*256|0).toString(16).padStart(2,'0').toUpperCase();return s}
for(var i=0;i<80;i++)lines.push(row());hex.textContent=lines.join('\\n');
setInterval(function(){if(paused||document.hidden||!hex.offsetParent&&innerWidth<821)return;lines.shift();lines.push(row());hex.textContent=lines.join('\\n')},120);
var btn=document.getElementById('stab');
btn.onclick=function(){var on=document.body.classList.toggle('stable');paused=still||on;btn.setAttribute('aria-pressed',on);btn.textContent=on?'DESTABILIZE':'STABILIZE'};
"""
