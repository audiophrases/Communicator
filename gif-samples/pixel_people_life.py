"""Individual life-stage and family-related scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_baby(f,n):
    c=Canvas();t=f/n
    # A sleeping infant wrapped in a soft swaddle, with subtle breathing.
    d=round(2*sin(t*2*pi))
    poly(c,[(18,36),(29,27),(53,27),(65,39),(62,59+d),(48,73),(31,73),(18,58+d)],'C')
    poly(c,[(24,47),(39,37),(59,48),(48,65+d),(31,67+d)],'B')
    line(c,[(22,53),(51,40)],'W',3);line(c,[(31,68+d),(60,50)],'W',3)
    poly(c,[(24,12),(34,6),(47,6),(57,13),(61,25),(55,36),(46,42),(33,42),(23,34),(19,23)],'S')
    c.rect(35,9,10,4,'H');line(c,[(28,24),(32,26),(36,24)],'K',2);line(c,[(44,24),(48,26),(52,24)],'K',2)
    c.rect(37,32,8,4,'M');c.rect(39,33,4,2,'W');c.outline();return c


def frame_child(f,n):
    c=Canvas();t=f/n
    # A young child plays with chunky building blocks.
    poly(c,[(15,13),(32,13),(40,22),(40,35),(32,44),(15,44),(7,35),(7,22)],'E')
    c.rect(11,13,25,7,'h');c.rect(16,28,4,4,'K');c.rect(30,28,4,4,'K');line(c,[(17,36),(23,39),(30,36)],'K',2)
    c.rect(11,44,27,19,'Y');poly(c,[(11,63),(26,63),(27,71),(5,71)],'B');poly(c,[(28,63),(37,63),(45,71),(27,71)],'B')
    c.rect(50,56,19,17,'B');c.rect(54,58,11,4,'C');c.rect(54,39,14,14,'G')
    y=17+round(12*min(1,t*1.6));c.rect(56,y,12,12,'R');line(c,[(34,47),(44,35),(54,y+7)],'E',5)
    c.outline();return c


def frame_adult(f,n):
    c=Canvas();t=f/n
    # A grown adult stands beside a shorter child to establish the age contrast.
    poly(c,[(20,5),(36,5),(42,12),(42,23),(35,30),(21,30),(14,23),(14,12)],'E')
    c.rect(16,5,24,6,'h');c.rect(20,16,4,3,'K');c.rect(33,16,4,3,'K');line(c,[(23,23),(28,25),(33,23)],'K',1)
    c.rect(13,30,30,23,'B');line(c,[(15,34),(8,52)],'B',7);line(c,[(41,34),(48,52)],'B',7)
    line(c,[(21,52),(20,71)],'D',8);line(c,[(35,52),(36,71)],'D',8)
    c.rect(15,70,13,5,'K');c.rect(32,70,13,5,'K')
    c.rect(55,35,15,14,'S');c.rect(55,35,15,4,'A');c.rect(53,49,19,13,'P');line(c,[(58,62),(57,73)],'D',5);line(c,[(67,62),(68,73)],'D',5)
    d=round(2*sin(t*2*pi));poly(c,[(7+d,11),(3+d,11),(3+d,24),(7+d,24)],'O');line(c,[(5+d,28),(5+d,70)],'O',2)
    c.outline();return c


def frame_teenager(f,n):
    c=Canvas();t=f/n
    # An adolescent with school backpack and headphones, checking a phone.
    poly(c,[(27,6),(48,6),(57,14),(57,29),(48,39),(27,39),(18,29),(18,14)],'S')
    poly(c,[(18,14),(26,5),(45,3),(57,12),(57,20),(46,14),(32,17),(18,21)],'H')
    line(c,[(16,24),(16,13),(25,4),(48,4),(60,13),(60,25)],'P',3);c.rect(14,22,6,12,'P');c.rect(55,22,6,12,'P')
    c.rect(29,23,4,4,'K');c.rect(45,23,4,4,'K');line(c,[(31,32),(38,34),(45,32)],'K',2)
    c.rect(19,39,39,22,'G');c.rect(15,43,9,19,'O');c.rect(25,41,4,17,'o')
    line(c,[(27,61),(25,73)],'D',8);line(c,[(47,61),(49,73)],'D',8)
    d=round(2*sin(t*2*pi));line(c,[(54,45),(65,48),(65,40+d)],'S',5);c.rect(62,30+d,10,17,'D');c.rect(64,32+d,6,12,'C')
    c.outline();return c


def frame_childhood(f,n):
    c=Canvas();t=f/n
    # A childhood memory is represented by a photo album with play scenes.
    c.rect(5,15,70,54,'B');c.rect(9,19,62,46,'W');c.rect(38,19,4,46,'N')
    c.rect(13,23,21,26,'C');c.rect(13,43,21,6,'G')
    c.rect(19,27,8,8,'S');c.rect(18,35,10,9,'R');line(c,[(20,44),(19,48)],'D',2);line(c,[(25,44),(28,48)],'D',2)
    c.rect(46,23,21,26,'L');c.rect(47,40,19,9,'G');c.rect(50,32,6,6,'B');c.rect(56,26,6,6,'Y');c.rect(57,38,7,9,'R')
    d=round(2*sin(t*2*pi));poly(c,[(25,5+d),(31,5+d),(31,10+d),(38,10+d),(28,19+d),(18,10+d),(25,10+d)],'O')
    c.rect(14,55,18,3,'N');c.rect(47,55,18,3,'N');c.outline();return c


def frame_birth(f,n):
    c=Canvas();t=f/n
    # A newborn rests in a parent's arms immediately after birth, shown non-graphically.
    poly(c,[(14,9),(31,9),(40,18),(40,34),(32,43),(16,43),(7,34),(7,18)],'S')
    poly(c,[(8,18),(14,9),(31,7),(40,15),(38,23),(30,17),(18,17),(12,26),(7,26)],'A')
    c.rect(18,26,4,4,'K');c.rect(30,26,4,4,'K');line(c,[(18,35),(25,39),(33,35)],'K',2)
    c.rect(9,43,36,29,'P')
    d=round(2*sin(t*2*pi));poly(c,[(33,48+d),(50,40+d),(65,49+d),(63,60+d),(45,70+d),(32,59+d)],'C')
    c.rect(49,33+d,15,15,'S');c.rect(52,36+d,3,3,'H');line(c,[(52,40+d),(55,41+d),(58,40+d)],'K',1)
    line(c,[(14,50),(23,64),(45,65+d)],'S',7);line(c,[(41,48),(52,56+d),(63,52+d)],'S',6)
    c.outline();return c


def frame_age(f,n):
    c=Canvas();t=f/n
    # A birthday cake gains candles while a calendar records the passage of years.
    c.rect(11,8,58,24,'W');c.rect(11,8,58,5,'B');c.rect(19,4,4,10,'D');c.rect(57,4,4,10,'D')
    for i in range(5):c.rect(17+i*10,19,7,6,'G' if i<=int(t*5) else 'N')
    c.rect(7,66,66,5,'N');c.rect(13,47,54,19,'T');c.rect(13,46,54,6,'M')
    for i,x in enumerate((20,30,40,50,60)):
        if i<=int(t*6):
            c.rect(x,36,4,11,'B');d=round(1*sin(t*4*pi+i));poly(c,[(x+2,29+d),(x+5,33),(x+2,36),(x-1,33)],'O')
    c.outline();return c


def frame_aged(f,n):
    c=Canvas();t=f/n
    # A birthday portrait is paired with an age numeral on a badge (example: eight years old).
    poly(c,[(11,11),(32,11),(40,20),(40,36),(32,44),(11,44),(3,36),(3,20)],'E');c.rect(7,11,29,7,'h')
    c.rect(12,27,4,4,'K');c.rect(27,27,4,4,'K');line(c,[(13,36),(21,39),(30,36)],'K',2);c.rect(5,44,33,28,'G')
    c.rect(45,21,30,45,'B');c.rect(49,25,22,37,'W')
    for x,y,w,h in ((55,30,10,3),(52,33,3,9),(65,33,3,9),(55,42,10,3),(52,45,3,9),(65,45,3,9),(55,54,10,3)):c.rect(x,y,w,h,'D')
    d=round(2*sin(t*2*pi));poly(c,[(42,8+d),(48,8+d),(48,15+d),(54,15+d),(45,24+d),(36,15+d),(42,15+d)],'O')
    c.outline();return c

LIFE_STAGES={
 'baby':(frame_baby,'A sleeping infant wrapped in a soft swaddle.'),
 'child':(frame_child,'A young child plays with chunky building blocks.'),
 'adult':(frame_adult,'A fully grown adult stands beside a shorter child.'),
 'teenager':(frame_teenager,'An adolescent wears a school backpack and headphones.'),
 'childhood':(frame_childhood,'A photo album records memories of early childhood play.'),
 'birth':(frame_birth,'A parent holds a newborn infant, without graphic medical imagery.'),
 'age':(frame_age,'A birthday cake gains candles as a calendar records passing years.'),
 'aged':(frame_aged,'A child portrait is paired with an example age of eight years.'),
}
