"""Sensory actions: smelling a flower and tasting a small sample."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def flower(c,x,y):
    c.rect(x-1,y+8,3,26,'G')
    poly(c,[(x,y+23),(x-10,y+15),(x-12,y+23),(x,y+27)],'g')
    for dx,dy in ((0,-7),(-7,0),(7,0),(0,7)):
        c.rect(x+dx-4,y+dy-4,9,9,'P')
    c.rect(x-4,y-4,9,9,'Y')


def frame_smell(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,25,12,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    p=progress(t,.08,.42);x=round(66-13*p);y=round(30+5*p)
    flower(c,x,y)
    line(c,[(25,70),(37,65),(x,y+30)],'S',6)
    if t>.35:
        for k in range(2):
            d=round(3*sin(t*4*pi+k));xx=49-k*6
            line(c,[(xx,30+d),(xx-3,33+d),(xx-1,36+d)],'O',2)
        c.rect(16,28,5,2,'K');c.rect(29,28,5,2,'K')
    c.outline();return c


def frame_taste(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,29,8,shirt='P',shirt_sh='p',hair='H',expr='neutral')
    p=progress(t,.08,.48);q=progress(t,.65,.88)
    x=round(61-27*p+23*q);y=round(53-17*p+18*q)
    # Tiny food sample on a spoon, rather than a whole meal.
    line(c,[(x+4,y),(min(75,x+21),y+9)],'n',3)
    poly(c,[(x-5,y-3),(x+3,y-3),(x+6,y),(x+3,y+4),(x-5,y+4),(x-7,y)],'N')
    if t<.49:c.rect(x-4,y-5,8,5,'O')
    c.rect(23,30,13,6,'S')
    if .34<t<.56:
        c.rect(25,31,9,4,'K');c.rect(29,34,8,3,'R')
    elif t>=.56:
        line(c,[(24,31),(29,34),(34,31)],'K',2)
        poly(c,[(57,10),(60,5),(63,10),(69,13),(63,16),(60,22),(57,16),(51,13)],'Y')
    else:line(c,[(26,33),(32,33)],'K',1)
    c.outline();return c


ACTION_SENSES={
 'smell':(frame_smell,'A person brings a flower toward their nose and inhales its scent.'),
 'taste':(frame_taste,'A person tries a small spoonful, touches it to their tongue and reacts to the flavour.'),
}
