"""Individually drawn homes and domestic rooms. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_house(f,n):
    c=Canvas();t=f/n
    c.rect(5,68,70,7,'G');c.rect(15,28,50,40,'T');poly(c,[(7,29),(40,5),(73,29)],'R');poly(c,[(17,28),(40,11),(63,28)],'r');c.rect(52,8,9,13,'H');c.rect(35,43,14,25,'H');c.rect(44,55,3,3,'Y')
    for x in (20,51):c.rect(x,35,10,13,'B');c.rect(x+2,37,6,9,'C');c.rect(x+4,35,2,13,'W')
    c.rect(33,68,19,7,'N');d=round(2*sin(t*2*pi));line(c,[(57,5),(54,2+d)],'N',2);c.outline();return c


def frame_home(f,n):
    c=Canvas();t=f/n
    # A person returns to a familiar, warmly lit home.
    c.rect(5,69,70,6,'G');c.rect(39,26,34,43,'T');poly(c,[(33,27),(56,7),(79,27)],'R');c.rect(47,34,17,14,'Y');c.rect(54,34,3,14,'H');c.rect(53,50,12,19,'H');c.rect(56,53,6,16,'L')
    x=12+round(23*min(1,t*1.6));c.rect(x-7,29,15,16,'S');c.rect(x-7,29,15,5,'H');c.rect(x+3,37,3,3,'K');c.rect(x-9,45,19,14,'B');d=round(4*sin(t*8*pi));line(c,[(x-4,59),(x-4+d,70)],'D',4);line(c,[(x+4,59),(x+4-d,70)],'D',4)
    poly(c,[(56,14),(51,9),(47,11),(47,16),(56,23),(65,16),(65,11),(61,9)],'M');c.outline();return c


def frame_apartment(f,n):
    c=Canvas();t=f/n
    # One dwelling within a larger multi-storey residential building is highlighted.
    c.rect(12,5,56,68,'N');c.rect(17,9,46,61,'T');c.rect(10,73,60,3,'D')
    for row in range(3):
        y=12+row*18
        for x in (21,43):c.rect(x,y,16,13,'B');c.rect(x+2,y+2,12,9,'C');c.rect(x+7,y,2,13,'W');c.rect(x-2,y+13,20,3,'D')
    c.rect(30,60,17,13,'H');c.rect(33,62,11,11,'C');c.rect(19,28,20,18,'Y');c.rect(23,31,12,12,'L');c.rect(28,31,2,12,'T')
    d=round(2*sin(t*2*pi));line(c,[(6,37),(16+d,37)],'O',3);poly(c,[(13+d,32),(21+d,37),(13+d,42)],'O');c.outline();return c


def frame_building(f,n):
    c=Canvas();t=f/n
    # A substantial multi-storey building, without residential or commercial signage.
    poly(c,[(10,15),(49,5),(70,17),(70,73),(10,73)],'N');poly(c,[(10,15),(49,5),(49,73),(10,73)],'B');poly(c,[(49,5),(70,17),(70,73),(49,73)],'b')
    for row in range(4):
        y=20+row*11
        for x in (15,31):c.rect(x,y,10,7,'C');c.rect(x+2,y+1,3,4,'W')
        c.rect(55,y-3,10,7,'C')
    c.rect(25,62,13,11,'D');c.rect(4,73,72,3,'G');d=round(2*sin(t*2*pi));c.rect(33,21+d,5,3,'Y');c.outline();return c


def frame_bedroom(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');c.rect(8,8,30,25,'C');c.rect(20,8,3,25,'T');c.rect(8,20,30,3,'T');c.rect(5,62,70,12,'T')
    c.rect(8,39,7,32,'H');c.rect(14,48,42,18,'N');c.rect(15,43,16,10,'W');poly(c,[(31,43),(56,43),(63,52),(63,66),(31,66)],'B');c.rect(34,49,25,4,'C');c.rect(57,61,6,12,'H');c.rect(14,66,5,7,'H')
    c.rect(63,46,12,17,'H');c.rect(67,35,4,11,'T');poly(c,[(64,29),(73,29),(76,37),(61,37)],'Y');d=round(2*sin(t*2*pi));c.rect(67,30+d,4,3,'L');c.outline();return c


def frame_bathroom(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C')
    for x in range(5,76,14):line(c,[(x,5),(x,58)],'W',1)
    for y in range(5,59,13):line(c,[(5,y),(75,y)],'W',1)
    c.rect(5,59,70,15,'N');c.rect(11,38,18,19,'W');c.rect(12,32,16,8,'N');c.rect(18,34,7,2,'D');poly(c,[(11,52),(37,52),(35,61),(27,65),(16,63)],'W');c.rect(20,63,12,10,'W')
    c.rect(44,10,24,20,'N');c.rect(47,13,18,14,'B');c.rect(48,14,3,11,'W');poly(c,[(40,39),(72,39),(66,48),(46,48)],'W');c.rect(51,48,10,23,'W');line(c,[(54,39),(54,33),(61,33),(61,37)],'D',2)
    y=37+int(t*8);c.rect(60,y,2,3,'B');c.outline();return c


def frame_bath(f,n):
    c=Canvas();t=f/n
    # A freestanding bathtub filled with water and foam.
    poly(c,[(6,36),(74,36),(68,59),(58,67),(22,67),(12,59)],'N');poly(c,[(6,36),(16,26),(64,26),(74,36),(64,45),(16,45)],'W');poly(c,[(12,36),(20,30),(60,30),(68,36),(60,41),(20,41)],'C')
    for i,(x,y) in enumerate(((20,33),(30,28),(40,34),(50,28),(59,34))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x-5,y+d),(x-3,y-4+d),(x+3,y-4+d),(x+5,y+d),(x+3,y+4+d),(x-3,y+4+d)],'W')
    poly(c,[(6,38),(16,46),(64,46),(74,38),(68,59),(58,67),(22,67),(12,59)],'W');c.rect(16,65,6,9,'D');c.rect(58,65,6,9,'D');line(c,[(65,27),(65,17),(58,17),(58,23)],'N',4);c.outline();return c


def frame_shower(f,n):
    c=Canvas();t=f/n
    # An overhead shower head releases falling streams into a shower tray.
    c.rect(8,5,64,69,'C');c.rect(12,9,56,61,'L');c.rect(13,9,4,61,'N');c.rect(63,9,4,61,'N');c.rect(10,67,60,7,'N')
    line(c,[(18,37),(18,14),(38,14),(38,23)],'D',4);poly(c,[(26,24),(50,24),(56,31),(20,31)],'N');c.rect(22,31,32,3,'D')
    for i,x in enumerate((24,32,40,48,54)):
        for j in range(3):y=36+int((t*15+j*10+i*2)%30);line(c,[(x,y),(x-2,y+5)],'B',2)
    c.rect(48,54,10,4,'N');c.rect(52,52,3,8,'D');c.outline();return c

PLACES_HOME={
 'house':(frame_house,'A detached house has a pitched roof, windows, chimney and front door.'),
 'home':(frame_home,'A person returns to a familiar warmly lit home.'),
 'apartment':(frame_apartment,'One specific dwelling within a larger residential building is highlighted.'),
 'building':(frame_building,'A substantial multi-storey building has repeated windows and a main entrance.'),
 'bedroom':(frame_bedroom,'A domestic room contains a bed, pillow, blanket and bedside lamp.'),
 'bathroom':(frame_bathroom,'A tiled domestic bathroom contains a toilet, sink and mirror.'),
 'bath':(frame_bath,'A freestanding bathtub contains water and moving foam.'),
 'shower':(frame_shower,'An overhead shower head releases streams of water into a shower tray.'),
}
