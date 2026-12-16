"""Arrival, departure and entry with explicit spatial destinations."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def building(c):
    c.rect(47,32,28,40,'T');c.rect(51,37,20,35,'b')
    poly(c,[(43,32),(61,15),(78,32)],'R')
    c.rect(58,36,13,35,'K');c.rect(60,38,9,33,'N')
    c.rect(65,54,2,3,'Y')


def journey(f,n,leaving=False):
    t=f/n;c=Canvas();ground(c);building(c)
    p=progress(t,.12,.8);x=round(16+19*p)
    if leaving:x=round(35-19*p)
    s=round(7*sin(p*4*pi))
    if leaving:
        from PIL import Image
        sprite=Canvas()
        actor(sprite,40,50,((s//2,11),(s,22),(-s//2,11),(-s,22)),((-5,-6),(-8,2),(5,-6),(8,2)),shirt='P',shadow='p')
        c.im.alpha_composite(sprite.im.transpose(Image.Transpose.FLIP_LEFT_RIGHT),(x-39,0))
        poly(c,[(39,4),(39,7),(25,7),(25,10),(17,5),(25,1),(25,4)],'O')
    else:
        actor(c,x,50,((s//2,11),(s,22),(-s//2,11),(-s,22)),((-5,-6),(-8,2),(5,-6),(8,2)),shirt='G',shadow='g')
        poly(c,[(17,4),(17,7),(31,7),(31,10),(39,5),(31,1),(31,4)],'O')
        if t>.8:
            line(c,[(50,10),(54,14),(62,5)],'G',3)
    c.outline();return c


def frame_arrive(f,n):return journey(f,n,False)
def frame_leave(f,n):return journey(f,n,True)


def frame_enter(f,n):
    t=f/n;c=Canvas();ground(c)
    c.rect(45,12,30,60,'T');c.rect(49,16,22,56,'b')
    c.rect(49,16,4,56,'N');c.rect(67,16,4,56,'N')
    p=progress(t,.08,.82);x=round(18+42*p);s=round(7*sin(p*6*pi))
    person=Canvas()
    actor(person,x,50,((s//2,11),(s,22),(-s//2,11),(-s,22)),((-5,-6),(-8,2),(5,-6),(8,2)),shirt='B',shadow='b')
    # Progressively conceal the character behind the interior wall after entry.
    if p>.65:
        cutoff=round(77-32*progress(p,.65,1))
        person.im.paste((0,0,0,0),(cutoff,0,80,80))
    c.im.alpha_composite(person.im)
    c.rect(70,12,7,60,'T');c.rect(45,12,32,5,'T')
    poly(c,[(8,4),(8,7),(27,7),(27,10),(35,5),(27,1),(27,4)],'O')
    c.outline();return c


ACTION_JOURNEY={
 'arrive':(frame_arrive,'A walking person approaches a house and stops beside it with a completion tick.'),
 'leave':(frame_leave,'A person turns away from a house and walks away in the opposite direction.'),
 'enter':(frame_enter,'A person crosses the threshold of an open doorway.'),
}
