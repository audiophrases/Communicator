"""Individually authored scenes for reasoning, clarity and comparison. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_clearly(f,n):
    c=Canvas();t=f/n
    # A magnifying glass resolves a small, indistinct mark into visible detail.
    c.rect(6,9,47,63,'W')
    for y in (17,24,52,59):c.rect(12,y,31,3,'N')
    c.rect(21,34,11,11,'D')
    x=39+round(5*sin(t*2*pi));y=37
    line(c,[(x+14,y+14),(73,71)],'H',8)
    poly(c,[(x+round(22*cos(i*pi/12)),y+round(22*sin(i*pi/12))) for i in range(24)],'B')
    poly(c,[(x+round(17*cos(i*pi/12)),y+round(17*sin(i*pi/12))) for i in range(24)],'L')
    c.rect(x-9,y-9,18,18,'G');line(c,[(x-6,y),(x-1,y+5),(x+7,y-6)],'W',3)
    c.outline();return c


def frame_obvious(f,n):
    c=Canvas();t=f/n
    # A large yellow object is immediately visible among dark, ordinary surroundings.
    c.rect(5,9,70,62,'D')
    for x,y in ((15,19),(58,17),(14,56),(62,55)):
        c.rect(x-6,y-5,13,11,'n')
    c.rect(28,27,24,24,'Y');c.rect(31,30,18,5,'L')
    d=round(2*sin(t*2*pi))
    for pts in [[(40,18-d),(40,23-d)],[(40,55+d),(40,61+d)],[(19-d,39),(24-d,39)],[(56+d,39),(62+d,39)]]:line(c,pts,'W',3)
    c.outline();return c


def frame_smart(f,n):
    c=Canvas();t=f/n
    # An inventive crow uses a stick to retrieve food from a deep container.
    c.rect(49,31,24,42,'C');c.rect(53,35,16,34,'W');c.rect(58,62,7,5,'O')
    poly(c,[(7,39),(10,22),(22,15),(35,20),(41,32),(39,45),(28,54),(13,51)],'D')
    poly(c,[(10,38),(3,47),(17,48)],'K');c.rect(28,25,5,5,'W');c.rect(31,26,2,3,'K')
    poly(c,[(39,30),(49,34),(39,38)],'T')
    d=round(11*min(1,t*2));line(c,[(45,34),(60,48+d)],'H',3)
    if t>.5:c.rect(58,59-d,7,5,'O')
    line(c,[(19,53),(17,66)],'K',2);line(c,[(29,53),(31,66)],'K',2)
    c.outline();return c


def frame_simple(f,n):
    c=Canvas();t=f/n
    # A single large switch controls one light, with an uncomplicated circuit.
    c.rect(9,43,22,25,'N');c.rect(13,47,14,17,'W')
    on=t>.3;c.rect(17,49 if on else 56,6,7,'G' if on else 'D')
    line(c,[(31,55),(45,55),(45,37),(54,37)],'D',3)
    poly(c,[(48,15),(55,7),(66,7),(73,15),(73,26),(65,35),(65,42),(56,42),(56,35),(48,26)],'Y' if on else 'N')
    c.rect(55,42,12,8,'D')
    if on:
        line(c,[(45,7),(40,2)],'O',2);line(c,[(72,5),(77,2)],'O',2);line(c,[(75,20),(78,20)],'O',2)
    c.outline();return c


def frame_perfectly(f,n):
    c=Canvas();t=f/n
    # A geometric piece slides into an exactly matching opening without leaving gaps.
    c.rect(7,29,66,44,'T');c.rect(12,34,56,34,'L')
    poly(c,[(25,39),(55,39),(55,49),(45,49),(45,63),(35,63),(35,49),(25,49)],'D')
    d=round(29*(1-min(1,t*2)))
    poly(c,[(25,39-d),(55,39-d),(55,49-d),(45,49-d),(45,63-d),(35,63-d),(35,49-d),(25,49-d)],'G')
    if t>.6:line(c,[(57,14),(63,21),(74,7)],'G',4)
    c.outline();return c


def frame_properly(f,n):
    c=Canvas();t=f/n
    # A drawer is aligned with its runners and slides into place correctly.
    c.rect(10,9,60,64,'T');c.rect(16,15,48,20,'t');c.rect(16,41,48,25,'D')
    d=round(15*(1-min(1,t*2)))
    poly(c,[(16,41),(64,41),(69,49+d),(21,49+d)],'L')
    c.rect(21,49+d,48,12,'T');c.rect(40,52+d,11,4,'N')
    if t>.6:line(c,[(27,22),(34,29),(47,16)],'G',3)
    c.outline();return c


def frame_positive(f,n):
    c=Canvas();t=f/n
    # A completed feedback card displays a positive response and an improving trend.
    c.rect(9,9,62,63,'W');c.rect(9,9,62,8,'B')
    line(c,[(17,61),(17,29)],'D',2);line(c,[(17,61),(63,61)],'D',2)
    pts=[(21,55),(33,46),(42,49),(57,30)]
    for i in range(min(3,int(t*4))):line(c,pts[i:i+2],'G',4)
    poly(c,[(51,28),(63,26),(61,38)],'G')
    c.rect(25,21,15,4,'G');c.rect(31,15,4,16,'G')
    c.outline();return c


def frame_negative(f,n):
    c=Canvas();t=f/n
    # A feedback card shows a deteriorating trend and a negative result.
    c.rect(9,9,62,63,'W');c.rect(9,9,62,8,'P')
    line(c,[(17,61),(17,29)],'D',2);line(c,[(17,61),(63,61)],'D',2)
    pts=[(21,30),(33,39),(43,36),(58,55)]
    for i in range(min(3,int(t*4))):line(c,pts[i:i+2],'R',4)
    poly(c,[(52,55),(64,62),(64,49)],'R')
    c.rect(26,22,16,4,'R')
    c.outline();return c

REASONING={
 'clearly':(frame_clearly,'A magnifying glass reveals the detail of a previously indistinct mark.'),
 'obvious':(frame_obvious,'A bright object is immediately apparent against dark surroundings.'),
 'smart':(frame_smart,'An inventive crow uses a tool to retrieve otherwise inaccessible food.'),
 'simple':(frame_simple,'A single switch controls one light through a straightforward circuit.'),
 'perfectly':(frame_perfectly,'A geometric piece fits exactly into its matching opening.'),
 'properly':(frame_properly,'A drawer is correctly aligned with its runners and closes neatly.'),
 'positive':(frame_positive,'An improving trend and plus sign communicate a positive result.'),
 'negative':(frame_negative,'A deteriorating trend and minus sign communicate a negative result.'),
}
