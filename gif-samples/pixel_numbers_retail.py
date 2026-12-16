"""Individually authored retail and shopping concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_basket(f,n):
    c=Canvas();t=f/n
    # A shopping basket contains groceries and has a hinged carrying handle.
    c.rect(18,30,13,22,'G');c.rect(21,24,7,9,'G');c.rect(40,23,14,30,'W');poly(c,[(40,23),(47,16),(54,23)],'B');poly(c,[(31,41),(35,18),(43,12),(48,19),(43,43)],'T');c.rect(34,22,10,2,'H');c.rect(33,30,10,2,'H');poly(c,[(7,44),(73,44),(64,72),(16,72)],'R');c.rect(7,44,66,5,'r')
    for i in range(7):c.rect(17+i*7,53,4,13,'L')
    d=round(8*sin(t*2*pi));line(c,[(14,45),(21,19+d),(40,8+d),(59,19+d),(66,45)],'D',4);c.outline();return c


def frame_checkout(f,n):
    c=Canvas();t=f/n
    # Products travel along a checkout conveyor toward a cash register and scanner.
    c.rect(6,43,68,29,'N');c.rect(6,43,68,9,'D');c.rect(13,56,4,16,'n');c.rect(64,56,4,16,'n');c.rect(49,25,24,18,'B');c.rect(53,29,16,8,'C');c.rect(55,16,14,9,'D');c.rect(57,18,10,5,'G');x=9+round(31*t);c.rect(x,26,13,17,'T');c.rect(x+2,29,9,5,'W');c.rect(25,34,11,9,'G');
    if x>31:line(c,[(48,39),(x+8,31)],'R',2)
    c.outline();return c


def frame_queue(f,n):
    c=Canvas();t=f/n
    # Four people stand in a single-file queue facing a service counter.
    from generate_pixel_direct import draw_person
    c.rect(5,69,70,4,'N');c.rect(60,40,15,28,'T');c.rect(58,38,19,5,'H')
    for i,(x,col,hair) in enumerate(((12,'P','H'),(26,'G','h'),(40,'B','A'))):
        d=round(2*sin(t*2*pi-i));c.rect(x-4,25+d,9,10,'E');c.rect(x-4,25+d,9,3,hair);c.rect(x-6,35+d,12,17,col);c.rect(x-4,52+d,4,15,'D');c.rect(x+2,52+d,4,15,'D')
    c.rect(51,25,9,10,'S');c.rect(51,25,9,3,'H');c.rect(49,35,13,17,'R');c.rect(51,52,4,15,'D');c.rect(57,52,4,15,'D');d=round(3*sin(t*2*pi));poly(c,[(16+d,12),(45+d,12),(45+d,7),(54+d,16),(45+d,25),(45+d,20),(16+d,20)],'O');c.outline();return c


def frame_store(f,n):
    c=Canvas();t=f/n
    # A retail storefront has a display window, entrance and striped awning.
    c.rect(9,18,62,54,'L');c.rect(12,9,56,14,'B');c.rect(18,13,44,5,'W');c.rect(15,35,29,28,'C');c.rect(17,54,25,3,'H');c.rect(20,43,7,11,'G');c.rect(30,40,9,14,'R');c.rect(50,35,16,37,'D');d=round(10*min(1,t*1.35));c.rect(50,35,16-d,37,'B');c.rect(52,39,9-d if d<9 else 1,20,'C');
    for i in range(8):c.rect(8+i*8,23,8,11,'R' if i%2==0 else 'W')
    c.rect(6,72,68,3,'N');c.outline();return c


def frame_sale(f,n):
    c=Canvas();t=f/n
    # A sale display reduces a marked item from 40 to 20.
    c.rect(7,9,66,62,'L');c.rect(7,9,66,8,'R');digit(c,17,23,4,'D',3);digit(c,31,23,0,'D',3);line(c,[(13,42),(44,22)],'R',3);u=min(1,t*1.35);d=round(8*u);poly(c,[(51,23+d),(59,23+d),(59,40+d),(65,40+d),(55,50+d),(45,40+d),(51,40+d)],'G');digit(c,20,49,2,'G',4);digit(c,39,49,0,'G',4);c.outline();return c


def frame_discount(f,n):
    c=Canvas();t=f/n
    # A discount coupon removes one quarter of an original price bar.
    c.rect(7,9,66,37,'Y');c.rect(7,9,66,4,'O');digit(c,13,20,2,'D',3);digit(c,26,20,5,'D',3);c.rect(43,18,8,8,'D');c.rect(45,20,4,4,'Y');c.rect(59,33,8,8,'D');c.rect(61,35,4,4,'Y');line(c,[(43,41),(66,17)],'D',3);c.rect(8,56,64,15,'N');c.rect(8,56,48,15,'G');d=round(7*min(1,t*1.35));c.rect(56,56-d,16,15,'R');c.outline();return c


def frame_sold_out(f,n):
    c=Canvas();t=f/n
    # The last product is removed from a shop shelf, leaving empty stock positions.
    c.rect(7,8,66,65,'T');c.rect(11,12,58,25,'L');c.rect(11,41,58,27,'L');c.rect(7,37,66,4,'H');c.rect(7,68,66,5,'H');
    for y in (16,45):
        for x in (15,33,51):c.rect(x,y+15,14,3,'N')
    u=min(1,t*1.5);x=33+round(24*u);y=44-round(20*u)
    if u<.95:c.rect(x,y,14,15,'B');c.rect(x+3,y+3,8,5,'W')
    else:digit(c,32,17,0,'R',5)
    c.outline();return c


def frame_try_on(f,n):
    c=Canvas();t=f/n
    # A person holds a shirt against their body in front of a fitting-room mirror.
    c.rect(43,7,30,65,'N');c.rect(46,10,24,59,'C');line(c,[(48,26),(62,12)],'W',2);line(c,[(51,31),(67,15)],'W',1);c.rect(20,9,14,15,'S');c.rect(20,9,14,5,'H');c.rect(17,24,20,25,'B');c.rect(19,49,7,21,'D');c.rect(29,49,7,21,'D');u=min(1,t*1.35);x=8+round(9*u);y=43-round(16*u);poly(c,[(x,y+5),(x+8,y),(x+13,y+4),(x+19,y),(x+27,y+5),(x+23,y+13),(x+19,y+10),(x+19,y+27),(x+8,y+27),(x+8,y+10),(x+4,y+13)],'P');line(c,[(17,29),(11,38),(x+3,y+8)],'S',3);line(c,[(36,29),(41,38),(x+24,y+8)],'S',3);c.outline();return c

NUMBERS_RETAIL={
 'basket':(frame_basket,'A grocery-filled shopping basket has a moving carrying handle.'),
 'checkout':(frame_checkout,'Products move along a checkout conveyor toward a scanner and cash register.'),
 'queue':(frame_queue,'Four people wait in a single-file line facing a service counter.'),
 'store':(frame_store,'A retail storefront has a striped awning, a display window and an opening entrance.'),
 'sale':(frame_sale,'A sale display marks down an original price of forty to twenty.'),
 'discount':(frame_discount,'A twenty-five percent coupon removes one quarter of the original price.'),
 'sold out':(frame_sold_out,'The final item disappears from a stock shelf, leaving zero available.'),
 'try on':(frame_try_on,'A person raises a garment against their body in front of a fitting-room mirror.'),
}
