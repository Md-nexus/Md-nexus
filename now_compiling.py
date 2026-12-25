"""Draws assets/now-compiling.svg from the latest public commit outside this repo."""
import json, os, urllib.request, xml.dom.minidom
from html import escape

URL = "https://api.github.com/search/commits?q=author:Md-nexus&sort=committer-date&per_page=50"

def main():
    headers = {"Accept": "application/vnd.github+json", "User-Agent": "Md-nexus"}
    if os.environ.get("GITHUB_TOKEN"):
        headers["Authorization"] = "Bearer " + os.environ["GITHUB_TOKEN"]
    with urllib.request.urlopen(urllib.request.Request(URL, headers=headers), timeout=30) as r:
        items = json.load(r)["items"]
    c = next(i for i in items if i["repository"]["name"] != "Md-nexus" and not i["repository"]["private"])
    repo = escape(c["repository"]["name"][:40])
    msg = c["commit"]["message"].split("\n")[0]
    msg = escape(msg[:62] + ("..." if len(msg) > 62 else ""))
    date = c["commit"]["committer"]["date"][:10]
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="760" height="150" viewBox="0 0 760 150" font-family="ui-monospace,Menlo,Consolas,monospace">
<style>.b{{animation:b 1.2s steps(1) infinite}}@keyframes b{{50%{{opacity:0}}}}.p{{animation:p 2.4s linear infinite}}@keyframes p{{from{{transform:translateX(0)}}to{{transform:translateX(592px)}}}}@media(prefers-reduced-motion:reduce){{.b,.p{{animation:none}}}}</style>
<path d="M1 1H738L759 22V149H22L1 128Z" fill="#070b12" stroke="#e879f9" stroke-width="1.5"/>
<text x="24" y="28" font-size="13" fill="#64748b">nexus@grid:~$ tail -1 now_compiling.log</text>
<circle class="b" cx="730" cy="24" r="4" fill="#22c55e"/>
<text x="24" y="68" font-size="24" font-weight="700" fill="#f8fafc">&gt; {repo}<tspan class="b" fill="#e879f9">_</tspan></text>
<text x="24" y="98" font-size="16" fill="#cbd5e1">{msg}</text>
<rect x="24" y="118" width="712" height="6" fill="#164e63"/><rect class="p" x="24" y="118" width="120" height="6" fill="#22d3ee"/>
<text x="736" y="142" text-anchor="end" font-size="12" fill="#22d3ee">LAST COMMIT {date}</text>
</svg>'''
    xml.dom.minidom.parseString(svg)
    with open("assets/now-compiling.svg", "w", encoding="utf-8") as f:
        f.write(svg)

try:
    main()
except Exception as e:  # keep the old panel if the API is unavailable
    print("now-compiling not updated:", e)
