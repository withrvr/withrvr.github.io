# Theme D, edit 1: bento. Cursor spotlight, lift, expanding project panels, toolkit chips, carousel, magnetic mail button, flow canvas.
TITLE = f"{NAME} · RiVeR"

CSS = """
:root{--page:#f5f5f7;--ink:#1d1d1f;--dim:#6e6e73;--lime:#c3f53c;--navy:#1b1f3b;--ease:cubic-bezier(.2,.8,.2,1)}
body{background:var(--page);color:var(--ink);font:15px/1.5 -apple-system,BlinkMacSystemFont,"Segoe UI",Inter,"Helvetica Neue",Arial,sans-serif;letter-spacing:-.01em;overflow-x:hidden}
body.locked{overflow:hidden}
.wrap{width:min(1320px,100% - 32px);margin:0 auto}
.top{display:flex;align-items:center;justify-content:space-between;gap:12px;height:76px}
.me{display:flex;align-items:center;gap:10px;font-weight:650}
.me img{width:40px;height:40px;border-radius:13px}
.links{display:flex;gap:4px;padding:4px;background:#ffffffb3;border-radius:999px;box-shadow:inset 0 0 0 1px #00000012}
.links a{width:38px;height:38px;border-radius:50%;display:grid;place-items:center;transition:background .2s,color .2s,transform .3s var(--ease)}
.links a:hover{background:var(--ink);color:var(--lime);transform:translateY(-3px)}
.links span{display:none}.links .ico{width:18px;height:18px}
.bento{display:grid;gap:16px;grid-template-columns:repeat(4,minmax(0,1fr));padding-bottom:28px}
.t{position:relative;isolation:isolate;min-width:0;background:#fff;border-radius:24px;padding:22px;overflow:hidden;
  box-shadow:0 2px 6px #0000000a,0 14px 30px -18px #0000002e;transition:transform .45s var(--ease),box-shadow .45s var(--ease),opacity .6s,translate .7s var(--ease);
  --mx:-999px;--my:-999px;--spot:#c3f53c38;--rim:#8fbf12b0}
.t::before,.t::after{content:"";position:absolute;inset:0;border-radius:inherit;pointer-events:none;opacity:0;transition:opacity .4s}
.t::before{z-index:-1;background:radial-gradient(360px circle at var(--mx) var(--my),var(--spot),transparent 45%)}
.t::after{z-index:3;padding:1.5px;background:radial-gradient(260px circle at var(--mx) var(--my),var(--rim),transparent 45%);
  -webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask-composite:exclude}
.bento.spot .t::before,.bento.spot .t::after{opacity:1}
.t:hover,.t:focus-within{transform:translateY(-4px);box-shadow:0 30px 50px -22px #00000047}
.js .t{opacity:0;translate:0 18px}.js .t.in{opacity:1;translate:0 0}
.dark{background:var(--navy);color:#f5f5f7;--spot:#ffffff17;--rim:#c3f53c99}
.lbl{font-size:12.5px;font-weight:550;color:#86868b;margin-bottom:8px}.dark .lbl{color:#f5f5f78c}
.w2{grid-column:span 2}.w3{grid-column:span 3}.w4{grid-column:span 4}

.hero{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);padding:0}
.intro{padding:30px 32px;align-self:center}
h1{font-size:clamp(42px,4.8vw,66px);line-height:.95;letter-spacing:-.055em;font-weight:750}
.tag{margin:16px 0 10px;font-size:clamp(17px,1.5vw,20px);font-weight:600;line-height:1.4}
.tag span{display:block}.tag mark{background:linear-gradient(transparent 60%,var(--lime) 60% 94%,transparent 0);color:inherit}
.intro>p:last-of-type{color:var(--dim);max-width:62ch}
.shot{position:relative;min-height:300px;overflow:hidden;margin:10px;border-radius:18px}
.shot img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:38% 65%;scale:1.04;translate:var(--px,0) var(--py,0);transition:scale .8s var(--ease),translate .25s}
.hero:hover .shot img{scale:1.11}

.chips{display:flex;flex-wrap:wrap;gap:10px;margin-bottom:14px}
.chip{display:inline-flex;align-items:center;gap:8px;padding:8px 13px;border-radius:999px;background:#fff;border:1px solid #00000012;box-shadow:0 4px 12px -4px #00000033;
  font-weight:600;font-size:13.5px;cursor:grab;touch-action:none;user-select:none;animation:float 6s ease-in-out infinite;translate:var(--dx,0) var(--dy,0)}
.chip::before{content:"";width:10px;height:10px;border-radius:3px;background:var(--c)}
.chip.drag{cursor:grabbing;z-index:5;animation-play-state:paused}
@keyframes float{33%{transform:translate(3px,-5px) rotate(2deg)}66%{transform:translate(-3px,3px) rotate(-2deg)}}
.does li{color:var(--dim);font-size:13.5px;list-style:none;padding:2px 0;border-top:1px solid #0000000f}

.ach{display:flex;flex-direction:column}
.slides{display:grid;flex:1;align-items:center}
.q{grid-area:1/1;opacity:0;translate:0 14px;visibility:hidden;transition:opacity .45s,translate .55s var(--ease),visibility 0s .45s}
.q.on{opacity:1;translate:0;visibility:visible;transition:opacity .45s,translate .55s var(--ease)}
.q blockquote{font-size:clamp(19px,2vw,26px);font-weight:620;line-height:1.3;letter-spacing:-.025em}
.q blockquote::before{content:"“";color:#8fbf12}.q blockquote::after{content:"”";color:#8fbf12}
.q a{display:inline-flex;align-items:center;gap:10px;margin-top:14px;text-decoration:none;font-weight:650}
.q i{width:34px;height:34px;border-radius:50%;background:#e9f9d0;display:grid;place-items:center;font:700 12px system-ui}
.dots{display:flex;gap:6px;justify-content:flex-end}
.dots button{width:8px;height:8px;border:0;border-radius:4px;background:#d2d2d7;cursor:pointer;transition:width .4s var(--ease),background .3s}
.dots button[aria-current=true]{width:24px;background:var(--ink)}

.proj{display:flex;flex-direction:column;cursor:pointer;min-height:370px}
.proj h2{font-size:21px;letter-spacing:-.035em;line-height:1.15}
.proj .d{font-size:13.5px;margin:6px 0;opacity:.72}
.open{position:absolute;inset:0;z-index:4;background:none;border:0;cursor:pointer;border-radius:24px}
.go{position:absolute;top:18px;right:18px;width:30px;height:30px;border-radius:50%;display:grid;place-items:center;background:#80808030;transition:transform .35s var(--ease),background .3s}
.proj:hover .go{transform:rotate(45deg);background:var(--lime);color:var(--ink)}
.vis{margin-top:auto;height:150px;border-radius:16px;overflow:hidden;font:12px/1.7 ui-monospace,Menlo,Consolas,monospace;padding:12px;transition:translate .5s var(--ease)}
.proj:hover .vis{translate:0 -6px}
.v-wa{background:#e8e2d8;color:var(--ink);font-family:inherit;display:flex;flex-direction:column;gap:6px}
.v-wa b{display:block;font-weight:500;padding:6px 10px;border-radius:12px;max-width:85%;background:#fff;animation:msg 6s infinite both}
.v-wa b+b{align-self:flex-end;background:#d8fdd2;animation-delay:1.2s}.v-wa b+b+b{align-self:flex-start;background:#fff;animation-delay:2.4s}
@keyframes msg{0%{opacity:0;transform:translateY(8px) scale(.95)}8%,90%{opacity:1;transform:none}100%{opacity:0}}
.v-tr{background:#0b0d1c;color:#777fb0}.v-tr .typed{display:inline-block;overflow:hidden;white-space:nowrap;vertical-align:bottom;color:var(--lime);width:0;border-right:7px solid var(--lime);animation:type 5s steps(30) infinite}
@keyframes type{70%,100%{width:30ch}}
.v-cw{background:#fff;color:var(--ink);display:flex;align-items:flex-end;gap:8px}
.v-cw b{flex:1;border-radius:6px 6px 0 0;background:var(--navy);transform-origin:bottom;animation:grow 5s var(--ease) infinite}
.v-cw b:nth-child(2n){background:#8fbf12;animation-delay:.2s}.v-cw b:nth-child(3n){background:#8f8cff;animation-delay:.4s}
@keyframes grow{0%,100%{transform:scaleY(.12)}25%,80%{transform:none}}
.p1{background:#eafbd3}.p3{background:#e7e8ff}

.flow{padding:0;min-height:370px;background:var(--navy);color:#fff}
.flow canvas{position:absolute;inset:0;width:100%;height:100%;z-index:-1}
.flow div{position:absolute;left:22px;right:22px;bottom:20px;display:flex;flex-direction:column;align-items:flex-start;gap:12px}
.flow b{font-size:28px;line-height:1.1;letter-spacing:-.04em}
.pill{border:0;border-radius:999px;padding:9px 15px;font:600 13px inherit;cursor:pointer;background:#ffffff26;color:inherit;transition:background .2s,transform .3s var(--ease)}
.pill:hover{transform:translateY(-2px);background:#ffffff40}

.line{list-style:none;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:18px;margin-top:26px;position:relative}
.line::before{content:"";position:absolute;left:0;right:0;top:-12px;height:3px;border-radius:3px;background:linear-gradient(90deg,#8fbf12,var(--lime),#e3e3e8);transform-origin:left;transform:scaleX(0);transition:transform 1.1s var(--ease) .2s}
.in .line::before{transform:none}
.line li{padding-top:26px;position:relative}
.line i{position:absolute;top:-30px;left:0;width:38px;height:38px;border-radius:13px;background:var(--navy);color:var(--lime);display:grid;place-items:center;font:750 12px system-ui;border:3px solid #fff;transition:transform .35s var(--ease)}
.line li:hover i{transform:translateY(-4px) rotate(-8deg)}
.line h3{line-height:1.25}.line p{margin:4px 0}.line small{display:block;color:var(--dim)}

.hi{display:flex;flex-direction:column;align-items:center;justify-content:space-between;text-align:center;gap:10px}
.mag{width:124px;height:124px;border-radius:50%;background:var(--lime);color:var(--ink);display:grid;place-items:center;text-decoration:none;font-weight:700;will-change:transform;transition:transform .15s,box-shadow .3s}
.mag:hover{box-shadow:0 18px 40px -8px #c3f53cbf}
.edu{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:4px 24px}.edu .lbl{grid-column:1/-1;margin:0}.edu p,.edu small{color:var(--dim);margin:0}

.cs{position:fixed;inset:0;z-index:20;background:var(--navy);color:#f5f5f7;overflow:auto;display:grid;place-items:center;padding:24px;
  clip-path:var(--from);transition:clip-path .6s cubic-bezier(.7,0,.2,1)}
.cs[hidden]{display:none}.cs.on{clip-path:inset(0 round 0)}
.cs div{max-width:640px}.cs h2{font-size:clamp(34px,7vw,68px);letter-spacing:-.05em;line-height:1.05;overflow-wrap:anywhere}
.cs p{font-size:19px;margin:16px 0;color:#f5f5f7c0}.cs small{color:var(--lime);font-weight:700}
.cs a{display:inline-block;background:var(--lime);color:var(--ink);text-decoration:none;font-weight:700;padding:11px 20px;border-radius:999px}
.close{position:fixed;top:18px;right:18px;width:44px;height:44px;border:0;border-radius:50%;background:#ffffff26;color:#fff;font-size:22px;cursor:pointer;transition:transform .3s var(--ease),background .2s}
.close:hover{transform:rotate(90deg);background:var(--lime);color:var(--ink)}
.toast{position:fixed;left:50%;bottom:22px;transform:translate(-50%,80px);opacity:0;background:var(--ink);color:#fff;padding:10px 18px;border-radius:999px;z-index:30;transition:.4s var(--ease);pointer-events:none}
.toast.on{transform:translate(-50%,0);opacity:1}
@media (max-width:1000px){.bento{grid-template-columns:repeat(2,minmax(0,1fr))}.w4,.w3{grid-column:span 2}.hero{grid-template-columns:minmax(0,1fr)}.shot{order:-1;min-height:220px}}
@media (max-width:620px){.bento{grid-template-columns:minmax(0,1fr)}.t{grid-column:auto!important}.line{grid-template-columns:minmax(0,1fr);gap:36px;margin-top:40px}.line::before{display:none}.edu{grid-template-columns:minmax(0,1fr)}
  .me span{display:none}.proj{min-height:330px}}
@media (prefers-reduced-motion:reduce){.js .t{opacity:1;translate:none}.v-tr .typed{width:auto}.line::before{transform:none}}
"""

