"""Individually drawn public services and outdoor destinations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bank(f,n):
    c=Canvas();t=f/n
    c.rect(5,68,70,7,'N');c.rect(9,28,62,40,'L');poly(c,[(5,28),(40,7),(75,28)],'B');c.rect(9,27,62,5,'b')
    for x in (13,24,49,60):c.rect(x,34,7,28,'W');c.rect(x+5,35,2,26,'N')
    c.rect(34,40,12,28,'D');c.rect(37,43,6,22,'C');c.rect(10,64,60,4,'T')
    x,y=40,20
    for r,col in ((9,'y'),(7,'Y')):poly(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(24)],col)
    line(c,[(44,16),(39,15),(36,18),(36,23),(39,25),(44,24)],'H',2);line(c,[(35,19),(42,19)],'H',1);line(c,[(35,22),(42,22)],'H',1)
    d=round(2*sin(t*2*pi));c.rect(37+d,14,2,2,'L');c.outline();return c


def frame_post_office(f,n):
    c=Canvas();t=f/n
    # A postal counter, envelope signage and parcel convey the postal service.
    c.rect(6,19,68,55,'T');c.rect(6,5,68,14,'B');c.rect(27,8,26,10,'Y');line(c,[(28,9),(40,16),(52,9)],'H',2)
    c.rect(12,26,36,31,'C');c.rect(15,29,30,25,'L');c.rect(23,30,13,13,'E');c.rect(23,30,13,4,'h');c.rect(22,43,15,12,'B');c.rect(9,55,42,6,'H')
    c.rect(53,26,17,48,'H');c.rect(56,29,11,30,'C');c.rect(63,63,3,3,'Y')
    x=13+round(9*min(1,t*1.6));c.rect(x,46,16,10,'W');line(c,[(x,46),(x+8,52),(x+16,46)],'N',1)
    c.rect(5,63,22,10,'T');c.rect(14,63,4,10,'Y');c.outline();return c


def frame_office(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'L');c.rect(9,9,29,25,'C');c.rect(22,9,3,25,'W');c.rect(9,21,29,3,'W');c.rect(5,65,70,9,'N')
    c.rect(11,49,60,7,'T');c.rect(15,56,5,17,'H');c.rect(63,56,5,17,'H');c.rect(15,29,28,19,'D');c.rect(18,32,22,13,'B');c.rect(26,48,6,3,'N');c.rect(19,50,21,3,'N')
    c.rect(51,22,15,16,'S');c.rect(51,22,15,5,'H');c.rect(54,30,3,3,'K');c.rect(62,30,3,3,'K');c.rect(48,38,21,12,'P')
    d=round(2*sin(t*4*pi));line(c,[(49,42),(43,47),(37+d,50)],'S',4);c.rect(57,57,14,16,'B');c.rect(60,73,3,3,'D');c.outline();return c


def frame_hotel(f,n):
    c=Canvas();t=f/n
    # A hotel reception desk features a room key and a guest checking in.
    c.rect(5,5,70,69,'L');c.rect(12,8,56,12,'B')
    for i in range(5):
        x=18+i*11;y=14;poly(c,[(x,y-4),(x+2,y-1),(x+5,y-1),(x+3,y+1),(x+4,y+4),(x,y+2),(x-4,y+4),(x-3,y+1),(x-5,y-1),(x-2,y-1)],'Y')
    c.rect(45,25,15,16,'E');c.rect(45,25,15,5,'h');c.rect(43,41,20,13,'B');c.rect(32,49,43,8,'H');c.rect(35,57,37,17,'T');c.rect(48,61,12,7,'Y')
    c.rect(10,26,16,17,'S');c.rect(10,26,16,5,'A');c.rect(8,43,20,20,'G');c.rect(11,63,6,11,'D');c.rect(20,63,6,11,'D');c.rect(3,60,8,12,'P');c.rect(5,57,4,3,'D')
    d=round(3*sin(t*2*pi));line(c,[(26,46),(34,42),(42+d,44)],'S',4);c.rect(42+d,42,9,4,'Y');c.rect(48+d,45,2,4,'Y');c.outline();return c


def frame_garden(f,n):
    c=Canvas();t=f/n
    # A cultivated private garden has flower beds, a fence and tended plants.
    c.rect(5,5,70,69,'G');c.rect(5,18,70,4,'T');c.rect(5,30,70,4,'T')
    for x in range(8,75,11):poly(c,[(x,35),(x,12),(x+3,7),(x+6,12),(x+6,35)],'W')
    poly(c,[(8,45),(27,38),(46,45),(42,72),(10,72)],'H');poly(c,[(49,42),(71,42),(73,72),(47,72)],'T')
    for i,(x,y) in enumerate(((15,53),(28,49),(37,59),(20,68))):
        d=round(2*sin(t*2*pi+i));line(c,[(x,y+6),(x,y-8+d)],'G',2);c.rect(x-5,y-10+d,10,5,('R','M','Y','P')[i]);c.rect(x-2,y-12+d,4,9,('R','M','Y','P')[i]);c.rect(x-1,y-9+d,3,3,'Y')
    for x,y in ((55,51),(65,62)):poly(c,[(x-5,y),(x,y-8),(x+5,y),(x,y+8)],'G')
    c.outline();return c


def frame_farm(f,n):
    c=Canvas();t=f/n
    # A barn, cultivated fields and a moving tractor represent a working farm.
    c.rect(5,5,70,69,'C');c.rect(5,33,70,41,'G');c.rect(8,22,29,29,'R');poly(c,[(5,22),(23,8),(40,22)],'H');c.rect(17,34,11,17,'H');line(c,[(17,34),(28,51)],'W',1);line(c,[(28,34),(17,51)],'W',1)
    for i in range(4):line(c,[(5+i*15,73),(39+i*8,39)],'T',4)
    x=43+round(10*t);c.rect(x,48,19,9,'G');c.rect(x+3,38,12,12,'B');c.rect(x+5,40,8,7,'C');c.rect(x+14,43,7,5,'H');c.rect(x-2,54,10,10,'D');c.rect(x+1,57,4,4,'N');c.rect(x+13,56,7,7,'D');c.rect(x+15,58,3,3,'N');c.outline();return c


def frame_beach(f,n):
    c=Canvas();t=f/n
    # A sandy shore meets animated sea waves beside a beach umbrella.
    c.rect(5,5,70,69,'C');poly(c,[(5,37),(25,32),(47,40),(75,34),(75,74),(5,74)],'Y');poly(c,[(5,19),(75,19),(75,35),(49,42),(25,35),(5,40)],'B')
    d=round(3*sin(t*2*pi));line(c,[(5,39+d),(25,34+d),(49,41+d),(75,35+d)],'W',3);c.rect(62,9,10,10,'Y')
    line(c,[(29,45),(37,70)],'H',3);poly(c,[(9,51),(13,42),(23,36),(34,36),(44,42),(49,51)],'R');poly(c,[(23,36),(34,36),(38,51),(20,51)],'W');poly(c,[(43,59),(64,56),(70,68),(49,72)],'P');c.rect(48,61,15,3,'M');c.outline();return c


def frame_village(f,n):
    c=Canvas();t=f/n
    # A small rural settlement of modest houses is surrounded by countryside.
    c.rect(5,5,70,69,'C');poly(c,[(5,34),(20,16),(34,29),(52,11),(75,32),(75,74),(5,74)],'G');poly(c,[(5,60),(34,48),(47,50),(75,71),(75,74),(5,74)],'T')
    for x,y,col in ((10,28,'R'),(34,36,'B'),(55,23,'O')):
        c.rect(x,y+9,17,19,'L');poly(c,[(x-3,y+9),(x+8,y),(x+20,y+9)],col);c.rect(x+3,y+13,5,6,'C');c.rect(x+10,y+17,5,11,'H')
    d=round(2*sin(t*2*pi));c.rect(7,8+d,10,4,'W');c.rect(18,8+d,6,3,'W');c.outline();return c

PLACES_SERVICES={
 'bank':(frame_bank,'A bank building has columns and a euro coin emblem.'),
 'post office':(frame_post_office,'A postal clerk handles an envelope at a counter beside a parcel.'),
 'office':(frame_office,'An office worker sits at a desk with a computer.'),
 'hotel':(frame_hotel,'A guest with luggage receives a room key at a hotel reception desk.'),
 'garden':(frame_garden,'A cultivated garden contains flower beds, a fence and tended plants.'),
 'farm':(frame_farm,'A barn, cultivated fields and moving tractor represent a working farm.'),
 'beach':(frame_beach,'Sea waves meet a sandy beach beside an umbrella and towel.'),
 'village':(frame_village,'A small cluster of houses is surrounded by green countryside.'),
}
