"""Following, leading and returning with explicit direction and destination."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def walker(c,x,p,shirt,shadow):
    s=round(6*sin(p*6*pi))
    actor(c,x,50,((s//2,11),(s,22),(-s//2,11),(-s,22)),((-4,-5),(-6,3),(8,-7),(12,-4)),shirt=shirt,shadow=shadow)


def pointer(c,x,y):
    poly(c,[(x-3,y),(x+3,y),(x+3,y+7),(x+7,y+7),(x,y+14),(x-7,y+7),(x-3,y+7)],'O')


def frame_follow(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.06,.86);x=round(15+13*p)
    walker(c,x,p,'P','p');walker(c,x+30,p,'G','g')
    pointer(c,x,1)
    for i in range(3):c.rect(9+i*5,64,3,2,'O')
    c.outline();return c


def frame_lead(f,n):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.06,.86);x=round(14+13*p)
    walker(c,x,p,'B','b');walker(c,x+30,p,'G','g')
    pointer(c,x+30,1)
    # The leader carries a flag, creating an additional cue beyond perspective.
    c.rect(x+37,8,2,34,'T')
    poly(c,[(x+39,8),(x+51,8),(x+51,20),(x+39,20)],'R')
    c.rect(x+40,10,9,2,'Y')
    c.outline();return c


def frame_return(f,n):
    t=f/n;c=Canvas()
    # A suitcase travels back to its original home along a curved return route.
    c.rect(6,42,26,28,'T');poly(c,[(2,42),(19,26),(36,42)],'R')
    c.rect(15,54,9,16,'t');c.rect(24,46,5,6,'C')
    line(c,[(61,28),(58,17),(47,11),(30,11),(19,17)],'O',4)
    poly(c,[(13,21),(16,7),(27,17)],'O')
    p=progress(t,.08,.82);x=round(57-26*p);y=round(48-9*sin(pi*p))
    c.rect(x,y,17,20,'B');c.rect(x+3,y+3,11,3,'C')
    line(c,[(x+5,y),(x+5,y-5),(x+12,y-5),(x+12,y)],'K',2)
    c.rect(x+3,y+20,4,3,'K');c.rect(x+10,y+20,4,3,'K')
    if t>.82:line(c,[(46,24),(51,29),(62,18)],'G',3)
    c.outline();return c


ACTION_DIRECTION={
 'follow':(frame_follow,'A highlighted person walks behind another person along the same path.'),
 'lead':(frame_lead,'A highlighted flag bearer guides another person along a path.'),
 'return':(frame_return,'A suitcase moves back toward its original home, following a return arrow.'),
}
