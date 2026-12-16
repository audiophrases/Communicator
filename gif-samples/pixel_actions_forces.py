"""Physical force and movement, contrasted through explicit hand-object contact."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def cart(c,x):
    c.rect(x,40,25,22,'T');c.rect(x+2,43,21,3,'E');c.rect(x+3,57,19,3,'t')
    for dx in (5,20):
        c.rect(x+dx-3,64,7,7,'K');c.rect(x+dx-1,66,3,3,'N')


def force(f,n,pulling):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.1,.82)
    x=round(19+16*p)
    if pulling:x=round(24-13*p)
    s=round(6*sin(p*4*pi));bx=x+(28 if pulling else 17)
    cart(c,bx)
    if pulling:
        line(c,[(x+12,39),(bx,46)],'t',3)
        line(c,[(x+13,38),(bx,45)],'E',1)
        actor(c,x,50,((s//2,11),(s+2,22),(-s//2,11),(-s-2,22)),((-4,-5),(-6,3),(8,-8),(12,-11)),lean=-3,shirt='P',shadow='p')
        poly(c,[(74,5),(74,9),(60,9),(60,12),(52,7),(60,2),(60,5)],'O')
    else:
        actor(c,x,50,((s//2,11),(s+2,22),(-s//2,11),(-s-2,22)),((8,-8),(17,-8),(11,-5),(17,-6)),lean=4,shirt='G',shadow='g')
        poly(c,[(52,5),(52,9),(66,9),(66,12),(74,7),(66,2),(66,5)],'O')
    c.outline();return c


def frame_push(f,n):return force(f,n,False)
def frame_pull(f,n):return force(f,n,True)


def ball(c,x,y):
    poly(c,[(x-5,y-7),(x+5,y-7),(x+8,y-2),(x+8,y+5),(x+3,y+8),(x-5,y+7),(x-8,y+1),(x-8,y-3)],'R')
    poly(c,[(x-6,y-5),(x-1,y-7),(x+6,y+5),(x+3,y+8)],'Y')
    c.rect(x-4,y-4,2,2,'W')


def frame_throw(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.30,.85)
    a=progress(t,.12,.32)
    hand=(round(10+11*a),round(-25+10*a))
    actor(c,22,50,((5,11),(7,22),(-3,11),(-5,22)),((-6,-3),(-7,4),(8,-20),hand),shirt='B',shadow='b')
    if t<.30:
        bx=22+hand[0];by=50+hand[1]-6
    else:
        bx=round(43+25*p);by=round(29-17*4*p*(1-p)+20*p)
    ball(c,bx,by)
    if .45<t<.8:
        for i in range(2):c.rect(bx-19-i*5,by+4+i*3,4,2,'O')
    c.outline();return c


def frame_drop(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.22,.73)
    actor(c,23,50,((3,11),(4,22),(-3,11),(-4,22)),((-5,-3),(-7,4),(11,-12),(22,-12)),shirt='G',shadow='g')
    y=round(31+34*p*p)
    ball(c,48,y)
    if .3<t<.8:
        poly(c,[(65,30),(72,30),(72,48),(77,48),(68,58),(59,48),(65,48)],'O')
    if t>.8:
        line(c,[(38,65),(32,62)],'O',2);line(c,[(58,65),(63,62)],'O',2)
    c.outline();return c


ACTION_FORCES={
 'push':(frame_push,'A person leans into a wheeled box and moves it away using their hands.'),
 'pull':(frame_pull,'A person draws a wheeled box toward themselves using a handle.'),
 'throw':(frame_throw,'A person swings an arm and releases a ball into an airborne trajectory.'),
 'drop':(frame_drop,'A ball leaves an extended hand and falls vertically to the ground.'),
}
