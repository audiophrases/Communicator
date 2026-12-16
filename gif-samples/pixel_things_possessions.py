"""Individually drawn possessions, parcels and miscellaneous objects. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_package(f,n):
    c=Canvas();t=f/n
    poly(c,[(9,23),(42,8),(72,23),(72,59),(40,75),(9,59)],'T');poly(c,[(9,23),(40,39),(40,75),(9,59)],'L');poly(c,[(40,39),(72,23),(72,59),(40,75)],'H');poly(c,[(9,23),(42,8),(72,23),(40,39)],'T')
    poly(c,[(22,17),(29,14),(59,30),(52,34)],'Y');poly(c,[(52,34),(59,30),(59,65),(52,69)],'y');poly(c,[(14,34),(34,44),(34,58),(14,48)],'W')
    for i in range(5):line(c,[(17+i*3,40+i),(17+i*3,48+i)],'D',1)
    d=round(2*sin(t*2*pi));line(c,[(27+d,23),(39+d,29)],'L',2);c.outline();return c


def frame_gift(f,n):
    c=Canvas();t=f/n
    c.rect(13,31,54,42,'B');c.rect(9,24,62,12,'C');c.rect(37,24,7,49,'Y');c.rect(13,50,54,6,'Y');c.rect(13,69,54,4,'b')
    d=round(3*sin(t*2*pi));poly(c,[(40,24),(24,23),(15,15-d),(17,7-d),(28,8-d),(40,19)],'O');poly(c,[(40,24),(56,23),(65,15+d),(63,7+d),(52,8+d),(40,19)],'O');c.rect(36,18,9,8,'Y');line(c,[(38,25),(29,38)],'y',3);line(c,[(42,25),(52,38)],'y',3);c.outline();return c


def frame_present(f,n):
    c=Canvas();t=f/n
    # A wrapped present is offered from one person to another.
    c.rect(6,12,23,24,'S');c.rect(6,12,23,6,'A');c.rect(10,23,4,4,'K');c.rect(22,23,4,4,'K');line(c,[(12,31),(18,33),(24,31)],'K',1);c.rect(5,36,26,34,'G')
    c.rect(51,12,23,24,'E');c.rect(51,12,23,6,'h');c.rect(55,23,4,4,'K');c.rect(67,23,4,4,'K');line(c,[(57,31),(63,33),(69,31)],'K',1);c.rect(49,36,26,34,'P')
    d=round(5*sin(t*pi));line(c,[(28,43),(35+d,54)],'S',6);line(c,[(52,43),(46+d,54)],'E',6);c.rect(28+d,35,24,24,'R');c.rect(26+d,32,28,6,'M');c.rect(38+d,32,5,27,'Y');poly(c,[(40+d,32),(30+d,25),(34+d,21),(40+d,28),(46+d,21),(50+d,25)],'Y');c.outline();return c


def frame_money(f,n):
    c=Canvas();t=f/n
    # Banknotes and coins together communicate money rather than a specific currency.
    for i in range(3):
        x=6+i*4;y=11+i*5;poly(c,[(x,y),(x+50,y+5),(x+47,y+30),(x-2,y+25)],'g');poly(c,[(x+3,y+3),(x+47,y+8),(x+44,y+27),(x+1,y+22)],'G');c.rect(x+19,y+10,12,12,'L')
    for i,(x,y) in enumerate(((18,57),(41,63),(63,49))):
        r=11;poly(c,[(x+round(r*cos(a*pi/16)),y+round(r*sin(a*pi/16))) for a in range(32)],'y');poly(c,[(x+round(8*cos(a*pi/16)),y+round(8*sin(a*pi/16))) for a in range(32)],'Y');c.rect(x-2,y-5,4,10,'H')
    d=round(2*sin(t*2*pi));line(c,[(58+d,44),(64+d,40)],'L',2);c.outline();return c


def frame_frame(f,n):
    c=Canvas();t=f/n
    # A wooden picture frame surrounds a removable illustration.
    c.rect(6,6,68,68,'H');c.rect(10,10,60,60,'T');c.rect(14,14,52,52,'Y');c.rect(19,19,42,42,'D');c.rect(22,22,36,36,'C');poly(c,[(22,53),(35,34),(47,53)],'G');poly(c,[(39,53),(51,39),(58,53)],'P');c.rect(48,27,6,6,'Y');c.rect(22,53,36,5,'B')
    d=round(2*sin(t*2*pi));line(c,[(3,10+d),(13,10+d)],'O',3);poly(c,[(13,5+d),(20,10+d),(13,15+d)],'O');c.outline();return c


def frame_sheet(f,n):
    c=Canvas();t=f/n
    # Sheet in the bedding sense: a thin sheet spreads over a mattress.
    poly(c,[(6,29),(30,14),(73,38),(49,54)],'N');poly(c,[(6,29),(49,54),(49,66),(6,41)],'D');poly(c,[(49,54),(73,38),(73,50),(49,66)],'N');c.rect(10,41,5,18,'H');c.rect(47,64,5,10,'H')
    d=round(8*sin(t*pi));poly(c,[(8,26),(30,12),(71,37),(49,52),(49,64+d),(27,51+d),(8,40+d)],'W');poly(c,[(8,26),(49,52),(49,64+d),(27,51+d),(8,40+d)],'C');line(c,[(12,30),(29,40),(29,48+d)],'W',2);line(c,[(34,44),(44,50),(44,59+d)],'W',2);c.outline();return c


def frame_rubbish(f,n):
    c=Canvas();t=f/n
    # A pile of discarded packaging and waste lies together.
    poly(c,[(9,56),(24,40),(43,44),(56,36),(74,62),(68,72),(14,72)],'N');poly(c,[(13,53),(20,43),(30,46),(33,56),(25,64),(15,60)],'W');line(c,[(17,49),(25,54),(21,59)],'D',1)
    poly(c,[(36,23),(43,20),(46,30),(51,34),(58,54),(44,60),(34,39)],'B');c.rect(37,19,9,6,'D');c.rect(40,38,12,9,'C');poly(c,[(56,51),(72,47),(74,61),(59,65)],'R');c.rect(59,50,9,3,'W')
    d=round(3*sin(t*pi));poly(c,[(19,22+d),(25,17+d),(34,21+d),(37,30+d),(27,37+d),(18,31+d)],'T');line(c,[(22,24+d),(30,30+d),(33,24+d)],'H',1);c.outline();return c


def frame_object(f,n):
    c=Canvas();t=f/n
    # A single physical object is isolated for examination on a small display surface.
    poly(c,[(7,57),(40,44),(73,57),(40,74)],'N');poly(c,[(7,57),(40,74),(40,77),(7,60)],'D');poly(c,[(40,74),(73,57),(73,60),(40,77)],'D')
    poly(c,[(19,22),(40,10),(61,22),(61,50),(40,62),(19,50)],'B');poly(c,[(19,22),(40,10),(61,22),(40,34)],'C');poly(c,[(40,34),(61,22),(61,50),(40,62)],'b');line(c,[(24,28),(24,45)],'W',2)
    d=round(2*sin(t*2*pi));line(c,[(12-d,13),(22-d,13),(22-d,8)],'O',2);line(c,[(68+d,13),(58+d,13),(58+d,8)],'O',2);line(c,[(12-d,54),(12-d,63),(21-d,63)],'O',2);line(c,[(68+d,54),(68+d,63),(59+d,63)],'O',2);c.outline();return c

THINGS_POSSESSIONS={
 'package':(frame_package,'A sealed cardboard parcel has packing tape and a shipping label.'),
 'gift':(frame_gift,'A colorful wrapped gift is decorated with a large ribbon and bow.'),
 'present':(frame_present,'One person offers another a wrapped present, using the regal sense.'),
 'money':(frame_money,'Several banknotes and coins represent money without specifying a currency.'),
 'frame':(frame_frame,'A wooden picture frame is highlighted around its enclosed illustration.'),
 'sheet':(frame_sheet,'A thin bedding sheet spreads over a mattress, using the llençol sense.'),
 'rubbish':(frame_rubbish,'Discarded paper, packaging and an empty bottle form a pile of rubbish.'),
 'object':(frame_object,'One tangible physical object is isolated on a display surface.'),
}