_t1, _t2 = TAG.split(" ~~ ")
_TOOLS = [("Python", "#3776ab"), ("FastAPI", "#009688"), ("Redis", "#d82c20"), ("MySQL", "#00758f"), ("MongoDB", "#47a248"), ("AWS", "#ff9900"),
          ("Nginx", "#009639"), ("Linux", "#1d1d1f"), ("WSL", "#4d4d4d"), ("Claude Code", "#d97757"), ("tmux", "#1bb91f"), ("Git", "#f05032"), ("LLM integration", "#8f8cff")]
_chips = "".join(f'<span class="chip" style="--c:{c};animation-delay:-{i * .45:.2f}s">{n}</span>' for i, (n, c) in enumerate(_TOOLS))
_does = "".join(f"<li>{d}</li>" for d in DAY[1:4])
_quotes = "".join(f'<div class="q"><blockquote>{d}</blockquote><a href="{u}" target="_blank" rel="noopener noreferrer"><i>{i + 1:02d}</i>{t} ↗</a></div>'
                  for i, (t, d, u) in enumerate(ACHIEVEMENTS))
_dots = "".join(f'<button type="button" aria-label="Achievement {i + 1}"></button>' for i in range(len(ACHIEVEMENTS)))
_VIS = {
    "wa": '<div class="vis v-wa" aria-hidden="true"><b>tell boss I will be late</b><b>Writing it for you…</b><b>Ready to paste ✓</b></div>',
    "tr": '<div class="vis v-tr" aria-hidden="true">$ typerush<br>mode: time · words · quote<br>&gt; <span class="typed">the quick brown fox jumps over</span><br>code · zen</div>',
    "cw": '<div class="vis v-cw" aria-hidden="true">' + "".join(f'<b style="height:{h}%"></b>' for h in (45, 70, 55, 90, 35, 75, 60)) + "</div>",
}
_cls = {"wa": "p1", "tr": "dark", "cw": "p3"}
_proj = "".join(
    f'<article class="t proj {_cls[k]}" data-url="{u}"><p class="lbl">Project · 0{i}</p><h2>{n}</h2><p class="d">{d}</p>{_VIS[k]}'
    f'<span class="go" aria-hidden="true">↗</span><button type="button" class="open" aria-label="Open {n}" data-name="{n}" data-tags="{tg}" data-desc="{d.replace("&", "&amp;")}"></button></article>'
    for i, (k, n, tg, d, u) in enumerate(WORK, 1))

