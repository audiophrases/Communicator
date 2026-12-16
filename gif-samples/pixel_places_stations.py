"""Individually drawn transport facilities and travel objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_airport(f,n):
    c=Canvas();t=f/n
    # An airport terminal, control tower and aircraft on a runway.
    c.rect(5,5,70,69,'C');c.rect(5,53,70,21,'N');c.rect(8,29,44,24,'W');c.rect(8,26,44,5,'B');c.rect(12,34,36,13,'B')
    for x in (20,30,40):c.rect(x,34,2,13,'W')
    c.rect(59,19,8,34,'N');poly(c,[(53,10),(73,10),(73,20),(68,24),(58,24),(53,20)],'D');c.rect(56,12,14,7,'B');c.rect(62,3,2,7,'D')
    x=12+round(22*t);poly(c,[(x,61),(x+18,59),(x+26,60),(x+31,63),(x+27,66),(x,66)],'W');poly(c,[(x+14,63),(x+4,72),(x+11,72),(x+24,63)],'W');poly(c,[(x+3,62),(x-2,54),(x+3,54),(x+10,62)],'W');c.rect(x+24,61,4,2,'B')
    c.rect(6,72,12,2,'W');c.rect(61,72,12,2,'W');c.outline();return c


def frame_station(f,n):
    c=Canvas();t=f/n
    # A railway station has a sheltered waiting area and a train arriving beside it.
    c.rect(5,5,70,69,'L');c.rect(7,15,66,8,'B');poly(c,[(7,15),(40,5),(73,15)],'b');c.rect(10,23,5,37,'D');c.rect(64,23,5,37,'D');c.rect(5,53,70,9,'T');c.rect(5,63,70,11,'N');c.rect(5,66,70,2,'D');c.rect(5,72,70,2,'D')
    c.rect(16,28,17,17,'W');c.rect(17,29,15,15,'N');c.rect(19,31,11,11,'W');line(c,[(24,36),(24,32)],'D',1);line(c,[(24,36),(28,36)],'D',1)
    x=32+round(9*t);poly(c,[(x,31),(x+24,31),(x+33,42),(x+33,60),(x,60)],'R');c.rect(x+3,35,16,11,'C');poly(c,[(x+22,35),(x+26,35),(x+31,42),(x+22,42)],'B');c.rect(x,50,33,3,'W');c.rect(x+4,60,6,5,'D');c.rect(x+22,60,6,5,'D');c.outline();return c


def frame_bus_stop(f,n):
    c=Canvas();t=f/n
    # A bus-stop sign and shelter stand next to a road while a passenger waits.
    c.rect(5,59,70,15,'N');c.rect(5,56,70,4,'T');c.rect(12,17,3,42,'D');c.rect(5,7,18,18,'B');c.rect(8,11,12,9,'W');c.rect(9,12,10,5,'B');c.rect(10,19,3,2,'D');c.rect(16,19,3,2,'D')
    c.rect(31,12,39,5,'B');c.rect(33,17,3,39,'N');c.rect(65,17,3,39,'N');c.rect(36,17,29,30,'C');c.rect(38,44,23,4,'H');c.rect(41,48,3,8,'H');c.rect(56,48,3,8,'H')
    c.rect(44,23,12,12,'E');c.rect(44,23,12,3,'h');c.rect(43,35,14,12,'P');c.rect(45,47,5,10,'D');c.rect(52,47,5,10,'D')
    d=round(11*t);c.rect(5+d,66,20,2,'W');c.rect(44+d,66,20,2,'W');c.outline();return c


def frame_platform(f,n):
    c=Canvas();t=f/n
    # The raised passenger platform is separated from railway tracks by a safety line.
    c.rect(5,5,70,70,'L');poly(c,[(5,5),(48,5),(48,75),(5,75)],'T');c.rect(43,5,5,70,'Y');c.rect(48,5,27,70,'N');c.rect(53,5,3,70,'D');c.rect(67,5,3,70,'D')
    for y in range(7,75,11):c.rect(49,y,25,4,'H');c.rect(53,y,3,4,'D');c.rect(67,y,3,4,'D')
    c.rect(20,21,14,15,'S');c.rect(20,21,14,4,'H');c.rect(19,36,16,17,'B');c.rect(21,53,5,11,'D');c.rect(29,53,5,11,'D')
    d=round(2*sin(t*2*pi));line(c,[(8,11+d),(36,11+d)],'O',2);line(c,[(8,11+d),(8,17+d)],'O',2);line(c,[(36,11+d),(36,17+d)],'O',2);c.outline();return c


def frame_flight(f,n):
    c=Canvas();t=f/n
    # A flight links two separate locations along an airborne route.
    c.rect(5,5,70,70,'C');poly(c,[(5,52),(18,45),(27,50),(35,61),(35,75),(5,75)],'G');poly(c,[(51,45),(63,39),(75,47),(75,75),(48,75)],'G')
    for x,y in ((17,58),(64,52)):c.rect(x-7,y,14,3,'N');c.rect(x-2,y-2,4,7,'W')
    pts=[(17+round(i*47/20),58-round(34*sin(i*pi/20))-round(i*6/20)) for i in range(21)]
    for i in range(0,20,2):line(c,pts[i:i+2],'W',2)
    x,y=pts[min(20,int(t*21))];poly(c,[(x-9,y),(x+7,y-2),(x+11,y),(x+6,y+3),(x-9,y+3)],'W');poly(c,[(x-1,y),(x-6,y-8),(x-1,y-8),(x+5,y)],'W');poly(c,[(x-1,y+2),(x-6,y+9),(x-1,y+9),(x+5,y+2)],'N');c.rect(x+5,y,3,2,'B');c.outline();return c


def frame_luggage(f,n):
    c=Canvas();t=f/n
    # Two distinct travel suitcases have carrying handles and wheels.
    c.rect(19,7,16,7,'D');c.rect(20,12,3,12,'N');c.rect(32,12,3,12,'N');c.rect(8,22,38,47,'B');c.rect(12,26,30,39,'C');c.rect(18,26,3,39,'b');c.rect(34,26,3,39,'b');c.rect(12,69,7,6,'D');c.rect(35,69,7,6,'D')
    c.rect(52,30,14,6,'D');c.rect(48,36,26,33,'R');c.rect(51,39,20,27,'M');c.rect(48,46,26,3,'r');c.rect(52,69,5,6,'D');c.rect(65,69,5,6,'D')
    d=round(2*sin(t*2*pi));line(c,[(35,16),(43,25+d)],'H',2);poly(c,[(40,25+d),(49,25+d),(49,36+d),(40,36+d)],'Y');c.rect(43,28+d,3,2,'H');c.outline();return c


def frame_single_ticket(f,n):
    c=Canvas();t=f/n
    # A single ticket permits travel from one point to another, with one direction only.
    poly(c,[(7,17),(73,17),(73,30),(68,35),(68,45),(73,50),(73,63),(7,63),(7,50),(12,45),(12,35),(7,30)],'Y');c.rect(13,21,54,8,'T');c.rect(15,24,28,3,'W');c.rect(19,35,9,13,'B');c.rect(21,38,5,5,'C');c.rect(19,46,9,2,'D')
    x=32+round(6*sin(t*pi));line(c,[(30,43),(x+15,43)],'D',3);poly(c,[(x+12,37),(x+23,43),(x+12,49)],'D');c.rect(18,54,23,3,'H');c.rect(56,53,3,7,'H');c.rect(61,53,2,7,'H');c.outline();return c


def frame_return_ticket(f,n):
    c=Canvas();t=f/n
    # Two opposing travel arrows distinguish a return ticket from a single ticket.
    poly(c,[(7,17),(73,17),(73,30),(68,35),(68,45),(73,50),(73,63),(7,63),(7,50),(12,45),(12,35),(7,30)],'G');c.rect(13,21,54,8,'g');c.rect(15,24,28,3,'W')
    col='Y' if t<.5 else 'W';line(c,[(19,36),(55,36)],col,3);poly(c,[(51,30),(62,36),(51,42)],col)
    col='Y' if t>=.5 else 'W';line(c,[(61,48),(25,48)],col,3);poly(c,[(29,42),(18,48),(29,54)],col)
    c.rect(18,56,23,3,'D');c.rect(56,53,3,7,'D');c.rect(61,53,2,7,'D');c.outline();return c

PLACES_STATIONS={
 'airport':(frame_airport,'An aircraft moves past an airport terminal and control tower.'),
 'station':(frame_station,'A passenger train approaches a sheltered railway station.'),
 'bus stop':(frame_bus_stop,'A waiting passenger stands beneath a roadside bus-stop shelter and sign.'),
 'platform':(frame_platform,'A raised passenger platform stands beside railway tracks and a yellow safety line.'),
 'flight':(frame_flight,'An aircraft follows an airborne route connecting two locations.'),
 'luggage':(frame_luggage,'Two travel suitcases have handles, wheels and a luggage tag.'),
 'single ticket':(frame_single_ticket,'A travel ticket displays a single directional arrow.'),
 'return ticket':(frame_return_ticket,'A travel ticket displays two opposing directional arrows.'),
}
