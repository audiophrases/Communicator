"""Individually drawn journey stages and travel experiences. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_arrival(f,n):
    c=Canvas();t=f/n
    # An aircraft descends onto a runway and touches down at its destination.
    c.rect(5,5,70,69,'C');c.rect(5,51,70,23,'G');c.rect(5,62,70,10,'D');c.rect(12,66,15,2,'W');c.rect(36,66,15,2,'W');c.rect(60,66,12,2,'W');u=min(1,t*1.35);x=8+round(22*u);y=19+round(31*u);poly(c,[(x,y),(x+31,y),(x+39,y+6),(x+34,y+10),(x,y+10)],'W');poly(c,[(x,y),(x+2,y-9),(x+10,y-9),(x+15,y)],'B');poly(c,[(x+14,y+3),(x+24,y+3),(x+17,y+14),(x+9,y+14)],'N');c.rect(x+31,y+2,5,3,'B');c.rect(x+9,y+10,5,3,'K');c.rect(x+29,y+10,5,3,'K');c.outline();return c


def frame_departure(f,n):
    c=Canvas();t=f/n
    # A passenger train leaves a stationary platform and moves away into the distance.
    c.rect(5,5,70,69,'L');c.rect(5,46,70,28,'N');c.rect(5,46,70,4,'Y');c.rect(5,67,70,3,'D');x=7+round(24*t);poly(c,[(x,17),(x+34,17),(x+42,24),(x+42,40),(x,40)],'R');c.rect(x+3,21,24,11,'C');c.rect(x+12,21,2,11,'D');c.rect(x+30,22,9,10,'B');c.rect(x+4,39,7,5,'K');c.rect(x+29,39,7,5,'K');c.rect(13,52,10,9,'S');c.rect(13,52,10,3,'H');c.rect(11,61,14,12,'G');d=round(4*sin(t*4*pi));line(c,[(23,64),(30,57),(32,53+d)],'S',3);c.outline();return c


def frame_destination(f,n):
    c=Canvas();t=f/n
    # A traveller follows a winding route to a clearly highlighted endpoint.
    c.rect(5,5,70,69,'L');line(c,[(15,63),(30,63),(30,44),(51,44),(51,23),(61,23)],'N',6);c.rect(9,57,12,12,'B');poly(c,[(59,8),(72,8),(72,19),(66,28),(59,19)],'R');c.rect(63,11,5,5,'W');pts=[(15,63),(30,63),(30,44),(51,44),(51,23),(61,23)];u=min(4.99,t*5);i=int(u);v=u-i;x=round(pts[i][0]+v*(pts[i+1][0]-pts[i][0]));y=round(pts[i][1]+v*(pts[i+1][1]-pts[i][1]));c.rect(x-3,y-3,7,7,'O');c.outline();return c


def frame_route(f,n):
    c=Canvas();t=f/n
    # A route is traced between two map points, emphasizing the complete itinerary.
    c.rect(5,5,70,69,'L');poly(c,[(5,24),(25,19),(42,25),(42,5),(75,5),(75,26),(57,33),(40,30),(25,36),(5,30)],'G');poly(c,[(5,54),(26,48),(36,55),(55,51),(75,56),(75,74),(5,74)],'C');pts=[(12,42),(22,42),(22,17),(39,17),(39,44),(58,44),(58,31),(70,31)];line(c,pts,'N',3);u=min(7,t*8);i=int(u);line(c,pts[:i+1],'R',4) if i>0 else None
    if i<7:
        v=u-i;line(c,[pts[i],(round(pts[i][0]+v*(pts[i+1][0]-pts[i][0])),round(pts[i][1]+v*(pts[i+1][1]-pts[i][1])))],'R',4)
    c.rect(8,38,8,8,'B');c.rect(66,27,8,8,'R');c.outline();return c


def frame_pack(f,n):
    c=Canvas();t=f/n
    # A folded garment descends into an open suitcase containing other travel essentials.
    c.rect(12,10,56,27,'B');c.rect(16,14,48,19,'C');c.rect(10,36,60,35,'b');c.rect(14,40,52,27,'N');c.rect(17,44,19,17,'G');line(c,[(19,48),(34,48)],'g',2);c.rect(46,45,13,16,'T');c.rect(49,42,7,5,'H');c.rect(29,70,22,5,'D');d=round(23*min(1,t*1.4));poly(c,[(29,17+d),(36,12+d),(45,12+d),(52,17+d),(49,25+d),(32,25+d)],'R');c.rect(32,23+d,17,6,'r');c.outline();return c


def frame_traveller(f,n):
    c=Canvas();t=f/n
    # A person with a backpack, wheeled suitcase and travel ticket walks through a terminal.
    c.rect(5,66,70,8,'N');c.rect(26,9,20,20,'E');c.rect(26,9,20,5,'h');c.rect(39,17,4,4,'K');poly(c,[(24,30),(45,30),(49,48),(44,53),(26,53),(20,44)],'G');c.rect(14,32,12,23,'P');c.rect(17,36,7,11,'M');d=round(3*sin(t*4*pi));line(c,[(30,52),(25+d,62),(25+d,70)],'D',5);line(c,[(41,52),(45-d,62),(48-d,70)],'D',5);line(c,[(46,33),(53,40),(58,36)],'E',4);c.rect(55,30,13,9,'W');c.rect(57,32,9,2,'B');line(c,[(20,43),(12,48),(12,53)],'E',4);c.rect(7,51,13,15,'R');c.rect(10,47,7,4,'D');c.rect(8,66,4,4,'K');c.rect(16,66,4,4,'K');c.outline();return c


def frame_accommodation(f,n):
    c=Canvas();t=f/n
    # A temporary lodging room includes a bed, luggage and a room key.
    c.rect(5,5,70,69,'L');c.rect(5,61,70,13,'T');c.rect(9,23,11,39,'H');c.rect(20,40,43,20,'W');c.rect(20,48,43,12,'B');c.rect(19,34,17,10,'N');c.rect(19,60,5,7,'H');c.rect(57,60,5,7,'H');c.rect(48,17,20,17,'C');c.rect(48,24,20,2,'W');c.rect(57,17,2,17,'W');c.rect(9,55,18,14,'R');c.rect(14,51,8,4,'D');d=round(3*sin(t*2*pi));c.rect(33,9+d,9,9,'Y');c.rect(40,12+d,16,4,'Y');c.rect(50,15+d,4,4,'Y');c.outline();return c


def frame_airline(f,n):
    c=Canvas();t=f/n
    # A branded but fictional airline fleet uses matching colours on two passenger aircraft.
    c.rect(5,5,70,69,'C');d=round(3*sin(t*2*pi))
    for x,y in ((8+d,20),(17-d,48)):
        poly(c,[(x,y),(x+42,y),(x+51,y+5),(x+47,y+9),(x,y+9)],'W');poly(c,[(x,y),(x+3,y-10),(x+11,y-10),(x+16,y)],'P');c.rect(x+4,y-8,5,5,'Y');c.rect(x+3,y+6,44,3,'P');poly(c,[(x+20,y+4),(x+30,y+4),(x+23,y+15),(x+14,y+15)],'N');c.rect(x+43,y+1,4,3,'B')
        for i in range(5):c.rect(x+15+i*5,y+2,2,2,'B')
    c.outline();return c

PLACES_JOURNEY_REMAINING={
 'arrival':(frame_arrival,'A passenger aircraft descends and touches down at its destination.'),
 'departure':(frame_departure,'A passenger train moves away from a platform while a person waves goodbye.'),
 'destination':(frame_destination,'A moving traveller marker follows a route toward a prominent endpoint.'),
 'route':(frame_route,'An itinerary is progressively traced across a map between two fixed points.'),
 'pack':(frame_pack,'A folded garment is placed inside an open suitcase containing travel essentials.'),
 'traveller':(frame_traveller,'A person carries a backpack, travel ticket and wheeled luggage through a terminal.'),
 'accommodation':(frame_accommodation,'A temporary lodging room contains a bed, luggage and a room key.'),
 'airline':(frame_airline,'Two passenger aircraft share the same fictional airline livery.'),
}
