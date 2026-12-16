"""Individually authored instruction and comprehension scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_instructions(f,n):
    c=Canvas();t=f/n
    # Three ordered illustrated instructions show how to assemble a box.
    c.rect(6,5,68,70,'W');c.rect(6,5,68,5,'B')
    for i,y in enumerate((16,35,54)):
        c.rect(11,y,12,13,'B')
        if i==0:line(c,[(15,y+4),(18,y+2),(18,y+10)],'W',2)
        elif i==1:line(c,[(14,y+3),(20,y+3),(20,y+6),(14,y+6),(14,y+10),(20,y+10)],'W',1)
        else:line(c,[(14,y+3),(20,y+3),(20,y+10),(14,y+10)],'W',1);c.rect(17,y+6,3,1,'W')
        c.rect(28,y+2,37,2,'D');c.rect(28,y+7,27,2,'N')
        if i==min(2,int(t*3)):line(c,[(9,y-2),(69,y-2),(69,y+15),(9,y+15),(9,y-2)],'O',2)
    c.outline();return c


def frame_rule(f,n):
    c=Canvas();t=f/n
    # A classroom rule requires raising a hand before speaking.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W');c.rect(16,14,48,5,'B')
    c.rect(29,31,20,20,'S');c.rect(29,31,20,5,'H');c.rect(33,41,4,4,'K');c.rect(44,41,4,4,'K');c.rect(26,51,26,17,'G')
    d=round(4*sin(t*2*pi));line(c,[(50,55),(57,44),(57,26+d)],'S',5);c.rect(54,22+d,7,9,'S')
    line(c,[(17,58),(21,63),(28,54)],'G',3);c.outline();return c


def frame_understanding(f,n):
    c=Canvas();t=f/n
    # Initially disconnected puzzle elements become a coherent whole in a learner's mind.
    poly(c,[(12,33),(37,33),(45,42),(45,58),(37,65),(12,65),(5,58),(5,42)],'E');c.rect(9,33,32,7,'h');c.rect(15,48,4,4,'K');c.rect(31,48,4,4,'K');c.rect(8,65,35,10,'B')
    if t<.45:line(c,[(17,59),(26,56),(34,59)],'K',2)
    else:line(c,[(17,57),(26,61),(34,57)],'K',2)
    c.rect(44,29,5,5,'N');c.rect(49,22,6,6,'N');c.rect(48,5,27,18,'W');c.rect(51,8,9,12,'G')
    d=round(9*(1-min(1,t*1.8)));c.rect(60+d,8,9,12,'B')
    if t>.55:line(c,[(54,43),(60,49),(72,35)],'G',4)
    c.outline();return c


def frame_educational(f,n):
    c=Canvas();t=f/n
    # An educational toy teaches basic shapes through a matching activity.
    c.rect(8,8,64,64,'T');c.rect(12,12,56,56,'L')
    c.rect(18,20,17,17,'D');c.rect(21,23,11,11,'W');poly(c,[(53,18),(65,38),(41,38)],'D');poly(c,[(53,23),(61,35),(45,35)],'W')
    c.rect(18,46,17,17,'R');d=round(17*(1-min(1,t*1.7)));poly(c,[(53,23+d),(61,35+d),(45,35+d)],'G')
    if t>.65:line(c,[(45,53),(51,59),(63,46)],'G',3)
    c.outline();return c


def frame_academic(f,n):
    c=Canvas();t=f/n
    # Academic work is represented by university study, research books and a scholarly paper.
    poly(c,[(6,20),(40,5),(74,20)],'T');c.rect(10,21,60,5,'H');c.rect(15,26,6,22,'T');c.rect(37,26,6,22,'T');c.rect(59,26,6,22,'T');c.rect(8,48,64,5,'H')
    c.rect(7,59,32,13,'B');c.rect(10,62,26,7,'W');c.rect(10,53,32,8,'G');c.rect(13,55,26,4,'W')
    c.rect(47,40,25,34,'N');c.rect(50,43,19,28,'W');c.rect(53,47,13,3,'D')
    for i in range(3):
        if i<=int(t*3):c.rect(53,54+i*5,13-i*2,2,'D')
    c.outline();return c


def frame_lecture(f,n):
    c=Canvas();t=f/n
    # A single lecturer addresses rows of listeners from a podium.
    c.rect(26,5,48,27,'g');c.rect(30,9,39,3,'W');c.rect(30,16,24,2,'W');c.rect(30,22,33,2,'W')
    c.rect(9,8,17,18,'S');c.rect(9,8,17,5,'H');c.rect(19,18,3,3,'K');c.rect(7,26,21,18,'D');c.rect(5,37,26,6,'T');c.rect(10,43,16,15,'H')
    d=round(3*sin(t*2*pi));line(c,[(25,30),(32,26),(40,20+d)],'S',4)
    for i,(x,y) in enumerate(((15,60),(40,44),(65,44),(40,64),(65,64))):c.rect(x-6,y,13,10,('H','h','A')[i%3]);c.rect(x-8,y+10,17,4,'B')
    c.outline();return c


def frame_examine(f,n):
    c=Canvas();t=f/n
    # A magnifying glass closely inspects a leaf and reveals its veins.
    poly(c,[(12,57),(12,30),(26,14),(52,8),(70,10),(68,36),(51,57),(31,66)],'G');line(c,[(7,73),(31,48),(61,18)],'g',4)
    for pts in ([(31,48),(20,28)],[(31,48),(51,50)],[(44,35),(36,20)],[(44,35),(62,36)]):line(c,pts,'g',2)
    x=26+round(17*sin(t*2*pi));y=34+round(9*cos(t*2*pi));r=18
    line(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(33)],'D',4);line(c,[(x+12,y+13),(x+24,y+29)],'T',6)
    c.outline();return c


def frame_review(f,n):
    c=Canvas();t=f/n
    # A reviewer evaluates a book, records an assessment and assigns a star rating.
    c.rect(7,9,28,47,'P');c.rect(10,12,22,41,'p');c.rect(14,17,14,6,'W');c.rect(14,29,14,14,'C');poly(c,[(14,43),(21,33),(28,43)],'G')
    c.rect(40,5,35,69,'N');c.rect(43,8,29,63,'W');c.rect(47,13,21,4,'D')
    for y in (24,30,36,42):c.rect(47,y,20-(y%3)*3,2,'N')
    for i,(x,y) in enumerate(((48,54),(57,54),(66,54),(52,65),(62,65))):
        pts=[]
        for j in range(10):a=-pi/2+j*pi/5;r=4 if j%2==0 else 2;pts.append((x+round(r*cos(a)),y+round(r*sin(a))))
        poly(c,pts,'Y' if i<=int(t*5) and i<4 else 'N')
    c.outline();return c

SCHOOL_INSTRUCTION={
 'instructions':(frame_instructions,'Three ordered steps illustrate a set of instructions.'),
 'rule':(frame_rule,'A posted classroom rule requires raising a hand before speaking.'),
 'understanding':(frame_understanding,'Initially disconnected ideas become coherent and a learner understands.'),
 'educational':(frame_educational,'A shape-matching toy is designed to teach through play.'),
 'academic':(frame_academic,'University study, books and a scholarly paper represent academic work.'),
 'lecture':(frame_lecture,'A lecturer addresses rows of listeners from a podium.'),
 'examine':(frame_examine,'A magnifying glass closely inspects the details of a leaf.'),
 'review':(frame_review,'A reviewer evaluates a book and records an assessment; review as a critique.'),
}
