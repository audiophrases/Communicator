"""Individually drawn furniture and household objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_chair(f,n):
    c=Canvas();t=f/n
    # Three-quarter wooden chair with a slatted back, seat and four legs.
    poly(c,[(18,9),(48,5),(48,37),(18,43)],'H');poly(c,[(22,13),(44,10),(44,35),(22,39)],'L');c.rect(30,12,4,24,'T');c.rect(39,10,4,25,'T')
    poly(c,[(18,43),(48,37),(68,49),(38,57)],'T');poly(c,[(18,43),(38,57),(38,62),(18,48)],'H');poly(c,[(38,57),(68,49),(68,54),(38,62)],'H')
    for x,y,h in ((18,47,19),(45,39,23),(38,60,15),(64,53,18)):c.rect(x,y,5,h,'H');c.rect(x,y,2,h-2,'T')
    d=round(2*sin(t*2*pi));line(c,[(24+d,43),(44+d,39),(60+d,49)],'L',2);c.outline();return c


def frame_table(f,n):
    c=Canvas();t=f/n
    # A rectangular wooden table is seen from above and in front.
    for x,y,h in ((10,28,31),(49,13,35),(25,48,25),(65,32,28)):
        c.rect(x,y,7,h,'H');c.rect(x+1,y,3,h-2,'T')
    poly(c,[(6,25),(48,9),(74,30),(31,48)],'L');poly(c,[(6,25),(31,48),(31,54),(6,31)],'T');poly(c,[(31,48),(74,30),(74,36),(31,54)],'H')
    for i in range(3):line(c,[(13+i*5,25+i*5),(49+i*5,12+i*5)],'T',1)
    d=round(2*sin(t*2*pi));line(c,[(19+d,24),(41+d,16)],'W',2);c.outline();return c


def frame_bed(f,n):
    c=Canvas();t=f/n
    # A standalone bed with a headboard, mattress, pillow and neatly arranged bedding.
    poly(c,[(7,14),(29,5),(29,39),(7,48)],'H');poly(c,[(11,17),(25,11),(25,37),(11,43)],'T');poly(c,[(7,40),(29,31),(73,54),(50,66)],'N');poly(c,[(7,35),(29,26),(73,49),(50,61)],'W');poly(c,[(7,35),(50,61),(50,67),(7,41)],'N');poly(c,[(50,61),(73,49),(73,55),(50,67)],'N')
    poly(c,[(13,34),(27,28),(42,36),(28,43)],'L');line(c,[(17,34),(28,30),(38,36)],'W',2)
    d=round(sin(t*2*pi));poly(c,[(30,43),(46,36),(73,49+d),(50,61+d)],'B');line(c,[(35,43),(48,38),(67,49+d)],'C',3);c.rect(9,43,5,12,'H');c.rect(48,66,5,9,'H');c.rect(68,55,5,11,'H');c.outline();return c


def frame_cupboard(f,n):
    c=Canvas();t=f/n
    # A tall storage cupboard with shelves revealed as one door opens.
    c.rect(12,6,56,66,'H');c.rect(16,10,48,58,'T');c.rect(20,14,40,50,'D');c.rect(20,31,40,4,'T');c.rect(20,49,40,4,'T')
    c.rect(24,18,11,13,'B');c.rect(39,21,15,10,'L');c.rect(24,38,16,11,'G');c.rect(44,40,10,9,'Y');c.rect(25,57,28,7,'N')
    c.rect(16,10,24,58,'T');c.rect(19,13,18,52,'L');c.rect(33,38,3,7,'H');d=round(16*min(1,t*1.6));poly(c,[(40+d,10),(64,10),(64,68),(40+d,68)],'T');c.rect(43+d,38,3,7,'H');c.rect(14,72,8,4,'D');c.rect(58,72,8,4,'D');c.outline();return c


def frame_shelf(f,n):
    c=Canvas();t=f/n
    # A single wall-mounted shelf supports a small plant and several objects.
    c.rect(5,49,70,7,'T');c.rect(5,49,70,2,'L');poly(c,[(14,56),(26,56),(14,70)],'D');poly(c,[(54,56),(66,56),(66,70)],'D')
    c.rect(10,26,10,23,'B');c.rect(21,31,10,18,'R');c.rect(12,29,6,3,'W');c.rect(23,34,6,3,'W');poly(c,[(46,36),(65,36),(61,49),(50,49)],'H');line(c,[(55,36),(55,18)],'G',2);d=round(2*sin(t*2*pi));poly(c,[(55,26),(43,22+d),(45,16+d),(55,21)],'G');poly(c,[(55,30),(67,18-d),(70,23-d),(62,29)],'g');c.outline();return c


def frame_furniture(f,n):
    c=Canvas();t=f/n
    # A furnished room contains multiple distinct pieces of household furniture.
    c.rect(5,5,70,69,'L');c.rect(5,59,70,15,'T');c.rect(8,10,19,49,'H');c.rect(11,13,13,42,'T');c.rect(16,31,3,6,'Y')
    c.rect(31,35,39,24,'B');c.rect(33,27,35,18,'C');c.rect(28,42,9,17,'b');c.rect(64,42,9,17,'b');c.rect(37,49,27,10,'B');c.rect(33,59,6,5,'H');c.rect(63,59,6,5,'H')
    c.rect(39,65,21,4,'H');c.rect(41,69,4,5,'H');c.rect(54,69,4,5,'H');c.rect(69,12,3,17,'D');poly(c,[(64,9),(76,9),(78,20),(62,20)],'Y');d=round(2*sin(t*2*pi));c.rect(67,11+d,5,3,'L');c.outline();return c


def frame_blanket(f,n):
    c=Canvas();t=f/n
    # A thick folded blanket is partially unfolded to reveal its woven pattern.
    d=round(4*sin(t*pi));poly(c,[(12,17),(61,12),(69,49+d),(20,58+d)],'P')
    for i in range(5):line(c,[(17+i*9,17-i),(25+i*9,55+d-i)],'M',3)
    poly(c,[(20,45+d),(69,37+d),(69,60),(20,70)],'p');poly(c,[(20,45+d),(69,37+d),(69,44+d),(20,52+d)],'P')
    for i in range(6):line(c,[(24+i*8,50+d-i),(24+i*8,65-i)],'M',2)
    for i in range(9):x=20+i*5;line(c,[(x,70-i),(x,75-i)],'P',2)
    c.outline();return c


def frame_carpet(f,n):
    c=Canvas();t=f/n
    # A decorative woven carpet unrolls across a wooden floor.
    c.rect(5,5,70,70,'T')
    for y in range(16,75,12):c.rect(5,y,70,1,'H')
    end=37+round(28*min(1,t*1.5));c.rect(14,12,52,end-12,'R');c.rect(18,16,44,end-16,'Y');c.rect(22,20,36,end-20,'B')
    for y in range(25,end-4,14):poly(c,[(40,y-5),(53,y),(40,y+5),(27,y)],'Y')
    c.rect(12,end-4,56,9,'r');c.rect(14,end-2,52,3,'M');c.rect(14,8,52,4,'L')
    for x in range(16,66,5):c.rect(x,5,2,6,'L')
    c.outline();return c

THINGS_FURNITURE={
 'chair':(frame_chair,'A three-quarter wooden chair shows a slatted back, seat and four legs.'),
 'table':(frame_table,'A rectangular wooden tabletop is supported by four legs.'),
 'bed':(frame_bed,'A standalone bed has a headboard, mattress, pillow and bedding.'),
 'cupboard':(frame_cupboard,'A tall cupboard opens to reveal shelves containing stored objects.'),
 'shelf':(frame_shelf,'A single wall-mounted shelf supports books and a potted plant.'),
 'furniture':(frame_furniture,'A furnished room contains a cupboard, sofa, table and lamp.'),
 'blanket':(frame_blanket,'A thick folded woven blanket partially unfolds to reveal its pattern.'),
 'carpet':(frame_carpet,'A decorative carpet unrolls across a wooden floor.'),
}
