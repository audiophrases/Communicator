"""Ball actions: differentiate catching, kicking and recreational exchange."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from pixel_actions_forces import ball
from math import sin,pi


def frame_catch(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.08,.68);x=round(66-24*p);y=round(23+17*p)
    reach=round(19-7*progress(t,.68,.85))
    actor(c,22,50,((5,11),(7,22),(-3,11),(-5,22)),((8,-8),(reach,-12),(10,-5),(reach,-7)),shirt='B',shadow='b')
    if t>.68:x=22+reach+3;y=40
    ball(c,x,y)
    if t<.60:
        line(c,[(x+6,y-11),(min(76,x+12),y-17)],'O',2)
    c.outline();return c


def frame_kick(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.30,.85);k=round(16*max(0,1-abs(t-.30)*5))
    actor(c,22,50,((5,10),(6+k,22-k//2),(-3,11),(-5,22)),((-6,-3),(-9,3),(8,-5),(11,-1)),shirt='G',shadow='g')
    x=round(40+29*p);y=round(63-23*4*p*(1-p))
    ball(c,x,y)
    if .34<t<.7:
        line(c,[(x-12,y+5),(x-20,y+8)],'O',2)
    c.outline();return c


def frame_fall(f,n):
    t=f/n;c=Canvas();ground(c)
    # A person loses balance and rotates toward the ground.
    from PIL import Image
    p=progress(t,.18,.72)
    person=Canvas()
    actor(person,40,49,((4,11),(7,22),(-3,11),(-5,22)),((-7,-7),(-12,-12),(8,-8),(14,-11)),shirt='P',shadow='p')
    bbox=person.im.getbbox()
    sprite=person.im.crop(bbox).rotate(-round(82*p),resample=Image.Resampling.NEAREST,expand=True)
    sprite=sprite.crop(sprite.getbbox())
    px=round(29+3*p-sprite.width/2);py=73-sprite.height
    c.im.alpha_composite(sprite,(max(1,px),max(1,py)))
    if .25<t<.75:
        poly(c,[(67,5),(72,5),(72,19),(76,19),(69,27),(62,19),(67,19)],'O')
    if t>.75:
        line(c,[(11,64),(5,57)],'O',2);line(c,[(15,59),(12,52)],'O',2)
    c.outline();return c


ACTION_BALL={
 'catch':(frame_catch,'An airborne ball approaches a person and stops securely in their hands.'),
 'kick':(frame_kick,'A foot strikes a ball and sends it away from the character.'),
 'fall':(frame_fall,'An upright person loses balance and comes down onto the ground.'),
}
