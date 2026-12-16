"""Individually drawn technology, machines and electrical concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_machine(f,n):
    c=Canvas();t=f/n
    # An industrial machine processes an object on a conveyor belt.
    c.rect(6,7,68,66,'D');c.rect(10,11,60,8,'N');c.rect(10,19,7,45,'N');c.rect(63,19,7,45,'N');c.rect(30,19,20,16,'B');d=round(8*sin(t*pi));c.rect(36,35,8,7+d,'N');c.rect(29,40+d,22,6,'D')
    c.rect(12,56,56,9,'N');c.rect(12,56,56,3,'D');c.rect(18+round(35*t),49,11,7,'O')
    for i,x in enumerate((19,33,47,61)):
        c.rect(x-4,61,8,8,'D');a=t*4*pi;line(c,[(x-round(3*cos(a)),65-round(3*sin(a))),(x+round(3*cos(a)),65+round(3*sin(a)))],'W',1)
    c.rect(55,12,5,4,'G');c.outline();return c


def frame_technology(f,n):
    c=Canvas();t=f/n
    # Connected modern equipment illustrates technology in practical use.
    c.rect(5,7,31,25,'D');c.rect(8,10,25,19,'C');c.rect(14,32,12,4,'N');c.rect(49,5,19,34,'D');c.rect(52,9,13,24,'B');c.rect(58,35,3,2,'W')
    c.rect(5,50,27,23,'N');c.rect(9,54,19,12,'D');c.rect(13,57,4,4,'C');c.rect(21,57,4,4,'C');c.rect(49,48,25,25,'P');c.rect(53,52,17,17,'D');c.rect(57,56,9,9,'Y')
    line(c,[(20,36),(20,41),(59,41),(59,39)],'G',2);line(c,[(40,41),(40,62),(32,62)],'G',2);line(c,[(40,62),(49,62)],'G',2)
    x=20+round(39*t);c.rect(x-2,39,5,5,'Y');c.outline();return c


def frame_electric(f,n):
    c=Canvas();t=f/n
    # An electric vehicle receives energy through a charging cable.
    c.rect(7,8,20,60,'N');c.rect(10,12,14,15,'D');c.rect(13,16,8,6,'G');c.rect(5,68,24,5,'D');line(c,[(27,32),(35,32),(35,18),(43,18),(43,42)],'D',4)
    poly(c,[(32,52),(40,40),(59,40),(67,49),(74,53),(74,65),(32,65)],'B');poly(c,[(43,43),(58,43),(64,50),(39,50)],'C');c.rect(35,62,10,10,'D');c.rect(61,62,10,10,'D');c.rect(38,65,4,4,'N');c.rect(64,65,4,4,'N')
    c.rect(41,36,5,8,'Y');d=round(2*sin(t*2*pi));poly(c,[(57,8+d),(48,22+d),(56,22+d),(52,34+d),(67,17+d),(59,17+d),(64,8+d)],'Y');c.outline();return c


def frame_electrical(f,n):
    c=Canvas();t=f/n
    # A mains outlet and household electrical plug show equipment using electricity.
    c.rect(6,12,32,48,'N');c.rect(9,15,26,42,'W');c.rect(13,21,18,29,'L');c.rect(16,28,5,10,'D');c.rect(24,28,5,10,'D')
    d=round(6*sin(t*pi));c.rect(43-d,24,17,22,'B');c.rect(38-d,29,6,4,'N');c.rect(38-d,37,6,4,'N');line(c,[(60-d,35),(69,35),(71,46),(66,57),(68,72)],'D',4)
    if t>.35:poly(c,[(53,8),(45,20),(52,20),(49,30),(62,15),(55,15),(59,8)],'Y')
    c.outline();return c


def frame_electronic(f,n):
    c=Canvas();t=f/n
    # A populated printed circuit board has chips, resistors and conductive traces.
    c.rect(7,8,66,64,'D');c.rect(10,11,60,58,'G');c.rect(27,24,27,29,'D');c.rect(31,28,19,21,'N')
    for i in range(5):
        y=25+i*5;c.rect(23,y,5,3,'W');c.rect(54,y,5,3,'W');line(c,[(23,y+1),(17,y+1),(17,15+i*9)],'Y',1);line(c,[(59,y+1),(64,y+1),(64,15+i*9)],'Y',1)
    for x,y in ((15,15),(61,15),(15,57),(61,57)):c.rect(x-3,y-3,7,8,'B');c.rect(x-1,y-2,3,5,'N')
    c.rect(36,15,8,4,'R' if t<.5 else 'Y');c.rect(30,60,20,4,'T');c.rect(36,60,3,4,'D');c.rect(42,60,3,4,'R');c.outline();return c


def frame_digital(f,n):
    c=Canvas();t=f/n
    # Discrete binary digits contrast with a continuous signal converted to samples.
    c.rect(5,7,70,66,'D');c.rect(9,11,62,58,'K')
    for row in range(3):
        for col in range(6):
            x=14+col*9;y=16+row*10;one=(row*3+col+int(t*4))%2;cl='C' if row==1 else 'G'
            if one:c.rect(x+3,y,2,7,cl)
            else:line(c,[(x,y),(x+5,y),(x+5,y+7),(x,y+7),(x,y)],cl,1)
    pts=[(14,58),(14,49),(25,49),(25,58),(36,58),(36,49),(47,49),(47,58),(58,58),(58,49),(66,49)];line(c,pts,'Y',2);c.outline();return c


def frame_version(f,n):
    c=Canvas();t=f/n
    # Successive editions of a software window show a numbered revision sequence.
    for i,(x,y) in enumerate(((5,9),(20,22),(35,35))):
        c.rect(x,y,39,39,'D');c.rect(x+3,y+3,33,33,'W');c.rect(x+3,y+3,33,7,('N','B','G')[i]);c.rect(x+7,y+15,13,3,'N');c.rect(x+7,y+21,23,2,'N');c.rect(x+7,y+26,18,2,'N')
    line(c,[(57,50),(65,50),(65,55),(59,55),(65,55),(65,62),(57,62)],'B',2)
    d=round(2*sin(t*2*pi));line(c,[(8,62+d),(20,62+d)],'O',3);poly(c,[(17,57+d),(26,62+d),(17,67+d)],'O');c.outline();return c


def frame_charge(f,n):
    c=Canvas();t=f/n
    # A phone connected to a charging cable progressively gains battery power.
    c.rect(22,5,38,61,'D');c.rect(25,9,32,52,'B');c.rect(29,13,24,44,'W');c.rect(36,17,10,5,'D');c.rect(31,22,20,30,'D');c.rect(34,25,14,24,'L');h=3+round(21*min(1,t*1.5));c.rect(34,49-h,14,h,'G');c.rect(37,63,8,6,'N');line(c,[(41,69),(41,75),(67,75),(71,68)],'D',3)
    poly(c,[(12,17),(5,30),(13,30),(9,45),(21,26),(14,26),(18,17)],'Y');c.outline();return c

THINGS_TECHNOLOGY={
 'machine':(frame_machine,'An industrial machine operates a moving press above a conveyor belt.'),
 'technology':(frame_technology,'Several modern devices are connected and exchange information.'),
 'electric':(frame_electric,'An electric vehicle receives power through a charging connection.'),
 'electrical':(frame_electrical,'A household plug approaches a mains electrical outlet.'),
 'electronic':(frame_electronic,'A populated circuit board contains chips, components and conductive traces.'),
 'digital':(frame_digital,'Binary digits and a discrete square-wave pattern represent digital information.'),
 'version':(frame_version,'Successive software editions are shown as overlapping revision windows.'),
 'charge':(frame_charge,'A connected phone progressively gains battery charge, using the carregar sense.'),
}
