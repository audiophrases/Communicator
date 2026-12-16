"""Individual physical actions and practical processes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_attract(f,n):
    c=Canvas();t=f/n
    # A horseshoe magnet attracts nearby metal objects.
    poly(c,[(9,12),(43,12),(57,26),(57,48),(42,48),(42,30),(36,24),(24,24),(24,48),(9,48)],'R');c.rect(9,39,15,9,'N');c.rect(42,39,15,9,'N')
    for i,(sx,sy,ex,ey) in enumerate(((15,69,16,52),(43,72,48,53),(69,61,55,50))):
        u=min(1,max(0,t*1.6-i*.12));x=round(sx+(ex-sx)*u);y=round(sy+(ey-sy)*u);line(c,[(x-3,y+4),(x+3,y-4)],'D',3);c.rect(x+1,y-5,6,3,'N')
    c.outline();return c


def frame_fit(f,n):
    c=Canvas();t=f/n
    # A shoe of the appropriate size slides onto a foot.
    poly(c,[(10,8),(31,8),(31,35),(43,45),(55,47),(59,55),(55,61),(19,61),(10,52)],'S');c.rect(13,10,15,24,'L');d=round(7*(1-min(1,t*1.5)));poly(c,[(12,43+d),(23,43+d),(33,51+d),(52,51+d),(64,56+d),(66,63+d),(60,68+d),(12,68+d)],'B');line(c,[(12,65+d),(60,65+d)],'b',3)
    if t>.7:line(c,[(49,18),(55,24),(68,11)],'G',4)
    c.outline();return c


def frame_gather(f,n):
    c=Canvas();t=f/n
    # Scattered fruit is gathered together into one basket.
    poly(c,[(18,48),(62,48),(56,73),(24,73)],'T');c.rect(15,46,50,5,'H');line(c,[(25,46),(26,36),(33,29),(47,29),(54,36),(55,46)],'H',3)
    for i,(sx,sy,ex,col) in enumerate(((10,15,28,'R'),(39,9,40,'Y'),(69,18,52,'G'))):
        u=min(1,max(0,t*1.8-i*.15));x=round(sx+(ex-sx)*u);y=round(sy+(44-sy)*u);poly(c,[(x-6,y-5),(x+5,y-5),(x+8,y),(x+5,y+7),(x-5,y+7),(x-8,y)],col);c.rect(x,y-9,3,5,'H')
    c.outline();return c


def frame_release(f,n):
    c=Canvas();t=f/n
    # A clasp opens and a previously restrained balloon rises into the air.
    c.rect(8,64,64,10,'T');c.rect(36,55,8,11,'D');d=round(7*min(1,t*2));line(c,[(37,56),(31-d,48),(34-d,40)],'N',4);line(c,[(43,56),(49+d,48),(46+d,40)],'N',4);u=min(1,max(0,t-.25)*1.6);x=40+round(10*u);y=28-round(13*u);poly(c,[(x-10,y-9),(x+8,y-9),(x+15,y-2),(x+13,y+9),(x,y+17),(x-12,y+9),(x-15,y-2)],'R');c.rect(x-2,y+17,5,4,'r');line(c,[(x,y+21),(x-4,y+29),(x+1,y+36)],'D',1);c.outline();return c


def frame_use(f,n):
    c=Canvas();t=f/n
    # A hand uses a screwdriver to turn a screw in a piece of wood.
    c.rect(8,54,64,19,'T');c.rect(10,58,60,3,'H');c.rect(37,44,6,18,'N');c.rect(33,43,14,4,'D');d=round(3*sin(t*4*pi));c.rect(38,28,4,16,'N');poly(c,[(30+d,10),(50+d,10),(53+d,17),(48+d,30),(32+d,30),(27+d,17)],'B');c.rect(34+d,12,4,15,'C');poly(c,[(53,12),(67,18),(65,29),(55,35),(47,30),(47,21)],'S');line(c,[(11,23),(17,15),(24,17)],'O',2);poly(c,[(18,12),(27,17),(19,22)],'O');c.outline();return c


def frame_set(f,n):
    c=Canvas();t=f/n
    # A person sets an alarm clock to a chosen time.
    c.rect(8,10,64,59,'R');c.rect(12,14,56,51,'r');x=40;y=39;r=21;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'W');
    for a in (0,pi/2,pi,3*pi/2):c.rect(x+round(17*cos(a))-1,y+round(17*sin(a))-1,3,3,'D')
    line(c,[(40,39),(40,23)],'D',3);a=-pi/2+min(1,t*1.4)*pi;line(c,[(40,39),(40+round(13*cos(a)),39+round(13*sin(a)))],'B',3);c.rect(32,5,16,8,'D');c.rect(13,69,10,6,'D');c.rect(57,69,10,6,'D');c.outline();return c


def frame_hurry(f,n):
    c=Canvas();t=f/n
    # A late traveller rushes towards a bus while checking the time.
    c.rect(5,69,70,6,'N');c.rect(51,35,23,28,'Y');c.rect(53,38,19,10,'C');c.rect(56,50,7,10,'D');c.rect(53,62,7,7,'D');c.rect(66,62,7,7,'D');x=19+round(13*min(1,t*1.5));d=round(5*sin(t*6*pi));c.rect(x-5,24,14,15,'E');c.rect(x-5,24,14,4,'h');c.rect(x+4,30,3,3,'K');line(c,[(x,39),(x+4,53)],'P',10);line(c,[(x+3,52),(x-4+d,60),(x-9+d,68)],'D',4);line(c,[(x+3,52),(x+10-d,59),(x+15-d,68)],'D',4);line(c,[(x+2,43),(x+12,38),(x+17,43)],'E',4);c.rect(33,5,19,17,'W');c.rect(41,8,2,7,'D');c.rect(41,13,6,2,'D');line(c,[(5,40),(12,40)],'O',2);line(c,[(5,48),(10,48)],'O',2);c.outline();return c


def frame_produce(f,n):
    c=Canvas();t=f/n
    # A factory machine produces finished bottles from its outlet.
    c.rect(5,10,43,42,'N');c.rect(9,14,35,34,'D');c.rect(13,18,23,17,'C');c.rect(18,39,5,5,'G');c.rect(28,39,5,5,'Y');c.rect(35,48,13,13,'N');c.rect(6,63,69,9,'D');c.rect(6,63,69,3,'N')
    for i in range(3):
        x=39+int((t*32+i*12)%30);c.rect(x-4,51,9,12,'G');c.rect(x-2,46,5,5,'g');c.rect(x-4,55,9,4,'W')
    c.outline();return c

ACTIONS_PHYSICAL_FINAL={
 'attract':(frame_attract,'A horseshoe magnet draws nearby metal objects towards itself.'),
 'fit':(frame_fit,'A shoe of the appropriate size slides onto a foot.'),
 'gather':(frame_gather,'Scattered fruit is gathered into one basket.'),
 'release':(frame_release,'A clasp opens and a previously restrained balloon rises freely.'),
 'use':(frame_use,'A hand operates a screwdriver to turn a screw.'),
 'set':(frame_set,'The hands of an alarm clock are adjusted to a chosen time.'),
 'hurry':(frame_hurry,'A late traveller rushes towards a bus with a clock indicating urgency.'),
 'produce':(frame_produce,'A factory machine produces finished bottles onto a conveyor belt.'),
}
