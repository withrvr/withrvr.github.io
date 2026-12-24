#!/usr/bin/env python3
"""Builds the four v4 theme candidates. Edit content here, then: python3 v4/src/build.py"""
import base64
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[1]
ASSETS = ROOT / "assets"


def data_uri(name):
    return "data:image/webp;base64," + base64.b64encode((ASSETS / name).read_bytes()).decode()


def icon(name):
    svg = (ASSETS / f"{name}.svg").read_text()
    return svg.replace("<svg ", '<svg class="ico" aria-hidden="true" fill="currentColor" ').split("<title>")[0] + svg.split("</title>")[1]


# ---------------------------------------------------------------- content
NAME = "Raghav Rathi"
ALIAS = '"RiVeR" / @withrvr'
TAG = "RiVeR goes with flow ~~ When you focus on the good, the good gets better"

DAY = [
    "Python, FastAPI, Redis, MySQL, MongoDB, AWS, Nginx",
    "Setup/Maintain/Monitor Linux Cloud Servers and local-dev in WSL",
    "Claude Code, tmux, Git, and a lot of .md files",
    "LLM integration, prompting, and watching logs",
    "checking news.ycombinator.com for what changed overnight",
    "drafting a LinkedIn post in my head and usually not posting it, because in the background "
    "I am already explaining it like a YouTube video, so it stays with me anyway :/",
    "Random post on x.com/withrvr",
]
BY_TITLE = (
    "By title, a Backend Software Engineer who started doing LLM integration and AI workflows. "
    "Quietly, somewhere along the way, I turned into an end to end software engineer. Frontend, cloud, "
    "DevOps and deploys, QA and testing, planning, architecture, implementation, manage all of it"
)
THANKS = "Thanks for actually reading about who I really am... x_D"

# (title, company, period, (start year, start month) when still there)
EXPERIENCE = [("Software Engineer", "Singularity Creditworld / Homeville Group", "Jun 2025 - Present", (2025, 6))]
EDUCATION = [
    ("B.E. Computer Engineering", "Thadomal Shahani Engineering College, Mumbai", "2021 - 2025"),
    ("Diploma, Computer Engineering", "Government Polytechnic Amravati", "2018 - 2021"),
]
ACHIEVEMENTS = [
    ("Global Fintech Festival 2025", "Recognized for the Direct Assignment and Securitization project",
     "https://www.linkedin.com/posts/withrvr_finternet-tokenisation-financialinnovation-activity-7382068576091873280-1n9Y/"),
    ("Coding Ninjas Master Badge", "Top 4% on Code360", "https://www.naukri.com/code360/profile/withrvr"),
    ("LeetCode", "Rating 1,563 (top 30%), 400+ problems solved", "https://leetcode.com/u/withrvr/"),
]
PROJECTS = [
    ("whatsapp-skills", "Agent skills that turn your situation into a ready-to-paste WhatsApp message",
     "https://github.com/withrvr/whatsapp-skills"),
    ("TypeRush", "A typing trainer that runs in your terminal, written in Rust",
     "https://github.com/withrvr/typerush"),
    ("collections-workflow", "Turns an ERP workbook into an overdue collections and data quality report",
     "https://github.com/withrvr/collections-workflow"),
]
SOCIAL = [
    ("x", "X", "x.com/withrvr", "https://x.com/withrvr"),
    ("github", "GitHub", "github.com/withrvr", "https://github.com/withrvr"),
    ("linkedin", "LinkedIn", "in/withrvr", "https://www.linkedin.com/in/withrvr/"),
]


def a(href, inner, cls=""):
    c = f' class="{cls}"' if cls else ""
    return f'<a{c} href="{href}" target="_blank" rel="noopener noreferrer">{inner}</a>'


def social(cls="social"):
    return f'<nav class="{cls}" aria-label="Social">' + "".join(
        a(u, f"{icon(i)}<span><b>{n}</b><small>{h}</small></span>") for i, n, h, u in SOCIAL) + "</nav>"


def linkify(t):
    for short, url in (("news.ycombinator.com", "https://news.ycombinator.com"), ("x.com/withrvr", "https://x.com/withrvr")):
        t = t.replace(short, a(url, short))
    return t


def about():
    return ("<p><b>A normal day looks like</b></p><ul class='day'>" + "".join(f"<li>{linkify(d)}</li>" for d in DAY)
            + f"</ul><p>{BY_TITLE}</p><p>{THANKS}</p>")


def experience():
    out = ""
    for title, co, period, start in EXPERIENCE:
        dyn = f' · <span data-since="{start[0]}-{start[1]}"></span>' if start else ""
        out += f"<div class='row'><h3>{title}</h3><p>{co}</p><small>{period}{dyn}</small></div>"
    return out


def education():
    return "".join(f"<div class='row'><h3>{d}</h3><p>{s}</p><small>{y}</small></div>" for d, s, y in EDUCATION)


def achievements():
    return "".join(f"<div class='row'><h3>{a(u, t + ' ↗')}</h3><p>{d}</p></div>" for t, d, u in ACHIEVEMENTS)


def projects():
    return "".join(a(u, f"<h3>{n} ↗</h3><p>{d}</p>", "proj") for n, d, u in PROJECTS)


# LinkedIn-style tenure (both end months inclusive), recomputed on every visit.
TENURE_JS = """
document.querySelectorAll('[data-since]').forEach(function(e){
  var s=e.dataset.since.split('-'),n=new Date();
  var t=Math.max(1,(n.getFullYear()-s[0])*12+(n.getMonth()+1-s[1])+1),y=Math.floor(t/12),m=t%12,p=[];
  if(y)p.push(y+(y>1?' yrs':' yr'));if(m)p.push(m+(m>1?' mos':' mo'));e.textContent=p.join(' ');
});
"""

BASE_CSS = """
*{box-sizing:border-box;margin:0;padding:0}
img{display:block;max-width:100%}
a{color:inherit}
.ico{width:22px;height:22px;flex:none}
.day{list-style:none}
.day li{position:relative;padding:2px 0 2px 1.4em}
.day li::before{content:"→";position:absolute;left:0}
p{margin:.5em 0}
h3{font-size:1.02em}
a:focus-visible,button:focus-visible{outline:3px solid #2f7de1;outline-offset:2px}
@media (prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important;scroll-behavior:auto!important}}
"""


def page(title, css, body, js=""):
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<meta name="description" content="{NAME} · {TAG}">
<style>{BASE_CSS}{css}</style>
</head>
<body>
{body}
<script>{TENURE_JS}{js}</script>
</body>
</html>
"""


def build():
    av, bn = data_uri("avatar.webp"), data_uri("banner.webp")
    themes = {p.stem: p for p in (ROOT / "src").glob("theme_*.py")}
    for stem, path in sorted(themes.items()):
        ns = dict(globals(), AV=av, BN=bn)
        exec(path.read_text(), ns)
        out = ROOT / (stem.replace("_", "-") + ".html")
        out.write_text(page(ns["TITLE"], ns["CSS"], ns["BODY"], ns.get("JS", "")))
        print(out.name, f"{out.stat().st_size // 1024} KB")


if __name__ == "__main__":
    build()
