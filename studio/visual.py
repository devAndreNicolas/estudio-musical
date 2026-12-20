"""Exemplo substituível. Desenho, composição e letras usam tempo absoluto."""
from PIL import Image, ImageDraw, ImageFont
from math import pi, sin, cos
from .rig import ease
from functools import lru_cache

def art(size,t,beat):
    # Fundo de prova. A direção visual pertence ao projeto.
    return Image.new('RGB',size,'#171717')

@lru_cache(60)
def font(path,n):
    return ImageFont.truetype(path,n) if path else ImageFont.load_default(size=n)

def caption(im,cue,t,beat,path):
    w,h=im.size
    d=ImageDraw.Draw(im)
    lines=cue['text'].splitlines()
    def width(f,line):
        return sum(d.textlength(s,font=f) for s in line.split())+d.textlength(' ',font=f)*(len(line.split())-1)
    n=int(min(w*.15,h*.22/len(lines)))
    while n>8 and max(width(font(path,n),s) for s in lines)>.78*w:
        n-=2
    if n<=8: raise ValueError('Divida a frase em mais cartões.')
    f=font(path,n)
    times=cue.get('words',[])
    i=0
    start,end=cue['start'],cue['end']
    for j,line in enumerate(lines):
        x=(w-width(f,line))/2
        for word in line.split():
            tw=d.textlength(word,font=f)
            hit=times[i] if times else start
            active=bool(times) and hit<=t<(times[i+1] if i+1<len(times) else end)
            y=h*.48+(j-(len(lines)-1)/2)*n*1.14
            y+=n*(.22*(1-ease((t-start)/.12))-.18*ease((t-end+.12)/.12)
                   +.033*sin(beat*pi-i*.68)-.06*max(0,1-abs(t-hit)/.16))
            sw=max(1,round(n*.038))
            for dy,col in [(sw*2,'#000000'),(0,'#c2c2c2' if active else '#ffffff')]:
                d.text((x+tw/2,y+dy),word,font=f,anchor='mm',fill=col,
                       stroke_width=sw,stroke_fill='#000000')
            x+=tw+d.textlength(' ',font=f)
            i+=1
