"""Individual product and consumption illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_brand(f,n):
    c=Canvas();t=f/n
    # The same fictional emblem identifies different products from one brand.
    c.rect(8,28,21,44,'B');c.rect(12,21,13,9,'D');c.rect(10,38,17,20,'W');c.rect(35,21,38,51,'T');poly(c,[(35,21),(54,10),(73,21)],'L');c.rect(39,34,30,27,'W')
    for x,y,s in ((18,47,5),(54,47,9)):
        poly(c,[(x,y-s),(x+s,y),(x,y+s),(x-s,y)],'P');c.rect(x-1,y-1,3,3,'Y')
    d=round(2*sin(t*2*pi));line(c,[(9,12+d),(29,12+d),(29,17+d)],'O',2);line(c,[(39,7+d),(69,7+d)],'O',2);c.outline();return c


def frame_product(f,n):
    c=Canvas();t=f/n
    # A manufactured lamp is presented together with its retail packaging.
    c.rect(8,30,28,43,'T');poly(c,[(8,30),(22,21),(36,30),(22,39)],'L');c.rect(11,46,22,17,'W');c.rect(16,54,12,2,'N');c.rect(20,49,3,7,'N');c.rect(17,49,9,3,'B');c.rect(52,36,5,30,'D');c.rect(41,66,27,6,'N');poly(c,[(45,13),(65,13),(73,37),(37,37)],'B');c.rect(42,34,26,3,'C')
    if int(t*4)%2:poly(c,[(43,38),(67,38),(73,62),(37,62)],'Y');c.rect(52,38,5,28,'D')
    c.outline();return c


def frame_goods(f,n):
    c=Canvas();t=f/n
    # A freight pallet carries different kinds of packaged merchandise.
    c.rect(6,64,68,6,'H');c.rect(9,70,8,4,'T');c.rect(35,70,8,4,'T');c.rect(63,70,8,4,'T');c.rect(9,40,25,24,'T');c.rect(17,40,7,24,'L');c.rect(38,32,31,32,'O');c.rect(48,32,8,32,'Y');c.rect(12,14,18,26,'B');c.rect(15,9,12,7,'N');c.rect(14,22,14,10,'W');d=round(3*sin(t*2*pi));c.rect(40,11+d,27,21,'G');c.rect(45,15+d,17,5,'L');c.outline();return c


def frame_packet(f,n):
    c=Canvas();t=f/n
    # A small sealed snack packet tears open to reveal its contents.
    poly(c,[(15,13),(65,13),(61,70),(19,70)],'O');c.rect(15,13,50,5,'R');c.rect(19,65,42,5,'R');c.rect(25,31,30,23,'W');poly(c,[(31,41),(39,34),(48,42),(40,49)],'Y');u=min(1,t*1.35);d=round(9*u)
    if d>0:poly(c,[(15,13-d),(65,13-d),(60,18-d),(18,18-d)],'R');c.rect(21,19,38,4,'D');poly(c,[(31,19),(38,11),(45,19)],'Y')
    c.outline();return c


def frame_pair(f,n):
    c=Canvas();t=f/n
    # Two matching mittens move together as a pair.
    d=round(6*(1-min(1,t*1.35)))
    for x,sgn in ((24-d,1),(56+d,-1)):
        poly(c,[(x-10,23),(x-5,16),(x+6,16),(x+11,23),(x+11,57),(x-10,57)],'P');poly(c,[(x+sgn*8,33),(x+sgn*15,29),(x+sgn*19,34),(x+sgn*11,47)],'P');c.rect(x-10,54,21,10,'p');c.rect(x-8,57,17,3,'M')
    line(c,[(14,68),(14,73),(66,73),(66,68)],'O',2);c.outline();return c


def frame_extra(f,n):
    c=Canvas();t=f/n
    # An additional wrapped gift appears beside an existing group of three.
    for i,x in enumerate((7,25,43)):
        c.rect(x,40,15,27,'B');c.rect(x,40,15,5,'C');c.rect(x+6,40,3,27,'Y');line(c,[(x+7,40),(x+2,33),(x+7,36),(x+12,33),(x+7,40)],'Y',2)
    d=round(19*(1-min(1,t*1.35)));x=61;c.rect(x,40-d,13,27,'G');c.rect(x+5,40-d,3,27,'Y');c.rect(x,40-d,13,5,'L');c.rect(64,8,4,13,'O');c.rect(59,12,14,4,'O');c.outline();return c


def frame_consume(f,n):
    c=Canvas();t=f/n
    # The contents of a drink carton gradually diminish as they are consumed.
    c.rect(19,25,42,48,'B');poly(c,[(19,25),(29,13),(50,13),(61,25)],'C');c.rect(28,30,24,34,'W');h=30-round(26*min(1,t*1.35));c.rect(30,62-h,20,h,'O');line(c,[(47,25),(47,9),(64,5)],'R',4);c.rect(21,66,38,4,'b');c.outline();return c


def frame_consumer(f,n):
    c=Canvas();t=f/n
    # A shopper selects and uses a packaged drink bought from a store.
    c.rect(5,13,27,58,'T');c.rect(8,17,21,22,'L');c.rect(8,43,21,24,'L');c.rect(5,39,27,4,'H');c.rect(11,22,7,17,'B');c.rect(20,25,7,14,'G');c.rect(12,48,13,19,'O');c.rect(49,12,16,16,'E');c.rect(49,12,16,5,'h');c.rect(46,28,22,24,'P');c.rect(48,52,8,20,'D');c.rect(59,52,8,20,'D');u=min(1,t*1.35);x=33+round(22*u);y=44-round(18*u);c.rect(x,y,10,14,'B');c.rect(x+1,y+3,8,5,'W');line(c,[(47,32),(39,44),(x+3,y+10)],'E',4);c.outline();return c

NUMBERS_PRODUCTS={
 'brand':(frame_brand,'Two different packages carry the same fictional brand emblem.'),
 'product':(frame_product,'A manufactured lamp is displayed beside its retail packaging.'),
 'goods':(frame_goods,'A freight pallet holds several different packaged goods.'),
 'packet':(frame_packet,'A sealed snack packet opens to reveal its contents.'),
 'pair':(frame_pair,'Two matching mittens move together as a pair.'),
 'extra':(frame_extra,'An additional gift joins an existing group of three.'),
 'consume':(frame_consume,'The contents of a drink carton diminish as they are consumed.'),
 'consumer':(frame_consumer,'A shopper selects a packaged drink and raises it toward their mouth.'),
}
