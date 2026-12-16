"""Individually drawn navigation and road vocabulary. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_road(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');c.rect(5,25,70,49,'G');poly(c,[(34,25),(46,25),(74,74),(6,74)],'D');line(c,[(34,25),(6,74)],'W',2);line(c,[(46,25),(74,74)],'W',2)
    for i in range(5):
        p=(i/5+t*.2)%1;y=26+round(44*p*p);h=2+round(p*7);w=1+round(p*3);c.rect(40-w//2,y,w,h,'Y')
    for x,y in ((12,29),(61,36)):
        c.rect(x,y+9,4,12,'H');poly(c,[(x-5,y+9),(x+2,y-6),(x+9,y+9)],'g')
    c.outline();return c


def frame_street(f,n):
    c=Canvas();t=f/n
    # An urban street has buildings, pavements, street lamps and moving traffic.
    c.rect(5,5,70,69,'C');c.rect(5,35,70,39,'N');c.rect(5,39,70,8,'T');c.rect(5,65,70,9,'T')
    for x,y,w,col in ((6,12,20,'T'),(28,6,23,'N'),(53,18,21,'L')):
        c.rect(x,y,w,35-y,col)
        for xx in range(x+3,x+w-4,8):
            c.rect(xx,y+5,5,7,'B')
        c.rect(x+7,27,6,8,'H')
    c.rect(13,25,3,18,'D');c.rect(13,24,10,3,'D');c.rect(19,27,4,3,'Y')
    for x in range(7,74,16):c.rect(x,55,9,2,'W')
    x=8+round(44*t);poly(c,[(x,53),(x+4,48),(x+13,48),(x+17,53),(x+20,53),(x+20,61),(x,61)],'R');c.rect(x+5,50,8,4,'C');c.rect(x+2,59,5,5,'D');c.rect(x+14,59,5,5,'D');c.outline();return c


def frame_traffic(f,n):
    c=Canvas();t=f/n
    # Several vehicles occupy the same road, advancing slowly in a queue.
    c.rect(5,5,70,70,'N');c.rect(5,36,70,3,'W')
    for x in (9,35,61):c.rect(x,5,2,70,'D')
    for i,(x,y,col) in enumerate(((15,14,'R'),(41,11,'B'),(15,35,'Y'),(41,34,'P'),(15,57,'G'),(41,56,'R'))):
        d=round(2*sin(t*2*pi+i));y+=d
        poly(c,[(x,y),(x+13,y),(x+16,y+4),(x+16,y+15),(x+13,y+18),(x,y+18),(x-3,y+15),(x-3,y+4)],col);c.rect(x,y+4,13,4,'C');c.rect(x,y+11,13,3,'D');c.rect(x,y+16,3,2,'R');c.rect(x+10,y+16,3,2,'R')
    c.outline();return c


def frame_traffic_lights(f,n):
    c=Canvas();t=f/n
    c.rect(35,59,10,15,'N');c.rect(23,5,34,57,'D')
    active=0 if t<.4 else (2 if t<.8 else 1)
    for i,y in enumerate((16,33,50)):
        col=(('R','r'),('Y','y'),('G','g'))[i][0 if i==active else 1]
        poly(c,[(40+round(7*cos(j*pi/12)),y+round(7*sin(j*pi/12))) for j in range(24)],col)
        if i==active:c.rect(37,y-4,4,3,'L')
    c.rect(27,8,26,2,'N');c.outline();return c


def frame_crossing(f,n):
    c=Canvas();t=f/n
    # A zebra crossing links opposite pavements as a pedestrian walks across it.
    c.rect(5,5,70,70,'D');c.rect(5,5,12,70,'T');c.rect(63,5,12,70,'T')
    for y in range(22,57,9):c.rect(17,y,46,5,'W')
    c.rect(17,5,2,15,'Y');c.rect(61,5,2,15,'Y');c.rect(17,60,2,15,'Y');c.rect(61,60,2,15,'Y')
    x=12+round(55*t);c.rect(x-5,25,10,11,'S');c.rect(x-5,25,10,3,'H');c.rect(x-6,36,12,13,'B');d=round(3*sin(t*8*pi));line(c,[(x-3,49),(x-3+d,58)],'P',4);line(c,[(x+3,49),(x+3-d,58)],'P',4);c.outline();return c


def frame_corner(f,n):
    c=Canvas();t=f/n
    # An L-shaped street intersection highlights the corner of a building.
    c.rect(5,5,70,70,'N');c.rect(5,5,43,43,'T');c.rect(5,5,35,35,'H');c.rect(8,8,29,29,'L');c.rect(48,5,4,47,'W');c.rect(5,48,47,4,'W');c.rect(61,5,2,27,'Y');c.rect(5,61,27,2,'Y')
    r=9+round(2*sin(t*2*pi));line(c,[(40+round(r*cos(i*pi/12)),40+round(r*sin(i*pi/12))) for i in range(25)],'O',3)
    line(c,[(69,70),(48,49)],'R',3);poly(c,[(45,44),(58,48),(48,58)],'R');c.outline();return c


def frame_map(f,n):
    c=Canvas();t=f/n
    # A folded paper map shows roads, a river, green areas and a route.
    poly(c,[(5,14),(28,5),(52,14),(75,5),(75,66),(52,75),(28,66),(5,75)],'L');poly(c,[(28,5),(52,14),(52,75),(28,66)],'T')
    line(c,[(8,32),(25,22),(45,42),(72,28)],'B',5);line(c,[(11,61),(29,48),(47,53),(69,43)],'N',4);line(c,[(15,13),(23,33),(35,52),(43,69)],'N',3)
    for x,y in ((11,19),(59,12),(58,54)):c.rect(x,y,10,9,'G')
    route=[(12,61),(29,48),(47,53),(69,43)];line(c,route,'R',2);d=round(2*sin(t*2*pi));c.rect(9,58,6,6,'Y');poly(c,[(64,36+d),(74,36+d),(74,42+d),(69,48+d),(64,42+d)],'R');c.outline();return c


def frame_directions(f,n):
    c=Canvas();t=f/n
    # An instruction sequence shows a route going straight, then turning right.
    c.rect(5,5,70,70,'L');c.rect(25,5,23,70,'N');c.rect(25,23,50,23,'N');c.rect(34,53,4,14,'W');c.rect(34,8,4,10,'W');c.rect(55,32,14,4,'W')
    pts=[(36,67),(36,55),(36,43),(36,34),(48,34),(60,34),(71,34)];line(c,pts,'B',5);poly(c,[(62,25),(75,34),(62,43)],'B')
    i=min(6,int(t*7));x,y=pts[i];c.rect(x-3,y-3,7,7,'Y');c.outline();return c

PLACES_NAVIGATION={
 'road':(frame_road,'A paved road with moving perspective lane markings extends through the countryside.'),
 'street':(frame_street,'An urban street has buildings, pavements, a street lamp and a moving car.'),
 'traffic':(frame_traffic,'Several vehicles occupy a road and move slowly in a queue.'),
 'traffic lights':(frame_traffic_lights,'Red, green and amber lights illuminate in sequence on a traffic signal.'),
 'crossing':(frame_crossing,'A pedestrian crosses a road on marked zebra stripes.'),
 'corner':(frame_corner,'An arrow highlights the right-angled corner at a street intersection.'),
 'map':(frame_map,'A folded paper map displays a river, roads, green areas and a marked route.'),
 'directions':(frame_directions,'A highlighted route indicates going straight and then turning right.'),
}
