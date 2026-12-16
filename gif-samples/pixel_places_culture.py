"""Individually drawn cultural, religious and leisure destinations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cinema(f,n):
    c=Canvas();t=f/n
    # A cinema auditorium has a large illuminated screen and rows of occupied seats.
    c.rect(5,5,70,69,'D');c.rect(9,8,62,34,'K');c.rect(13,12,54,26,'W');c.rect(15,14,50,22,'C');c.rect(15,28,50,8,'G');x=22+round(21*t);c.rect(x,24,13,7,'R');c.rect(x+3,20,7,5,'R');c.rect(x+2,29,3,4,'D');c.rect(x+9,29,3,4,'D')
    for row in range(2):
        y=48+row*14
        for i in range(4):
            x=9+i*16;c.rect(x+4,y-5,8,8,('S','E','S','E')[i]);c.rect(x+4,y-5,8,3,('H','h','A','h')[i]);c.rect(x,y+3,15,10,'r');c.rect(x+2,y+4,11,6,'R')
    c.outline();return c


def frame_theatre(f,n):
    c=Canvas();t=f/n
    # A live performer stands beneath a spotlight on a curtained stage.
    c.rect(5,5,70,69,'D');poly(c,[(9,9),(31,9),(25,29),(18,43),(9,53)],'R');poly(c,[(49,9),(71,9),(71,53),(62,43),(55,29)],'R');c.rect(7,7,66,8,'r');line(c,[(13,13),(13,42)],'M',2);line(c,[(67,13),(67,42)],'M',2)
    poly(c,[(37,15),(43,15),(58,61),(22,61)],'T');c.rect(5,61,70,9,'H');c.rect(5,61,70,3,'L')
    c.rect(33,24,14,14,'S');c.rect(33,24,14,4,'A');c.rect(35,31,3,3,'K');c.rect(43,31,3,3,'K');c.rect(32,38,16,15,'P');c.rect(34,53,5,8,'D');c.rect(42,53,5,8,'D')
    d=round(8*sin(t*2*pi));line(c,[(32,40),(23,34+d)],'S',4);line(c,[(48,40),(57,34-d)],'S',4);c.outline();return c


def frame_museum(f,n):
    c=Canvas();t=f/n
    # A visitor looks at paintings and a sculpture in a museum exhibition room.
    c.rect(5,5,70,69,'L');c.rect(5,61,70,13,'T');c.rect(9,10,26,28,'H');c.rect(12,13,20,22,'C');poly(c,[(12,35),(22,19),(32,35)],'G');c.rect(25,15,5,5,'Y');c.rect(46,8,24,24,'T');c.rect(49,11,18,18,'W');poly(c,[(51,25),(57,14),(65,25)],'P')
    c.rect(10,51,24,10,'N');c.rect(13,48,18,4,'W');poly(c,[(17,47),(17,39),(23,35),(29,39),(29,47)],'N');c.rect(20,29,7,8,'W')
    x=56+round(2*sin(t*2*pi));c.rect(x-7,35,15,15,'E');c.rect(x-7,35,15,5,'h');c.rect(x-4,43,3,3,'K');c.rect(x-9,50,19,15,'B');c.rect(x-6,65,5,9,'D');c.rect(x+3,65,5,9,'D');c.outline();return c


def frame_church(f,n):
    c=Canvas();t=f/n
    # A church has a bell tower, cross, arched doorway and stained-glass window.
    c.rect(5,69,70,6,'G');c.rect(9,35,62,34,'T');poly(c,[(5,35),(40,16),(75,35)],'R');c.rect(29,15,22,54,'L');poly(c,[(25,15),(40,5),(55,15)],'H');c.rect(38,1,4,10,'D');c.rect(34,4,12,3,'D')
    c.rect(35,19,10,14,'D');d=round(2*sin(t*2*pi));poly(c,[(38+d,22),(42+d,22),(44+d,29),(36+d,29)],'Y');c.rect(39+d,29,2,3,'T')
    poly(c,[(34,69),(34,53),(40,46),(46,53),(46,69)],'H')
    for x in (14,57):poly(c,[(x,59),(x,46),(x+5,40),(x+10,46),(x+10,59)],'B');c.rect(x+3,48,4,5,'Y');c.rect(x+4,43,2,16,'W')
    c.outline();return c


def frame_mosque(f,n):
    c=Canvas();t=f/n
    # A mosque has a central dome, arched entrance and two slender minarets.
    c.rect(5,69,70,6,'G');c.rect(18,34,44,35,'L');poly(c,[(16,34),(20,23),(29,15),(40,10),(51,15),(60,23),(64,34)],'G');c.rect(39,5,3,8,'T');poly(c,[(43,2),(39,2),(36,5),(36,8),(39,11),(44,10),(40,8),(39,5)],'Y')
    for x in (7,65):c.rect(x,19,8,50,'T');c.rect(x-2,24,12,4,'W');poly(c,[(x-2,19),(x+4,8),(x+10,19)],'G');c.rect(x+3,35,2,9,'D')
    poly(c,[(32,69),(32,51),(40,41),(48,51),(48,69)],'H')
    for x in (22,52):poly(c,[(x,57),(x,45),(x+4,40),(x+8,45),(x+8,57)],'B')
    d=round(2*sin(t*2*pi));c.rect(30+d,22,4,3,'C');c.outline();return c


def frame_gym(f,n):
    c=Canvas();t=f/n
    # An indoor exercise room contains a treadmill and a weight rack.
    c.rect(5,5,70,69,'L');c.rect(5,58,70,16,'N');c.rect(8,10,27,23,'C');c.rect(20,10,3,23,'W')
    c.rect(46,29,26,4,'D');c.rect(48,33,3,34,'D');c.rect(67,33,3,34,'D');c.rect(46,47,26,4,'D')
    for x,y in ((49,22),(62,22),(49,40),(62,40)):line(c,[(x,y+3),(x+7,y+3)],'N',3);c.rect(x,y,3,7,'P');c.rect(x+7,y,3,7,'P')
    poly(c,[(7,61),(15,52),(39,52),(44,61),(39,67),(7,67)],'D');c.rect(12,55,26,4,'N');line(c,[(39,52),(39,27),(29,27)],'D',4);c.rect(27,24,13,6,'B')
    d=round(4*sin(t*8*pi));c.rect(17,19,11,11,'S');c.rect(17,19,11,3,'H');c.rect(16,30,13,13,'G');line(c,[(19,43),(15+d,55)],'D',4);line(c,[(25,43),(29-d,55)],'D',4);line(c,[(28,33),(35,30)],'S',3);c.outline();return c


def frame_pool(f,n):
    c=Canvas();t=f/n
    # A swimming pool is bounded by tiled edges, lane lines and a metal ladder.
    c.rect(5,8,70,64,'T');c.rect(10,13,60,54,'C');c.rect(13,16,54,48,'B')
    for y in (28,49):
        for x in range(14,66,8):c.rect(x,y,5,2,'W')
    for i in range(4):x=15+i*13;y=20+round(2*sin(t*2*pi+i));line(c,[(x,y),(x+5,y+2),(x+9,y)],'C',2)
    x=20+round(32*t);c.rect(x,35,7,8,'S');c.rect(x,35,7,3,'H');c.rect(x-8,37,8,4,'P');d=round(4*sin(t*6*pi));line(c,[(x-2,39),(x-8,33+d)],'S',3);line(c,[(x-2,40),(x-8,46-d)],'S',3)
    line(c,[(61,9),(61,21),(56,21)],'N',3);line(c,[(69,9),(69,21),(64,21)],'N',3);line(c,[(61,15),(69,15)],'W',2);c.outline();return c


def frame_park(f,n):
    c=Canvas();t=f/n
    # A public green space combines trees, a walking path and a park bench.
    c.rect(5,5,70,69,'G');poly(c,[(29,74),(53,74),(45,48),(36,31),(49,5),(36,5),(23,32),(29,48)],'T');c.rect(11,27,6,21,'H');poly(c,[(5,27),(5,14),(13,7),(23,13),(27,25),(20,33),(10,33)],'g');c.rect(60,21,6,20,'H');poly(c,[(52,20),(54,8),(64,5),(74,12),(75,24),(66,28),(55,26)],'g')
    c.rect(48,47,23,5,'H');c.rect(48,54,23,5,'T');c.rect(51,59,3,8,'H');c.rect(65,59,3,8,'H')
    x=33+round(3*sin(t*2*pi));y=45;c.rect(x-4,y-10,9,9,'S');c.rect(x-4,y-10,9,3,'H');c.rect(x-5,y-1,11,10,'B');d=round(3*sin(t*6*pi));line(c,[(x-2,y+9),(x-2+d,y+16)],'D',3);line(c,[(x+2,y+9),(x+2-d,y+16)],'D',3);c.outline();return c

PLACES_CULTURE={
 'cinema':(frame_cinema,'A cinema auditorium shows a moving film on a large screen above rows of seats.'),
 'theatre':(frame_theatre,'A live performer gestures on a curtained stage beneath a spotlight.'),
 'museum':(frame_museum,'A museum visitor looks at framed paintings and a sculpture on display.'),
 'church':(frame_church,'A church has a bell tower, cross, arched doorway and stained-glass windows.'),
 'mosque':(frame_mosque,'A mosque has a central dome, minarets and an arched entrance.'),
 'gym':(frame_gym,'An indoor exercise room contains a moving treadmill user and a weight rack.'),
 'pool':(frame_pool,'A swimmer moves through a tiled swimming pool with marked lanes and a ladder.'),
 'park':(frame_park,'A public green space contains trees, a winding walking path and a bench.'),
}
