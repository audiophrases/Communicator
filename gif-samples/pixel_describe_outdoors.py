"""Individual illustrations of outdoor settings, condition and everyday concepts."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_outdoor(f,n):
    c=Canvas();t=f/n
    # An open-air picnic table beneath a tree, with no enclosing walls or roof.
    c.rect(5,68,70,6,'G');c.rect(15,27,9,41,'H')
    poly(c,[(4,27),(4,16),(14,7),(27,7),(38,17),(39,29),(30,38),(11,38)],'G')
    c.rect(33,43,41,7,'T');line(c,[(42,50),(35,68)],'H',5);line(c,[(65,50),(72,68)],'H',5)
    c.rect(28,57,51,5,'T');c.rect(46,34,8,9,'R');c.rect(59,37,8,6,'W')
    d=round(2*sin(t*2*pi));poly(c,[(56,8+d),(64,3+d),(73,8+d),(73,17+d),(64,22+d),(56,17+d)],'Y')
    c.outline();return c


def frame_outdoors(f,n):
    c=Canvas();t=f/n
    # A person leaves a house and moves into the open garden.
    c.rect(5,26,34,43,'T');poly(c,[(2,26),(22,7),(43,26)],'R');c.rect(23,39,13,30,'D');c.rect(10,34,9,10,'C')
    c.rect(40,64,36,9,'G');c.rect(65,35,5,30,'H');poly(c,[(54,33),(57,21),(67,16),(76,24),(76,38),(65,43)],'G')
    x=26+round(28*t);c.rect(x-5,32,12,12,'S');c.rect(x-5,32,12,4,'H');c.rect(x-6,44,14,14,'B')
    d=round(3*sin(t*4*pi));line(c,[(x-3,58),(x-4+d,68)],'D',5);line(c,[(x+4,58),(x+6-d,68)],'D',5)
    c.outline();return c


def frame_used(f,n):
    c=Canvas();t=f/n
    # A previously worn shoe has creases, scuffs and a visibly worn sole.
    poly(c,[(8,20),(29,20),(34,43),(48,49),(64,49),(73,59),(70,68),(12,68),(5,61)],'T')
    poly(c,[(8,20),(29,20),(30,29),(10,29)],'H');c.rect(9,62,62,6,'D')
    for i in range(3):line(c,[(15+i*5,36+i*4),(29+i*5,33+i*4)],'W',2)
    line(c,[(35,50),(42,56),(48,54)],'t',2);line(c,[(56,54),(62,59),(68,57)],'t',2)
    c.rect(17,58,7,3,'N');c.rect(41,64,12,4,'N')
    d=round(2*sin(t*2*pi));line(c,[(58,28+d),(58,38+d),(65,38+d)],'O',2);poly(c,[(53,34+d),(58,43+d),(63,34+d)],'O')
    c.outline();return c


def frame_working(f,n):
    c=Canvas();t=f/n
    # A functioning electric fan spins and produces a stream of moving air.
    c.rect(18,66,33,7,'D');c.rect(31,42,7,24,'B')
    for i in range(4):
        a=i*pi/2+t*2*pi;x=34+round(19*cos(a));y=29+round(19*sin(a))
        poly(c,[(34,29),(x-6,y-4),(x+2,y-7),(x+7,y),(x+3,y+6)],'C')
    line(c,[(34+round(26*cos(i*pi/12)),29+round(26*sin(i*pi/12))) for i in range(25)],'D',2)
    c.rect(30,25,9,9,'B')
    for i in range(3):
        y=19+i*12;x=58+round(7*t);line(c,[(x,y),(x+9,y)],'G',2)
    c.outline();return c


def frame_original(f,n):
    c=Canvas();t=f/n
    # A hand paints the first artwork on an easel; two copies remain beside it.
    c.rect(7,8,37,49,'W');c.rect(7,8,37,4,'T');c.rect(7,53,37,4,'T')
    line(c,[(14,57),(8,73)],'H',4);line(c,[(37,57),(43,73)],'H',4)
    c.rect(13,15,25,30,'C');poly(c,[(13,39),(24,24),(38,39)],'G');c.rect(29,19,6,6,'Y')
    for x,y in ((48,30),(53,44)):
        c.rect(x,y,21,26,'W');c.rect(x+3,y+4,15,18,'C');poly(c,[(x+3,y+19),(x+10,y+9),(x+18,y+19)],'G')
    d=round(3*sin(t*2*pi));line(c,[(20,40+d),(39,62+d)],'T',4);c.rect(18,36+d,5,7,'G')
    c.outline();return c


def frame_related(f,n):
    c=Canvas();t=f/n
    # A flower and bee are connected by the visible act of pollination.
    line(c,[(25,70),(25,32)],'G',5);poly(c,[(25,54),(10,46),(11,59),(25,63)],'g')
    for dx,dy in ((-9,0),(9,0),(0,-9),(0,9)):c.rect(20+dx,25+dy,11,11,'M')
    c.rect(20,25,11,11,'Y')
    x=60-round(22*min(1,t*1.6));y=26+round(3*sin(t*4*pi));c.rect(x-8,y-4,17,10,'Y');c.rect(x-4,y-4,3,10,'K');c.rect(x+2,y-4,3,10,'K')
    c.rect(x-7,y-10,7,6,'W');c.rect(x+1,y-10,7,6,'C');c.rect(x+6,y-2,3,3,'K')
    if t>.5:c.rect(34,35,4,4,'Y');c.rect(39,39,3,3,'O')
    c.outline();return c


def frame_technical(f,n):
    c=Canvas();t=f/n
    # An engineering drawing of a component shows dimensions and construction details.
    c.rect(5,5,70,70,'B');c.rect(9,9,62,62,'b')
    for x in range(13,70,10):line(c,[(x,10),(x,70)],'B',1)
    for y in range(13,70,10):line(c,[(10,y),(70,y)],'B',1)
    poly(c,[(20,29),(36,20),(57,31),(57,51),(41,60),(20,49)],'N');line(c,[(20,29),(41,40),(57,31)],'W',2);line(c,[(41,40),(41,60)],'W',2)
    c.rect(27,36,7,8,'D');c.rect(46,43,6,8,'D')
    d=round(2*sin(t*2*pi));line(c,[(17,19-d),(58,19-d)],'Y',2);line(c,[(17,16-d),(17,23-d)],'Y',2);line(c,[(58,16-d),(58,23-d)],'Y',2)
    c.outline();return c

EVERYDAY_CONTEXT={
 'outdoor':(frame_outdoor,'An open-air picnic table stands beneath a tree.'),
 'outdoors':(frame_outdoors,'A person leaves a house and walks into an open garden.'),
 'used':(frame_used,'A previously worn shoe displays creases, scuffs and a worn sole.'),
 'working':(frame_working,'A functioning electric fan spins and produces moving air.'),
 'original':(frame_original,'An artwork is painted on an easel beside two smaller reproductions.'),
 'related':(frame_related,'A flower and a bee are connected through pollination.'),
 'technical':(frame_technical,'An engineering blueprint shows a component and its dimensions.'),
}
