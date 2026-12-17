"""Render a 52-week radar from GitHub's English public calendar on stdin."""
from datetime import date
from math import cos, sin, tau, sqrt
from pathlib import Path
import re
import sys

html = sys.stdin.read()
counts = {key: 0 if n == 'No' else int(n.replace(',', ''))
          for key, n in re.findall(r'for="(contribution-day-component-[\d-]+)"[^>]*>\s*(No|[\d,]+) contributions? on', html)}
days = sorted((date.fromisoformat(d), counts[key], int(level))
              for d, key, level in re.findall(
                  r'data-date="([0-9-]+)"[^>]*id="([^"]+)"[^>]*data-level="([0-4])"', html))[-364:]
if len(set(d for d, _, _ in days)) != 364 or (days[-1][0]-days[0][0]).days != 363:
    raise ValueError("Incomplete contribution calendar")
weekly = [0]*52
active = streak = best = 0
for i, (_, count, level) in enumerate(days):
    if bool(count) != bool(level):
        raise ValueError("Contribution count and intensity disagree")
    weekly[i//7] += count
    active += bool(count)
    streak = streak + 1 if count else 0
    best = max(best, streak)

svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="460" viewBox="0 0 1000 460">
<defs>
<radialGradient id="sea"><stop stop-color="#093637"/><stop offset="1" stop-color="#071623"/></radialGradient>
<linearGradient id="fill" x2="0" y2="1"><stop stop-color="#33eaff" stop-opacity=".38"/><stop offset="1" stop-color="#33eaff" stop-opacity="0"/></linearGradient>
</defs>
<style>
text{font:16px monospace;fill:#9db6cc}.mint{fill:#51ffca}.value{font:bold 39px monospace;fill:#edfbff}
@media(prefers-reduced-motion:no-preference){
#beam{transform-origin:230px 230px;animation:rotate 8s linear infinite}
@keyframes rotate{to{transform:rotate(360deg)}}
.echo{animation:echo 8s linear infinite;transform-box:fill-box;transform-origin:center}
@keyframes echo{0%{opacity:1;transform:scale(.5)}13%,100%{opacity:0;transform:scale(2.4)}}
.hit{animation:flash 8s linear infinite}@keyframes flash{0%{fill:white}12%,100%{fill:inherit}}
}
</style>
<rect width="1000" height="460" rx="18" fill="#060d19"/>
<circle cx="230" cy="230" r="183" fill="url(#sea)" stroke="#276065"/>
<path stroke="#203748" d="M462 32V428M500 85H960M500 255H960M500 386H960"/>
<text x="500" y="58" class="mint" style="font-size:21px;letter-spacing:2px">ACTIVITY RADAR</text>
<text x="960" y="58" text-anchor="end">[ 52 WEEKS ]</text>''']
add = svg.append

def point(turn, radius):
    return f'{230+radius*sin(tau*turn):.2f} {230-radius*cos(tau*turn):.2f}'

for r in range(45, 178, 22):
    add(f'<circle cx="230" cy="230" r="{r}" fill="none" stroke="#1b4950"/>')
for i in range(104):
    start = 0 if i%26 == 0 else 184 if i%2 else 179
    add(f'<path d="M{point(i/104,start)}L{point(i/104,190 if i%2 else 195)}" stroke="#34616c"/>')
for i in range(4):
    x,y = point(i/4,211).split()
    add(f'<text x="{x}" y="{y}" dy="5" text-anchor="middle" style="font-size:13px">W{i*13+1:02}</text>')
add('<g id="beam" fill="#23ffae">')
for i in range(60):
    add(f'<path d="M230 230L{point(-i/360,183)}L{point(-(i+1.2)/360,183)}Z" opacity="{.46*(1-i/60)**3:.3f}"/>')
add('<path d="M230 230V47" stroke="#85ffce" stroke-width="2"/></g>')
add('<circle cx="230" cy="230" r="5" fill="#7fffd4"/>')
for i, (day, count, level) in enumerate(days):
    if not count:
        continue
    turn = (i//7)/52
    x,y = point(turn,45+22*day.weekday()).split()
    color = ['','#318d98','#2dcfc9','#45ffb3','#beffda'][level]
    radius = min(5, 1.4 + .65*sqrt(count))
    delay = f'animation-delay:{8*turn-8:.3f}s'
    add(f'<g fill="{color}"><circle class="hit" style="{delay}" cx="{x}" cy="{y}" r="{radius:.2f}"/></g>')
    if level >= 3:
        add(f'<circle class="echo" style="{delay}" cx="{x}" cy="{y}" r="6" stroke="{color}" fill="none" opacity="0"/>')

for x,y,label,value in [(500,116,'CONTRIBUTIONS',sum(weekly)),(755,116,'ACTIVE DAYS',active),
                        (500,194,'CURRENT STREAK',streak),(755,194,'BEST STREAK',best)]:
    add(f'<text x="{x}" y="{y}">{label}</text><text x="{x}" y="{y+41}" class="value">{value:,}</text>')
add('<text x="500" y="289">WEEKLY SIGNAL</text>')
peak = max(weekly)
add(f'<text x="960" y="289" text-anchor="end" class="mint">PEAK {peak}</text>')
line = 'M'+' '.join(f'{500+i*9} {366-60*n/max(peak,1):.1f}' for i,n in enumerate(weekly))
add(f'<path d="{line}V367H500Z" fill="url(#fill)"/><path d="{line}" stroke="#43eaff" stroke-width="2" fill="none"/>')
add(f'<text x="500" y="422" class="mint">❯ scan --through {days[-1][0]}</text><text x="960" y="422" text-anchor="end">[ OK ]</text></svg>\n')
Path('assets/activity.svg').write_text('\n'.join(svg))
