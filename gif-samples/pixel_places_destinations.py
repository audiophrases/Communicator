"""Individually drawn destinations with distinctive architectural landmarks. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_barcelona(f,n):
    c=Canvas();t=f/n
    # Sagrada Familia: four slender, perforated towers and a central sculpted facade.
    c.rect(5,5,70,69,'C');c.rect(5,68,70,6,'G');c.rect(15,42,50,26,'T')
    for x,y in ((17,19),(28,8),(43,8),(54,19)):
        poly(c,[(x,y),(x+3,y-5),(x+6,y),(x+8,y+12),(x+10,62),(x-4,62),(x-2,y+12)],'L');c.rect(x+2,y-8,3,5,'O')
        for yy in range(y+13,56,8):c.rect(x+1,yy,4,5,'H')
    poly(c,[(27,57),(40,32),(53,57),(53,68),(27,68)],'T');poly(c,[(35,68),(35,53),(40,46),(45,53),(45,68)],'H');c.rect(37,39,6,6,'B')
    d=round(2*sin(t*2*pi));c.rect(7,8+d,11,3,'W');c.rect(10,6+d,5,5,'W');c.outline();return c


def frame_catalonia(f,n):
    c=Canvas();t=f/n
    # Simplified Catalan territory on the Mediterranean coast with the Senyera.
    c.rect(5,5,70,70,'B');poly(c,[(5,5),(75,5),(75,21),(62,29),(58,38),(46,49),(39,58),(31,75),(5,75)],'L')
    pts=[(16,18),(26,16),(34,22),(43,19),(52,24),(62,22),(62,29),(58,38),(46,49),(39,58),(32,64),(25,57),(28,48),(20,38),(21,29)]
    poly(c,pts,'Y');line(c,pts+[pts[0]],'H',2);line(c,[(37,13),(37,48)],'D',3)
    d=round(2*sin(t*2*pi));poly(c,[(39,12),(69,12+d),(69,32+d),(39,32)],'Y')
    for i in range(4):y=14+i*5;poly(c,[(39,y),(69,y+d),(69,y+2+d),(39,y+2)],'R')
    c.outline();return c


def frame_madrid(f,n):
    c=Canvas();t=f/n
    # The bear and strawberry tree sculpture in Puerta del Sol.
    c.rect(5,5,70,69,'L');c.rect(5,66,70,8,'N');c.rect(10,59,60,8,'D');c.rect(43,27,8,32,'H');poly(c,[(29,24),(31,12),(43,7),(56,10),(65,19),(64,30),(53,37),(39,35),(30,31)],'G')
    for x,y in ((36,18),(49,13),(56,23),(42,28),(60,29)):c.rect(x,y,4,4,'R')
    poly(c,[(17,40),(23,33),(34,32),(39,38),(35,45),(34,52),(38,59),(26,59),(22,49),(19,59),(11,59),(13,48)],'H');poly(c,[(26,24),(31,20),(37,23),(42,27),(44,32),(36,37),(27,34)],'T');c.rect(28,20,5,5,'H');c.rect(37,26,3,3,'K');line(c,[(33,40),(43,31),(47,30)],'H',6);line(c,[(31,44),(40,38),(46,38)],'T',5)
    d=round(2*sin(t*2*pi));c.rect(15,8+d,9,3,'W');c.outline();return c


def frame_paris(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');c.rect(5,69,70,5,'G')
    poly(c,[(39,5),(42,5),(45,23),(49,40),(57,55),(69,69),(54,69),(49,60),(31,60),(26,69),(11,69),(23,55),(31,40),(35,23)],'H')
    poly(c,[(39,25),(41,25),(44,39),(36,39)],'C');poly(c,[(35,45),(45,45),(51,55),(29,55)],'C');poly(c,[(33,62),(47,62),(50,69),(30,69)],'C');c.rect(29,39,22,4,'T');c.rect(22,54,36,4,'T');c.rect(38,1,4,9,'D')
    for x in (10,65):c.rect(x,60,4,9,'H');poly(c,[(x-5,61),(x+2,49),(x+9,61)],'G')
    d=round(2*sin(t*2*pi));c.rect(53+d,12,16,4,'W');c.rect(57+d,9,8,5,'W');c.outline();return c


def frame_london(f,n):
    c=Canvas();t=f/n
    # Elizabeth Tower and Westminster silhouette with a recognizable red double-decker.
    c.rect(5,5,70,69,'C');c.rect(32,34,42,28,'T');c.rect(36,29,5,33,'H');c.rect(51,26,5,36,'H');c.rect(65,29,5,33,'H')
    for x in (42,57,70):c.rect(x,40,3,10,'B')
    c.rect(12,21,21,41,'T');poly(c,[(9,21),(22,5),(36,21)],'H');c.rect(21,2,3,8,'D');c.rect(15,24,15,15,'W');c.rect(17,26,11,11,'L');line(c,[(22,31),(22,27)],'D',1);line(c,[(22,31),(26,33)],'D',1);c.rect(17,43,4,17,'H');c.rect(25,43,4,17,'H');c.rect(5,62,70,12,'N')
    x=6+round(34*t);c.rect(x,48,29,18,'R');c.rect(x+2,50,25,5,'C');c.rect(x+2,58,25,4,'C');c.rect(x+7,49,2,14,'r');c.rect(x+18,49,2,14,'r');c.rect(x+4,64,5,6,'D');c.rect(x+21,64,5,6,'D');c.outline();return c


def frame_near(f,n):
    c=Canvas();t=f/n
    # A person stands close to a house; the short distance is explicitly marked.
    c.rect(5,65,70,9,'G');c.rect(41,32,31,33,'T');poly(c,[(35,32),(56,13),(77,32)],'R');c.rect(53,45,11,20,'H');c.rect(45,37,8,9,'B')
    x=22+round(3*sin(t*2*pi));c.rect(x-6,32,13,13,'S');c.rect(x-6,32,13,4,'H');c.rect(x-7,45,15,12,'B');c.rect(x-5,57,4,8,'D');c.rect(x+2,57,4,8,'D')
    line(c,[(x+8,69),(40,69)],'O',2);line(c,[(x+8,66),(x+8,72)],'O',2);line(c,[(40,66),(40,72)],'O',2);c.outline();return c


def frame_far(f,n):
    c=Canvas();t=f/n
    # A small distant house and a long perspective path establish remoteness.
    c.rect(5,5,70,69,'C');c.rect(5,30,70,44,'G');poly(c,[(59,29),(64,29),(42,74),(11,74)],'T');c.rect(56,20,13,11,'L');poly(c,[(53,20),(62,12),(72,20)],'R');c.rect(61,24,4,7,'H')
    c.rect(12,29,15,15,'E');c.rect(12,29,15,5,'h');c.rect(10,44,19,17,'P');c.rect(13,61,6,11,'D');c.rect(21,61,6,11,'D')
    d=round(2*sin(t*2*pi));line(c,[(32,40),(52,18+d)],'O',2);poly(c,[(46,16+d),(56,15+d),(54,25+d)],'O');c.outline();return c


def frame_left(f,n):
    c=Canvas();t=f/n
    # Left as a direction, using an unmistakable left-pointing arrow.
    x=round(5*sin(t*2*pi));poly(c,[(8+x,40),(34+x,14),(34+x,29),(70+x,29),(70+x,51),(34+x,51),(34+x,66)],'B');line(c,[(37+x,33),(65+x,33)],'C',3);c.outline();return c

DESTINATIONS={
 'barcelona':(frame_barcelona,'The distinctive slender towers and facade of the Sagrada Familia represent Barcelona.'),
 'catalonia':(frame_catalonia,'A simplified Mediterranean map highlights Catalonia alongside the four-striped Senyera.'),
 'madrid':(frame_madrid,'The bear and strawberry tree sculpture represents Madrid.'),
 'paris':(frame_paris,'The Eiffel Tower represents Paris.'),
 'london':(frame_london,'Elizabeth Tower, Westminster and a red double-decker bus represent London.'),
 'near':(frame_near,'A person stands close to a house, with the short distance explicitly indicated.'),
 'far':(frame_far,'A small house lies far away at the end of a long perspective path.'),
 'left':(frame_left,'A prominent animated arrow points toward the left.'),
}
