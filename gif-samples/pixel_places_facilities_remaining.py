"""Individually drawn public and domestic facilities. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_gallery(f,n):
    c=Canvas();t=f/n
    # An art gallery interior with framed artworks and a visitor observing them.
    c.rect(5,5,70,69,'L');poly(c,[(5,58),(75,58),(75,74),(5,74)],'N');c.rect(9,12,25,30,'H');c.rect(12,15,19,24,'C');poly(c,[(12,33),(19,22),(25,32),(31,25),(31,39),(12,39)],'G');c.rect(23,18,5,5,'Y');c.rect(41,10,29,25,'T');c.rect(44,13,23,19,'W');poly(c,[(48,16),(62,16),(53,30)],'P');poly(c,[(45,26),(58,17),(66,28)],'M');d=round(2*sin(t*2*pi));c.rect(35,42+d,13,13,'E');c.rect(35,42+d,13,5,'h');c.rect(33,55+d,17,13,'B');c.rect(35,68,5,5,'D');c.rect(44,68,5,5,'D');line(c,[(48,57),(55,50+d)],'E',4);c.outline();return c


def frame_stadium(f,n):
    c=Canvas();t=f/n
    # An oval stadium surrounds a marked sports pitch and tiered spectator stands.
    for r,col in ((34,'D'),(30,'N'),(26,'B'),(22,'N')):
        poly(c,[(40+round(r*cos(a*pi/32)),40+round(r*.88*sin(a*pi/32))) for a in range(64)],col)
    c.rect(19,25,42,30,'G');c.rect(21,27,38,26,'g');line(c,[(21,27),(59,27),(59,53),(21,53),(21,27)],'W',1);line(c,[(40,27),(40,53)],'W',1);pts=[(40+round(6*cos(a*pi/12)),40+round(6*sin(a*pi/12))) for a in range(25)];line(c,pts,'W',1);line(c,[(21,34),(28,34),(28,46),(21,46)],'W',1);line(c,[(59,34),(52,34),(52,46),(59,46)],'W',1);x=30+round(16*t);c.rect(x,38,3,3,'Y');c.rect(30,34,3,4,'R');c.rect(48,45,3,4,'R');c.rect(33,46,3,4,'C');c.rect(47,32,3,4,'C');c.outline();return c


def frame_bar(f,n):
    c=Canvas();t=f/n
    # A hospitality counter has stools, bottles on a shelf and a drink being served.
    c.rect(5,5,70,69,'L');c.rect(10,26,60,5,'H')
    for x,col,h in ((13,'G',14),(25,'B',18),(38,'P',12),(52,'T',17),(63,'R',11)):
        c.rect(x,26-h,6,h,col);c.rect(x+2,23-h,2,4,col);c.rect(x+1,19,4,4,'W')
    c.rect(6,43,68,8,'T');c.rect(9,51,62,20,'H');c.rect(13,54,54,13,'T');
    for x in (20,40,60):
        c.rect(x-7,59,14,5,'R');c.rect(x-2,64,4,9,'N');c.rect(x-6,72,12,3,'D')
    d=round(6*sin(t*pi));x=31+d;c.rect(x,32,9,10,'C');c.rect(x+2,35,5,6,'Y');c.rect(x+8,34,4,5,'N');poly(c,[(7,33),(18,29),(26+d,33),(31+d,38),(25+d,41),(17,39),(7,40)],'S');c.outline();return c


def frame_mall(f,n):
    c=Canvas();t=f/n
    # Several distinct shopfronts share a large indoor shopping corridor.
    c.rect(5,5,70,69,'L');c.rect(5,5,70,9,'N');c.rect(5,48,70,26,'N');
    for x,col in ((7,'R'),(30,'B'),(53,'G')):
        c.rect(x,20,20,28,'D');c.rect(x,16,20,8,col);c.rect(x+2,26,16,19,'C');c.rect(x+9,26,2,19,'W')
    poly(c,[(10,30),(15,27),(20,30),(22,35),(18,37),(18,43),(12,43),(12,37),(8,35)],'P');c.rect(34,35,13,5,'T');c.rect(37,30,7,5,'T');c.rect(57,31,11,11,'Y');line(c,[(60,31),(60,27),(65,27),(65,31)],'H',2);x=12+round(40*t);c.rect(x,50,8,8,'E');c.rect(x,50,8,3,'h');c.rect(x-1,58,10,10,'P');c.rect(x,68,3,5,'D');c.rect(x+5,68,3,5,'D');c.rect(x+10,61,6,9,'Y');c.outline();return c


def frame_garage(f,n):
    c=Canvas();t=f/n
    # A car is visible beneath the rising sectional door of a domestic garage.
    c.rect(8,23,64,50,'T');poly(c,[(5,23),(40,6),(75,23)],'R');c.rect(15,30,50,41,'D');c.rect(22,53,36,13,'B');poly(c,[(25,53),(31,44),(49,44),(55,53)],'B');c.rect(32,46,16,7,'C');c.rect(24,56,7,4,'Y');c.rect(49,56,7,4,'Y');c.rect(24,64,8,5,'K');c.rect(48,64,8,5,'K');h=36-round(30*min(1,t*1.35));c.rect(15,30,50,h,'N');
    for y in range(34,30+h,6):c.rect(16,y,48,2,'D')
    c.outline();return c


def frame_reception(f,n):
    c=Canvas();t=f/n
    # A receptionist welcomes an arriving visitor across a reception desk.
    c.rect(5,5,70,69,'L');c.rect(29,9,22,12,'B');c.rect(37,12,5,5,'W');c.rect(11,25,19,18,'S');c.rect(11,25,19,5,'A');c.rect(15,32,3,3,'K');c.rect(23,32,3,3,'K');c.rect(9,43,23,14,'G');c.rect(6,47,45,9,'T');c.rect(9,56,39,17,'H');c.rect(19,60,19,5,'L');c.rect(34,39,11,8,'N');c.rect(37,36,6,3,'D');c.rect(57,29,13,16,'E');c.rect(57,29,13,4,'h');c.rect(55,45,17,21,'P');c.rect(57,66,5,8,'D');c.rect(65,66,5,8,'D');d=round(3*sin(t*2*pi));line(c,[(56,49),(49,44+d),(44,45+d)],'E',4);line(c,[(29,43),(36,41+d),(43,45+d)],'S',4);c.outline();return c


def frame_hall(f,n):
    c=Canvas();t=f/n
    # A spacious entrance hall has an interior doorway, benches and a central perspective.
    c.rect(5,5,70,69,'L');poly(c,[(5,5),(25,20),(25,52),(5,74)],'T');poly(c,[(75,5),(55,20),(55,52),(75,74)],'N');poly(c,[(5,74),(25,52),(55,52),(75,74)],'W');c.rect(32,24,16,28,'B');c.rect(34,27,12,25,'C');c.rect(40,27,1,25,'W');c.rect(10,42,12,6,'H');c.rect(11,48,3,9,'D');c.rect(19,48,3,9,'D');c.rect(58,42,12,6,'H');c.rect(59,48,3,9,'D');c.rect(67,48,3,9,'D');line(c,[(25,52),(17,74)],'N',1);line(c,[(55,52),(63,74)],'N',1);d=round(3*sin(t*2*pi));c.rect(31,11,18,5,'Y');c.rect(35+d,12,8,2,'W');c.outline();return c


def frame_studio(f,n):
    c=Canvas();t=f/n
    # An artist's studio contains an easel, painting, brushes and work materials.
    c.rect(5,5,70,69,'L');c.rect(5,65,70,9,'T');line(c,[(35,12),(15,71)],'H',4);line(c,[(35,12),(51,71)],'H',4);c.rect(14,17,42,39,'W');c.rect(17,20,36,33,'C');poly(c,[(17,44),(30,28),(42,41),(53,32),(53,53),(17,53)],'G');c.rect(42,23,7,7,'Y');c.rect(11,55,49,4,'H');c.rect(58,44,14,22,'N');d=round(3*sin(t*2*pi));line(c,[(62,46),(58,29+d)],'H',2);line(c,[(67,45),(70,28-d)],'H',2);c.rect(56,24+d,4,8,'R');c.rect(69,23-d,4,8,'B');poly(c,[(8,61),(19,58),(29,62),(26,71),(12,71)],'T');c.rect(13,62,4,4,'R');c.rect(20,64,4,4,'Y');c.outline();return c

PLACES_FACILITIES_REMAINING={
 'gallery':(frame_gallery,'A visitor observes framed artworks in an art gallery.'),
 'stadium':(frame_stadium,'An oval stadium surrounds a sports pitch and tiered spectator stands.'),
 'bar':(frame_bar,'A hospitality bar has a counter, stools, bottles and a drink being served.'),
 'mall':(frame_mall,'A shopper walks past several different shops in a shared indoor shopping corridor.'),
 'garage':(frame_garage,'A sectional garage door rises to reveal a parked car.'),
 'reception':(frame_reception,'A receptionist welcomes an arriving visitor across a reception desk.'),
 'hall':(frame_hall,'A spacious entrance hall contains benches, an interior doorway and a central corridor.'),
 'studio':(frame_studio,'An artist studio contains an easel, painting, brushes and work materials.'),
}
