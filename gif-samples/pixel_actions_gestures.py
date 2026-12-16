"""Touching, pointing and knocking with distinct hand gestures and targets."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def frame_touch(f,n):
    t=f/n;c=Canvas()
    # Gentle fingertip contact with a large rounded ball, not an impact.
    poly(c,[(59,20),(68,22),(75,30),(77,40),(75,50),(68,58),(59,60),(50,58),(43,50),(41,40),(43,30),(50,22)],'B')
    poly(c,[(59,23),(66,25),(72,32),(74,40),(69,49),(61,54),(52,52),(45,44),(45,34),(50,27)],'C')
    c.rect(53,26,8,4,'W');c.rect(69,43,4,8,'b')
    p=progress(t,.08,.65);x=round(26+15*p)
    poly(c,[(3,48),(10,40),(x-15,37),(x-15,33),(x-3,33),(x,36),(x,40),(x-13,42),(x-10,47),(x-15,54),(10,59),(3,56)],'S')
    line(c,[(x-14,43),(x-19,46),(x-14,49)],'e',2)
    if t>.65:
        c.rect(40,34,2,7,'Y')
    c.outline();return c


def frame_point(f,n):
    t=f/n;c=Canvas()
    # Extended index finger indicates a distant target without touching it.
    poly(c,[(59,12),(64,22),(75,23),(67,31),(70,42),(59,36),(48,42),(51,31),(43,23),(54,22)],'Y')
    p=progress(t,.08,.65);y=round(50-15*p)
    poly(c,[(4,y+12),(14,y+3),(25,y+3),(38,y-4),(42,y-1),(40,y+3),(28,y+11),(31,y+16),(27,y+22),(12,y+23),(4,y+20)],'S')
    if t>.65:
        for x,yy in ((45,31),(49,28)):c.rect(x,yy,2,2,'O')
    c.outline();return c


def frame_knock(f,n):
    t=f/n;c=Canvas()
    # Closed fist repeatedly contacts a recognisable door.
    c.rect(42,5,34,69,'t');c.rect(46,8,27,64,'T')
    c.rect(49,12,20,19,'E');c.rect(51,14,16,15,'T')
    c.rect(49,46,20,21,'E');c.rect(51,48,16,17,'T')
    c.rect(66,36,5,5,'Y')
    p=max(0,sin(t*6*pi));x=round(17+13*p)
    poly(c,[(3,44),(x-4,38),(x-4,30),(x+8,26),(x+13,30),(x+13,43),(x+6,47),(3,55)],'S')
    for yy in (31,35,39):c.rect(x+6,yy,5,1,'e')
    if p>.8:
        line(c,[(39,24),(35,18)],'O',2)
        line(c,[(39,48),(35,54)],'O',2)
    c.outline();return c


ACTION_GESTURES={
 'touch':(frame_touch,'An extended fingertip gently touches a rounded ball and remains in contact.'),
 'point':(frame_point,'An extended index finger indicates a distant star without touching it.'),
 'knock':(frame_knock,'A closed fist repeatedly knocks against a wooden door.'),
}
