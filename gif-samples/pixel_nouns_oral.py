"""Oral anatomy: mouth, tooth and tongue as distinct anatomical nouns."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_mouth(f,n):
    t=f/n;c=Canvas()
    h=round(4+5*(.5-.5*cosine(t)))
    poly(c,[(7,39),(23,29),(34,31),(40,28),(46,31),(57,29),(73,39),(61,48+h),(48,53+h),(32,53+h),(19,48+h)],'R')
    poly(c,[(13,39),(27,36),(53,36),(67,39),(55,44+h),(25,44+h)],'K')
    poly(c,[(20,37),(60,37),(57,42),(23,42)],'W')
    line(c,[(27,49+h),(40,51+h),(53,49+h)],'r',3)
    c.rect(23,32,8,2,'E')
    c.outline();return c


def cosine(t):
    from math import cos
    return cos(t*2*pi)


def frame_tooth(f,n):
    t=f/n;c=Canvas()
    poly(c,[(19,9),(31,5),(40,9),(49,5),(61,9),(67,20),(64,34),(56,48),(52,68),(47,74),(42,66),(40,53),(37,66),(31,74),(25,68),(22,49),(15,34),(12,20)],'W')
    poly(c,[(55,12),(62,17),(61,33),(53,48),(49,65),(46,67),(48,48),(55,32)],'N')
    line(c,[(30,13),(40,18),(50,13)],'N',3)
    c.rect(21,17,5,12,'C')
    if .3<t<.7:
        poly(c,[(69,4),(72,10),(78,13),(72,16),(69,22),(66,16),(60,13),(66,10)],'Y')
    c.outline();return c


def frame_tongue(f,n):
    t=f/n;c=Canvas()
    # Open mouth provides context; the large protruding tongue is the central subject.
    poly(c,[(7,28),(22,17),(34,19),(40,16),(46,19),(58,17),(73,28),(67,43),(57,52),(23,52),(13,43)],'R')
    poly(c,[(15,29),(25,24),(55,24),(65,29),(59,43),(21,43)],'K')
    c.rect(25,25,30,7,'W')
    y=round(57+5*sin(t*2*pi))
    poly(c,[(25,38),(33,33),(47,33),(55,38),(55,y),(50,y+7),(40,y+10),(30,y+7),(25,y)],'R')
    poly(c,[(29,39),(35,36),(45,36),(50,40),(50,y),(45,y+5),(35,y+5),(29,y)],'M')
    line(c,[(40,38),(40,y-3)],'m',2)
    c.outline();return c


NOUNS_ORAL={
 'mouth':(frame_mouth,'An isolated mouth with red lips, visible teeth and a slight opening movement.'),
 'tooth':(frame_tooth,'A single white molar with a recognisable crown and two roots.'),
 'tongue':(frame_tongue,'A prominent tongue extends from an open mouth, with a slight natural movement.'),
}
