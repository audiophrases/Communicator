"""Individual occupational scenes for healthcare and public services. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_doctor(f,n):
    c=Canvas();t=f/n
    # A physician in a white coat listens through a stethoscope.
    poly(c,[(20,7),(43,7),(51,15),(51,31),(43,40),(20,40),(12,31),(12,15)],'E');c.rect(16,7,31,7,'h')
    c.rect(23,22,4,4,'K');c.rect(39,22,4,4,'K');line(c,[(25,32),(32,35),(39,32)],'K',2)
    poly(c,[(20,40),(43,40),(56,50),(56,74),(7,74),(7,50)],'W');poly(c,[(21,40),(32,54),(42,40),(41,64),(23,64)],'B')
    line(c,[(20,42),(20,55),(26,60),(34,55),(34,42)],'D',3);line(c,[(26,60),(26,67),(40,67),(48,57)],'D',2)
    c.rect(44,52,9,10,'N');c.rect(47,54,4,5,'C')
    d=round(2*sin(t*2*pi));c.rect(61,23,11,11,'W');c.rect(65,19,3,19,'R');c.rect(57,27,19,3,'R')
    line(c,[(53,54),(64,44+d),(68,36+d)],'E',5);c.outline();return c


def frame_nurse(f,n):
    c=Canvas();t=f/n
    # A nurse measures a seated patient's blood pressure.
    c.rect(8,9,24,29,'H');c.rect(12,14,17,20,'S');c.rect(15,23,3,3,'K');c.rect(24,23,3,3,'K');c.rect(6,38,28,30,'C')
    c.rect(15,43,9,9,'W');c.rect(18,44,3,7,'R');c.rect(16,46,7,3,'R')
    c.rect(53,15,17,19,'E');c.rect(53,15,17,5,'h');c.rect(49,34,25,26,'G');c.rect(51,60,21,13,'D')
    line(c,[(55,40),(46,48),(36,48)],'E',7);c.rect(42,40,9,14,'B')
    line(c,[(46,54),(46,63),(35,63)],'D',2);c.rect(20,54,17,16,'N');c.rect(23,57,11,8,'W')
    d=round(3*sin(t*2*pi));line(c,[(27,64),(30+d,59)],'R',2);line(c,[(29,43),(36,54)],'S',5)
    c.outline();return c


def frame_dentist(f,n):
    c=Canvas();t=f/n
    # A masked dental professional examines a patient's teeth using a dental mirror.
    c.rect(7,8,24,25,'S');c.rect(7,8,24,6,'H');c.rect(11,19,4,4,'K');c.rect(23,19,4,4,'K');c.rect(8,24,22,10,'C');c.rect(5,34,28,37,'W')
    poly(c,[(40,54),(64,54),(75,64),(75,73),(35,73)],'B');c.rect(46,45,24,14,'E');c.rect(64,43,9,16,'h')
    c.rect(43,49,10,8,'K');c.rect(43,49,8,3,'W')
    d=round(3*sin(t*2*pi));line(c,[(28,40),(37,44),(43,48+d)],'S',6);line(c,[(39,44),(47,51+d)],'N',2);c.rect(46,49+d,5,5,'W')
    line(c,[(47,6),(62,6),(62,20)],'D',3);poly(c,[(49,20),(74,20),(71,27),(52,27)],'N');c.rect(54,24,15,3,'Y')
    c.outline();return c


def frame_police(f,n):
    c=Canvas();t=f/n
    # A uniformed police officer directs a vehicle to stop with an open palm.
    poly(c,[(21,13),(43,13),(51,22),(51,35),(43,43),(21,43),(13,35),(13,22)],'S')
    poly(c,[(11,12),(21,5),(43,5),(53,12),(53,18),(11,18)],'B');c.rect(17,17,30,4,'D');c.rect(29,8,7,6,'Y')
    c.rect(23,28,4,4,'K');c.rect(38,28,4,4,'K');line(c,[(26,36),(38,36)],'K',2)
    c.rect(12,43,40,31,'B');c.rect(12,61,40,6,'D');c.rect(29,61,9,6,'N');c.rect(19,47,9,10,'Y');c.rect(36,47,10,3,'N')
    d=round(2*sin(t*2*pi));line(c,[(48,47),(59,40),(59,27+d)],'B',7);poly(c,[(53,28+d),(53,14+d),(57,11+d),(60,14+d),(61,8+d),(65,11+d),(65,18+d),(70,15+d),(73,19+d),(68,30+d)],'S')
    c.outline();return c


def frame_driver(f,n):
    c=Canvas();t=f/n
    # A driver sits behind a windshield, turning the steering wheel.
    c.rect(5,8,70,65,'B');c.rect(10,13,60,46,'C');c.rect(10,59,60,10,'D')
    poly(c,[(26,16),(49,16),(57,24),(57,38),(49,46),(26,46),(18,38),(18,24)],'E');c.rect(22,16,31,6,'h');c.rect(28,30,4,4,'K');c.rect(44,30,4,4,'K');c.rect(18,46,40,15,'G')
    x,y=38,57;r=15
    line(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(25)],'K',4)
    a=.5*sin(t*2*pi)
    for i in range(3):q=a+i*2*pi/3;line(c,[(x,y),(x+round(r*cos(q)),y+round(r*sin(q)))],'D',3)
    for s in (-1,1):xx=x+s*round(r*cos(a));yy=y+s*round(r*sin(a));line(c,[(x+s*18,48),(xx,yy)],'E',6)
    c.outline();return c


def frame_mechanic(f,n):
    c=Canvas();t=f/n
    # A mechanic turns a spanner on an exposed vehicle engine.
    c.rect(8,11,25,24,'E');c.rect(8,11,25,6,'h');c.rect(12,23,4,4,'K');c.rect(25,23,4,4,'K');c.rect(6,35,29,37,'B');c.rect(12,42,10,13,'b')
    poly(c,[(40,47),(65,47),(74,57),(74,68),(39,68)],'R');c.rect(43,48,20,13,'D');c.rect(44,51,7,8,'N');c.rect(54,51,7,8,'N');c.rect(45,64,11,9,'K')
    line(c,[(39,47),(59,26)],'r',5)
    d=round(4*sin(t*2*pi));line(c,[(28,43),(40,47),(48,40+d)],'E',5);line(c,[(42,45),(55,32+d)],'N',5)
    poly(c,[(52,28+d),(58,24+d),(63,28+d),(58,33+d),(62,36+d),(56,41+d),(50,35+d)],'N')
    c.outline();return c


def frame_farmer(f,n):
    c=Canvas();t=f/n
    # A farmer tends rows of vegetables with a hoe.
    c.rect(4,51,72,23,'T')
    for y in (54,62,70):line(c,[(5,y),(74,y)],'H',2)
    for x,y in ((48,50),(65,54),(52,65),(69,68)):
        c.rect(x,y,4,8,'O');poly(c,[(x+2,y+2),(x-4,y-5),(x+1,y-4),(x+3,y-9),(x+5,y-3),(x+9,y-5)],'G')
    c.rect(16,16,19,19,'S');c.rect(12,13,27,5,'Y');c.rect(18,7,15,8,'T');c.rect(21,24,4,4,'K');c.rect(30,24,3,3,'K')
    c.rect(14,35,23,22,'G');c.rect(17,38,17,19,'B');line(c,[(20,57),(18,72)],'D',6);line(c,[(31,57),(33,72)],'D',6)
    d=round(5*sin(t*2*pi));line(c,[(35,39),(45,45),(49,37+d)],'S',5);line(c,[(43,24+d),(59,65)],'H',3);line(c,[(52,65),(66,65)],'N',4)
    c.outline();return c


def frame_scientist(f,n):
    c=Canvas();t=f/n
    # A laboratory scientist observes a reaction in a glass flask.
    c.rect(8,7,26,28,'E');c.rect(8,7,26,7,'h');c.rect(10,18,11,9,'C');c.rect(23,18,11,9,'C');c.rect(20,21,4,3,'D');c.rect(6,35,30,34,'W')
    c.rect(5,67,70,7,'T');line(c,[(42,19),(66,19)],'D',3);c.rect(45,16,3,51,'D')
    poly(c,[(55,25),(64,25),(64,42),(73,57),(69,66),(50,66),(46,57),(55,42)],'C')
    poly(c,[(51,52),(69,52),(70,59),(66,63),(53,63),(49,59)],'G')
    for i in range(3):y=53-int((t*20+i*7)%18);c.rect(55+i*4,y,3,3,'W')
    line(c,[(31,42),(40,48),(50,43)],'E',5);c.outline();return c

MEDICAL_PEOPLE={
 'doctor':(frame_doctor,'A doctor wears a white coat and a stethoscope.'),
 'nurse':(frame_nurse,'A nurse uses a blood-pressure cuff to care for a patient.'),
 'dentist':(frame_dentist,'A dental professional examines a patient using a dental mirror.'),
 'police':(frame_police,'A uniformed police officer directs traffic with an open palm.'),
 'driver':(frame_driver,'A driver sits behind a windshield and turns a steering wheel.'),
 'mechanic':(frame_mechanic,'A mechanic uses a spanner to work on a vehicle engine.'),
 'farmer':(frame_farmer,'A farmer tends rows of growing vegetables with a hoe.'),
 'scientist':(frame_scientist,'A scientist observes a chemical reaction in laboratory glassware.'),
}
