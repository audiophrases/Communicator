"""Individually drawn seasons, plants and natural objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_spring(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');c.rect(5,53,70,21,'G');c.rect(59,12,10,10,'Y');line(c,[(24,61),(24,30),(15,19)],'H',5);line(c,[(24,39),(36,22)],'H',3)
    for i,(x,y) in enumerate(((15,19),(24,27),(36,22),(25,12))):
        r=4+round(2*sin(t*pi));poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'M');c.rect(x-1,y-1,3,3,'Y')
    for i,(x,y) in enumerate(((12,62),(42,58),(57,66),(68,57))):
        d=round(2*sin(t*2*pi+i));line(c,[(x,y+8),(x+d,y)],'g',2);c.rect(x+d-3,y-3,7,5,('R','M','Y','W')[i]);c.rect(x+d-1,y-1,3,3,'O')
    c.outline();return c


def frame_summer(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');c.rect(5,38,70,14,'B');c.rect(5,52,70,22,'Y');x,y=59,20
    poly(c,[(x+round(10*cos(a*pi/16)),y+round(10*sin(a*pi/16))) for a in range(32)],'Y')
    for i in range(8):a=i*pi/4;line(c,[(x+round(12*cos(a)),y+round(12*sin(a))),(x+round(16*cos(a)),y+round(16*sin(a)))],'O',2)
    line(c,[(29,37),(29,65)],'H',3);poly(c,[(8,40),(13,30),(23,25),(35,25),(45,30),(50,40)],'R');poly(c,[(23,25),(20,40),(37,40),(35,25)],'W');poly(c,[(35,56),(59,56),(64,69),(40,69)],'P')
    d=round(3*sin(t*2*pi));line(c,[(49+d,45),(66+d,45)],'W',2);line(c,[(8-d,48),(21-d,48)],'C',2);c.outline();return c


def frame_autumn(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');c.rect(5,64,70,10,'T');line(c,[(32,67),(32,30)],'H',7);line(c,[(32,44),(15,22)],'H',4);line(c,[(32,39),(48,17)],'H',4)
    poly(c,[(8,26),(12,14),(25,9),(38,8),(51,15),(58,29),(49,39),(30,43),(16,37)],'O');poly(c,[(12,24),(25,11),(34,21),(27,37),(16,34)],'Y');poly(c,[(37,13),(51,17),(56,29),(46,36),(38,29)],'R')
    for i in range(5):
        x=14+i*12+round(3*sin(t*2*pi+i));y=43+int((t*25+i*7)%23);poly(c,[(x,y),(x+6,y-3),(x+5,y+5),(x-2,y+4)],('R','O','Y')[i%3])
    c.outline();return c


def frame_winter(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'N');poly(c,[(5,57),(21,50),(40,57),(57,48),(75,56),(75,74),(5,74)],'W');c.rect(15,35,27,25,'T');poly(c,[(10,35),(29,17),(47,35)],'R');poly(c,[(10,33),(29,15),(47,33),(41,33),(29,22),(17,33)],'W');c.rect(25,46,8,14,'H');c.rect(18,39,6,6,'Y');c.rect(36,39,5,6,'Y')
    c.rect(59,56,4,10,'H');poly(c,[(61,14),(48,36),(55,36),(44,54),(74,54),(66,36),(72,36)],'g');poly(c,[(61,14),(53,28),(69,28)],'W');poly(c,[(53,39),(68,39),(74,49),(48,49)],'W')
    for i,(x,y) in enumerate(((12,8),(42,10),(70,8),(50,27),(8,46))):d=round(4*sin(t*2*pi+i));c.rect(x,y+d,2,2,'W');c.rect(x-2,y+2+d,6,1,'W');c.rect(x,y-2+d,2,6,'W')
    c.outline();return c


def frame_flower(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*2*pi))
    line(c,[(40,74),(40,45),(40+d,29)],'G',5);poly(c,[(39,59),(20,43),(12,45),(17,58),(30,63)],'G');poly(c,[(42,53),(58,39),(69,42),(62,53),(49,58)],'g')
    for i in range(8):
        a=i*pi/4;x=40+d+round(17*cos(a));y=28+round(17*sin(a));poly(c,[(x+round(10*cos(k*pi/12)),y+round(10*sin(k*pi/12))) for k in range(24)],'M')
    poly(c,[(40+d+round(10*cos(k*pi/16)),28+round(10*sin(k*pi/16))) for k in range(32)],'Y');c.rect(37+d,24,6,5,'L');c.outline();return c


def frame_plant(f,n):
    c=Canvas();t=f/n;d=round(3*sin(t*2*pi))
    poly(c,[(19,48),(61,48),(54,74),(26,74)],'O');c.rect(16,45,48,8,'T');c.rect(21,46,38,3,'H');line(c,[(40,47),(40,27),(42+d,10)],'G',4)
    for x,y,side in ((40,36,-1),(40,25,1),(41,16,-1)):
        poly(c,[(x,y),(x+side*12,y-11),(x+side*24,y-12+d),(x+side*20,y+2),(x+side*9,y+5)],'G');line(c,[(x,y),(x+side*17,y-5+d)],'g',2)
    c.outline();return c


def frame_stone(f,n):
    c=Canvas();t=f/n
    poly(c,[(8,49),(16,24),(32,11),(50,9),(68,25),(75,47),(65,65),(44,73),(22,66)],'N');poly(c,[(16,24),(32,11),(50,9),(68,25),(50,36),(28,33)],'W');poly(c,[(50,36),(68,25),(75,47),(65,65),(44,73),(47,51)],'n');line(c,[(16,24),(28,33),(24,51),(44,73)],'D',2)
    d=round(2*sin(t*2*pi));line(c,[(34+d,18),(48+d,16)],'L',3);c.outline();return c


def frame_star(f,n):
    c=Canvas();t=f/n
    # A bright five-point star twinkles against a dark night-sky background.
    c.rect(5,5,70,70,'D');pts=[]
    for i in range(10):a=-pi/2+i*pi/5;r=27 if i%2==0 else 12;pts.append((40+round(r*cos(a)),40+round(r*sin(a))))
    poly(c,pts,'Y');poly(c,[(40,13),(40,40),(14,32),(29,44),(24,62),(40,40),(56,62),(51,44),(66,32),(40,40)],'y');c.rect(38,34,4,8,'L')
    for i,(x,y) in enumerate(((15,14),(66,17),(12,64),(66,64))):r=1+round(2*(.5+.5*sin(t*4*pi+i)));line(c,[(x-r,y),(x+r,y)],'W',1);line(c,[(x,y-r),(x,y+r)],'W',1)
    c.outline();return c

NATURE_SEASONS={
 'spring':(frame_spring,'Blossoms and newly emerging flowers indicate the spring season.'),
 'summer':(frame_summer,'A bright sun, warm beach and parasol illustrate summer.'),
 'autumn':(frame_autumn,'A tree with orange and golden foliage sheds falling leaves.'),
 'winter':(frame_winter,'A snow-covered house and evergreen tree stand amid falling snow.'),
 'flower':(frame_flower,'A single pink flower has distinct petals, a stem and green leaves.'),
 'plant':(frame_plant,'A leafy green plant grows from soil inside a terracotta pot.'),
 'stone':(frame_stone,'A single irregular natural stone has angular faces and mineral shading.'),
 'star':(frame_star,'A conventional golden five-point star twinkles against a night sky.'),
}
