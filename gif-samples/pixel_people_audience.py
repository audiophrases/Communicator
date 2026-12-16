"""Individual audience, participation and leadership scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_reader(f,n):
    c=Canvas();t=f/n
    # A reader follows successive lines in an open book.
    poly(c,[(25,5),(54,5),(63,15),(63,33),(54,43),(25,43),(16,33),(16,15)],'E');c.rect(20,5,39,7,'h')
    c.rect(23,21,13,9,'D');c.rect(25,23,9,5,'L');c.rect(43,21,13,9,'D');c.rect(45,23,9,5,'L');c.rect(36,24,7,2,'D')
    c.rect(29,25,3,3,'K');c.rect(49,25,3,3,'K');line(c,[(32,36),(40,38),(48,36)],'K',2)
    c.rect(13,43,54,30,'G');poly(c,[(7,43),(39,50),(73,43),(73,69),(40,76),(7,69)],'W');line(c,[(40,50),(40,76)],'N',2)
    for i in range(4):c.rect(12,50+i*5,22,2,'N');c.rect(46,50+i*5,21,2,'N')
    y=51+int(t*4)*5;c.rect(12,y,21,2,'Y');c.rect(7,56,7,10,'E');c.rect(67,56,7,10,'E')
    c.outline();return c


def frame_listener(f,n):
    c=Canvas();t=f/n
    # An attentive listener turns toward a speaker, emphasizing the listening ear.
    c.rect(5,22,17,21,'S');c.rect(5,22,17,5,'H');c.rect(17,32,3,3,'K');c.rect(17,38,5,3,'K');c.rect(4,43,20,29,'B')
    poly(c,[(44,9),(64,9),(74,19),(74,38),(63,48),(44,48),(37,40),(32,30),(38,24),(38,18)],'E')
    poly(c,[(38,18),(43,9),(64,9),(74,18),(74,28),(60,20),(48,21)],'h');c.rect(41,26,4,4,'K');c.rect(37,39,11,3,'e')
    c.rect(57,25,11,15,'S');line(c,[(61,28),(65,30),(61,35)],'e',2);c.rect(42,48,32,24,'G')
    for i in range(3):
        x=24+i*4+round(2*sin(t*2*pi-i));line(c,[(x,30-i),(x+2,35),(x,40+i)],'O',2)
    c.outline();return c


def frame_speaker(f,n):
    c=Canvas();t=f/n
    # A public speaker addresses an audience from behind a lectern.
    poly(c,[(27,8),(49,8),(57,16),(57,31),(49,39),(27,39),(19,31),(19,16)],'S');c.rect(23,8,30,7,'A');c.rect(30,22,4,4,'K');c.rect(44,22,4,4,'K')
    d=round(2*sin(t*4*pi));c.rect(32,31-d,13,5+2*d,'K');c.rect(23,39,32,23,'D');poly(c,[(32,39),(39,48),(46,39)],'W')
    c.rect(17,52,45,7,'T');poly(c,[(21,59),(58,59),(52,74),(27,74)],'H')
    line(c,[(48,53),(54,39),(51,33)],'D',2);c.rect(47,30,8,5,'N')
    line(c,[(23,42),(14,35),(12,26+d)],'S',5)
    for x in (8,70):c.rect(x-4,66,9,8,'E');c.rect(x-4,66,9,3,'h')
    c.outline();return c


def frame_viewer(f,n):
    c=Canvas();t=f/n
    # A seated viewer watches changing pictures on a television screen.
    c.rect(8,6,64,43,'D');c.rect(12,10,56,34,'C');c.rect(35,49,10,7,'N');c.rect(25,56,30,4,'D')
    c.rect(12,34,56,10,'G');x=18+round(35*t);poly(c,[(x-5,25),(x+5,25),(x+9,31),(x+5,37),(x-5,37),(x-9,31)],'Y')
    poly(c,[(29,49),(50,49),(56,57),(56,68),(24,68),(24,57)],'H');c.rect(20,66,40,9,'P');c.rect(8,60,13,15,'p');c.rect(60,60,13,15,'p')
    c.outline();return c


def frame_fan(f,n):
    c=Canvas();t=f/n
    # A music fan proudly holds a concert poster and cheers.
    poly(c,[(13,8),(33,8),(41,16),(41,31),(33,39),(13,39),(5,31),(5,16)],'S');c.rect(9,8,28,6,'H');c.rect(15,22,4,4,'K');c.rect(28,22,4,4,'K');line(c,[(15,31),(23,36),(31,31)],'K',2)
    c.rect(7,39,33,34,'P');d=round(3*sin(t*2*pi));line(c,[(9,44),(4,30),(5,17+d)],'S',5)
    c.rect(45,13,29,53,'B');c.rect(48,16,23,47,'L');c.rect(54,21,12,12,'H');c.rect(57,24,6,8,'S');c.rect(51,33,19,14,'G')
    c.rect(58,48,3,10,'P');c.rect(53,55,8,5,'P');line(c,[(36,47),(45,56)],'S',5)
    c.outline();return c


def frame_supporter(f,n):
    c=Canvas();t=f/n
    # A sports supporter raises a team scarf from the stands.
    poly(c,[(27,18),(52,18),(59,27),(59,41),(50,49),(29,49),(21,41),(21,27)],'E');c.rect(25,18,30,6,'h');c.rect(30,32,4,4,'K');c.rect(46,32,4,4,'K');line(c,[(32,41),(40,45),(48,41)],'K',2)
    c.rect(23,49,35,23,'G');d=round(3*sin(t*2*pi));line(c,[(25,54),(13,40),(12,15+d)],'E',6);line(c,[(55,54),(67,40),(68,15+d)],'E',6)
    c.rect(7,6+d,66,13,'G')
    for x in range(10,73,14):c.rect(x,6+d,7,13,'Y')
    for x in (4,74):c.rect(x,9+d,3,15,'G')
    c.outline();return c


def frame_leader(f,n):
    c=Canvas();t=f/n
    # A group follows the person carrying a flag along a trail.
    line(c,[(7,67),(74,67)],'T',8)
    for i,(x,col,skin) in enumerate(((15,'B','S'),(39,'P','E'),(64,'G','S'))):
        y=25 if i<2 else 17;c.rect(x-6,y,13,13,skin);c.rect(x-6,y,13,4,'H');c.rect(x+2,y+7,3,3,'K');c.rect(x-8,y+13,17,21,col)
        d=round(3*sin(t*4*pi+i));line(c,[(x-4,y+34),(x-6+d,70)],'D',5);line(c,[(x+4,y+34),(x+6-d,70)],'D',5)
    line(c,[(69,7),(69,49)],'H',2);d=round(2*sin(t*2*pi));poly(c,[(69,7),(54,5+d),(54,20+d),(69,18)],'R');line(c,[(67,35),(69,42)],'S',4)
    c.outline();return c


def frame_user(f,n):
    c=Canvas();t=f/n
    # A person actively interacts with a tablet interface by tapping an onscreen control.
    c.rect(5,7,70,62,'D');c.rect(10,12,60,49,'W');c.rect(35,63,10,3,'N')
    for i,col in enumerate(('B','G','P','O','C','M')):
        x=16+(i%3)*17;y=18+(i//3)*18;c.rect(x,y,13,13,col);c.rect(x+4,y+4,5,5,'W')
    d=round(5*(1-min(1,t*1.7)));poly(c,[(49,74),(45,59),(35,46+d),(36,41+d),(41,40+d),(50,51),(56,47),(64,50),(68,62),(64,74)],'S')
    if t>.5:line(c,[(31,34),(25,30)],'O',2);line(c,[(39,30),(39,25)],'O',2)
    c.outline();return c

AUDIENCE_PEOPLE={
 'reader':(frame_reader,'A reader follows successive lines in an open book.'),
 'listener':(frame_listener,'An attentive person listens to a nearby speaker.'),
 'speaker':(frame_speaker,'A public speaker addresses an audience from behind a lectern.'),
 'viewer':(frame_viewer,'A seated viewer watches changing pictures on a television.'),
 'fan':(frame_fan,'An enthusiastic music fan holds a concert poster and cheers.'),
 'supporter':(frame_supporter,'A sports supporter raises a team scarf.'),
 'leader':(frame_leader,'A person carrying a flag leads a group along a trail.'),
 'user':(frame_user,'A tablet user actively taps a control on the interface.'),
}