BODY = f"""
<div class="wrap">
  <header class="top"><div class="me"><img src="{AV}" alt=""><span>{ALIAS}</span></div><nav class="links" aria-label="Contact">{icon_links()}</nav></header>
  <main class="bento" id="bento">
    <section class="t w4 hero"><div class="intro"><h1>{NAME}</h1><p class="tag"><span>{_t1} ~~</span><mark>{_t2}</mark></p><p>{BY_TITLE}</p></div>
      <div class="shot"><img src="{BN}" alt="Kame House on a tiny island"></div></section>
    <section class="t w2"><p class="lbl">Toolkit · drag them around</p><div class="chips">{_chips}</div><ul class="does">{_does}</ul></section>
    <section class="t w2 ach" id="ach"><p class="lbl">Achievements</p><div class="slides">{_quotes}</div><div class="dots">{_dots}</div></section>
    {_proj}
    <section class="t flow" id="flow"><canvas aria-hidden="true"></canvas><div><b>Goes with<br>the flow</b><button type="button" class="pill" id="shuffle">⇄ Shuffle</button></div></section>
    <section class="t w3"><p class="lbl">Experience</p>{jobs()}</section>
    <section class="t dark hi" id="hi"><p class="lbl">Say hi</p><a class="mag" href="mailto:{MAIL}">Mail me</a><button type="button" class="pill" id="copy">Copy address</button></section>
    <section class="t w4 edu"><p class="lbl">Education</p>{"".join(f"<div><h3>{d}</h3><p>{s}</p><small>{y}</small></div>" for d, s, y in EDUCATION)}</section>
  </main>
</div>
<div class="cs dark" id="cs" hidden role="dialog" aria-modal="true" aria-labelledby="csName"><button type="button" class="close" aria-label="Close">×</button>
  <div><small id="csTags"></small><h2 id="csName"></h2><p id="csDesc"></p><a id="csLink" target="_blank" rel="noopener noreferrer">Open on GitHub ↗</a></div></div>
<div class="toast" id="toast" role="status"></div>
"""

