"""Individually drawn commercial, professional and travel roles. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_customer(f,n):
    c=Canvas();t=f/n
    # The customer selects goods and pays at a checkout counter.
    c.rect(43,8,30,27,'T');c.rect(47,12,22,19,'D');c.rect(50,16,16,4,'G');c.rect(54,22,12,4,'N')
    c.rect(40,38,35,35,'B');c.rect(37,34,40,7,'N')
    c.rect(9,12,22,23,'S');c.rect(9,12,22,6,'H');c.rect(24,24,4,4,'K');c.rect(7,35,26,24,'G')
    line(c,[(13,59),(12,73)],'D',6);line(c,[(27,59),(28,73)],'D',6)
    x=30+round(10*min(1,t*1.6));line(c,[(29,39),(x,31)],'S',5);c.rect(x,26,12,8,'P');c.rect(x+2,29,8,2,'W')
    poly(c,[(9,47),(29,47),(26,60),(12,60)],'O');line(c,[(13,47),(13,42),(25,42),(25,47)],'H',2)
    c.outline();return c


def frame_boss(f,n):
    c=Canvas();t=f/n
    # A supervisor stands at the head of a workplace meeting and presents assignments.
    c.rect(26,5,28,25,'E');c.rect(26,5,28,7,'h');c.rect(32,18,4,4,'K');c.rect(45,18,4,4,'K');c.rect(23,30,34,20,'D')
    poly(c,[(34,30),(46,30),(40,43)],'W');poly(c,[(38,33),(42,33),(43,42),(40,46),(37,42)],'R')
    poly(c,[(10,46),(70,46),(76,66),(4,66)],'T');c.rect(9,66,62,7,'H')
    for x,col,skin in ((14,'B','S'),(66,'G','E')):
        c.rect(x-8,43,16,16,skin);c.rect(x-8,43,16,5,'H');c.rect(x-10,59,20,16,col)
    c.rect(31,49,18,11,'W');c.rect(34,52,12,2,'N');c.rect(34,56,9,2,'N')
    d=round(4*sin(t*2*pi));line(c,[(53,34),(57,43),(48+d,51)],'E',5)
    c.outline();return c


def frame_worker(f,n):
    c=Canvas();t=f/n
    # A construction worker in protective gear assembles a wall.
    poly(c,[(8,17),(14,7),(28,7),(36,17),(36,21),(8,21)],'Y');c.rect(5,19,34,5,'O')
    c.rect(11,24,23,19,'E');c.rect(26,29,4,4,'K');c.rect(9,43,27,29,'O');c.rect(15,43,5,25,'Y');c.rect(27,43,5,25,'Y');c.rect(9,63,27,5,'Y')
    for y in (56,66):
        for x in range(40,76,12):c.rect(x,y,11,8,'R')
    c.rect(46,46,11,8,'R');c.rect(58,46,11,8,'R')
    x=36+round(16*min(1,t*1.7));y=29+round(9*min(1,t*1.7));c.rect(x,y,11,8,'R');line(c,[(32,47),(40,41),(x,y+5)],'E',5)
    c.outline();return c


def frame_owner(f,n):
    c=Canvas();t=f/n
    # A property owner holds the key and ownership document beside their house.
    c.rect(43,29,31,43,'T');poly(c,[(39,29),(58,12),(78,29)],'R');c.rect(49,34,9,10,'C');c.rect(62,48,9,24,'D')
    c.rect(8,10,23,23,'S');c.rect(8,10,23,6,'H');c.rect(12,21,4,4,'K');c.rect(25,21,4,4,'K');c.rect(6,33,27,39,'G')
    c.rect(9,47,18,24,'W');c.rect(12,51,12,2,'N');c.rect(12,55,9,2,'N');c.rect(12,59,12,2,'N');c.rect(18,64,5,5,'R')
    d=round(3*sin(t*2*pi));line(c,[(30,38),(38,27+d)],'S',5);c.rect(35,12+d,12,12,'Y');c.rect(39,16+d,4,4,'W');c.rect(39,24+d,4,15,'Y');c.rect(43,33+d,5,4,'Y')
    c.outline();return c


def frame_passenger(f,n):
    c=Canvas();t=f/n
    # A seated passenger watches scenery move past a train window.
    c.rect(7,5,66,70,'B');c.rect(12,10,56,40,'C');c.rect(12,39,56,11,'G')
    x=59-round(47*t);poly(c,[(x-12,39),(x,18),(x+12,39)],'g');c.rect(x-2,39,4,10,'H')
    c.rect(15,14,4,33,'W');c.rect(61,14,4,33,'W');c.rect(12,50,56,5,'D')
    c.rect(15,40,25,29,'P');c.rect(17,62,36,9,'p')
    poly(c,[(27,26),(43,26),(49,34),(49,46),(42,52),(28,52),(21,46),(21,34)],'E');c.rect(24,26,22,6,'h');c.rect(40,37,4,4,'K')
    c.rect(24,52,25,13,'Y');line(c,[(45,61),(59,64),(59,72)],'D',7)
    c.outline();return c


def frame_tourist(f,n):
    c=Canvas();t=f/n
    # A tourist consults a folded city map beside a recognizable sightseeing landmark.
    c.rect(49,25,22,47,'T');c.rect(45,22,30,5,'H');c.rect(54,9,12,14,'T');poly(c,[(51,9),(60,3),(69,9)],'R');c.rect(55,34,10,12,'C');c.rect(55,55,10,17,'D')
    c.rect(8,15,23,21,'S');c.rect(4,12,32,5,'Y');c.rect(11,5,18,8,'T');c.rect(24,24,4,4,'K');c.rect(7,36,26,36,'B');c.rect(4,38,9,19,'O')
    poly(c,[(22,43),(32,38),(43,43),(54,38),(54,61),(43,66),(32,61),(22,66)],'W');line(c,[(32,38),(32,61)],'N',1);line(c,[(43,43),(43,66)],'N',1)
    d=round(5*sin(t*2*pi));line(c,[(26,58),(32,48),(42,54),(48,45+d)],'G',2);line(c,[(28,40),(34,46+d)],'S',5)
    c.outline();return c


def frame_visitor(f,n):
    c=Canvas();t=f/n
    # A visitor enters a museum through its entrance after receiving an admission ticket.
    poly(c,[(5,20),(40,5),(75,20)],'T');c.rect(5,20,70,7,'H');c.rect(10,27,8,42,'T');c.rect(62,27,8,42,'T');c.rect(5,69,70,6,'H');c.rect(24,27,32,42,'D')
    c.rect(30,33,20,30,'W');c.rect(34,37,12,14,'B');poly(c,[(34,48),(40,40),(46,48)],'G')
    x=9+round(28*min(1,t*1.6));y=40;c.rect(x,y,11,11,'E');c.rect(x,y,11,4,'h');c.rect(x-2,y+11,15,13,'P')
    d=round(2*sin(t*4*pi));line(c,[(x+2,y+24),(x+d,y+33)],'D',4);line(c,[(x+9,y+24),(x+11-d,y+33)],'D',4)
    c.rect(x+12,y+13,9,6,'Y');c.rect(x+14,y+15,5,2,'O');c.outline();return c


def frame_servant(f,n):
    c=Canvas();t=f/n
    # A historically dressed household attendant carries a folded linen bundle.
    poly(c,[(21,7),(40,7),(48,15),(48,31),(40,39),(21,39),(13,31),(13,15)],'E');c.rect(17,7,27,6,'h');c.rect(23,22,4,4,'K');c.rect(38,22,4,4,'K')
    poly(c,[(21,39),(40,39),(51,48),(48,72),(10,72),(9,48)],'D');poly(c,[(24,39),(30,49),(37,39),(39,52),(22,52)],'W');c.rect(19,54,24,18,'W')
    d=round(2*sin(t*2*pi));c.rect(43,45+d,30,20,'C');c.rect(45,48+d,26,4,'W');c.rect(45,56+d,26,4,'W');line(c,[(45,44),(51,66+d),(69,66+d)],'E',6)
    c.outline();return c

ROLE_PEOPLE={
 'customer':(frame_customer,'A customer pays at a shop checkout.'),
 'boss':(frame_boss,'A workplace supervisor presents assignments at a meeting.'),
 'worker':(frame_worker,'A construction worker assembles a brick wall in protective clothing.'),
 'owner':(frame_owner,'A property owner holds a key and ownership document beside a house.'),
 'passenger':(frame_passenger,'A seated passenger watches scenery pass a train window.'),
 'tourist':(frame_tourist,'A tourist consults a city map beside a sightseeing landmark.'),
 'visitor':(frame_visitor,'A visitor carries an admission ticket into a museum.'),
 'servant':(frame_servant,'A historically dressed household attendant carries folded linen.'),
}
