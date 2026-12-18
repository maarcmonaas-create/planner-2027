import math
F={'2':["01110","10001","00001","00110","01000","10000","11111"],
   '0':["01110","10001","10011","10101","11001","10001","01110"],
   '7':["11111","00001","00010","00100","01000","01000","01000"]}
ON='fill="url(#led)" filter="url(#gl)"'
OFF='fill="rgba(255,255,255,.07)"'

def leds(txt,cx,cy,step,r):
    w=len(txt)*6*step-step
    x0=cx-w/2+step/2;y0=cy-7*step/2+step/2;out=[]
    for i,ch in enumerate(txt):
        for ry,row in enumerate(F[ch]):
            for rx,b in enumerate(row):
                x=x0+(i*6+rx)*step;y=y0+ry*step
                out.append('<circle cx="%.1f" cy="%.1f" r="%.1f" %s/>'%(x,y,r,ON if b=='1' else OFF))
    return '\n'.join(out)

def art(S):
    c=S/2;R=S*0.36
    def pt(a):return c+R*math.cos(math.radians(a)),c+R*math.sin(math.radians(a))
    x0,y0=pt(-90);x1,y1=pt(210)
    sw=S*.055
    return f'''
<rect width="{S}" height="{S}" fill="url(#bg)"/>
<circle cx="{S*.18}" cy="{S*.15}" r="{S*.42}" fill="#ff5fc8" opacity=".55" filter="url(#bl)"/>
<circle cx="{S*.95}" cy="{S*.95}" r="{S*.45}" fill="#5b2bd6" opacity=".7" filter="url(#bl)"/>
<circle cx="{S*.9}" cy="{S*.2}" r="{S*.25}" fill="#7fd3ff" opacity=".25" filter="url(#bl)"/>
<circle cx="{c}" cy="{c}" r="{R}" fill="none" stroke="rgba(255,255,255,.12)" stroke-width="{sw}"/>
<path d="M{x0:.1f} {y0:.1f} A{R} {R} 0 1 1 {x1:.1f} {y1:.1f}" fill="none" stroke="url(#ring)" stroke-width="{sw}" stroke-linecap="round" filter="url(#gl2)"/>
<circle cx="{x1:.1f}" cy="{y1:.1f}" r="{S*.042}" fill="#fff" filter="url(#gl2)"/>
{leds("2027",c,c,S*0.025,S*0.0102)}'''

def defs(S):
    return f'''<defs>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3a1260"/><stop offset=".55" stop-color="#1f0b3a"/><stop offset="1" stop-color="#12061f"/></linearGradient>
<linearGradient id="ring" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#ff5fc8"/><stop offset=".6" stop-color="#b9a4ff"/><stop offset="1" stop-color="#7fd3ff"/></linearGradient>
<radialGradient id="led" cx=".35" cy=".3" r=".8"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#ffd7f1"/></radialGradient>
<filter id="bl" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{S*.09}"/></filter>
<filter id="gl" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="{S*.006}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="gl2" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{S*.012}" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
<filter id="sh" x="-20%" y="-20%" width="140%" height="140%"><feDropShadow dx="0" dy="10" stdDeviation="14" flood-color="#000" flood-opacity=".35"/></filter>
<clipPath id="sq"><rect x="100" y="100" width="824" height="824" rx="185"/></clipPath>
</defs>'''

mac=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">{defs(824)}
<rect x="100" y="100" width="824" height="824" rx="185" fill="#1f0b3a" filter="url(#sh)"/>
<g clip-path="url(#sq)"><g transform="translate(100 100)">{art(824)}</g></g>
<rect x="101.5" y="101.5" width="821" height="821" rx="184" fill="none" stroke="rgba(255,255,255,.18)" stroke-width="3"/></svg>'''
full=f'''<svg xmlns="http://www.w3.org/2000/svg" width="1024" height="1024" viewBox="0 0 1024 1024">{defs(1024)}{art(1024)}</svg>'''
open('mac.svg','w').write(mac);open('full.svg','w').write(full)
print('ok')
