"""Generate the Neural OS wireframe and terminal. Run from the repository root."""
from math import sin, cos, tau
from pathlib import Path
from random import Random

rng = Random(42)
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="366" viewBox="0 0 1000 366">
<defs>
<radialGradient id="halo"><stop stop-color="#11364b"/><stop offset="1" stop-color="#060b14"/></radialGradient>
<linearGradient id="wire" x2="95%" y2="35%"><stop stop-color="#9372ff"/><stop offset=".43" stop-color="#37ccff"/><stop offset="1" stop-color="#41ffbd"/></linearGradient>
<pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".85" fill="#52869a" opacity=".32"/></pattern>
</defs>
<style>
text{font-family:monospace;fill:#9eb7cd;font-size:15px}
.m{fill:#51ffca}.name{font:bold 71px Arial,sans-serif;letter-spacing:-2px;fill:#edf6ff}
@media(prefers-reduced-motion:no-preference){
#core{animation:float 7s ease-in-out infinite alternate}
@keyframes float{to{transform:translateY(-7px) rotate(4deg)}}#core{transform-origin:765px 185px}
.p{animation:pulse 3s ease-in-out infinite alternate}@keyframes pulse{to{opacity:.15}}
.flow{animation:stream 9s linear infinite}@keyframes stream{to{stroke-dashoffset:-360}}
}
</style>
<rect width="1000" height="366" rx="18" fill="#060b14"/>
<ellipse cx="751" cy="183" rx="249" ry="183" fill="url(#halo)"/>
<rect width="1000" height="366" fill="url(#grid)"/>
<path stroke="#284151" d="M40 60H960M40 306H960"/>
<text x="42" y="39" class="m" letter-spacing="3">▰▰▰ NEURAL OS</text>
<text x="926" y="39" text-anchor="end" letter-spacing="2">ONLINE</text><circle class="p" fill="#51ffca" cx="950" cy="33" r="5"/>
<text x="40" y="150" class="name">JOSE FCO</text>
<text x="40" y="224" class="name">HERNANDEZ</text>
<text x="44" y="269" class="m" style="font-size:19px">Human by nature. Augmented by AI.</text>
<text x="42" y="342">~/josefcohernandez <tspan class="m">❯</tspan> ./init --agentic<tspan class="m p"> ▋</tspan></text>
<text x="958" y="342" text-anchor="end" letter-spacing="2">[ SYS.01 ]</text>
<g id="core">''']
def point(u,v):
    r=118+49*cos(v)+12*sin(3*u+v)
    x,y=r*cos(u),r*sin(u)*.56+49*sin(v)*.83+22*sin(2*u)
    return 759+x*.94+y*.34,183+y*.94-x*.34

for i in range(120):
    x,y=rng.uniform(558,953),rng.uniform(72,295)
    svg.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r=".9" fill="#82dcff" opacity=".5"/>')
for n,m,loop in [(34,100,True),(76,34,False)]:
    for i in range(n):
        pts=[point(tau*j/m,tau*i/n) if loop else point(tau*i/n,tau*j/m) for j in range(m)]
        d='M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in pts)+'Z'
        svg.append(f'<path d="{d}" fill="none" stroke="url(#wire)" stroke-width=".8" opacity=".56"/>')
        if i%7==0:
            svg.append(f'<path class="flow" d="{d}" fill="none" stroke="#bcfff9" stroke-width="1.6" stroke-dasharray="3 177"/>')
        x,y=rng.choice(pts)
        svg.append(f'<circle class="p" style="animation-delay:-{i%5}s" cx="{x:.1f}" cy="{y:.1f}" r="1.6" fill="#b5fff4"/>')
Path('assets/core.svg').write_text('\n'.join(svg+['</g></svg>\n']))
