"""Individually drawn medical care and accessibility concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_medicine(f,n):
    c=Canvas();t=f/n
    c.rect(12,9,36,13,'N');c.rect(15,10,5,10,'W');c.rect(25,10,4,10,'D');c.rect(36,10,4,10,'D')
    poly(c,[(15,22),(45,22),(51,31),(51,65),(44,72),(16,72),(9,65),(9,31)],'T');c.rect(13,36,34,25,'W');c.rect(26,41,8,15,'R');c.rect(22,45,16,7,'R');c.rect(13,25,5,9,'L')
    for i,(x,y) in enumerate(((59,49),(64,66))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x-9,y-4+d),(x-4,y-8+d),(x+5,y-8+d),(x+10,y-3+d),(x+10,y+3+d),(x+5,y+7+d),(x-4,y+7+d),(x-9,y+3+d)],'W');poly(c,[(x,y-8+d),(x+5,y-8+d),(x+10,y-3+d),(x+10,y+3+d),(x+5,y+7+d),(x,y+7+d)],'R')
    c.outline();return c


def frame_hospital(f,n):
    c=Canvas();t=f/n
    # A multi-storey medical building with a prominent medical symbol and entrance.
    c.rect(7,22,66,50,'N');c.rect(20,8,40,64,'W');c.rect(35,12,10,23,'R');c.rect(28,18,24,10,'R')
    for x in (11,25,47,63):
        for y in (39,51):c.rect(x,y,8,8,'B');c.rect(x+1,y+1,3,6,'C')
    c.rect(31,48,18,24,'D');c.rect(34,51,12,18,'C');c.rect(39,51,2,18,'N');c.rect(4,72,72,4,'G')
    d=round(2*sin(t*2*pi));c.rect(29,44+d,22,3,'G');c.outline();return c


def frame_pharmacy(f,n):
    c=Canvas();t=f/n
    # A pharmacy storefront has a green cross and shelves of medicine boxes.
    c.rect(8,20,64,52,'T');c.rect(8,6,64,14,'G');c.rect(35,3,10,23,'W');c.rect(28,10,24,9,'W')
    c.rect(12,30,34,34,'D');c.rect(15,33,28,28,'C');c.rect(15,46,28,3,'H')
    for i in range(4):
        x=17+i*6;c.rect(x,36,5,9,('W','Y','B','W')[i]);c.rect(x,51,5,8,('R','W','P','G')[i])
    c.rect(51,30,17,42,'H');c.rect(54,34,11,25,'C');c.rect(61,62,3,3,'Y');c.rect(5,72,70,4,'N')
    if int(t*4)%2==0:c.rect(39,6,3,12,'L')
    c.outline();return c


def frame_ambulance(f,n):
    c=Canvas();t=f/n
    c.rect(5,65,70,9,'N');c.rect(5,70,16,2,'W');c.rect(51,70,24,2,'W')
    poly(c,[(7,24),(49,24),(49,30),(64,30),(75,43),(75,60),(7,60)],'W');c.rect(9,43,64,7,'R');c.rect(53,34,11,10,'C');c.rect(65,39,7,5,'B');c.rect(7,55,68,5,'N')
    c.rect(26,28,7,13,'R');c.rect(23,31,13,7,'R');c.rect(18,18,20,6,'B');c.rect(21,17,14,4,'C')
    for x in (19,62):
        poly(c,[(x-7,59),(x-4,54),(x+4,54),(x+7,59),(x+7,65),(x+4,69),(x-4,69),(x-7,65)],'D');c.rect(x-3,59,6,6,'N')
    if int(t*8)%2==0:line(c,[(17,12),(11,7)],'C',3);line(c,[(28,11),(28,3)],'C',3);line(c,[(39,12),(46,7)],'C',3)
    c.outline();return c


def frame_emergency(f,n):
    c=Canvas();t=f/n
    # An emergency beacon and a medical help symbol communicate an urgent situation.
    poly(c,[(20,23),(28,15),(50,15),(60,23),(60,59),(20,59)],'R');poly(c,[(26,25),(31,20),(46,20),(53,26),(53,54),(26,54)],'M');c.rect(17,58,46,11,'D');c.rect(22,69,36,5,'N')
    x=33+round(10*sin(t*2*pi));c.rect(x,25,7,28,'Y');c.rect(x+1,27,3,24,'L')
    if int(t*8)%2==0:
        for a,b in (((40,10),(40,3)),((14,20),(5,13)),((66,20),(75,13)),((12,37),(3,37)),((68,37),(77,37))):line(c,[a,b],'O',3)
    c.outline();return c


def frame_appointment(f,n):
    c=Canvas();t=f/n
    # A specific date and time are recorded together for an appointment.
    c.rect(5,9,47,59,'N');c.rect(8,12,41,53,'W');c.rect(8,12,41,9,'B');c.rect(15,5,4,12,'D');c.rect(39,5,4,12,'D')
    for i in range(12):x=12+(i%3)*12;y=26+(i//3)*9;c.rect(x,y,9,6,'N')
    c.rect(24,44,9,6,'G');d=round(2*sin(t*2*pi));line(c,[(22-d,42),(35+d,42),(35+d,52),(22-d,52),(22-d,42)],'O',2)
    x,y=58,55
    for r,col in ((18,'D'),(14,'W')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    line(c,[(58,55),(58,45)],'D',2);line(c,[(58,55),(66,55)],'D',3);c.rect(57,54,3,3,'R');c.outline();return c


def frame_hearing_aid(f,n):
    c=Canvas();t=f/n
    # An enlarged ear wears a behind-the-ear hearing aid with a curved sound tube.
    poly(c,[(23,10),(35,5),(48,7),(58,16),(62,29),(58,43),(49,53),(44,64),(35,72),(25,70),(20,62),(23,49),(14,37),(13,23)],'S');poly(c,[(25,18),(36,13),(47,16),(53,25),(51,37),(42,45),(34,57),(29,54),(30,43),(38,35),(38,27),(29,26)],'s');poly(c,[(28,23),(36,19),(45,22),(47,31),(42,38),(33,37),(29,31)],'L');c.rect(33,34,6,7,'H')
    poly(c,[(53,12),(62,9),(68,15),(69,29),(65,43),(59,47),(54,41),(57,29),(56,21)],'B');c.rect(61,16,4,16,'C');line(c,[(61,12),(51,6),(44,8),(43,20),(37,30)],'N',3);c.rect(33,30,8,5,'D')
    r=4+round(4*t);line(c,[(71,42-r),(76,46),(71,50+r)],'C',2);c.outline();return c


def frame_wheelchair(f,n):
    c=Canvas();t=f/n
    # A manual wheelchair has a seat, backrest, footrest and rotating spoked wheels.
    line(c,[(18,7),(29,7),(29,42),(53,42),(60,60),(72,60)],'D',5);c.rect(22,13,8,29,'B');c.rect(29,35,27,8,'B');line(c,[(30,43),(48,65),(60,65)],'N',4);c.rect(60,58,15,5,'D')
    x,y=28,53
    for r,col in ((23,'D'),(19,'N'),(16,'W')):poly(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(48)],col)
    for i in range(6):a=t*2*pi+i*pi/3;line(c,[(x,y),(x+round(16*cos(a)),y+round(16*sin(a)))],'N',2)
    c.rect(24,49,9,9,'D');c.rect(58,62,5,5,'N');poly(c,[(59,66),(64,64),(69,67),(69,73),(64,76),(59,73)],'D');c.rect(62,68,4,4,'N');c.outline();return c

FOOD_MEDICAL={
 'medicine':(frame_medicine,'A labelled medicine bottle is accompanied by two capsules.'),
 'hospital':(frame_hospital,'A medical building has a prominent medical symbol, patient windows and an entrance.'),
 'pharmacy':(frame_pharmacy,'A green-cross pharmacy storefront displays shelves of medicine boxes.'),
 'ambulance':(frame_ambulance,'An ambulance has medical markings and flashing emergency lights.'),
 'emergency':(frame_emergency,'A flashing emergency beacon signals an urgent situation.'),
 'appointment':(frame_appointment,'A selected calendar date is associated with a specific clock time.'),
 'hearing aid':(frame_hearing_aid,'A behind-the-ear hearing aid connects to the ear canal through a curved tube.'),
 'wheelchair':(frame_wheelchair,'A manual wheelchair has a seat, backrest, footrest and rotating spoked wheels.'),
}
