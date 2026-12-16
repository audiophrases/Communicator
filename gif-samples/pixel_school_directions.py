"""Individually authored directional and positional relationships. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_across(f,n):
    c=Canvas();t=f/n
    # A pedestrian crosses from one side of a road to the other on a zebra crossing.
    c.rect(5,5,70,70,'G');c.rect(23,5,34,70,'N');c.rect(19,5,4,70,'T');c.rect(57,5,4,70,'T')
    for x in range(25,57,8):c.rect(x,26,5,29,'W')
    x=12+round(55*min(1,t*1.6));y=39;c.rect(x-5,y-18,11,11,'E');c.rect(x-5,y-18,11,3,'h');c.rect(x-6,y-7,13,15,'B');d=round(4*sin(t*8*pi));line(c,[(x-3,y+8),(x-3+d,y+18)],'D',3);line(c,[(x+3,y+8),(x+3-d,y+18)],'D',3)
    line(c,[(9,67),(68,67)],'O',2);poly(c,[(63,62),(73,67),(63,72)],'O');c.outline();return c


def frame_around(f,n):
    c=Canvas();t=f/n
    # A small figure follows a circular route around a central obstacle.
    c.rect(6,6,68,68,'G');x,y=40,40;r=14
    poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],'T');c.rect(35,30,10,19,'H');c.rect(30,25,20,10,'g')
    pts=[(40+round(26*cos(i*pi/24)),40+round(26*sin(i*pi/24))) for i in range(49)];line(c,pts,'W',3)
    a=t*2*pi;x=40+round(26*cos(a));y=40+round(26*sin(a));c.rect(x-4,y-8,9,9,'S');c.rect(x-4,y-8,9,3,'H');c.rect(x-5,y+1,11,12,'B')
    poly(c,[(62,16),(70,23),(59,25)],'O');c.outline();return c


def frame_into(f,n):
    c=Canvas();t=f/n
    # A ball moves from outside an open container into its interior.
    poly(c,[(20,34),(60,34),(72,45),(8,45)],'H');poly(c,[(20,34),(60,34),(60,55),(20,55)],'D')
    y=9+round(42*min(1,t*1.65));x=40;r=10
    poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*sin(i*pi/8))) for i in range(16)],'R');c.rect(x-5,y-5,6,3,'M')
    poly(c,[(8,45),(40,53),(72,45),(67,72),(13,72)],'T');line(c,[(40,53),(40,72)],'H',2)
    line(c,[(65,10),(65,29)],'O',3);poly(c,[(59,25),(71,25),(65,34)],'O');c.outline();return c


def frame_out(f,n):
    c=Canvas();t=f/n
    # A rabbit emerges from inside a burrow into the open space outside it.
    c.rect(5,49,70,25,'T');poly(c,[(6,49),(6,26),(14,17),(25,17),(35,26),(35,49)],'H');poly(c,[(12,49),(12,29),(18,23),(25,23),(29,29),(29,49)],'D');c.rect(36,49,39,6,'G')
    x=19+round(38*min(1,t*1.7));c.rect(x-8,37,17,12,'W');c.rect(x+3,28,12,15,'W');c.rect(x+4,15,4,16,'W');c.rect(x+11,16,4,15,'W');c.rect(x+5,18,2,10,'M');c.rect(x+12,19,2,9,'M');c.rect(x+11,33,3,3,'K');c.rect(x-11,39,6,6,'N');c.rect(x-6,47,10,4,'W');c.rect(x+6,47,9,4,'W')
    line(c,[(34,65),(65,65)],'O',3);poly(c,[(60,59),(72,65),(60,71)],'O');c.outline();return c


def frame_through(f,n):
    c=Canvas();t=f/n
    # A moving ball enters a tunnel at one opening and exits through the other.
    c.rect(5,66,70,7,'G');c.rect(26,22,28,44,'N');c.rect(30,26,20,36,'D');c.rect(26,22,5,44,'n');c.rect(49,22,5,44,'n')
    x=11+round(58*t);y=48;r=8
    poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*sin(i*pi/8))) for i in range(16)],'R');c.rect(x-4,y-4,5,3,'M')
    # Transparent-style cutaway shows the same route through the tunnel.
    if 31<=x<=49:line(c,[(31,31),(49,31)],'C',2);line(c,[(31,59),(49,59)],'C',2)
    line(c,[(9,11),(66,11)],'O',3);poly(c,[(62,5),(74,11),(62,17)],'O');c.outline();return c


def frame_towards(f,n):
    c=Canvas();t=f/n
    # A walker approaches a destination without reaching it.
    c.rect(5,65,70,9,'G');c.rect(55,28,19,37,'T');poly(c,[(51,28),(64,15),(77,28)],'R');c.rect(61,46,8,19,'H');c.rect(58,33,6,7,'C')
    x=12+round(24*t);y=26;c.rect(x-6,y,13,13,'S');c.rect(x-6,y,13,4,'H');c.rect(x+2,y+7,3,3,'K');c.rect(x-7,y+13,15,17,'B');d=round(5*sin(t*8*pi));line(c,[(x-4,y+30),(x-4+d,64)],'D',4);line(c,[(x+4,y+30),(x+4-d,64)],'D',4);line(c,[(x+7,y+16),(x+11,y+25)],'S',3)
    line(c,[(12,12),(45,12)],'O',3);poly(c,[(40,6),(52,12),(40,18)],'O');c.outline();return c


def frame_away(f,n):
    c=Canvas();t=f/n
    # A person walks farther away from a fixed starting point.
    c.rect(5,65,70,9,'G');c.rect(7,28,19,37,'T');poly(c,[(3,28),(16,15),(29,28)],'R');c.rect(13,46,8,19,'H');c.rect(10,33,6,7,'C')
    x=34+round(29*t);y=25;c.rect(x-6,y,13,13,'E');c.rect(x-6,y,13,4,'h');c.rect(x+2,y+7,3,3,'K');c.rect(x-7,y+13,15,17,'P');d=round(5*sin(t*8*pi));line(c,[(x-4,y+30),(x-4+d,64)],'D',4);line(c,[(x+4,y+30),(x+4-d,64)],'D',4)
    line(c,[(33,12),(68,12)],'O',3);poly(c,[(63,6),(75,12),(63,18)],'O');c.outline();return c


def frame_against(f,n):
    c=Canvas();t=f/n
    # A person presses against a solid wall, which resists the force.
    c.rect(5,70,70,4,'G');c.rect(58,7,17,63,'T')
    for y in range(14,70,11):line(c,[(58,y),(74,y)],'H',2)
    d=round(2*sin(t*2*pi));poly(c,[(18+d,14),(33+d,14),(39+d,21),(39+d,34),(18+d,34),(13+d,27),(13+d,21)],'E');c.rect(17+d,14,18,5,'h');c.rect(32+d,25,4,4,'K')
    poly(c,[(18+d,34),(39+d,34),(45+d,53),(24+d,57)],'B');line(c,[(38+d,39),(48,32),(57,33)],'E',5);line(c,[(39+d,46),(49,45),(57,45)],'E',5)
    line(c,[(28+d,56),(16,62),(8,69)],'D',5);line(c,[(40+d,54),(35,61),(27,69)],'D',5)
    line(c,[(27,7),(48,7)],'O',2);poly(c,[(44,3),(54,7),(44,11)],'O');c.outline();return c

SCHOOL_DIRECTIONS={
 'across':(frame_across,'A pedestrian crosses from one side of a road to the other.'),
 'around':(frame_around,'A figure follows a circular route around a central obstacle.'),
 'into':(frame_into,'A ball moves from outside an open container into its interior.'),
 'out':(frame_out,'A rabbit emerges from a burrow into the space outside it.'),
 'through':(frame_through,'A ball travels through a tunnel from one opening to the other.'),
 'towards':(frame_towards,'A walker approaches a destination without reaching it.'),
 'away':(frame_away,'A person moves progressively farther away from a fixed starting point.'),
 'against':(frame_against,'A person presses against a solid wall that resists the force.'),
}
