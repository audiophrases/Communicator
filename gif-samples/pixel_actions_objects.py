"""Everyday object actions: visible transformations and contrasting outcomes."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground


def doorway(c,p):
    c.rect(37,8,36,64,'t');c.rect(41,12,28,60,'N');c.rect(44,15,22,57,'b')
    w=round(25*(1-p)+5*p)
    poly(c,[(42,14),(42+w,14+round(9*p)),(42+w,70-round(6*p)),(42,70)],'T')
    line(c,[(45,18),(45,65)],'t',2)
    c.rect(42+w-4,40,3,4,'Y')


def door_action(f,n,opening):
    t=f/n;c=Canvas();ground(c)
    p=progress(t,.12,.65)
    if not opening:p=1-p
    doorway(c,p)
    # Hand follows the handle, with the torso moving to keep arm length plausible.
    handle=42+round(25*(1-p)+5*p)-3
    x=min(40,handle-18)
    actor(c,x,50,((2,11),(4,22),(-3,11),(-5,22)),((-4,-5),(-6,3),(10,-9),(handle-x,-8)),shirt='G',shadow='g')
    if opening:
        poly(c,[(72,2),(72,7),(57,7),(57,11),(50,5),(57,1),(57,2)],'O')
    else:
        poly(c,[(50,2),(50,7),(65,7),(65,11),(72,5),(65,1),(65,2)],'O')
    c.outline();return c


def frame_open(f,n):return door_action(f,n,True)
def frame_close(f,n):return door_action(f,n,False)


def book(c,x,y):
    poly(c,[(x,y+3),(x+18,y),(x+25,y+5),(x+32,y),(x+50,y+3),(x+50,y+29),(x+32,y+26),(x+25,y+30),(x+18,y+26),(x,y+29)],'B')
    poly(c,[(x+2,y),(x+18,y-2),(x+25,y+3),(x+32,y-2),(x+48,y),(x+48,y+24),(x+32,y+22),(x+25,y+26),(x+18,y+22),(x+2,y+24)],'W')
    line(c,[(x+25,y+4),(x+25,y+24)],'n',2)
    for i in range(3):
        c.rect(x+6,y+6+i*5,12,1,'n');c.rect(x+32,y+6+i*5,12,1,'n')


def frame_read(f,n):
    from generate_pixel_direct import draw_portrait
    t=f/n;c=Canvas()
    draw_portrait(c,40,4,shirt='P',shirt_sh='p',hair='H',expr='neutral',look_dx=round(2-4*progress(t,.15,.8)))
    book(c,15,47)
    c.rect(11,60,8,9,'S');c.rect(62,60,8,9,'S')
    # Highlight advances across the two facing pages without replacing the text.
    row=min(5,int(t*6));x=21 if row<3 else 47;y=53+5*(row%3)
    c.rect(x,y+1,12,2,'Y')
    c.outline();return c


def frame_write(f,n):
    t=f/n;c=Canvas()
    poly(c,[(12,8),(60,8),(69,17),(69,72),(12,72)],'W')
    poly(c,[(60,8),(60,17),(69,17)],'N')
    for y in (22,34,46,58):c.rect(19,y,41,1,'N')
    p=progress(t,.05,.85);x=round(22+23*p);y=44
    # Handwriting strokes appear only behind the pencil tip.
    for i in range(5):
        end=22+i*4
        if end+4<=x:line(c,[(end,44),(end+2,40),(end+4,44)],'b',2)
    poly(c,[(x,y),(x+1,y-9),(x+18,y-29),(x+25,y-23),(x+8,y-3)],'Y')
    poly(c,[(x,y),(x+1,y-9),(x+8,y-3)],'T')
    c.set(x,y,'K')
    poly(c,[(x+18,y-29),(x+22,y-33),(x+29,y-27),(x+25,y-23)],'R')
    poly(c,[(x+14,y-19),(x+21,y-20),(x+26,y-15),(x+25,y-9),(x+19,y-5),(x+15,y-8),(x+11,y-11)],'S')
    c.outline();return c


ACTION_OBJECTS={
 'open':(frame_open,'A closed door swings open, revealing the doorway.'),
 'close':(frame_close,'An open door swings shut until the opening disappears.'),
 'read':(frame_read,'A person looks at an open book while their attention moves along the lines.'),
 'write':(frame_write,'A hand moves a pencil across paper, leaving successive handwritten marks.'),
}
