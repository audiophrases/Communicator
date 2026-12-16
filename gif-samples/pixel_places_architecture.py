"""Individual architectural structures and residential places. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_castle(f,n):
    c=Canvas();t=f/n
    c.rect(5,68,70,6,'G');c.rect(12,21,17,47,'N');c.rect(51,21,17,47,'N');c.rect(29,35,22,33,'n')
    for x in (10,19,27,49,58,66):c.rect(x,15,6,12,'N')
    for x in (29,37,45):c.rect(x,29,6,9,'n')
    for x in (19,58):c.rect(x,34,4,12,'D');c.rect(x-4,51,4,8,'D')
    poly(c,[(32,68),(32,52),(36,46),(44,46),(48,52),(48,68)],'H');line(c,[(40,48),(40,68)],'T',2);line(c,[(12,45),(29,45)],'D',1);line(c,[(51,45),(68,45)],'D',1);c.rect(19,5,2,11,'D');d=round(3*sin(t*2*pi));poly(c,[(21,5),(36,7+d),(30,12+d),(21,11)],'R');c.outline();return c


def frame_palace(f,n):
    c=Canvas();t=f/n
    # A grand symmetrical palace with a central dome, columned entrance and ornate wings.
    c.rect(5,69,70,5,'T');c.rect(7,33,66,34,'L');c.rect(25,27,30,40,'Y');poly(c,[(25,27),(29,17),(39,10),(50,17),(55,27)],'B');c.rect(38,5,3,7,'O');c.rect(7,30,18,5,'T');c.rect(55,30,18,5,'T')
    for x in (12,19,58,65):c.rect(x,40,5,12,'B');c.rect(x,56,5,6,'B')
    for x in (27,34,44,51):c.rect(x,37,4,25,'W')
    poly(c,[(24,37),(40,27),(56,37)],'L');poly(c,[(36,65),(36,48),(40,44),(44,48),(44,65)],'H');c.rect(22,65,36,4,'N');c.rect(18,69,44,4,'N');d=round(3*sin(t*2*pi));line(c,[(31,21),(37+d,16),(40+d,16)],'C',2);c.outline();return c


def frame_cottage(f,n):
    c=Canvas();t=f/n
    # Small rural cottage with a thatched roof, stone walls and chimney smoke.
    c.rect(5,65,70,9,'G');c.rect(18,34,44,31,'L');poly(c,[(10,35),(22,18),(42,10),(61,20),(70,35)],'T');line(c,[(14,32),(25,23),(42,15),(59,24),(66,32)],'Y',3);c.rect(52,10,8,15,'H');c.rect(26,41,11,12,'B');c.rect(44,40,11,13,'B');line(c,[(31,41),(31,53)],'W',1);line(c,[(26,47),(37,47)],'W',1);c.rect(37,49,9,16,'H');c.rect(43,56,2,2,'Y');poly(c,[(32,74),(37,65),(46,65),(52,74)],'T')
    for i in range(3):u=(t+i/3)%1;x=56+round(8*u);y=10-round(6*u);c.rect(x,y,5+round(u*3),3,'N')
    c.outline();return c


def frame_flat(f,n):
    c=Canvas();t=f/n
    # A single apartment is highlighted within a multi-storey residential building.
    c.rect(13,6,54,67,'N');c.rect(13,6,54,6,'D');
    for y in (17,35,53):
        for x in (20,36,52):
            c.rect(x,y,9,11,'B');c.rect(x+4,y,1,11,'W');c.rect(x,y+5,9,1,'W')
        c.rect(15,y+13,50,3,'D')
    c.rect(35,59,10,14,'H');c.rect(16,32,31,17,'Y');c.rect(19,35,25,11,'L');c.rect(21,37,8,7,'B');c.rect(34,37,8,7,'B');d=round(3*sin(t*2*pi));poly(c,[(5,36+d),(11,36+d),(11,32+d),(17,40+d),(11,48+d),(11,44+d),(5,44+d)],'O');c.outline();return c


def frame_tower(f,n):
    c=Canvas();t=f/n
    # A tall observation tower rises above much smaller neighbouring buildings.
    c.rect(5,68,70,6,'G');c.rect(6,51,19,17,'T');poly(c,[(5,51),(15,42),(26,51)],'R');c.rect(56,55,18,13,'L');poly(c,[(54,55),(65,47),(75,55)],'R');poly(c,[(31,68),(34,21),(46,21),(49,68)],'N');c.rect(26,17,28,12,'D');c.rect(29,19,22,7,'C');c.rect(30,12,20,5,'N');c.rect(39,5,2,8,'D');c.rect(36,5,8,4,'R' if int(t*4)%2==0 else 'r');
    for y in (34,45,56):c.rect(37,y,6,7,'B')
    c.outline();return c


def frame_bridge(f,n):
    c=Canvas();t=f/n
    # A road bridge connects two riverbanks; a small vehicle crosses the span.
    c.rect(5,35,70,39,'B');c.rect(5,46,15,28,'G');c.rect(60,46,15,28,'G');c.rect(5,34,70,8,'D');c.rect(5,31,70,3,'N');c.rect(22,42,6,24,'T');c.rect(52,42,6,24,'T');line(c,[(20,58),(29,45),(40,41),(51,45),(60,58)],'N',5);x=8+round(49*t);c.rect(x,24,16,6,'R');poly(c,[(x+3,24),(x+6,19),(x+12,19),(x+15,24)],'R');c.rect(x+7,20,5,4,'C');c.rect(x+2,29,4,4,'K');c.rect(x+11,29,4,4,'K');c.rect(31,69,17,2,'C');c.outline();return c


def frame_architecture(f,n):
    c=Canvas();t=f/n
    # A building elevation on drafting paper corresponds to a completed architectural facade.
    c.rect(5,8,34,64,'B');line(c,[(9,64),(9,29),(22,17),(35,29),(35,64),(9,64)],'W',1);line(c,[(9,29),(35,29)],'W',1);c.rect(15,35,5,8,'C');c.rect(25,35,5,8,'C');line(c,[(19,64),(19,49),(26,49),(26,64)],'W',1);line(c,[(7,68),(37,68)],'C',1);c.rect(45,31,28,36,'L');poly(c,[(41,31),(59,18),(77,31)],'T');c.rect(48,37,7,10,'B');c.rect(63,37,7,10,'B');poly(c,[(55,67),(55,54),(59,50),(63,54),(63,67)],'H');c.rect(43,67,32,5,'N');d=round(5*sin(t*pi));line(c,[(10+d,15),(10+d,27)],'Y',2);line(c,[(7+d,15),(13+d,15)],'Y',2);c.outline();return c


def frame_property(f,n):
    c=Canvas();t=f/n
    # A house and its enclosed plot are distinguished from neighbouring land by a boundary.
    c.rect(5,5,70,69,'G');poly(c,[(17,20),(64,20),(70,65),(11,65)],'L');poly(c,[(26,31),(49,26),(59,38),(36,43)],'R');poly(c,[(26,31),(36,43),(36,56),(26,44)],'T');poly(c,[(36,43),(59,38),(59,51),(36,56)],'W');c.rect(44,45,6,9,'H');line(c,[(11,65),(17,20),(64,20),(70,65),(11,65)],'O',2);d=round(3*sin(t*2*pi));poly(c,[(31,8+d),(49,8+d),(49,12+d),(54,12+d),(40,20+d),(26,12+d),(31,12+d)],'Y');c.outline();return c

PLACES_ARCHITECTURE={
 'castle':(frame_castle,'A fortified stone castle has battlements, towers, an arched gate and a moving flag.'),
 'palace':(frame_palace,'An ornate symmetrical palace features a dome, columned entrance and decorative wings.'),
 'cottage':(frame_cottage,'A small rural cottage has a thatched roof, stone walls and chimney smoke.'),
 'flat':(frame_flat,'One apartment is highlighted within a multi-storey residential building.'),
 'tower':(frame_tower,'A tall observation tower stands above smaller neighbouring buildings.'),
 'bridge':(frame_bridge,'A road bridge spans a river while a vehicle crosses from one bank to the other.'),
 'architecture':(frame_architecture,'A building elevation drawing is presented beside its corresponding completed facade.'),
 'property':(frame_property,'A house and its surrounding plot are highlighted within a distinct land boundary.'),
}
