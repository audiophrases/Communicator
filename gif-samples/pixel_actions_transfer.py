"""Object manipulation: distinct starting points, destinations and hand contact."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def box(c,x,y):
    c.rect(x,y,18,18,'T');c.rect(x+2,y+2,14,4,'E');c.rect(x+7,y,4,18,'Y')
    c.rect(x+2,y+13,14,3,'t')


def table(c,x,y,w):
    c.rect(x,y,w,5,'T');c.rect(x+2,y+5,4,22,'t');c.rect(x+w-6,y+5,4,22,'t')


def manipulate(f,n,taking):
    t=f/n;c=Canvas();ground(c);table(c,45,46,30)
    p=progress(t,.14,.72)
    if taking:p=1-p
    bx=round(27+24*p);by=round(27-10*sin(pi*p))
    actor(c,22,50,((2,11),(4,22),(-3,11),(-5,22)),((-4,-5),(-6,3),(10,-8),(bx-22,by+9-50)),shirt='B',shadow='b')
    box(c,bx,by)
    if taking:
        poly(c,[(65,7),(65,12),(50,12),(50,16),(43,10),(50,3),(50,7)],'O')
    else:
        poly(c,[(43,7),(43,12),(58,12),(58,16),(65,10),(58,3),(58,7)],'O')
    c.outline();return c


def frame_take(f,n):return manipulate(f,n,True)
def frame_put(f,n):return manipulate(f,n,False)


def frame_hold(f,n):
    from generate_pixel_direct import draw_portrait
    t=f/n;c=Canvas()
    draw_portrait(c,40,4,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    # Both forearms meet a stationary box, with small grip emphasis at the sides.
    box(c,29,53)
    line(c,[(16,58),(23,67),(31,65)],'S',7)
    line(c,[(63,58),(56,67),(45,65)],'S',7)
    if .2<t<.7:
        for x in (23,54):
            c.rect(x,51,3,5,'O')
    c.outline();return c


def frame_carry(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.08,.82);x=round(17+30*p);s=round(9*sin(p*4*pi));y=50
    actor(c,x,y,((s//2,11),(s,22),(-s//2,11),(-s,22)),((7,-7),(12,-4),(9,-5),(17,-3)),shirt='P',shadow='p')
    box(c,x+10,32)
    line(c,[(x+3,39),(x+8,48),(x+20,48)],'S',5)
    c.outline();return c


ACTION_TRANSFER={
 'take':(frame_take,'A person takes a box off a table and draws it toward their body.'),
 'put':(frame_put,'A person moves a box from their hands onto a table.'),
 'hold':(frame_hold,'A person keeps a box securely held in both hands.'),
 'carry':(frame_carry,'A person walks while supporting a box in their arms.'),
}
