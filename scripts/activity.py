"""Render GitHub's public contribution levels from a calendar on stdin."""
from datetime import date
from pathlib import Path
import re
import sys

days = sorted((date.fromisoformat(d), int(level)) for d, level in
              re.findall(r'data-date="([0-9-]+)"[^>]*data-level="([0-4])"', sys.stdin.read()))[-364:]
if len(set(d for d, _ in days)) != 364 or (days[-1][0]-days[0][0]).days != 363:
    raise ValueError("Incomplete contribution calendar")
colors = ['#192539','#214c69','#257fa1','#28c5be','#64ffca']
active = sum(level > 0 for _, level in days)
svg = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="222" viewBox="0 0 1000 222">
<style>text{{font:17px monospace;fill:#acbed6}}
@media(prefers-reduced-motion:no-preference){{#scan{{animation:s 10s linear infinite}}@keyframes s{{to{{transform:translateX(1000px)}}}}}}</style>
<rect width="1000" height="222" rx="14" fill="#080f1c"/>
<text x="32" y="34" style="fill:#51ffca">{active} ACTIVE DAYS / 52 WEEKS</text>
<text x="966" y="34" text-anchor="end">{days[0][0]} — {days[-1][0]}</text>''']
for i, (_, level) in enumerate(days):
    svg.append(f'<rect x="{34+i//7*18}" y="{52+i%7*18}" width="14" height="14" rx="3" fill="{colors[level]}"/>')
svg.append('''<rect id="scan" x="-4" y="50" width="3" height="128" fill="#86ffe6" opacity=".6"/>
<text x="32" y="205">❯ exit 0</text><text x="966" y="205" text-anchor="end">SESSION CLOSED</text></svg>
''')
Path('assets/activity.svg').write_text('\n'.join(svg))
