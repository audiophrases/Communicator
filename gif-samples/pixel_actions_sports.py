"""Recreation and physical activity scenes with distinct body movements."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from pixel_actions_locomotion import actor,ground
from math import sin,pi


def frame_swim(f,n):
    t=f/n;c=Canvas()
    c.rect(4,43,72,30,'C');c.rect(4,62,72,11,'B')
    p=progress(t,.05,.85);x=round(14+22*p);y=44
    # Horizontal swimmer, alternating arm stroke and kicking legs.
    poly(c,[(x,y),(x+18,y-5),(x+31,y-4),(x+36,y+4),(x+10,y+6)],'P')
    k=round(5*sin(t*6*pi))
    line(c,[(x+6,y+3),(x-4,y+1+k),(x-10,y+4+k)],'S',5)
    line(c,[(x+5,y+5),(x-4,y+7-k),(x-10,y+8-k)],'E',5)
    hx=x+30;hy=y-10
    poly(c,[(hx-6,hy-8),(hx+5,hy-8),(hx+10,hy-2),(hx+10,hy+6),(hx+3,hy+10),(hx-7,hy+7),(hx-10,hy)],'S')
    poly(c,[(hx-10,hy),(hx-8,hy-9),(hx+4,hy-10),(hx+9,hy-5),(hx+9,hy-2),(hx-3,hy-2),(hx-4,hy+3),(hx-10,hy+3)],'h')
    c.rect(hx+3,hy+1,3,2,'K')
    a=round(9*sin(t*4*pi));b=round(6*sin(t*4*pi+pi/2))
    line(c,[(x+20,y),(x+15+a,y-12+b),(x+28+a,y-14-b)],'S',6)
    for i in range(4):
        xx=6+i*18;yy=round(53+2*sin(t*4*pi+i));line(c,[(xx,yy),(xx+5,yy-2),(xx+10,yy)],'W',2)
    c.outline();return c


def frame_climb(f,n):
    t=f/n;c=Canvas()
    c.rect(24,5,5,71,'T');c.rect(51,5,5,71,'T')
    for yy in range(10,74,12):c.rect(29,yy,22,4,'t')
    p=progress(t,.07,.87);y=round(51-24*p);a=round(6*sin(p*6*pi))
    # Compact rear-view climber keeps both hands and feet within the ladder.
    c.rect(34,y-17,12,12,'H');c.rect(35,y-8,10,4,'S')
    line(c,[(34,y),(29,y-5-a),(27,y-10-a)],'S',5)
    line(c,[(46,y),(51,y-5+a),(53,y-10+a)],'E',5)
    poly(c,[(33,y-4),(47,y-4),(47,y+12),(33,y+12)],'G')
    line(c,[(36,y+11),(32,y+18+a),(29,y+21+a)],'K',5)
    line(c,[(44,y+11),(48,y+18-a),(52,y+21-a)],'n',5)
    c.rect(27,y+20+a,6,3,'K');c.rect(49,y+20-a,6,3,'K')
    poly(c,[(66,43),(66,23),(61,23),(70,13),(78,23),(74,23),(74,43)],'O')
    c.outline();return c


def frame_dance(f,n):
    t=f/n;c=Canvas();ground(c)
    s=round(8*sin(t*4*pi));x=40+round(5*sin(t*4*pi));y=49-round(3*abs(s)/8)
    actor(c,x,y,((6,10),(10+s//2,72-y),(-6,10),(-10+s//2,72-y)),((-11,-10),(-17,-18-s),(11,-9),(17,-17+s)),lean=s//3,shirt='P',shadow='p')
    for xx,yy in ((5,9),(64,13)):
        c.rect(xx,yy+9,6,5,'B');c.rect(xx+4,yy,3,12,'B');c.rect(xx+6,yy,4,3,'B')
    c.outline();return c


ACTION_SPORTS={
 'swim':(frame_swim,'A horizontal swimmer alternates arm strokes and kicks through blue water.'),
 'climb':(frame_climb,'A climber moves upward on a ladder, alternating hand and foot positions.'),
 'dance':(frame_dance,'A dancer moves rhythmically from side to side with raised arms and musical notes.'),
}
