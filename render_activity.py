#!/usr/bin/env python3
"""Create the public, isometric activity visualization from GitHub's anonymous calendar."""
from html.parser import HTMLParser
from urllib.request import Request,urlopen
from datetime import date,timedelta
from pathlib import Path
from xml.sax.saxutils import escape
import re, sys
class CalendarParser(HTMLParser):
    def __init__(self):
        super().__init__(); self.cells={}; self.tips={}; self.tip=None
    def handle_starttag(self,tag,attrs):
        a=dict(attrs)
        if tag=='td' and a.get('data-date'):
            self.cells[a['data-date']]=(a.get('id',''),a.get('data-count'),int(a.get('data-level','0')))
        if tag=='tool-tip' and a.get('for'): self.tip=a['for']; self.tips[self.tip]=''
    def handle_endtag(self,tag):
        if tag=='tool-tip':self.tip=None
    def handle_data(self,s):
        if self.tip: self.tips[self.tip]+=s
def fetch():
    url='https://github.com/users/waleedarman/contributions'
    req=Request(url,headers={'User-Agent':'Mozilla/5.0','Accept':'text/html'})
    with urlopen(req,timeout=30) as r: html=r.read().decode('utf-8')
    p=CalendarParser();p.feed(html)
    if len(p.cells)<350:raise RuntimeError('Incomplete public contribution calendar; keeping last valid image.')
    days={}
    for day,(id,count,level) in p.cells.items():
        if count is not None: value=int(count)
        else:
            match=re.search(r'(\d[\d,]*)\s+contribution',p.tips.get(id,''))
            if match:value=int(match.group(1).replace(',',''))
            elif level==0:value=0
            else:raise RuntimeError('Unable to read public daily contribution count')
        days[date.fromisoformat(day)]=value
    return days
def render(days,destination,preview=False):
    first=min(days); last=max(days)
    origin=first-timedelta(days=(first.weekday()+1)%7)
    layer=[]
    def poly(points,fill,stroke='#21434a',sw=.55):
        return '<polygon points="'+ ' '.join(f'{x:.2f},{y:.2f}' for x,y in points)+f'" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"/>'
    # Near-horizontal isometric perspective echoing the approved artwork.
    for row in range(7):
        for week in range(54):
            current=origin+timedelta(days=week*7+row)
            if current>last:continue
            count=days.get(current,0)
            x=47+week*17.3+(6-row)*9.3; y=174-row*13.9
            layer.append((y,x,count))
    out=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1122 227" width="1122" height="227" role="img"><title>Public GitHub contribution activity</title>',
         '<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop stop-color="#0e181d"/><stop offset="1" stop-color="#0d151a"/></linearGradient><linearGradient id="active" x1="0" x2="1" y1="0" y2="1"><stop stop-color="#7affeb"/><stop offset="1" stop-color="#278c88"/></linearGradient></defs><rect width="1122" height="227" fill="url(#bg)"/>']
    for y,x,n in sorted(layer):
        h=2 if n==0 else min(65,4+n*5.8)
        a=(x,y-h);b=(x+15,y-h);c=(x+23,y-h-11.4);d=(x+8,y-h-11.4)
        top='#15383c' if n==0 else '#37a19a' if n<3 else '#64ded0' if n<7 else '#8dffeb'
        front='#11252b' if n==0 else '#268d88'
        side='#0f2024' if n==0 else '#1a585c'
        out.append(poly([a,b,(x+15,y),(x,y)],front))
        out.append(poly([b,c,(x+23,y-11.4),(x+15,y)],side))
        out.append(poly([a,b,c,d],top,stroke='#38696b' if n==0 else '#61bdb6'))
    note='Public calendar snapshot · Dec 2026 · pending automatic refresh' if preview else f'Public contributions · {sum(days.values())} in this calendar · Updated {last.isoformat()}'
    out.append(f'<text x="49" y="215" fill="#829da2" font-size="12" font-family="monospace">{escape(note)}</text></svg>')
    Path(destination).write_text(''.join(out))
if __name__=='__main__':
    destination=Path(__file__).parent/'assets'/'workbench-activity.svg'
    if '--snapshot' in sys.argv:
        # Previously viewed anonymous profile's observed daily counts. Unobserved days are zero;
        # no private session contribution counts are used, nor an exact aggregate advertised.
        p=[{12:3,16:4,17:4,33:1,44:1,47:2,52:2},{16:2,17:2,35:3,44:1,46:3,48:2,49:5,52:1},{17:3,50:1},{14:2,15:2,17:1,18:7,22:1,45:3,46:3,49:11,51:5},{7:6,11:1,13:1,15:1,17:1,33:2,50:2,51:10},{7:1,8:10,17:1,19:1,22:2},{7:1,8:1,10:1,12:2,14:2,15:3,34:8,39:1,46:1}]
        start=date(2025,12,14); end=date(2026,12,17)
        days={start+timedelta(days=i):p[i%7].get(i//7,0) for i in range((end-start).days+1)}
        render(days,destination,True)
    else:render(fetch(),destination)
