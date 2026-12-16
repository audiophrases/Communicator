"""Individually authored dining experiences and restaurant vocabulary. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_hungry(f,n):
    c=Canvas();t=f/n
    # A hungry person holds their stomach while imagining a sandwich.
    poly(c,[(18,12),(30,6),(44,9),(51,19),(49,34),(40,42),(26,41),(17,32)],'S');poly(c,[(18,12),(30,6),(44,9),(51,19),(42,17),(31,16),(22,22),(17,18)],'H');c.rect(25,25,4,4,'K');c.rect(41,25,4,4,'K');line(c,[(29,36),(34,33),(40,36)],'K',2)
    poly(c,[(26,42),(40,42),(51,49),(55,74),(11,74),(16,49)],'B');line(c,[(17,50),(20,63),(35,65)],'S',6);line(c,[(47,50),(44,60),(34,62)],'S',6)
    d=round(2*sin(t*4*pi));line(c,[(25,68+d),(29,65+d),(33,68+d),(37,65+d)],'Y',2)
    poly(c,[(51,5),(75,5),(77,10),(77,31),(70,36),(58,36),(52,30)],'W');c.rect(48,38,5,4,'W');poly(c,[(55,20),(64,11),(74,20),(72,28),(57,28)],'T');c.rect(57,21,15,3,'G');c.rect(58,24,13,2,'R');c.outline();return c


def frame_thirsty(f,n):
    c=Canvas();t=f/n
    # A thirsty person gestures toward their dry mouth and a glass of water.
    poly(c,[(10,15),(21,8),(36,9),(45,19),(45,35),(36,45),(21,44),(10,35)],'E');poly(c,[(10,15),(21,8),(36,9),(45,19),(33,16),(20,19),(11,24)],'h');c.rect(18,27,4,4,'K');c.rect(34,27,4,4,'K');c.rect(24,36,13,3,'K');c.rect(28,38,8,3,'M')
    poly(c,[(20,44),(36,44),(48,53),(51,74),(5,74),(8,53)],'P');d=round(4*sin(t*2*pi));line(c,[(12,54),(13,62),(26,43+d)],'E',5)
    poly(c,[(54,36),(76,36),(72,68),(58,68)],'N');poly(c,[(57,40),(73,40),(69,65),(61,65)],'W');poly(c,[(59,49),(71,49),(69,65),(61,65)],'B');c.rect(61,50,3,12,'C');c.rect(57,37,16,2,'W')
    y=12+round(2*sin(t*2*pi));poly(c,[(65,y),(59,y+8),(59,y+13),(65,y+17),(71,y+13),(71,y+8)],'C');c.rect(62,y+8,3,4,'W');c.outline();return c


def frame_delicious(f,n):
    c=Canvas();t=f/n
    # A delighted diner savours a bite of cake, smiling with closed eyes.
    poly(c,[(17,9),(31,5),(47,9),(56,21),(56,38),(46,50),(29,50),(16,42),(11,26)],'S');poly(c,[(17,9),(31,5),(47,9),(56,21),(44,17),(32,15),(23,19),(12,26),(11,17)],'A')
    line(c,[(22,29),(26,25),(31,29)],'K',2);line(c,[(39,29),(43,25),(48,29)],'K',2);line(c,[(26,37),(34,43),(44,37)],'K',3);c.rect(18,34,6,3,'M');c.rect(46,34,6,3,'M')
    poly(c,[(28,50),(45,50),(58,60),(62,76),(13,76),(17,60)],'G');d=round(3*sin(t*2*pi));line(c,[(54,61),(63,52),(56,39+d)],'S',6);line(c,[(56,39+d),(49,38+d)],'N',3)
    poly(c,[(6,60),(17,56),(27,60),(27,70),(6,70)],'T');c.rect(6,61,21,4,'M');c.rect(10,65,13,2,'W');c.rect(15,55,5,4,'R')
    for x,y in ((65,13),(69,28),(5,15)):
        q=2+round(sin(t*2*pi+x));line(c,[(x-q,y),(x+q,y)],'Y',2);line(c,[(x,y-q),(x,y+q)],'Y',2)
    c.outline();return c


def frame_menu(f,n):
    c=Canvas();t=f/n
    # An open restaurant menu shows a choice of illustrated dishes and their prices.
    poly(c,[(5,10),(28,7),(40,12),(52,7),(75,10),(75,71),(52,67),(40,73),(28,67),(5,71)],'H');poly(c,[(8,13),(28,10),(38,15),(38,68),(28,63),(8,67)],'W');poly(c,[(42,15),(52,10),(72,13),(72,67),(52,63),(42,68)],'W')
    for x in (11,45):c.rect(x,17,23,4,'R')
    for i,(x,y) in enumerate(((12,25),(12,43),(46,25),(46,43))):
        c.rect(x,y,12,11,'L');col=('G','O','R','T')[i];c.rect(x+2,y+3,8,5,col);c.rect(x+15,y+2,9,2,'D');c.rect(x+15,y+6,7,2,'N')
    i=min(3,int(t*4));x,y=((12,25),(12,43),(46,25),(46,43))[i];line(c,[(x-2,y-2),(x+25,y-2),(x+25,y+13),(x-2,y+13),(x-2,y-2)],'O',2);c.outline();return c


def frame_bill(f,n):
    c=Canvas();t=f/n
    # A restaurant receipt on a payment tray is followed by payment in coins.
    c.rect(6,8,68,64,'D');c.rect(10,12,60,56,'N');c.rect(16,6,42,58,'W');c.rect(22,12,30,4,'B')
    for y in (22,30,38):c.rect(22,y,17,2,'D');c.rect(44,y,8,2,'D')
    c.rect(22,46,30,2,'N');c.rect(22,51,13,4,'K');c.rect(41,51,11,4,'K')
    for i,(x,y) in enumerate(((60,54),(65,66),(49,65))):
        if t>.12+i*.22:
            poly(c,[(x+round(7*cos(j*pi/8)),y+round(6*sin(j*pi/8))) for j in range(16)],'y');c.rect(x-3,y-3,6,5,'Y');c.rect(x-2,y-3,2,2,'L')
    c.outline();return c


def frame_cafe(f,n):
    c=Canvas();t=f/n
    # A small cafe storefront has an awning, coffee sign and outdoor table.
    c.rect(8,19,64,50,'T');c.rect(12,5,56,13,'B');c.rect(26,7,20,8,'W');c.rect(29,8,12,5,'H');line(c,[(41,8),(46,8),(46,13),(41,13)],'W',2)
    for i in range(8):c.rect(8+i*8,19,8,13,'R' if i%2==0 else 'W')
    c.rect(14,35,27,25,'C');c.rect(26,35,3,25,'H');c.rect(14,46,27,3,'H');c.rect(48,35,17,34,'H');c.rect(51,38,11,19,'C');c.rect(60,58,3,3,'Y');c.rect(5,69,70,6,'N')
    c.rect(9,58,22,4,'H');c.rect(18,62,4,12,'H');c.rect(13,50,9,8,'W');c.rect(15,50,5,2,'H');d=round(2*sin(t*2*pi));line(c,[(17,48),(15,44+d),(18,40+d)],'N',2);c.outline();return c


def frame_restaurant(f,n):
    c=Canvas();t=f/n
    # A restaurant interior has set tables and a waiter carrying a covered dish.
    c.rect(5,6,70,68,'L');c.rect(9,10,26,22,'C');c.rect(21,10,3,22,'T');c.rect(9,20,26,3,'T');c.rect(5,65,70,9,'T')
    c.rect(10,47,37,7,'W');c.rect(14,54,4,18,'H');c.rect(39,54,4,18,'H');c.rect(17,44,12,3,'N');c.rect(32,44,10,3,'N');c.rect(30,34,3,10,'Y');c.rect(29,31,5,4,'O')
    x=56+round(2*sin(t*2*pi));c.rect(x-7,17,15,16,'E');c.rect(x-7,17,15,5,'h');c.rect(x-3,25,3,3,'K');c.rect(x+3,25,3,3,'K');c.rect(x-10,33,21,24,'W');poly(c,[(x-4,33),(x+4,33),(x,42)],'R');c.rect(x-7,57,6,15,'D');c.rect(x+2,57,6,15,'D');line(c,[(x-9,38),(x-16,42),(x-25,37)],'E',4);c.rect(x-34,34,23,4,'N');poly(c,[(x-31,34),(x-28,28),(x-22,25),(x-16,28),(x-14,34)],'W');c.rect(x-24,22,5,4,'D');c.outline();return c


def frame_kitchen(f,n):
    c=Canvas();t=f/n
    # A kitchen contains a sink, cooker, cupboards and a steaming pot.
    c.rect(5,5,70,69,'L');c.rect(8,8,29,18,'T');c.rect(43,8,29,18,'T');c.rect(21,9,2,15,'H');c.rect(56,9,2,15,'H');c.rect(17,19,3,3,'Y');c.rect(25,19,3,3,'Y');c.rect(50,19,3,3,'Y');c.rect(60,19,3,3,'Y')
    c.rect(7,42,66,8,'N');c.rect(8,50,35,23,'B');c.rect(24,50,3,23,'b');c.rect(19,54,3,5,'Y');c.rect(29,54,3,5,'Y');c.rect(12,39,26,6,'D');c.rect(16,40,18,3,'C');line(c,[(22,39),(22,31),(29,31),(29,36)],'N',3)
    c.rect(45,50,27,23,'D');c.rect(49,56,19,13,'N');c.rect(52,59,13,7,'K');c.rect(49,52,3,3,'W');c.rect(56,52,3,3,'W');c.rect(64,52,3,3,'W')
    c.rect(49,35,18,8,'R');c.rect(46,33,24,3,'N');c.rect(55,30,6,3,'D');d=round(2*sin(t*2*pi));line(c,[(58,28),(55,23+d),(59,19+d)],'C',2);c.outline();return c

FOOD_EXPERIENCE={
 'hungry':(frame_hungry,'A hungry person holds their stomach while imagining a sandwich.'),
 'thirsty':(frame_thirsty,'A person gestures towards their mouth beside a glass of water.'),
 'delicious':(frame_delicious,'A delighted diner savours a bite of cake with a satisfied expression.'),
 'menu':(frame_menu,'An open restaurant menu presents illustrated dishes and prices.'),
 'bill':(frame_bill,'A restaurant receipt on a payment tray is accompanied by coins.'),
 'cafe':(frame_cafe,'A small cafe storefront has a coffee sign and outdoor table.'),
 'restaurant':(frame_restaurant,'A restaurant dining room contains set tables and a waiter serving food.'),
 'kitchen':(frame_kitchen,'Kitchen cupboards, a sink, an oven and a steaming cooking pot.'),
}
