"""Individually drawn geographical and spatial concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_capital(f,n):
    c=Canvas();t=f/n
    # One principal city is distinguished from several smaller cities within a country outline.
    poly(c,[(9,23),(24,9),(42,12),(54,6),(71,22),(64,39),(72,54),(53,72),(34,64),(17,70),(7,49)],'L');line(c,[(18,28),(39,39),(60,23)],'N',2);line(c,[(39,39),(54,59)],'N',2);line(c,[(39,39),(19,55)],'N',2)
    for x,y in ((18,28),(60,23),(54,59),(19,55)):
        c.rect(x-4,y-4,9,9,'N');c.rect(x-2,y-2,5,5,'B')
    c.rect(27,30,25,24,'Y');c.rect(30,36,19,15,'W');poly(c,[(28,36),(39,27),(51,36)],'R');c.rect(37,42,5,9,'D');c.rect(32,38,3,5,'B');c.rect(44,38,3,5,'B');d=round(2*sin(t*2*pi));pts=[]
    for i in range(10):
        a=-pi/2+i*pi/5;r=9+d if i%2==0 else 4;pts.append((40+round(r*cos(a)),19+round(r*sin(a))))
    poly(c,pts,'O');c.outline();return c


def frame_entry(f,n):
    c=Canvas();t=f/n
    # An admission ticket is presented at the entrance to a venue.
    c.rect(7,8,66,65,'L');c.rect(43,15,24,44,'D');c.rect(47,20,16,39,'C');c.rect(7,59,66,14,'N');c.rect(37,42,8,24,'H');c.rect(33,39,16,6,'N');c.rect(12,21,17,18,'E');c.rect(12,21,17,5,'h');c.rect(23,29,3,3,'K');c.rect(9,39,23,26,'G');d=round(7*min(1,t*1.4));line(c,[(29,43),(35,40),(39+d,35)],'E',5);c.rect(32+d,29,16,10,'Y');c.rect(34+d,31,9,2,'W');c.rect(43+d,34,2,3,'D');c.rect(52,12,8,3,'G');c.outline();return c


def frame_location(f,n):
    c=Canvas();t=f/n
    # A precise point on a street map is marked with a prominent location pin.
    c.rect(5,5,70,69,'L');c.rect(8,9,20,20,'G');c.rect(48,9,23,17,'G');c.rect(8,49,22,22,'G');c.rect(50,49,21,22,'G');c.rect(5,33,70,10,'W');c.rect(35,5,10,69,'W');line(c,[(5,38),(75,38)],'N',1);line(c,[(40,5),(40,74)],'N',1);d=round(3*sin(t*2*pi));poly(c,[(29,19+d),(34,12+d),(46,12+d),(51,19+d),(51,29+d),(40,41),(29,29+d)],'R');c.rect(35,18+d,11,10,'W');c.rect(38,21+d,5,5,'R');c.outline();return c


def frame_located(f,n):
    c=Canvas();t=f/n
    # A fixed building is situated between a river and a road, shown in its surrounding context.
    c.rect(5,5,70,69,'G');poly(c,[(6,5),(19,5),(24,21),(18,39),(23,58),(18,74),(5,74)],'B');c.rect(59,5,11,69,'N');c.rect(32,31,20,23,'L');poly(c,[(28,31),(42,19),(56,31)],'R');c.rect(39,42,7,12,'H');c.rect(34,35,5,6,'B');c.rect(47,35,4,6,'B');d=round(2*sin(t*2*pi));line(c,[(27-d,17),(25-d,17),(25-d,58),(27-d,58)],'Y',3);line(c,[(55+d,17),(57+d,17),(57+d,58),(55+d,58)],'Y',3);c.outline();return c


def frame_neighbourhood(f,n):
    c=Canvas();t=f/n
    # A residential neighbourhood contains multiple houses, shared streets and a small park.
    c.rect(5,5,70,69,'G');c.rect(5,33,70,12,'N');c.rect(34,5,12,69,'N');c.rect(5,38,70,2,'W');c.rect(39,5,2,69,'W');
    for x,y,col in ((9,8,'R'),(49,8,'B'),(9,48,'O')):
        c.rect(x+2,y+9,20,15,'L');poly(c,[(x,y+9),(x+12,y),(x+24,y+9)],col);c.rect(x+10,y+16,6,8,'H');c.rect(x+5,y+12,4,5,'B');c.rect(x+17,y+12,4,5,'B')
    c.rect(49,49,23,23,'g');c.rect(56,58,4,9,'H');poly(c,[(58,48),(50,59),(66,59)],'G');c.rect(63,65,6,3,'T');x=7+round(21*t);c.rect(x,35,9,7,'P');c.rect(x+3,36,4,3,'C');c.outline();return c


def frame_local(f,n):
    c=Canvas();t=f/n
    # A resident walks directly from home to a nearby neighbourhood shop.
    c.rect(5,5,70,69,'C');c.rect(5,47,70,27,'N');c.rect(9,23,23,25,'L');poly(c,[(6,23),(21,10),(35,23)],'R');c.rect(18,34,7,14,'H');c.rect(43,19,29,29,'T');c.rect(42,19,31,7,'G');
    for x in range(43,72,8):c.rect(x,26,4,5,'W');c.rect(x+4,26,4,5,'R')
    c.rect(47,33,10,12,'C');c.rect(62,33,7,15,'D');x=23+round(24*t);d=round(2*sin(t*6*pi));c.rect(x,44,10,11,'S');c.rect(x,44,10,3,'A');c.rect(x-1,55,12,10,'P');line(c,[(x+2,65),(x+d,73)],'D',3);line(c,[(x+8,65),(x+10-d,73)],'D',3);c.outline();return c


def frame_region(f,n):
    c=Canvas();t=f/n
    # Several adjoining geographical subdivisions make up a country; one region is highlighted.
    poly(c,[(7,21),(21,8),(42,10),(58,5),(73,24),(64,41),(72,55),(55,73),(29,65),(12,70),(5,47)],'N');poly(c,[(7,21),(21,8),(42,10),(37,31),(23,39),(5,47)],'G');poly(c,[(42,10),(58,5),(73,24),(64,41),(48,37),(37,31)],'C');poly(c,[(5,47),(23,39),(37,31),(48,37),(43,53),(29,65),(12,70)],'Y');poly(c,[(48,37),(64,41),(72,55),(55,73),(29,65),(43,53)],'P');d=round(2*sin(t*2*pi));line(c,[(5+d,47),(23,39-d),(37,31-d),(48+d,37),(43+d,53),(29,65+d),(12,70),(5+d,47)],'O',3);c.outline();return c


def frame_remote(f,n):
    c=Canvas();t=f/n
    # A small isolated cabin lies far from other settlements in a broad mountain landscape.
    c.rect(5,5,70,69,'C');poly(c,[(5,47),(23,11),(42,47)],'N');poly(c,[(32,47),(56,8),(75,47)],'D');poly(c,[(16,26),(23,11),(31,28),(23,24)],'W');poly(c,[(47,23),(56,8),(65,25),(56,21)],'W');c.rect(5,46,70,28,'G');poly(c,[(9,74),(23,64),(40,61),(57,50),(59,53),(43,65),(30,70),(25,74)],'T');c.rect(54,41,17,15,'L');poly(c,[(51,41),(62,32),(74,41)],'R');c.rect(61,47,5,9,'H');c.rect(56,45,4,5,'B');c.rect(66,33,4,7,'H');
    for i in range(3):u=(t+i/3)%1;c.rect(67+round(4*u),31-round(8*u),4,3,'N')
    c.outline();return c

PLACES_GEOGRAPHY_REMAINING={
 'capital':(frame_capital,'A principal city marked with a star is distinguished from smaller cities within a country.'),
 'entry':(frame_entry,'A visitor presents an admission ticket at a venue entrance.'),
 'location':(frame_location,'A prominent location pin identifies one precise point on a street map.'),
 'located':(frame_located,'A building is highlighted in its fixed position between a river and a road.'),
 'neighbourhood':(frame_neighbourhood,'Several homes share residential streets and a small neighbourhood park.'),
 'local':(frame_local,'A resident walks from home to a nearby neighbourhood shop.'),
 'region':(frame_region,'One geographical subdivision is highlighted among several adjoining regions.'),
 'remote':(frame_remote,'A small isolated cabin stands far from other settlements in a mountain landscape.'),
}
