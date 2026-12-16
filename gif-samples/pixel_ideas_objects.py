"""Individually authored objects, grouping and visual-information concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bit(f,n):
    c=Canvas();t=f/n
    # A small piece separates from a larger bar of chocolate.
    c.rect(8,26,45,43,'H');c.rect(11,29,39,37,'T');
    for i in range(3):
        for j in range(3):
            if (i,j)!=(2,0):
                x=12+i*13;y=30+j*12;c.rect(x,y,11,10,'H');c.rect(x+2,y+2,7,2,'T')
    c.rect(37,27,15,14,'L');u=min(1,t*1.35);x=38+round(21*u);y=30-round(18*u);c.rect(x,y,11,10,'H');c.rect(x+2,y+2,7,2,'T');c.outline();return c


def frame_block(f,n):
    c=Canvas();t=f/n
    # A single solid building block rotates slightly, exposing its faces.
    d=round(5*sin(t*2*pi));poly(c,[(9,26),(35+d,9),(72,25),(46+d,43)],'Y');poly(c,[(9,26),(46+d,43),(46+d,73),(9,56)],'O');poly(c,[(46+d,43),(72,25),(72,55),(46+d,73)],'o');line(c,[(14,28),(45+d,42),(67,27)],'W',1);c.outline();return c


def frame_case(f,n):
    c=Canvas();t=f/n
    # A protective carrying case opens to reveal its contents.
    c.rect(10,36,60,35,'B');c.rect(14,40,52,27,'b');c.rect(15,43,50,21,'N');c.rect(20,46,16,15,'Y');c.rect(43,46,16,15,'G');line(c,[(31,71),(31,75),(49,75),(49,71)],'D',3);u=min(1,t*1.35);h=5+round(24*u);poly(c,[(10,36),(70,36),(65,36-h),(15,36-h)],'B');poly(c,[(15,33),(65,33),(61,39-h),(19,39-h)],'b');c.rect(36,67,8,4,'Y');c.outline();return c


def frame_category(f,n):
    c=Canvas();t=f/n
    # Objects are sorted into categories by their shape.
    c.rect(6,33,32,40,'L');c.rect(42,33,32,40,'L');c.rect(6,33,32,5,'B');c.rect(42,33,32,5,'G');
    for x,y in ((16,48),(28,62)):c.rect(x-5,y-5,11,11,'B')
    for x,y in ((52,48),(64,62)):poly(c,[(x,y-6),(x+6,y+5),(x-6,y+5)],'G')
    u=min(1,t*1.35);x=40-round(18*u);y=10+round(40*u);c.rect(x-5,y-5,11,11,'B');c.outline();return c


def frame_variety(f,n):
    c=Canvas();t=f/n
    # A collection contains several different kinds of fruit.
    c.rect(7,44,66,8,'T');poly(c,[(10,52),(70,52),(63,72),(17,72)],'H');
    for x in range(19,64,7):line(c,[(x,54),(x,69)],'T',2)
    poly(c,[(10,34),(14,26),(24,26),(30,33),(27,44),(15,44)],'R');line(c,[(20,27),(22,21),(27,22)],'G',2);poly(c,[(29,18),(33,29),(43,35),(53,30),(50,40),(42,45),(33,40),(27,30)],'Y');poly(c,[(59+round(10*cos(a*pi/12)),35+round(10*sin(a*pi/12))) for a in range(24)],'O');c.rect(57,23,5,4,'G');d=round(3*sin(t*2*pi));
    for x,y in ((44,17),(50,17),(41,23),(47,23),(53,23),(47,29)):c.rect(x-3,y-3+d,6,6,'P')
    c.outline();return c


def frame_content(f,n):
    c=Canvas();t=f/n
    # The contents of an open book are revealed as a page turns.
    poly(c,[(7,14),(24,9),(40,15),(56,9),(73,14),(73,69),(56,64),(40,70),(24,64),(7,69)],'B');poly(c,[(11,17),(25,13),(40,19),(55,13),(69,17),(69,64),(55,59),(40,65),(25,59),(11,64)],'W');line(c,[(40,19),(40,65)],'H',1);c.rect(16,23,18,14,'C');poly(c,[(17,35),(23,27),(28,31),(33,25),(33,35)],'G');
    for y in (43,49,55):c.rect(16,y,17,2,'N')
    for y in (25,33,41,49,55):c.rect(46,y,18,2,'N')
    w=round(18*sin(t*pi));
    if w>0:poly(c,[(40,19),(40+w,12),(40+w,57),(40,65)],'L')
    c.outline();return c


def frame_image(f,n):
    c=Canvas();t=f/n
    # A developed photographic image becomes fully visible within a frame.
    c.rect(8,9,64,62,'W');c.rect(13,14,54,46,'C');c.rect(53,19,8,8,'Y');poly(c,[(13,47),(29,23),(40,38),(53,29),(67,47),(67,60),(13,60)],'N');poly(c,[(22,33),(29,23),(36,33),(29,30)],'W');poly(c,[(13,51),(28,44),(40,52),(55,43),(67,51),(67,60),(13,60)],'G');u=min(1,t*1.35);w=round(54*(1-u));
    if w>0:c.rect(67-w,14,w,46,'N')
    c.outline();return c


def frame_detail(f,n):
    c=Canvas();t=f/n
    # A magnifier reveals a small vein pattern within a larger leaf.
    poly(c,[(7,39),(23,12),(51,9),(70,18),(64,44),(44,61),(19,58)],'G');line(c,[(9,64),(29,45),(60,19)],'g',3);line(c,[(22,50),(20,30)],'g',1);line(c,[(34,39),(50,46)],'g',1);line(c,[(45,30),(43,17)],'g',1);d=round(5*sin(t*2*pi));x=48+d;y=35;poly(c,[(x+round(17*cos(a*pi/24)),y+round(17*sin(a*pi/24))) for a in range(48)],'L');line(c,[(x-12,y+11),(x+11,y-11)],'g',3);line(c,[(x-5,y+4),(x-6,y-9)],'g',2);line(c,[(x+2,y-2),(x+12,y+4)],'g',2);line(c,[(x+round(17*cos(a*pi/24)),y+round(17*sin(a*pi/24))) for a in range(49)],'D',3);line(c,[(x+12,y+12),(x+20,y+27)],'H',5);c.outline();return c

IDEAS_OBJECTS={
 'bit':(frame_bit,'A small piece separates from a larger chocolate bar.'),
 'block':(frame_block,'A solid building block displays its three-dimensional faces.'),
 'case':(frame_case,'A protective carrying case opens to reveal its contents.'),
 'category':(frame_category,'Objects are grouped according to shared shape characteristics.'),
 'variety':(frame_variety,'A basket contains several different kinds of fruit.'),
 'content':(frame_content,'The information and illustrations inside a book are revealed.'),
 'image':(frame_image,'A photographic image becomes visible within its frame.'),
 'detail':(frame_detail,'A magnifier reveals a small feature of a leaf.'),
}
