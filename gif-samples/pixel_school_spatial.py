"""Individually authored spatial relationships. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_above(f,n):
    c=Canvas();t=f/n
    c.rect(12,48,56,8,'T');c.rect(17,56,7,18,'H');c.rect(56,56,7,18,'H')
    y=19+round(3*sin(t*2*pi));poly(c,[(31,y),(49,y),(55,y+7),(49,y+19),(31,y+19),(25,y+7)],'R');c.rect(32,y+4,10,3,'M')
    line(c,[(65,39),(65,19)],'O',3);poly(c,[(59,23),(71,23),(65,14)],'O');c.outline();return c


def frame_below(f,n):
    c=Canvas();t=f/n
    # The indicated picture is vertically lower than the other, with empty space between.
    c.rect(19,5,42,24,'T');c.rect(22,8,36,18,'C');poly(c,[(22,26),(33,13),(45,26)],'G');c.rect(47,11,7,7,'Y')
    c.rect(19,46,42,24,'T');c.rect(22,49,36,18,'L');c.rect(34,53,12,10,'P')
    d=round(3*sin(t*2*pi));line(c,[(68,29),(68,43+d)],'O',3);poly(c,[(62,40+d),(74,40+d),(68,49+d)],'O');c.outline();return c


def frame_under(f,n):
    c=Canvas();t=f/n
    # A cat shelters directly under the horizontal surface of a table.
    c.rect(6,23,68,9,'T');c.rect(11,32,8,42,'H');c.rect(61,32,8,42,'H')
    poly(c,[(25,57),(29,48),(47,48),(54,55),(54,68),(25,68)],'O');poly(c,[(43,49),(43,38),(50,44),(58,38),(58,56),(49,60),(43,56)],'T');c.rect(47,50,3,3,'K');c.rect(54,50,3,3,'K');c.rect(51,55,3,2,'K')
    d=round(4*sin(t*2*pi));line(c,[(26,60),(22,55),(22,48+d)],'O',5);c.rect(29,66,8,5,'T');c.rect(46,66,9,5,'T');c.outline();return c


def frame_over(f,n):
    c=Canvas();t=f/n
    # A jumping figure passes over a hurdle, rather than around or through it.
    c.rect(5,70,70,4,'G');c.rect(34,42,12,28,'T');c.rect(31,42,18,5,'R')
    x=13+round(53*t);y=44-round(32*sin(t*pi));c.rect(x-6,y-12,13,13,'S');c.rect(x-6,y-12,13,4,'H');c.rect(x+2,y-5,3,3,'K');c.rect(x-7,y+1,15,14,'B')
    line(c,[(x-4,y+15),(x-10,y+20),(x-6,y+26)],'D',4);line(c,[(x+4,y+15),(x+11,y+17),(x+13,y+22)],'D',4);line(c,[(x+7,y+4),(x+13,y)],'S',3)
    c.outline();return c


def frame_next_to(f,n):
    c=Canvas();t=f/n
    # A blue cup is positioned immediately next to a red cup on the same surface.
    c.rect(5,66,70,7,'T');c.rect(9,28,25,38,'R');c.rect(12,30,19,5,'r');line(c,[(10,35),(5,35),(5,50),(10,50)],'R',4);c.rect(13,39,4,19,'M')
    x=49-round(9*min(1,t*1.7));c.rect(x,28,25,38,'B');c.rect(x+3,30,19,5,'b');line(c,[(x+24,35),(x+30,35),(x+30,50),(x+24,50)],'B',4);c.rect(x+4,39,4,19,'C')
    if t>.55:line(c,[(22,19),(52,19)],'O',3);c.rect(21,17,4,6,'O');c.rect(50,17,4,6,'O')
    c.outline();return c


def frame_behind(f,n):
    c=Canvas();t=f/n
    # A person steps behind a tree and is visibly occluded by its trunk.
    c.rect(5,70,70,5,'G');x=57-round(20*min(1,t*1.7));c.rect(x-8,20,17,17,'E');c.rect(x-8,20,17,5,'h');c.rect(x-4,29,3,3,'K');c.rect(x+3,29,3,3,'K');c.rect(x-10,37,21,24,'B');c.rect(x-7,61,6,9,'D');c.rect(x+3,61,6,9,'D')
    c.rect(29,20,20,50,'H');c.rect(32,23,5,43,'T');poly(c,[(12,24),(12,14),(24,7),(38,5),(54,10),(65,20),(60,30),(19,30)],'G')
    d=round(2*sin(t*2*pi));line(c,[(65,45),(55-d,45)],'O',2);poly(c,[(58-d,40),(49-d,45),(58-d,50)],'O')
    c.outline();return c


def frame_in_front_of(f,n):
    c=Canvas();t=f/n
    # A person moves in front of a doorway and visibly overlaps it.
    c.rect(5,8,70,64,'T');c.rect(22,13,36,59,'H');c.rect(27,18,26,54,'B');c.rect(47,43,4,4,'Y');c.rect(7,70,66,5,'N')
    x=14+round(26*min(1,t*1.7));c.rect(x-8,28,17,17,'S');c.rect(x-8,28,17,5,'A');c.rect(x-4,37,3,3,'K');c.rect(x+3,37,3,3,'K');c.rect(x-10,45,21,19,'G');c.rect(x-7,64,6,9,'D');c.rect(x+3,64,6,9,'D')
    c.outline();return c


def frame_opposite(f,n):
    c=Canvas();t=f/n
    # Two houses face one another on opposite sides of a street.
    c.rect(5,5,70,70,'G');c.rect(31,5,18,70,'N')
    for y in range(8,74,13):c.rect(39,y,2,7,'W')
    for x,col in ((6,'B'),(53,'R')):
        c.rect(x,28,21,32,'T');poly(c,[(x-2,28),(x+10,15),(x+23,28)],col);c.rect(x+4,35,7,8,'C');c.rect(x+12,44,7,16,'H')
    d=round(2*sin(t*2*pi));line(c,[(28,40),(52,40)],'O',3);poly(c,[(34+d,35),(26+d,40),(34+d,45)],'O');poly(c,[(46-d,35),(54-d,40),(46-d,45)],'O');c.outline();return c

SCHOOL_SPATIAL={
 'above':(frame_above,'An object is suspended vertically above a table without touching it.'),
 'below':(frame_below,'A second picture is positioned vertically below another picture.'),
 'under':(frame_under,'A cat shelters directly underneath a table.'),
 'over':(frame_over,'A person jumps over a hurdle, clearing its upper edge.'),
 'next to':(frame_next_to,'Two cups are positioned immediately beside one another.'),
 'behind':(frame_behind,'A person steps behind a tree and becomes partly hidden.'),
 'in front of':(frame_in_front_of,'A person moves in front of a door, visibly obscuring it.'),
 'opposite':(frame_opposite,'Two houses stand across a street from one another.'),
}
