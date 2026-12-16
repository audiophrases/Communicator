"""Individually drawn shopping and booking concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_market(f,n):
    c=Canvas();t=f/n
    # An open-air produce stall displays fresh fruit and vegetables under a striped canopy.
    c.rect(8,16,5,57,'H');c.rect(67,16,5,57,'H')
    for i in range(7):poly(c,[(9+i*9,8),(18+i*9,8),(21+i*9,23),(6+i*9,23)],'R' if i%2==0 else 'W')
    c.rect(7,23,66,5,'T');c.rect(8,47,64,7,'H');c.rect(11,54,58,18,'T')
    for i,x in enumerate((12,34,56)):
        c.rect(x,32,18,16,'T');c.rect(x+2,34,14,12,'H')
        for j in range(4):
            xx=x+3+(j%2)*6;yy=35+(j//2)*6;c.rect(xx,yy,5,5,('R','G','Y')[i]);c.rect(xx+2,yy-2,2,2,'G')
    d=round(2*sin(t*2*pi));c.rect(34,57+d,12,10,'W');c.rect(37,60+d,6,2,'D');c.outline();return c


def frame_supermarket(f,n):
    c=Canvas();t=f/n
    # Organized supermarket shelves contain packaged groceries, with a shopping trolley in the aisle.
    c.rect(5,5,70,69,'L');c.rect(7,9,66,44,'T')
    for y in (22,36,51):c.rect(7,y,66,4,'H')
    for i in range(9):
        x=10+i*7;c.rect(x,11,5,10,('B','G','R')[i%3]);c.rect(x+1,14,3,4,'W');c.rect(x,27,6,8,('Y','P','C')[i%3]);c.rect(x+1,29,4,3,'L');c.rect(x,41,5,9,('R','B','G')[i%3]);c.rect(x+1,43,3,4,'W')
    d=round(10*min(1,t*1.7));x=12+d;poly(c,[(x,53),(x+34,53),(x+29,66),(x+6,66)],'N');c.rect(x+4,56,26,6,'C')
    for i in range(5):c.rect(x+5+i*5,54,2,12,'D')
    line(c,[(x,53),(x-4,47),(x-9,47)],'D',3);c.rect(x+7,68,6,6,'D');c.rect(x+24,68,6,6,'D');c.outline();return c


def frame_shop(f,n):
    c=Canvas();t=f/n
    # A small shopfront features a display window, entrance and an open sign.
    c.rect(8,17,64,55,'T');c.rect(8,5,64,12,'B');c.rect(18,9,44,4,'W');c.rect(12,21,56,7,'P')
    c.rect(13,32,31,29,'D');c.rect(16,35,25,23,'C');c.rect(17,48,23,3,'T');c.rect(19,40,7,8,'R');c.rect(30,39,8,9,'Y');c.rect(19,53,8,4,'P');c.rect(30,52,8,5,'G')
    c.rect(49,31,18,41,'H');c.rect(52,35,12,22,'C');c.rect(59,61,4,4,'Y');d=round(2*sin(t*2*pi));c.rect(53+d,42,10,7,'G');line(c,[(55+d,45),(57+d,47),(61+d,43)],'W',1);c.rect(5,72,70,4,'N');c.outline();return c


def frame_cheap(f,n):
    c=Canvas();t=f/n
    # A modest price is contrasted with a large price on an identical product.
    for x in (8,44):c.rect(x,9,28,30,'B');c.rect(x+4,13,20,7,'C');c.rect(x+7,24,14,8,'W')
    c.rect(8,46,28,24,'G');c.rect(44,46,28,24,'N');line(c,[(16,51),(28,51),(28,57),(16,63),(16,65),(28,65)],'W',3)
    for x in (48,60):line(c,[(x,51),(x+7,51),(x+7,65),(x,65),(x,51)],'W',2)
    d=round(2*sin(t*2*pi));line(c,[(10-d,42),(34+d,42)],'O',3);poly(c,[(16,40),(22,46),(28,40)],'O');c.outline();return c


def frame_expensive(f,n):
    c=Canvas();t=f/n
    # A high-priced item requires a large stack of coins.
    poly(c,[(9,19),(20,9),(43,9),(54,19),(54,44),(43,54),(20,54),(9,44)],'B');poly(c,[(14,20),(23,14),(40,14),(49,20),(31,39)],'C');poly(c,[(14,20),(31,39),(49,20),(43,44),(31,54),(20,44)],'b');line(c,[(23,14),(31,39),(40,14)],'W',2)
    for i in range(7):
        if t>.06*i:
            y=65-i*7;c.rect(52,y,21,7,'y');c.rect(54,y,17,3,'Y');c.rect(56,y+1,3,2,'L')
    c.rect(13,60,28,13,'T');c.rect(18,63,18,3,'D');c.rect(22,68,11,2,'D');c.outline();return c


def frame_book(f,n):
    c=Canvas();t=f/n
    # A customer books a hotel room on a calendar by selecting a date and confirming it.
    c.rect(6,7,43,60,'N');c.rect(10,11,35,52,'W');c.rect(10,11,35,8,'B');c.rect(16,4,4,12,'D');c.rect(35,4,4,12,'D')
    for i in range(12):x=13+(i%3)*10;y=24+(i//3)*9;c.rect(x,y,7,6,'N')
    c.rect(23,33,7,6,'G' if t>.4 else 'Y');c.rect(52,34,22,25,'T');c.rect(52,33,22,5,'R');c.rect(55,41,6,6,'C');c.rect(65,41,6,6,'C');c.rect(61,50,6,9,'H')
    if t>.4:line(c,[(51,66),(57,72),(72,61)],'G',4)
    c.outline();return c


def frame_reservation(f,n):
    c=Canvas();t=f/n
    # A reserved restaurant table displays a booking card and remains set aside for its guests.
    c.rect(8,31,12,35,'H');c.rect(60,31,12,35,'H');c.rect(5,40,70,9,'T');c.rect(10,49,60,14,'R');c.rect(13,63,5,12,'H');c.rect(62,63,5,12,'H')
    c.rect(14,32,17,7,'W');c.rect(49,32,17,7,'W');c.rect(18,26,7,6,'C');c.rect(55,26,7,6,'C')
    poly(c,[(25,8),(55,8),(60,31),(20,31)],'W');c.rect(29,13,22,4,'B');c.rect(28,20,24,3,'N');c.rect(33,25,14,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(62,10+d),(66,14+d),(74,5+d)],'G',3);c.outline();return c


def frame_cancel(f,n):
    c=Canvas();t=f/n
    # An existing scheduled appointment is crossed out and removed.
    c.rect(10,10,60,61,'N');c.rect(14,14,52,53,'W');c.rect(14,14,52,10,'B');c.rect(20,5,5,14,'D');c.rect(55,5,5,14,'D')
    for i in range(12):x=18+(i%4)*12;y=30+(i//4)*11;c.rect(x,y,9,8,'N')
    c.rect(30,41,9,8,'G' if t<.4 else 'W')
    if t>.35:
        d=round(20*min(1,(t-.35)*3));line(c,[(25,34),(25+d,34+d)],'R',5);line(c,[(45,34),(45-d,34+d)],'R',5)
    c.outline();return c

FOOD_SHOPPING={
 'market':(frame_market,'An open-air market stall displays fresh produce beneath a striped canopy.'),
 'supermarket':(frame_supermarket,'A shopping trolley moves past organized shelves of packaged groceries.'),
 'shop':(frame_shop,'A small shopfront has a display window and an open entrance.'),
 'cheap':(frame_cheap,'Identical products have contrasting prices, with the low price emphasized.'),
 'expensive':(frame_expensive,'A high-value item requires a substantial stack of coins.'),
 'book':(frame_book,'A date is selected and confirmed for a hotel stay; reservation verb sense.'),
 'reservation':(frame_reservation,'A restaurant table is set aside for guests and displays a confirmed booking card.'),
 'cancel':(frame_cancel,'An existing scheduled appointment is crossed out on a calendar.'),
}