JS = r"""
var $=function(s){return document.querySelector(s)},$$=function(s){return [].slice.call(document.querySelectorAll(s))};
var RM=matchMedia('(prefers-reduced-motion:reduce)').matches,tiles=$$('.t'),bento=$('#bento');
/* staggered entrance */
if('IntersectionObserver' in window&&!RM){document.documentElement.classList.add('js');
  var io=new IntersectionObserver(function(es){var n=0;es.forEach(function(e){if(e.isIntersecting){e.target.style.transitionDelay=(n++*60)+'ms';e.target.classList.add('in');io.unobserve(e.target);
    setTimeout(function(){e.target.style.transitionDelay=''},1200)}})},{threshold:.06});
  tiles.forEach(function(t){io.observe(t)})}else tiles.forEach(function(t){t.classList.add('in')});
/* cursor spotlight + hero parallax */
bento.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse')return;bento.classList.add('spot');
  tiles.forEach(function(t){var r=t.getBoundingClientRect();t.style.setProperty('--mx',e.clientX-r.left+'px');t.style.setProperty('--my',e.clientY-r.top+'px')});
  if(!RM){var h=$('.hero').getBoundingClientRect();$('.shot').style.setProperty('--px',(h.left+h.width/2-e.clientX)/90+'px');$('.shot').style.setProperty('--py',(h.top+h.height/2-e.clientY)/60+'px')}});
bento.addEventListener('pointerleave',function(){bento.classList.remove('spot')});
/* draggable toolkit chips */
$$('.chip').forEach(function(c){var x=0,y=0,sx,sy,on=false;
  c.addEventListener('pointerdown',function(e){on=true;sx=e.clientX-x;sy=e.clientY-y;c.setPointerCapture(e.pointerId);c.classList.add('drag')});
  c.addEventListener('pointermove',function(e){if(!on)return;x=e.clientX-sx;y=e.clientY-sy;c.style.setProperty('--dx',x+'px');c.style.setProperty('--dy',y+'px')});
  function up(){on=false;c.classList.remove('drag')}c.addEventListener('pointerup',up);c.addEventListener('pointercancel',up)});
/* achievements carousel */
var qs=$$('.q'),ds=$$('.dots button'),qi=0,hold=false,timer;
function show(i){qi=(i+qs.length)%qs.length;qs.forEach(function(q,k){q.classList.toggle('on',k===qi)});ds.forEach(function(d,k){d.setAttribute('aria-current',k===qi)})}
function auto(){clearInterval(timer);if(!RM)timer=setInterval(function(){if(!hold&&!document.hidden)show(qi+1)},4500)}
ds.forEach(function(d,k){d.onclick=function(){show(k);auto()}});
['pointerenter','focusin'].forEach(function(n){$('#ach').addEventListener(n,function(){hold=true})});
['pointerleave','focusout'].forEach(function(n){$('#ach').addEventListener(n,function(){hold=false})});
show(0);auto();
/* expanding project panel */
var cs=$('#cs'),last,from;
function close(){if(cs.hidden)return;cs.classList.remove('on');setTimeout(function(){cs.hidden=true;document.body.classList.remove('locked');$('.wrap').inert=false;last.focus({preventScroll:true})},RM?0:600)}
$$('.open').forEach(function(b){b.onclick=function(){var card=b.parentNode,r=card.getBoundingClientRect();last=b;
  $('#csName').textContent=b.dataset.name;$('#csTags').textContent=b.dataset.tags;$('#csDesc').textContent=b.dataset.desc;$('#csLink').href=card.dataset.url;
  cs.style.setProperty('--from','inset('+r.top+'px '+(innerWidth-r.right)+'px '+(innerHeight-r.bottom)+'px '+r.left+'px round 24px)');
  cs.hidden=false;document.body.classList.add('locked');$('.wrap').inert=true;cs.offsetWidth;cs.classList.add('on');$('.close').focus({preventScroll:true})}});
$('.close').onclick=close;addEventListener('keydown',function(e){if(e.key==='Escape')close()});
/* magnetic mail button */
var hi=$('#hi'),mag=$('.mag');
hi.addEventListener('pointermove',function(e){if(e.pointerType!=='mouse'||RM)return;var r=hi.getBoundingClientRect();
  mag.style.transform='translate('+(e.clientX-r.left-r.width/2)*.3+'px,'+(e.clientY-r.top-r.height/2)*.2+'px)'});
hi.addEventListener('pointerleave',function(){mag.style.transform=''});
var toastT;function say(m){var t=$('#toast');t.textContent=m;t.classList.add('on');clearTimeout(toastT);toastT=setTimeout(function(){t.classList.remove('on')},1900)}
$('#copy').onclick=function(){var v=mag.href.slice(7);(navigator.clipboard?navigator.clipboard.writeText(v):Promise.reject()).then(function(){say('Address copied')},function(){say(v)})};
/* flow canvas: drifting colour, one blob follows the mouse */
var flow=$('#flow'),cv=flow.querySelector('canvas'),g=cv.getContext('2d'),W,H,px=null,py,seen=true,blobs,n=0;
var PAL=[['#ff8a3d','#ffc93c','#4a6cff','#ff6fb1'],['#c3f53c','#35d7f2','#5b5bf7','#ff6fb1'],['#ffcf3c','#f26b1d','#35d7f2','#9d5cff']];
function seed(){blobs=PAL[n%PAL.length].map(function(c){return{c:c,p:Math.random()*6.3,f:.25+Math.random()*.4,x:.5,y:.4}})}
function size(){W=cv.width=cv.clientWidth;H=cv.height=cv.clientHeight}
function draw(t){t/=1000;g.globalCompositeOperation='source-over';g.fillStyle='#14173a';g.fillRect(0,0,W,H);g.globalCompositeOperation='screen';
  blobs.forEach(function(b,i){var x=.5+Math.sin(t*b.f+b.p)*.4,y=.42+Math.cos(t*b.f*.8+b.p*1.7)*.34;if(i===0&&px!==null){x=px;y=py}
    b.x+=(x-b.x)*.05;b.y+=(y-b.y)*.05;var R=Math.max(W,H)*.42,gr=g.createRadialGradient(b.x*W,b.y*H,0,b.x*W,b.y*H,R);
    gr.addColorStop(0,b.c+'88');gr.addColorStop(1,b.c+'00');g.fillStyle=gr;g.fillRect(0,0,W,H)})}
function loop(t){if(seen&&!document.hidden&&cs.hidden)draw(t);requestAnimationFrame(loop)}
flow.addEventListener('pointermove',function(e){var r=flow.getBoundingClientRect();px=(e.clientX-r.left)/r.width;py=(e.clientY-r.top)/r.height});
flow.addEventListener('pointerleave',function(){px=null});
$('#shuffle').onclick=function(){n++;seed();if(RM)draw(2000)};
if('IntersectionObserver' in window)new IntersectionObserver(function(es){seen=es[0].isIntersecting}).observe(flow);
seed();size();addEventListener('resize',function(){size();draw(performance.now())});
if(RM)draw(2000);else requestAnimationFrame(loop);
"""
