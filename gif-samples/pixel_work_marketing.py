"""Individually authored marketing and commercial illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ad(f,n):
    c=Canvas();t=f/n
    # A sponsored advertisement appears among ordinary website content.
    c.rect(6,7,68,66,'D');c.rect(9,10,62,60,'W');c.rect(9,10,62,7,'N');c.rect(13,21,34,3,'D');c.rect(13,27,23,2,'N');c.rect(13,32,54,24,'Y');poly(c,[(18,48),(22,39),(28,42),(36,48),(35,52),(18,52)],'B');c.rect(41,36,21,3,'D');c.rect(41,42,18,2,'D');c.rect(43,47,19,6,'R');c.rect(13,61,46,2,'N');d=round(2*sin(t*2*pi));c.rect(43-d,47-d,19+2*d,2,'O');c.outline();return c


def frame_advertisement(f,n):
    c=Canvas();t=f/n
    # A public billboard presents a product, price and promotional message.
    c.rect(5,65,70,9,'G');c.rect(18,47,6,20,'N');c.rect(56,47,6,20,'N');c.rect(6,8,68,43,'D');c.rect(9,11,62,37,'C');c.rect(13,15,54,5,'R');poly(c,[(18,29),(25,23),(34,29),(38,37),(31,42),(18,42)],'P');c.rect(40,26,23,4,'D');c.rect(40,34,19,2,'N');c.rect(45,40,18,5,'Y');d=round(2*sin(t*2*pi));line(c,[(10,5+d),(14,2+d)],'Y',2);line(c,[(65,2+d),(69,5+d)],'Y',2);c.outline();return c


def frame_advertising(f,n):
    c=Canvas();t=f/n
    # A single advertising campaign presents the same branded product across three media channels.
    c.rect(30,31,20,19,'P');c.rect(34,26,12,6,'p');c.rect(34,37,12,7,'Y');c.rect(6,7,29,17,'D');c.rect(8,9,25,13,'C');c.rect(12,11,8,9,'P');c.rect(22,12,9,2,'Y');c.rect(46,5,21,25,'D');c.rect(48,8,17,18,'W');c.rect(51,11,11,10,'P');c.rect(52,15,9,3,'Y');c.rect(7,53,24,17,'W');c.rect(10,55,9,12,'P');c.rect(12,59,5,3,'Y');c.rect(21,56,7,2,'D');c.rect(21,61,7,2,'N');k=min(2,int(t*3));routes=[[(32,31),(23,24)],[(48,31),(53,30)],[(31,49),(23,53)]]
    for i,pts in enumerate(routes):line(c,pts,'O' if i==k else 'N',3)
    c.rect(45,58,27,12,'G');line(c,[(49,65),(55,68),(65,60)],'W',2);c.outline();return c


def frame_marketing(f,n):
    c=Canvas();t=f/n
    # A marketer uses customer research to develop a product campaign and measure its results.
    c.rect(6,8,29,27,'W');c.rect(6,8,29,5,'B');
    for i,x in enumerate((12,21,30)):
        c.rect(x-3,17,6,7,'S');c.rect(x-4,24,8,7,('G','P','B')[i])
    c.rect(45,8,29,27,'Y');c.rect(49,13,10,17,'P');c.rect(51,18,6,5,'W');c.rect(62,14,9,3,'D');c.rect(62,20,7,2,'N');c.rect(23,47,35,26,'W');line(c,[(28,51),(28,68),(54,68)],'D',1);k=round(12*t);c.rect(31,62,5,6,'G');c.rect(39,58,5,10,'G');c.rect(47,64-k,5,4+k,'G');poly(c,[(36,18),(41,18),(41,14),(46,21),(41,28),(41,24),(36,24)],'O');line(c,[(60,36),(60,42),(49,47)],'O',2);line(c,[(23,47),(17,42),(17,36)],'N',2);c.outline();return c


def frame_commercial(f,n):
    c=Canvas();t=f/n
    # A television commercial demonstrates a product before displaying its offer.
    c.rect(5,9,70,57,'D');c.rect(9,13,62,49,'L');c.rect(12,16,56,5,'R');c.rect(16,28,21,24,'G');c.rect(21,23,11,6,'g');c.rect(19,35,15,9,'W');c.rect(45,27,20,3,'D');c.rect(45,34,18,2,'N');
    if t>.35:c.rect(42,43,24,12,'Y');c.rect(46,47,16,3,'R')
    d=round(3*sin(t*2*pi));line(c,[(13,25+d),(10,22+d)],'O',2);c.rect(13,66,9,6,'D');c.rect(58,66,9,6,'D');c.outline();return c


def frame_promote(f,n):
    c=Canvas();t=f/n
    # A shop promotes a selected product by moving it into a prominent highlighted display.
    c.rect(7,12,66,61,'T');c.rect(10,15,60,55,'L');c.rect(10,36,60,4,'H');c.rect(10,65,60,5,'H');
    for x,col in ((14,'B'),(32,'G'),(50,'P')):
        c.rect(x,44,12,21,col);c.rect(x+3,40,6,5,col);c.rect(x+2,50,8,5,'W')
    u=min(1,t*1.35);y=44-round(25*u);c.rect(32,y,12,21,'R');c.rect(35,y-4,6,5,'r');c.rect(34,y+6,8,5,'Y');
    if u>.6:line(c,[(23,21),(27,25)],'O',2);line(c,[(51,25),(55,21)],'O',2);c.rect(37,8,3,7,'Y')
    c.outline();return c


def frame_profit(f,n):
    c=Canvas();t=f/n
    # Revenue exceeds costs; the remaining difference is isolated as profit.
    c.rect(6,7,68,66,'W');c.rect(6,7,68,6,'B');c.rect(11,21,24,38,'G');c.rect(45,37,24,22,'R');c.rect(14,24,18,4,'L');c.rect(48,40,18,4,'M');c.rect(11,61,58,3,'D');u=min(1,t*1.35);d=round(9*u);c.rect(45,21,24,14,'N');
    if u>.3:c.rect(45,21,round(24*u),14,'Y')
    line(c,[(40,21),(37,21),(37,35),(40,35)],'D',1);c.rect(28,66,24,5,'Y');c.rect(28+d,67,5,3,'O');c.outline();return c

WORK_MARKETING={
 'ad':(frame_ad,'A short sponsored advertisement appears within a webpage.'),
 'advertisement':(frame_advertisement,'A public billboard presents a product and promotional offer.'),
 'advertising':(frame_advertising,'A coordinated advertising campaign distributes the same product message across multiple media channels.'),
 'marketing':(frame_marketing,'Customer research informs product promotion, followed by measurement of campaign results.'),
 'commercial':(frame_commercial,'A television commercial demonstrates a product and displays an offer.'),
 'promote':(frame_promote,'A selected product is moved into a prominent highlighted display to promote it.'),
 'profit':(frame_profit,'The difference between revenue and lower costs is highlighted as profit.'),
}
