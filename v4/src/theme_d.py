# Theme D: Bento. Rounded tiles: identity, IST clock, banner, numbers, about, links, projects.
TITLE = f"{NAME} · RiVeR"

CSS = """
:root{--bg:#f4f4f6;--card:#fff;--ink:#1d1d1f;--dim:#6e6e73;--lime:#c6f432;--navy:#1d1f3d;--orange:#ff8a3d}
body{background:var(--bg);color:var(--ink);font:15px/1.55 Inter,system-ui,-apple-system,"Segoe UI",sans-serif;padding:16px}
.grid{max-width:1240px;margin:0 auto;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px}
.t{background:var(--card);border-radius:24px;padding:24px;box-shadow:0 1px 2px #0000000d,0 8px 24px #0000000a;
  animation:rise .45s both;transition:transform .18s,box-shadow .18s;min-width:0}
.t:hover{transform:translateY(-3px);box-shadow:0 14px 34px #00000018}
@keyframes rise{from{opacity:0;translate:0 16px}}
.t:nth-child(2){animation-delay:.05s}.t:nth-child(3){animation-delay:.1s}.t:nth-child(4){animation-delay:.15s}
.w2{grid-column:span 2}.w4{grid-column:span 4}.h2{grid-row:span 2}
h1{font-size:clamp(2.2rem,5vw,3.4rem);letter-spacing:-.045em;line-height:1.05;margin-top:14px}
h2{font-size:.82rem;font-weight:600;color:var(--dim);margin-bottom:10px}
.av{width:84px;height:84px;border-radius:22px}
.alias{font-size:1.25rem;font-weight:700;color:var(--dim)}
.tag{font-weight:600;font-size:1.05rem}
.tag mark{background:linear-gradient(transparent 62%,var(--lime) 0);color:inherit}
.banner{padding:0;overflow:hidden;min-height:230px;position:relative}
.banner img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:38% 65%;transition:transform .6s}
.banner:hover img{transform:scale(1.07)}
.big{font-size:2.1rem;font-weight:800;letter-spacing:-.04em;line-height:1.1}
.clock{background:var(--navy);color:#fff}.clock h2{color:#ffffff99}
.now{background:var(--lime)}.now h2{color:#33400a}
.social{display:contents}
.social a{display:flex;flex-direction:column;justify-content:space-between;gap:28px;text-decoration:none;background:var(--card);border-radius:24px;padding:22px;transition:transform .18s;min-width:0}
.social a:hover{transform:translateY(-4px) rotate(-1deg)}
.social a:nth-child(1){background:#000;color:#fff}
.social a:nth-child(2){background:#24292f;color:#fff}
.social a:nth-child(3){background:#0a66c2;color:#fff}
.social .ico{width:34px;height:34px}
.social span{display:flex;flex-direction:column}.social small{opacity:.75}
.row{padding:10px 0;border-top:1px solid #eee}.row:first-of-type{border:0;padding-top:0}
.row p{margin:0;color:var(--dim)}.row small{color:var(--dim)}
.proj{display:block;text-decoration:none;color:inherit}.proj p{color:var(--dim)}
.p1{background:#e9f9d0}.p2{background:#ffe6d6}.p3{background:#e5e6ff}
footer{text-align:center;color:var(--dim);padding:24px}
@media (max-width:900px){.grid{grid-template-columns:repeat(2,minmax(0,1fr))}.w4{grid-column:span 2}.h2{grid-row:auto}}
@media (max-width:560px){.grid{grid-template-columns:minmax(0,1fr)}.w2,.w4{grid-column:auto}.social a{flex-direction:row;align-items:center;gap:16px}}
"""

_tag_a, _tag_b = TAG.split(" ~~ ")
_proj = "".join(f'<div class="t p{i}">{a(u, f"<h2>Project 0{i}</h2><h3>{n} ↗</h3><p>{d}</p>", "proj")}</div>'
                for i, (n, d, u) in enumerate(PROJECTS, 1))
BODY = f"""
<main class="grid">
  <div class="t w2 h2"><img class="av" src="{AV}" alt="{NAME}'s profile picture"><h1>{NAME}</h1><p class="alias">{ALIAS}</p>
    <p class="tag">{_tag_a} ~~ <mark>{_tag_b}</mark></p></div>
  <div class="t w2 banner"><img src="{BN}" alt="Kame House on a tiny island"></div>
  <div class="t clock"><h2>My time (India)</h2><div class="big" id="clock">--:--</div><p id="date"></p></div>
  <div class="t now"><h2>At current role</h2><div class="big"><span data-since="2025-6"></span></div><p>and counting</p></div>
  <div class="t w2 h2"><h2>About</h2>{about()}</div>
  <div class="t w2"><h2>Experience</h2>{experience()}</div>
  <div class="t"><h2>Education</h2>{education()}</div>
  <div class="t"><h2>Achievements</h2>{achievements()}</div>
  {social()}
  <div class="t now"><h2>Say hi</h2><div class="big">Find me online</div></div>
  {_proj}
  <div class="t"><h2>More code</h2>{a("https://github.com/withrvr?tab=repositories", "<h3>All repositories ↗</h3><p>The rest lives on GitHub</p>", "proj")}</div>
</main>
<footer>v4 · {ALIAS}</footer>
"""

JS = """
function tick(){var d=new Date(),o={timeZone:'Asia/Kolkata'};
  document.getElementById('clock').textContent=d.toLocaleTimeString('en-GB',Object.assign({hour:'2-digit',minute:'2-digit'},o));
  document.getElementById('date').textContent=d.toLocaleDateString('en-GB',Object.assign({weekday:'long',day:'numeric',month:'short'},o));}
tick();setInterval(tick,10000);
"""
