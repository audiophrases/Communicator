"""Individually authored location and proximity concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_upstairs(f,n):
    c=Canvas();t=f/n
    c.rect(6,70,68,5,'T');c.rect(51,25,24,7,'T');c.rect(70,32,5,38,'H')
    for i in range(5):c.rect(8+i*9,62-i*8,9,8+i*8,'T');c.rect(8+i*9,62-i*8,9,3,'L')
    p=min(4,int(t*5));x=13+p*9;y=36-p*8
    c.rect(x-5,y,11,11,'S');c.rect(x-5,y,11,3,'H');c.rect(x-6,y+11,13,9,'B');line(c,[(x-3,y+20),(x-4,y+26)],'D',3);line(c,[(x+3,y+20),(x+6,y+26)],'D',3)
    line(c,[(14,15),(35,15),(35,5)],'O',3);poly(c,[(29,9),(41,9),(35,1)],'O');c.outline();return c


def frame_downstairs(f,n):
    c=Canvas();t=f/n
    c.rect(5,70,70,5,'T');c.rect(5,25,24,7,'T');c.rect(5,32,5,38,'H')
    for i in range(5):c.rect(28+i*9,30+i*8,9,40-i*8,'T');c.rect(28+i*9,30+i*8,9,3,'L')
    p=min(4,int(t*5));x=32+p*9;y=4+p*8
    c.rect(x-5,y,11,11,'E');c.rect(x-5,y,11,3,'h');c.rect(x-6,y+11,13,9,'G');line(c,[(x-3,y+20),(x-4,y+26)],'D',3);line(c,[(x+3,y+20),(x+6,y+26)],'D',3)
    line(c,[(52,8),(70,8),(70,22)],'O',3);poly(c,[(64,18),(76,18),(70,28)],'O');c.outline();return c


def frame_there(f,n):
    c=Canvas();t=f/n
    # A distant place is indicated by a person's pointing gesture.
    c.rect(5,60,70,14,'G');c.rect(53,26,21,34,'T');poly(c,[(49,26),(63,13),(78,26)],'R');c.rect(60,43,8,17,'H');c.rect(56,31,6,7,'C')
    c.rect(9,24,18,19,'S');c.rect(9,24,18,5,'H');c.rect(21,34,3,3,'K');c.rect(7,43,22,20,'B');c.rect(9,63,7,10,'D');c.rect(21,63,7,10,'D')
    d=round(2*sin(t*2*pi));line(c,[(27,46),(37,37),(48,32+d)],'S',5);line(c,[(44,32+d),(52,30+d)],'S',2)
    line(c,[(56,6),(70,6)],'O',3);poly(c,[(58,8),(68,8),(63,16)],'O');c.outline();return c


def frame_somewhere(f,n):
    c=Canvas();t=f/n
    # One unspecified location exists within a map of possible places.
    c.rect(5,6,70,68,'L');line(c,[(14,6),(19,29),(43,38),(46,74)],'C',6);line(c,[(5,47),(26,47),(39,18),(75,18)],'T',4)
    for x,y in ((24,13),(59,30),(15,59),(58,59)):c.rect(x-5,y-5,10,10,'G')
    x,y=44,45;poly(c,[(x-10,y-12),(x+10,y-12),(x+13,y-5),(x+10,y+3),(x,y+17),(x-10,y+3),(x-13,y-5)],'R');c.rect(x-4,y-8,8,8,'W')
    d=round(2*sin(t*2*pi));line(c,[(x-18-d,y-16),(x+18+d,y-16)],'O',2);line(c,[(x-18-d,y-16),(x-18-d,y+17)],'O',2);line(c,[(x+18+d,y-16),(x+18+d,y+17)],'O',2);c.outline();return c


def frame_anywhere(f,n):
    c=Canvas();t=f/n
    # Several different locations are equally available as possible destinations.
    c.rect(5,6,70,68,'L');line(c,[(5,40),(75,40)],'C',5);line(c,[(40,6),(40,74)],'T',4)
    for i,(x,y) in enumerate(((20,20),(60,20),(20,60),(60,60))):
        col='R' if i==min(3,int(t*4)) else 'G';poly(c,[(x-9,y-11),(x+9,y-11),(x+11,y-3),(x,y+13),(x-11,y-3)],col);c.rect(x-3,y-7,6,6,'W')
    c.outline();return c


def frame_nowhere(f,n):
    c=Canvas();t=f/n
    # A search checks multiple possible locations but finds nothing in any of them.
    for i,(x,y) in enumerate(((6,6),(44,6),(6,44),(44,44))):
        c.rect(x,y,30,30,'N');c.rect(x+3,y+3,24,24,'W')
        if i<=int(t*4):line(c,[(x+8,y+8),(x+22,y+22)],'R',3);line(c,[(x+22,y+8),(x+8,y+22)],'R',3)
    c.outline();return c


def frame_by(f,n):
    c=Canvas();t=f/n
    # A bench stands close by a tree in a shared outdoor setting.
    c.rect(5,66,70,8,'G');c.rect(53,25,12,41,'H');poly(c,[(40,28),(39,17),(48,7),(61,5),(72,13),(77,24),(68,35),(49,35)],'G')
    c.rect(9,35,31,7,'T');c.rect(9,45,31,7,'T');c.rect(7,55,35,6,'H');c.rect(12,61,5,9,'D');c.rect(34,61,5,9,'D')
    d=round(2*sin(t*2*pi));line(c,[(43,49),(50+d,49)],'O',3);poly(c,[(47+d,44),(54+d,49),(47+d,54)],'O');c.outline();return c


def frame_off(f,n):
    c=Canvas();t=f/n
    # A switch turns off a lamp; its emitted light disappears.
    c.rect(34,32,7,37,'H');c.rect(22,69,32,5,'T');poly(c,[(24,10),(50,10),(63,34),(11,34)],'Y' if t<.4 else 'N');c.rect(17,30,40,4,'T')
    if t<.4:
        for x,y,x2,y2 in ((6,12,1,7),(65,12,72,6),(7,40,2,47),(66,40,73,47)):line(c,[(x,y),(x2,y2)],'O',2)
    c.rect(57,48,17,23,'W');c.rect(60,51,11,17,'D');y=53 if t<.4 else 61;c.rect(62,y,7,6,'G' if t<.4 else 'N');c.outline();return c

SCHOOL_LOCATION={
 'upstairs':(frame_upstairs,'A person climbs a staircase toward an upper floor.'),
 'downstairs':(frame_downstairs,'A person descends a staircase toward a lower floor.'),
 'there':(frame_there,'A person points toward a distant place.'),
 'somewhere':(frame_somewhere,'One unspecified location exists within a map of possible places.'),
 'anywhere':(frame_anywhere,'Several different places are equally available as possible destinations.'),
 'nowhere':(frame_nowhere,'A search checks possible locations and finds nothing in any of them.'),
 'by':(frame_by,'A bench stands close beside a tree; proximity sense.'),
 'off':(frame_off,'A switch turns a lamp off and its light disappears; deactivated sense.'),
}
