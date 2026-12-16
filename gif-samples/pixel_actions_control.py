"""Starting, stopping and turning: contrasting changes of movement."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def signal(c,active):
    c.rect(56,7,18,30,'K')
    c.rect(59,10,12,10,'R' if not active else 'n')
    c.rect(59,24,12,10,'G' if active else 'n')
    c.rect(61,12 if not active else 26,3,3,'W')


def movement(f,n,stopping=False):
    t=f/n;c=Canvas();ground(c)
    if stopping:
        p=progress(t,.02,.55);active=t<.55
    else:
        p=progress(t,.32,.88);active=t>=.32
    x=round(13+27*p);s=round(7*sin(p*6*pi)) if 0<p<1 else 0
    actor(c,x,50,((s//2,11),(s+2,22),(-s//2,11),(-s-2,22)),((s//2,-5),(s,-1),(-s//2,-5),(-s,1)),shirt='B' if stopping else 'G',shadow='b' if stopping else 'g')
    signal(c,active)
    if active and 0<p<1:
        for yy in (40,46,52):
            c.rect(max(2,x-21),yy,5,2,'O')
    c.outline();return c


def frame_start(f,n):return movement(f,n,False)
def frame_stop(f,n):return movement(f,n,True)


def frame_turn(f,n):
    t=f/n;c=Canvas()
    # Top-view directional object rotates around a fixed centre.
    from PIL import Image
    sprite=Canvas()
    poly(sprite,[(40,17),(58,39),(48,39),(48,61),(32,61),(32,39),(22,39)],'B')
    poly(sprite,[(40,21),(49,34),(40,34),(35,40),(35,57),(32,57),(32,39),(26,39)],'C')
    p=progress(t,.15,.78)
    c.im.alpha_composite(sprite.im.rotate(-round(90*p),resample=Image.Resampling.NEAREST,center=(40,40)))
    line(c,[(40,5),(54,8),(65,16),(72,28)],'O',3)
    poly(c,[(66,24),(76,24),(73,36)],'O')
    c.outline();return c


ACTION_CONTROL={
 'start':(frame_start,'A stationary person begins moving when the signal changes from red to green.'),
 'stop':(frame_stop,'A moving person becomes stationary as the signal changes from green to red.'),
 'turn':(frame_turn,'A directional object rotates through a quarter turn alongside a curved movement arrow.'),
}
