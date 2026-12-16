"""Individually drawn transport vehicles with characteristic silhouettes and movement. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_lorry(f,n):
    c=Canvas();t=f/n
    # A heavy goods vehicle has a large rectangular cargo body and a separate driving cab.
    c.rect(5,66,70,7,'N');c.rect(8,21,43,35,'B');c.rect(11,24,37,29,'b');c.rect(12,25,35,3,'C');poly(c,[(53,32),(65,32),(75,43),(75,56),(53,56)],'R');poly(c,[(57,35),(64,35),(71,43),(57,43)],'C');c.rect(7,56,68,5,'D');c.rect(71,49,4,5,'Y');c.rect(7,48,3,6,'R');
    for x in (18,39,65):
        poly(c,[(x+round(8*cos(a*pi/12)),62+round(8*sin(a*pi/12))) for a in range(24)],'K');c.rect(x-3,59,7,7,'N');a=t*4*pi;line(c,[(x,62),(x+round(5*cos(a)),62+round(5*sin(a)))],'W',2)
    x=6+int(t*45);c.rect(x,71,16,2,'W');c.outline();return c


def frame_van(f,n):
    c=Canvas();t=f/n
    # A single-bodied delivery van has an enclosed rear cargo area and integrated cab.
    c.rect(5,66,70,7,'N');poly(c,[(8,28),(51,28),(61,35),(73,49),(73,61),(7,61),(7,36)],'W');poly(c,[(52,32),(60,37),(68,47),(52,47)],'C');c.rect(11,32,34,25,'N');line(c,[(46,30),(46,58)],'D',1);c.rect(36,43,6,3,'D');c.rect(57,50,5,3,'D');c.rect(69,51,5,5,'Y');c.rect(8,50,4,6,'R');c.rect(8,58,65,4,'D');
    for x in (20,60):
        poly(c,[(x+round(8*cos(a*pi/12)),62+round(8*sin(a*pi/12))) for a in range(24)],'K');c.rect(x-3,59,7,7,'N');a=t*4*pi;line(c,[(x,62),(x+round(5*cos(a)),62+round(5*sin(a)))],'W',2)
    x=6+int(t*45);c.rect(x,71,16,2,'W');c.outline();return c


def frame_coach(f,n):
    c=Canvas();t=f/n
    # A long-distance passenger coach features a high cabin, luggage compartment and multiple windows.
    c.rect(5,67,70,7,'N');poly(c,[(7,23),(59,23),(69,29),(74,44),(74,59),(7,59)],'P');c.rect(10,26,47,19,'D');
    for x in (12,23,34,45):c.rect(x,28,9,15,'C');c.rect(x+1,29,2,11,'W')
    poly(c,[(60,27),(67,32),(72,43),(60,43)],'C');c.rect(56,44,9,13,'p');c.rect(12,49,35,7,'M');line(c,[(29,49),(29,56)],'p',1);c.rect(69,49,5,5,'Y');c.rect(7,49,3,5,'R')
    for x in (20,60):
        poly(c,[(x+round(8*cos(a*pi/12)),62+round(8*sin(a*pi/12))) for a in range(24)],'K');c.rect(x-3,59,7,7,'N');a=t*4*pi;line(c,[(x,62),(x+round(5*cos(a)),62+round(5*sin(a)))],'W',2)
    x=6+int(t*40);c.rect(x,71,18,2,'W');c.outline();return c


def frame_motorcycle(f,n):
    c=Canvas();t=f/n
    # A motorbike has two wheels, exposed engine, fuel tank, seat and handlebars.
    c.rect(5,70,70,4,'N');
    for x in (19,62):
        poly(c,[(x+round(13*cos(a*pi/16)),56+round(13*sin(a*pi/16))) for a in range(32)],'K');poly(c,[(x+round(8*cos(a*pi/16)),56+round(8*sin(a*pi/16))) for a in range(32)],'N');a=t*4*pi;line(c,[(x-round(7*cos(a)),56-round(7*sin(a))),(x+round(7*cos(a)),56+round(7*sin(a)))],'D',2)
    line(c,[(19,56),(33,33),(45,56),(19,56)],'R',4);poly(c,[(29,39),(43,39),(49,47),(43,56),(31,56),(26,48)],'N');
    for y in (43,47,51):c.rect(31,y,12,2,'D')
    poly(c,[(34,26),(48,24),(55,32),(48,40),(34,39),(28,33)],'R');c.rect(17,29,18,6,'D');line(c,[(52,28),(62,56)],'N',4);line(c,[(52,29),(56,17),(63,17)],'D',3);c.rect(59,25,9,6,'Y');line(c,[(35,56),(12,50)],'N',4);c.outline();return c


def frame_helicopter(f,n):
    c=Canvas();t=f/n
    # A helicopter flies with an animated main rotor, tail rotor and landing skids.
    d=round(2*sin(t*2*pi));poly(c,[(24,32+d),(36,24+d),(55,24+d),(69,34+d),(73,44+d),(64,54+d),(34,54+d),(23,45+d)],'G');poly(c,[(48,28+d),(55,28+d),(65,36+d),(68,43+d),(48,43+d)],'C');c.rect(32,32+d,12,11,'B');poly(c,[(25,36+d),(10,28+d),(7,33+d),(24,45+d)],'g');poly(c,[(8,31+d),(5,18+d),(12,18+d),(15,32+d)],'G');c.rect(44,17+d,5,9,'D');w=round(10+25*abs(cos(t*6*pi)));line(c,[(46-w,15+d),(46+w//2,15+d)],'D',3);a=t*6*pi;line(c,[(10-round(6*cos(a)),28+d-round(6*sin(a))),(10+round(6*cos(a)),28+d+round(6*sin(a)))],'N',2);line(c,[(36,53+d),(34,64+d),(63,64+d),(68,60+d)],'D',3);line(c,[(59,53+d),(61,64+d)],'D',3);c.outline();return c


def frame_ship(f,n):
    c=Canvas();t=f/n
    # A large cargo ship has a deep hull, stacked containers and a bridge superstructure.
    c.rect(5,57,70,17,'B');d=round(2*sin(t*2*pi));poly(c,[(6,43+d),(74,43+d),(65,59+d),(18,59+d),(10,52+d)],'D');c.rect(14,48+d,55,4,'R');c.rect(15,26+d,15,17,'W');c.rect(18,19+d,11,8,'W');c.rect(20,21+d,7,4,'B');c.rect(17,12+d,5,7,'R');
    for x,col in ((33,'R'),(45,'G'),(57,'Y')):
        c.rect(x,32+d,11,11,col);c.rect(x+1,34+d,2,7,'D');c.rect(x+6,34+d,2,7,'D')
    c.rect(34,22+d,11,10,'B');c.rect(46,22+d,11,10,'O');c.rect(59,34+d,2,7,'D');
    for i in range(3):x=6+int((t*15+i*19)%54);c.rect(x,65+i%2*4,11,2,'C')
    c.outline();return c


def frame_vehicle(f,n):
    c=Canvas();t=f/n
    # Different road vehicles grouped together illustrate the general vehicle category.
    c.rect(5,6,70,21,'L');c.rect(5,30,70,21,'W');c.rect(5,54,70,20,'N');d=round(3*sin(t*2*pi));x=12+d;c.rect(x,17,28,6,'R');poly(c,[(x+5,17),(x+10,10),(x+21,10),(x+26,17)],'R');c.rect(x+11,12,9,5,'C');c.rect(x+4,21,6,5,'K');c.rect(x+20,21,6,5,'K');x=23-d;c.rect(x,34,24,12,'G');poly(c,[(x+24,38),(x+34,38),(x+39,43),(x+39,47),(x+24,47)],'B');c.rect(x+27,39,6,4,'C');c.rect(x+4,44,7,6,'K');c.rect(x+28,44,7,6,'K');x=11+d;c.rect(x,57,45,11,'P');c.rect(x+2,59,41,5,'C');
    for j in range(4):c.rect(x+9+j*9,59,2,5,'D')
    c.rect(x+6,66,7,6,'K');c.rect(x+34,66,7,6,'K');c.outline();return c


def frame_transport(f,n):
    c=Canvas();t=f/n
    # Three transport modes connect different environments: rail, air and water.
    c.rect(5,5,70,23,'C');c.rect(5,31,70,20,'L');c.rect(5,54,70,20,'B');d=round(4*sin(t*2*pi));x=19+d;poly(c,[(x-8,16),(x+14,16),(x+27,19),(x+14,23),(x-8,23)],'W');poly(c,[(x+4,17),(x-2,7),(x+6,7),(x+15,17)],'N');poly(c,[(x+6,21),(x+15,27),(x+20,26),(x+15,21)],'N');c.rect(x+19,18,4,3,'B');x=10-d;c.rect(x,35,55,11,'R');c.rect(x+4,37,46,5,'C');
    for i in range(5):c.rect(x+9+i*9,37,2,5,'D')
    for i in range(4):c.rect(x+5+i*14,44,5,5,'K')
    c.rect(5,49,70,2,'D');x=18+d;poly(c,[(x-6,64),(x+40,64),(x+33,71),(x+2,71)],'W');c.rect(x+5,57,13,7,'N');c.rect(x+20,59,13,5,'Y');c.outline();return c

PLACES_VEHICLES_REMAINING={
 'lorry':(frame_lorry,'A heavy goods lorry has a large rectangular cargo body and separate cab.'),
 'van':(frame_van,'A delivery van has an integrated cab and enclosed cargo compartment.'),
 'coach':(frame_coach,'A long-distance passenger coach has a high cabin and luggage compartment.'),
 'motorcycle':(frame_motorcycle,'A motorbike has two rotating wheels, an exposed engine, fuel tank and handlebars.'),
 'helicopter':(frame_helicopter,'A helicopter flies with moving main and tail rotors and landing skids.'),
 'ship':(frame_ship,'A large container ship floats on water with stacked cargo and a bridge superstructure.'),
 'vehicle':(frame_vehicle,'A car, lorry and coach illustrate different types of road vehicle.'),
 'transport':(frame_transport,'An aircraft, train and ship illustrate three distinct modes of transport.'),
}
