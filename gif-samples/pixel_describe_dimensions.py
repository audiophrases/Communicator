"""Distinct semantic illustrations of dimensions and physical properties."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_narrow(f,n):
    c=Canvas();t=f/n
    # Overhead view of a person squeezing through a narrow passage.
    c.rect(5,5,26,70,'T');c.rect(49,5,26,70,'T')
    for y in range(8,73,12):
        line(c,[(6,y),(30,y)],'t',2);line(c,[(50,y),(74,y)],'t',2)
    y=19+round(40*t)
    c.rect(32,y-5,16,10,'B');c.rect(36,y-6,8,12,'S');c.rect(37,y-6,6,4,'H')
    line(c,[(10,12),(30,12)],'O',3);poly(c,[(25,8),(31,12),(25,16)],'O')
    line(c,[(70,12),(50,12)],'O',3);poly(c,[(55,8),(49,12),(55,16)],'O')
    c.outline();return c


def frame_wide(f,n):
    c=Canvas();t=f/n
    # Broad doorway permits two people to walk through side by side.
    c.rect(4,8,9,65,'T');c.rect(67,8,9,65,'T');c.rect(4,8,72,8,'T')
    c.rect(14,17,52,55,'C');c.rect(14,64,52,8,'N')
    for x,col in ((27,'B'),(53,'G')):
        c.rect(x-6,30,13,13,'S');c.rect(x-6,30,13,4,'H');c.rect(x-7,43,15,14,col)
        d=round(3*sin(t*4*pi));line(c,[(x-4,57),(x-5+d,65)],'D',5);line(c,[(x+4,57),(x+5-d,65)],'D',5)
    line(c,[(17,23),(63,23)],'O',3);poly(c,[(17,18),(11,23),(17,28)],'O');poly(c,[(63,18),(69,23),(63,28)],'O')
    c.outline();return c


def frame_thick(f,n):
    c=Canvas();t=f/n
    # Thick book in perspective; the substantial stack of pages is highlighted.
    poly(c,[(9,23),(54,8),(70,20),(70,58),(25,73),(9,60)],'B')
    poly(c,[(15,29),(25,37),(65,24),(65,54),(25,67),(15,57)],'W')
    poly(c,[(9,23),(54,8),(70,20),(25,35)],'C')
    for y in range(39,66,5):line(c,[(25,y),(64,y-13)],'N',1)
    d=round(2*sin(t*2*pi));line(c,[(5,31-d),(5,63+d)],'O',3);line(c,[(5,31-d),(13,31-d)],'O',3);line(c,[(5,63+d),(13,63+d)],'O',3)
    c.outline();return c


def frame_thin(f,n):
    c=Canvas();t=f/n
    # A thin sheet of paper flexes, contrasting its surface with its narrow edge.
    d=round(4*sin(t*2*pi));poly(c,[(8,24),(32,13),(69,19+d),(73,49+d),(46,63),(12,57)],'W')
    poly(c,[(12,57),(46,63),(73,49+d),(73,52+d),(46,66),(12,60)],'N')
    line(c,[(19,30),(38,24),(59,27+d)],'C',2);line(c,[(21,38),(39,32),(60,35+d)],'N',2)
    line(c,[(47,72),(68,64+d)],'O',2);poly(c,[(65,60+d),(72,62+d),(68,69+d)],'O')
    c.outline();return c


def frame_tiny(f,n):
    c=Canvas();t=f/n
    # A tiny ladybird on the end of a much larger human finger.
    poly(c,[(5,40),(29,38),(51,31),(66,31),(73,39),(72,47),(65,52),(45,52),(29,59),(5,59)],'S')
    poly(c,[(58,33),(67,33),(71,39),(70,45),(60,45)],'L')
    x=56+round(5*sin(t*2*pi));y=25
    c.rect(x-4,y-4,8,8,'R');c.rect(x+3,y-3,4,6,'K');c.rect(x-2,y-2,2,2,'K');c.rect(x-1,y+1,2,2,'K')
    for a in (-3,1,4):line(c,[(x+a,y+3),(x+a,y+6)],'K',1)
    line(c,[(44,8),(51,17)],'O',2);poly(c,[(45,17),(54,21),(53,12)],'O')
    c.outline();return c


def frame_low(f,n):
    c=Canvas();t=f/n
    # A bird flies close to the ground beneath a much higher reference line.
    poly(c,[(4,65),(20,61),(38,65),(55,60),(76,65),(76,75),(4,75)],'G')
    for x in range(6,72,11):c.rect(x,14,6,2,'N')
    x=19+round(34*t);d=round(5*sin(t*4*pi));y=51
    poly(c,[(x-12,y),(x-3,y-5),(x+10,y-4),(x+17,y),(x+8,y+5),(x-5,y+5)],'B')
    poly(c,[(x-5,y),(x-9,y-12-d),(x+5,y-7),(x+8,y)],'C');poly(c,[(x+16,y-2),(x+21,y+1),(x+16,y+3)],'O')
    c.rect(x+10,y-2,2,2,'K');line(c,[(9,19),(9,48)],'O',3);poly(c,[(4,43),(14,43),(9,52)],'O')
    c.outline();return c


def frame_sharp(f,n):
    c=Canvas();t=f/n
    # A pointed pencil produces a precise, narrow line.
    poly(c,[(9,9),(20,4),(55,40),(44,51)],'Y');poly(c,[(20,4),(55,40),(51,44),(16,8)],'O')
    poly(c,[(44,51),(55,40),(63,60)],'T');poly(c,[(56,52),(63,60),(53,56)],'D')
    c.rect(8,61,64,12,'W');x=10+round(48*t);line(c,[(10,66),(x,66)],'K',1)
    d=round(2*sin(t*2*pi));line(c,[(67,45+d),(63,52+d)],'O',2)
    c.outline();return c


def frame_whole(f,n):
    c=Canvas();t=f/n
    # Intact orange contrasted with an orange cut into two halves.
    poly(c,[(8,17),(18,9),(32,9),(43,18),(45,33),(38,46),(24,51),(11,45),(5,32)],'O')
    poly(c,[(23,10),(28,3),(39,4),(32,10)],'G');c.rect(12,19,6,5,'Y')
    for x,y in ((59,20),(60,51)):
        poly(c,[(x-12,y-8),(x+12,y-8),(x+11,y+3),(x+5,y+10),(x-5,y+10),(x-11,y+3)],'O')
        line(c,[(x-10,y-6),(x+10,y-6)],'L',3);line(c,[(x,y-6),(x,y+8)],'Y',2)
    d=round(2*sin(t*2*pi));line(c,[(14,57+d),(23,64+d),(38,53+d)],'G',4)
    c.outline();return c

DIMENSIONS={
 'narrow':(frame_narrow,'A person squeezes through a narrow passage between close parallel walls.'),
 'wide':(frame_wide,'Two people comfortably pass side by side through a broad doorway.'),
 'thick':(frame_thick,'A thick book has a substantial visible stack of pages.'),
 'thin':(frame_thin,'A flexible sheet of paper has a very narrow visible edge.'),
 'tiny':(frame_tiny,'A miniature ladybird walks along the tip of a much larger finger.'),
 'low':(frame_low,'A bird flies close to the ground, well below a higher reference line.'),
 'sharp':(frame_sharp,'A pointed pencil makes a precise fine line.'),
 'whole':(frame_whole,'An intact orange contrasts with another orange cut into halves.'),
}
