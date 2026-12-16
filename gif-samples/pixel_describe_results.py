"""Individually authored scenes showing certainty, effectiveness and results."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_effective(f,n):
    c=Canvas();t=f/n
    # A wrench tightens a leaking pipe joint; dripping stops.
    c.rect(4,22,72,16,'N');c.rect(4,32,72,6,'n')
    c.rect(31,17,18,26,'D');c.rect(34,20,12,20,'N')
    d=round(8*sin(min(1,t*2)*pi));line(c,[(42,37),(51+d,51),(65+d,63)],'B',9)
    poly(c,[(32,40),(29,47),(37,54),(46,50),(49,42),(43,38),(39,45)],'N')
    if t<.55:
        y=46+round(22*(t/.55));poly(c,[(39,y),(34,y+8),(36,y+12),(43,y+12),(46,y+8)],'C')
    else:line(c,[(8,53),(17,63),(29,47)],'G',4)
    c.outline();return c


def frame_effectively(f,n):
    c=Canvas();t=f/n
    # A cleaning tool removes the entire dirty patch in one deliberate pass.
    c.rect(5,11,70,62,'N');c.rect(9,15,62,54,'W')
    x=12+round(43*min(1,t*1.6))
    for a,b in [(18,25),(29,39),(46,26),(58,45),(34,57),(60,60)]:
        if a>x+9:c.rect(a,b,8,7,'T');c.rect(a+2,b+2,5,4,'t')
    poly(c,[(x,19),(x+12,19),(x+17,62),(x-3,62)],'C')
    line(c,[(x+6,21),(x+12,7)],'D',5)
    if t>.7:
        line(c,[(20,27),(20,41)],'Y',2);line(c,[(13,34),(27,34)],'Y',2)
        line(c,[(42,46),(42,58)],'Y',2);line(c,[(36,52),(48,52)],'Y',2)
    c.outline();return c


def frame_certain(f,n):
    c=Canvas();t=f/n
    # A completed calculation provides a definite verified result.
    c.rect(7,8,66,64,'B');c.rect(12,13,56,54,'W')
    c.rect(18,23,5,5,'R');c.rect(26,23,5,5,'R')
    line(c,[(37,21),(37,30)],'D',2);line(c,[(33,25),(41,25)],'D',2)
    c.rect(46,23,5,5,'R');c.rect(54,23,5,5,'R')
    line(c,[(17,36),(60,36)],'N',2)
    for x in (20,31,42,53):c.rect(x,44,6,6,'R')
    d=round(2*sin(t*2*pi));line(c,[(25,57),(32,64),(48,52+d)],'G',4)
    c.outline();return c


def frame_definite(f,n):
    c=Canvas();t=f/n
    # Three possible routes resolve into one clearly selected destination.
    c.rect(8,33,13,13,'B')
    line(c,[(21,40),(33,40),(33,15),(60,15)],'N',4)
    line(c,[(21,40),(60,40)],'N',4)
    line(c,[(21,40),(33,40),(33,65),(60,65)],'N',4)
    for y in (8,33,58):c.rect(60,y,13,14,'W')
    if t<.25:
        c.rect(63,36,7,8,'N')
    else:
        line(c,[(21,40),(59,40)],'G',5);c.rect(60,33,13,14,'G')
        line(c,[(62,40),(66,44),(71,36)],'W',2)
    for y in (11,61):line(c,[(63,y),(70,y+8)],'n',2);line(c,[(70,y),(63,y+8)],'n',2)
    c.outline();return c


def frame_completely(f,n):
    c=Canvas();t=f/n
    # The final puzzle pieces fill every gap in a square picture.
    c.rect(7,7,66,66,'D');c.rect(11,11,58,58,'W')
    for x,y,col in [(12,12,'B'),(41,12,'G'),(12,41,'Y')]:
        c.rect(x,y,27,27,col);c.rect(x+10,y+23,7,6,col)
    d=round(14*(1-min(1,t*2)));c.rect(41+d,41-d,27,27,'R');c.rect(41+d,51-d,6,7,'R')
    if t>.6:line(c,[(26,41),(35,50),(53,30)],'W',4)
    c.outline();return c


def frame_essential(f,n):
    c=Canvas();t=f/n
    # A lamp cannot shine without its essential battery.
    poly(c,[(13,10),(50,10),(58,24),(5,24)],'Y');c.rect(27,24,8,35,'T');c.rect(13,59,37,8,'T')
    x=55;y=49-round(12*min(1,t*2));c.rect(x,y,17,25,'G');c.rect(x+5,y-4,7,4,'D');c.rect(x+3,y+3,11,5,'W')
    line(c,[(35,60),(50,60),(50,y+15),(55,y+15)],'D',2)
    if t>.55:
        for pts in [[(6,7),(2,2)],[(27,5),(27,1)],[(48,7),(55,2)],[(58,16),(70,13)]]:line(c,pts,'O',3)
    c.outline();return c


def frame_expected(f,n):
    c=Canvas();t=f/n
    # A scheduled parcel arrives on the marked calendar day.
    c.rect(6,9,47,51,'W');c.rect(6,9,47,10,'B');c.rect(14,5,4,11,'D');c.rect(40,5,4,11,'D')
    for y in (25,35,45):
        for x in (12,23,34,45):c.rect(x,y,5,5,'N')
    c.rect(34,35,6,6,'R');line(c,[(39,38),(50,38),(50,47)],'R',2)
    d=round(15*(1-min(1,t*2)));x=53;y=49-d;c.rect(x,y,22,22,'T');c.rect(x+8,y,6,22,'Y');c.rect(x,y+17,22,5,'t')
    if t>.6:line(c,[(12,64),(19,71),(34,57)],'G',3)
    c.outline();return c


def frame_determined(f,n):
    c=Canvas();t=f/n
    # A runner continues uphill toward a finish despite repeated obstacles.
    line(c,[(4,70),(20,62),(36,53),(52,43),(75,30)],'T',6)
    c.rect(67,5,4,31,'D');poly(c,[(71,5),(77,8),(77,17),(71,14)],'R')
    x=12+round(35*t);y=54-round(21*t)
    c.rect(x-4,y-22,10,9,'S');c.rect(x-5,y-23,12,4,'H');c.rect(x-4,y-13,11,13,'G')
    d=round(4*sin(t*6*pi));line(c,[(x+5,y-10),(x+12,y-7-d)],'S',3)
    line(c,[(x-2,y),(x-7+d,y+8)],'D',4);line(c,[(x+5,y),(x+10-d,y+4)],'D',4)
    c.outline();return c

RESULTS={
 'effective':(frame_effective,'A leaking pipe is repaired successfully and the dripping stops.'),
 'effectively':(frame_effectively,'A deliberate cleaning pass removes all dirt and leaves a clean surface.'),
 'certain':(frame_certain,'A concrete addition problem yields a verified result with no ambiguity.'),
 'definite':(frame_definite,'Several possibilities resolve into one clearly selected destination.'),
 'completely':(frame_completely,'The last puzzle piece fills the final gap, making the picture complete.'),
 'essential':(frame_essential,'A battery supplies the energy required for a lamp to shine.'),
 'expected':(frame_expected,'A parcel arrives on its marked calendar day as anticipated.'),
 'determined':(frame_determined,'A runner persists uphill toward a finish flag.'),
}
