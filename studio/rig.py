"""Rig plano em coordenadas de tela. Os comprimentos não mudam durante o passo."""
from math import hypot, sqrt, cos, sin, pi, dist
from PIL import Image, ImageDraw

def joint(hip,ankle,thigh,shin,side=1):
    x,y=hip
    dx,dy=ankle[0]-x,ankle[1]-y
    d=hypot(dx,dy)
    if min(thigh,shin,d)<=0 or side not in (-1,1) or not abs(thigh-shin)<=d<=thigh+shin:
        raise ValueError('Alvo fora do alcance. Mova a pelve ou reveja o passo.')
    a=(thigh**2-shin**2+d*d)/(2*d)
    h=side*sqrt(max(0,thigh**2-a*a))
    return x+(dx*a-dy*h)/d,y+(dy*a+dx*h)/d

def ease(t):
    t=max(0,min(t,1))
    return t*t*(3-2*t)

def pose(t):
    # Passo para a esquerda, freia, mantém os dois apoios e retoma.
    u=ease(t/.8)
    v=ease((t-1.4)/.8)
    pelvis=(365-78*u-78*v,113+7*sin(pi*(u+v))**2)
    feet=[(411-156*u,374-33*sin(pi*u)),(333-156*v,374-33*sin(pi*v))]
    return pelvis,[(joint(pelvis,p,138,136),p) for p in feet]

def sheet(dest):
    out=Image.new('RGB',(4*310,3*310),'#fff1cf')
    for i,t in enumerate([0,.2,.4,.6,.8,1.1,1.4,1.6,1.8,2,2.1,2.2]):
        im=Image.new('RGB',(480,480),'#fff1cf')
        d=ImageDraw.Draw(im)
        hip,legs=pose(t)
        d.line((16,394,464,394),'#d49c6e',3)
        for (k,p),color in zip(legs,['#9c543e','#13513d']):
            d.line([hip,k,p,(p[0]+4,p[1]+15),(p[0]-50,p[1]+15)],color,10)
            for x,y in [hip,k,p]:
                d.ellipse((x-10,y-10,x+10,y+10),'#ffd24e',color,4)
            if abs(p[1]-374)<.001:
                d.line((p[0]-50,397,p[0]+5,397),'#dd512f',5)
        d.text((20,18),f'{i+1:02d}   {t:.2f}s','#13513d',font_size=23)
        out.paste(im.resize((310,310)),(310*(i%4),310*(i//4)))
    out.save(dest)
