"""Render only verified public GitHub contribution counts."""
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from urllib.request import Request, urlopen
import re

def calendar(html):
    cells = re.findall(r'data-date="([\d-]+)"[^>]*></td>\s*<tool-tip [^>]*>(No|[\d,]+) contributions? on ', html)
    days = sorted((date.fromisoformat(d), 0 if n == "No" else int(n.replace(",", ""))) for d, n in cells)
    total = re.search(r'>(?:\s*)([\d,]+)\s+contributions?\s+in the last year', html)
    if not total or len(days) < 365 or sum(n for d,n in days) != int(total[1].replace(",", "")):
        raise ValueError("Incomplete GitHub calendar or inconsistent total")
    if any(b[0]-a[0] != timedelta(days=1) for a,b in zip(days, days[1:])):
        raise ValueError("Missing or duplicate dates")
    if (datetime.now(timezone.utc).date()-days[-1][0]).days not in (0,1):
        raise ValueError("Stale calendar")
    return days[-30:]

def render(days):
    total = sum(n for _,n in days)
    active = sum(n > 0 for _,n in days)
    peak = max(n for _,n in days)
    span = f"{days[0][0]:%d %b} – {days[-1][0]:%d %b %Y}"
    lines = [f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 316" width="960" height="316">
<title>{span} · {total} contributions on {active} days</title>
<style>
text{{font-family:Arial,sans-serif;fill:#161619}}
.num{{font-size:22px;font-weight:bold;text-anchor:middle}}
.day{{font-size:15px;text-anchor:middle;fill:#55545a}}
@keyframes wave{{0%,16%,100%{{transform:translateY(0)}}7%{{transform:translateY(-6px)}}}}
@keyframes flash{{0%,16%,100%{{opacity:0}}7%{{opacity:1}}}}
@media (prefers-reduced-motion:no-preference){{
  .tile{{animation:wave 6s ease-in-out var(--delay) infinite}}
  .stroke{{animation:flash 6s ease-in-out var(--delay) infinite}}
}}
</style>
<rect width="960" height="316" fill="#f6f5ef"/>
<path fill="#141416" d="M0 0H320L294 56H0Z"/>
<text x="22" y="37" font-size="25" font-weight="bold" font-style="italic" style="fill:white">{total} CONTRIBUTIONS</text>
<text x="335" y="36" font-size="20" font-weight="bold">{active} active days</text>
<text x="937" y="36" text-anchor="end" font-size="20">{span}</text>''']
    for i,(day,n) in enumerate(days):
        x,y = 22 + i%15*61, 72 + i//15*119
        shade = '#a62129' if n and n == peak else '#171719' if n else '#e6e5df'
        ink = '#ffffff' if n else '#77767a'
        lines.append(f'''<g class="cell" style="--delay:{i*130}ms" transform="translate({x} {y})">
<title>{day}: {n}</title>
<g class="tile">
<rect width="57" height="73" fill="{shade}"/>
<text class="num" style="fill:{ink}" x="28.5" y="42">{n}</text>
<rect x="6" y="62" width="{45*n/max(peak,1):.2f}" height="4" fill="white"/>
<path class="stroke" d="M0 0H57V5L0 2Z" fill="{'#fff' if n else '#19191b'}" opacity="0"/>
</g>
<text class="day" x="28.5" y="94">{day:%d %b}</text></g>''')
    return '\n'.join(lines+['</svg>',''])

if __name__ == "__main__":
    req = Request("https://github.com/users/EverVerity/contributions", headers={"Accept-Language":"en-US"})
    with urlopen(req,timeout=30) as response:
        days = calendar(response.read().decode())
    Path("assets/calendar.svg").write_text(render(days))
    print(days[-1][0],sum(n for _,n in days))
