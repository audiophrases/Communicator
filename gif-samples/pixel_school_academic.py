"""Individually authored academic stages and teaching concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_primary(f,n):
    c=Canvas();t=f/n
    # A primary-school pupil works with elementary counting blocks.
    c.rect(8,7,24,24,'S');c.rect(8,7,24,7,'H');c.rect(13,20,4,4,'K');c.rect(25,20,4,4,'K');line(c,[(15,27),(20,29),(26,27)],'K',1);c.rect(6,31,28,30,'G')
    c.rect(5,62,70,8,'T');c.rect(10,70,5,6,'H');c.rect(65,70,5,6,'H')
    for i,x in enumerate((40,52,64)):c.rect(x,50,10,12,'B' if i%2 else 'R');c.rect(x+2,52,6,3,'L')
    d=round(4*sin(t*2*pi));line(c,[(29,37),(37,42),(43,47+d)],'S',5);c.rect(39,35+d,10,10,'Y')
    c.rect(42,8,31,17,'W');line(c,[(48,12),(48,21)],'D',2);line(c,[(55,12),(62,12),(62,16),(55,16),(55,21),(62,21)],'D',2)
    c.outline();return c


def frame_secondary(f,n):
    c=Canvas();t=f/n
    # An adolescent pupil works with subject textbooks and algebra at secondary school.
    poly(c,[(13,7),(34,7),(42,15),(42,31),(34,39),(13,39),(5,31),(5,15)],'E');c.rect(9,7,29,7,'h');c.rect(15,23,4,4,'K');c.rect(29,23,4,4,'K');c.rect(7,39,34,25,'B')
    c.rect(5,65,70,7,'T');c.rect(46,8,28,34,'g')
    line(c,[(51,15),(59,23)],'W',2);line(c,[(59,15),(51,23)],'W',2);c.rect(62,17,8,2,'W');c.rect(62,21,8,2,'W');line(c,[(52,29),(52,35),(60,35),(60,28),(60,39)],'W',2)
    c.rect(48,55,23,9,'P');c.rect(51,46,22,9,'G');c.rect(51,48,18,4,'W');c.rect(48,57,20,4,'W')
    poly(c,[(15,50),(28,53),(41,49),(41,64),(28,67),(15,64)],'W');line(c,[(28,53),(28,67)],'N',2)
    d=round(3*sin(t*2*pi));line(c,[(37,43),(40,49),(34+d,57)],'E',5);line(c,[(34+d,57),(40+d,47)],'Y',2)
    c.outline();return c


def frame_graduate(f,n):
    c=Canvas();t=f/n
    # A graduate receives a rolled diploma while wearing a graduation gown.
    poly(c,[(23,14),(48,14),(57,22),(57,37),(48,45),(23,45),(14,37),(14,22)],'S');c.rect(18,14,35,6,'H');c.rect(25,28,5,4,'K');c.rect(43,28,5,4,'K');line(c,[(28,37),(36,40),(44,37)],'K',2)
    poly(c,[(10,12),(36,3),(62,12),(36,22)],'D');c.rect(20,14,32,8,'D');d=round(3*sin(t*2*pi));line(c,[(61,12),(61+d,28)],'Y',2);c.rect(58+d,27,6,7,'Y')
    poly(c,[(23,45),(48,45),(62,56),(65,74),(7,74),(10,56)],'D');poly(c,[(23,45),(36,58),(48,45),(44,63),(28,63)],'P')
    x=49;y=50+round(5*(1-min(1,t*1.7)));poly(c,[(x,y),(x+18,y-5),(x+23,y+8),(x+5,y+13)],'W');line(c,[(x+8,y-2),(x+13,y+11)],'R',4);line(c,[(45,58),(52,65),(x+7,y+9)],'S',5)
    c.outline();return c


def frame_degree(f,n):
    c=Canvas();t=f/n
    # An academic degree certificate is distinguished by a formal seal and signature.
    c.rect(5,11,70,58,'T');c.rect(9,15,62,50,'W');line(c,[(13,19),(67,19),(67,61),(13,61),(13,19)],'y',2)
    c.rect(21,24,38,5,'B');c.rect(18,34,44,2,'D');c.rect(23,39,34,2,'N');c.rect(18,44,36,2,'N')
    line(c,[(19,55),(24,49),(27,56),(33,50),(37,55)],'B',2)
    x,y=57,53;poly(c,[(x+round(9*cos(i*pi/8)),y+round(9*sin(i*pi/8))) for i in range(16)],'Y');c.rect(54,50,7,7,'y');poly(c,[(52,59),(58,59),(55,72),(50,67)],'R');poly(c,[(57,59),(62,59),(65,69),(59,72)],'R')
    d=round(2*sin(t*2*pi));line(c,[(70,5),(70,13+d)],'Y',2);line(c,[(66-d,9),(74+d,9)],'Y',2)
    c.outline();return c


def frame_professor(f,n):
    c=Canvas();t=f/n
    # A university professor lectures beside an advanced scientific diagram.
    c.rect(35,5,40,44,'T');c.rect(38,8,34,38,'g')
    for a in (0,pi/3,2*pi/3):
        pts=[]
        for i in range(25):
            q=i*pi/12;x=13*cos(q);y=5*sin(q);pts.append((55+round(x*cos(a)-y*sin(a)),23+round(x*sin(a)+y*cos(a))))
        line(c,pts,'W',1)
    c.rect(53,21,5,5,'Y');c.rect(43,39,24,2,'W')
    c.rect(8,10,24,25,'S');c.rect(8,10,24,7,'N');c.rect(10,20,9,7,'D');c.rect(22,20,9,7,'D');c.rect(19,22,3,2,'D');c.rect(12,22,5,3,'L');c.rect(24,22,5,3,'L');c.rect(6,35,28,29,'D');poly(c,[(14,35),(20,47),(26,35)],'W')
    d=round(4*sin(t*2*pi));line(c,[(30,40),(39,33),(47,25+d)],'S',5);line(c,[(47,25+d),(56,16+d)],'T',2)
    for x in (20,47,67):c.rect(x-6,64,13,12,'H')
    c.outline();return c


def frame_teach(f,n):
    c=Canvas();t=f/n
    # An adult demonstrates how to assemble a simple shape, then a learner reproduces it.
    c.rect(6,7,24,24,'E');c.rect(6,7,24,6,'h');c.rect(20,19,4,4,'K');c.rect(4,31,28,22,'B')
    c.rect(54,11,18,18,'S');c.rect(54,11,18,5,'H');c.rect(57,20,3,3,'K');c.rect(66,20,3,3,'K');c.rect(51,29,24,24,'G')
    c.rect(5,53,70,8,'T');c.rect(11,61,5,13,'H');c.rect(64,61,5,13,'H')
    c.rect(16,43,15,10,'B');poly(c,[(15,43),(23,32),(32,43)],'R')
    c.rect(50,43,15,10,'B');d=round(12*(1-min(1,t*1.7)));poly(c,[(49,43-d),(57,32-d),(66,43-d)],'R')
    line(c,[(28,34),(34,39),(25,40)],'E',4);line(c,[(56,32),(50,35),(55,39-d)],'S',4)
    c.outline();return c


def frame_teaching(f,n):
    c=Canvas();t=f/n
    # A teacher passes knowledge to a group of learners in an instructional setting.
    c.rect(27,5,26,24,'E');c.rect(27,5,26,7,'h');c.rect(32,18,4,4,'K');c.rect(44,18,4,4,'K');c.rect(24,29,32,21,'P')
    poly(c,[(16,32),(39,37),(64,32),(64,46),(40,51),(16,46)],'W');line(c,[(40,37),(40,51)],'N',2)
    c.rect(21,39,14,2,'B');c.rect(45,39,14,2,'B')
    for i,x in enumerate((14,40,66)):
        y=59;c.rect(x-7,y,15,13,('H','h','A')[i]);c.rect(x-10,y+13,21,5,('B','G','O')[i]);d=round(4*sin(t*2*pi+i));line(c,[(40,49),(x,55+d)],'O',2)
    c.outline();return c


def frame_educate(f,n):
    c=Canvas();t=f/n
    # Guided instruction builds a learner's knowledge progressively across multiple stages.
    for i,(x,y) in enumerate(((7,14),(31,25),(55,36))):
        c.rect(x,y,18,18,'S');c.rect(x,y,18,5,'H');c.rect(x+4,y+9,3,3,'K');c.rect(x+12,y+9,3,3,'K');c.rect(x-2,y+18,22,14,'G')
        for j in range(i+1):
            if t>.06+j*.15:c.rect(x+2+j*5,y-7,4,5,'Y')
    line(c,[(9,70),(70,70)],'O',3);poly(c,[(64,64),(75,70),(64,76)],'O')
    c.rect(6,58,18,6,'B');c.rect(29,58,19,6,'B');c.rect(52,58,19,6,'B')
    c.outline();return c

ACADEMIC_SCHOOL={
 'primary':(frame_primary,'A primary-school pupil learns elementary counting with coloured blocks.'),
 'secondary':(frame_secondary,'An adolescent pupil studies algebra and subject textbooks at secondary school.'),
 'graduate':(frame_graduate,'A graduate wearing a cap and gown receives a diploma.'),
 'degree':(frame_degree,'A formal academic degree certificate bears a seal and signature; qualification sense.'),
 'professor':(frame_professor,'A university professor lectures beside an advanced scientific diagram.'),
 'teach':(frame_teach,'An adult demonstrates an activity that a learner reproduces.'),
 'teaching':(frame_teaching,'A teacher conveys knowledge to a group of learners.'),
 'educate':(frame_educate,'Guided instruction progressively develops a learner’s knowledge.'),
}
