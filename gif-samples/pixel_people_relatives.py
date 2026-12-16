"""Individually authored extended family relationships. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_grandfather(f,n):
    c=Canvas();t=f/n
    # An elderly grandfather teaches his grandchild to plant a seedling.
    poly(c,[(12,8),(32,8),(40,16),(40,33),(32,42),(12,42),(4,33),(4,16)],'S');c.rect(8,8,28,8,'N')
    c.rect(10,23,11,8,'D');c.rect(12,25,7,4,'L');c.rect(25,23,11,8,'D');c.rect(27,25,7,4,'L');c.rect(21,26,4,2,'D')
    poly(c,[(13,34),(22,37),(31,34),(30,40),(22,44),(14,40)],'N');c.rect(6,42,33,30,'G')
    c.rect(54,27,17,18,'E');c.rect(54,27,17,5,'h');c.rect(51,45,23,27,'B');c.rect(57,36,3,3,'K');c.rect(65,36,3,3,'K')
    poly(c,[(30,59),(53,59),(49,73),(34,73)],'O');c.rect(29,56,25,6,'H')
    d=round(4*sin(t*2*pi));line(c,[(41,57),(41,43+d)],'G',3);poly(c,[(41,49+d),(32,42+d),(33,49+d)],'G');poly(c,[(41,46+d),(51,39+d),(50,46+d)],'g')
    line(c,[(32,47),(37,54),(42,54)],'S',5);line(c,[(56,51),(51,57)],'E',5)
    c.outline();return c


def frame_grandmother(f,n):
    c=Canvas();t=f/n
    # A grandmother with silver hair shares a homemade biscuit with her grandchild.
    c.rect(10,7,29,36,'N');c.rect(14,3,15,8,'n')
    poly(c,[(13,16),(33,16),(39,25),(35,37),(26,43),(16,43),(8,34),(8,24)],'S')
    c.rect(12,24,11,8,'D');c.rect(14,26,7,4,'L');c.rect(26,24,10,8,'D');c.rect(28,26,6,4,'L');c.rect(23,27,4,2,'D')
    line(c,[(16,36),(23,39),(31,36)],'K',2);c.rect(7,43,33,29,'P')
    c.rect(54,30,17,18,'S');c.rect(54,30,17,5,'A');c.rect(51,48,23,24,'G');c.rect(57,38,3,3,'K');c.rect(65,38,3,3,'K')
    d=round(12*min(1,t*1.7));x=35+d;line(c,[(30,49),(39,57),(x,53)],'S',5)
    poly(c,[(x-5,49),(x+5,49),(x+8,55),(x+4,62),(x-4,62),(x-8,55)],'T');c.rect(x-3,53,3,3,'H');c.rect(x+2,57,3,3,'H')
    line(c,[(60,51),(53,57)],'S',5);c.outline();return c


def frame_aunt(f,n):
    c=Canvas();t=f/n
    # A simple family tree highlights the mother's sister, connected to the child.
    for x,col,hair in ((19,'B','H'),(59,'P','A')):
        c.rect(x-12,7,24,24,hair);c.rect(x-8,11,16,16,'S');c.rect(x-5,18,3,3,'K');c.rect(x+3,18,3,3,'K');c.rect(x-13,31,26,15,col)
    line(c,[(19,48),(19,53),(59,53),(59,48)],'D',2);line(c,[(19,53),(19,60)],'D',2)
    c.rect(12,60,14,9,'E');c.rect(12,60,14,3,'h');c.rect(10,69,18,7,'G')
    d=round(2*sin(t*2*pi));line(c,[(44-d,4),(74+d,4),(74+d,48),(44-d,48),(44-d,4)],'O',2)
    c.outline();return c


def frame_uncle(f,n):
    c=Canvas();t=f/n
    # A family tree highlights the father's brother, connected to the child.
    for x,col,hair in ((19,'G','h'),(59,'B','H')):
        poly(c,[(x-9,7),(x+9,7),(x+13,14),(x+13,27),(x+7,34),(x-7,34),(x-13,27),(x-13,14)],'E')
        c.rect(x-10,7,20,6,hair);c.rect(x-6,19,4,4,'K');c.rect(x+3,19,4,4,'K');c.rect(x-13,34,26,14,col)
    line(c,[(19,49),(19,54),(59,54),(59,49)],'D',2);line(c,[(59,54),(59,60)],'D',2)
    c.rect(52,60,14,9,'S');c.rect(52,60,14,3,'A');c.rect(50,69,18,7,'Y')
    d=round(2*sin(t*2*pi));line(c,[(4-d,4),(34+d,4),(34+d,49),(4-d,49),(4-d,4)],'O',2)
    c.outline();return c


def frame_cousin(f,n):
    c=Canvas();t=f/n
    # Two sibling parents each have a child; the children are linked as cousins.
    for x,col,hair in ((20,'B','H'),(60,'P','A')):
        c.rect(x-9,7,19,18,'S');c.rect(x-9,7,19,5,hair);c.rect(x-5,16,3,3,'K');c.rect(x+3,16,3,3,'K');c.rect(x-11,25,23,12,col)
        line(c,[(x,37),(x,50)],'D',2)
    line(c,[(20,5),(60,5)],'D',2)
    for x,col in ((20,'Y'),(60,'G')):
        c.rect(x-8,50,16,13,'E');c.rect(x-8,50,16,4,'h');c.rect(x-4,56,3,3,'K');c.rect(x+3,56,3,3,'K');c.rect(x-10,63,20,12,col)
    d=round(3*sin(t*2*pi));line(c,[(31,65),(49,65)],'O',3);poly(c,[(30,60+d),(23,65),(30,70+d)],'O');poly(c,[(50,60+d),(57,65),(50,70+d)],'O')
    c.outline();return c


def frame_son(f,n):
    c=Canvas();t=f/n
    # A parent and son stand together, with the son explicitly indicated.
    poly(c,[(12,8),(34,8),(42,17),(42,35),(34,44),(12,44),(4,35),(4,17)],'E');c.rect(8,8,30,7,'H');c.rect(14,25,4,4,'K');c.rect(29,25,4,4,'K');c.rect(7,44,33,29,'C')
    poly(c,[(51,31),(67,31),(73,38),(73,51),(66,57),(52,57),(46,51),(46,38)],'S');c.rect(49,31,21,6,'h');c.rect(53,42,4,4,'K');c.rect(64,42,4,4,'K');line(c,[(54,50),(60,53),(66,50)],'K',2);c.rect(48,57,24,16,'G')
    line(c,[(34,49),(42,58),(51,56)],'E',5);d=round(2*sin(t*2*pi));poly(c,[(54,13+d),(66,13+d),(66,19+d),(72,19+d),(60,30+d),(48,19+d),(54,19+d)],'O')
    c.outline();return c


def frame_daughter(f,n):
    c=Canvas();t=f/n
    # A parent helps a daughter tie her hair, with the daughter indicated.
    poly(c,[(13,8),(34,8),(43,16),(43,37),(34,45),(13,45),(5,37),(5,16)],'H');c.rect(12,17,24,23,'S');c.rect(16,26,4,4,'K');c.rect(29,26,4,4,'K');c.rect(7,45,35,28,'P')
    c.rect(49,31,22,29,'h');c.rect(53,35,16,18,'E');c.rect(56,42,3,3,'K');c.rect(64,42,3,3,'K');line(c,[(56,49),(61,51),(66,49)],'K',1);c.rect(47,60,27,13,'Y')
    d=round(2*sin(t*2*pi));line(c,[(35,49),(44,40),(52,36+d)],'S',5);poly(c,[(49,30+d),(55,32+d),(49,37+d)],'M')
    poly(c,[(56,13+d),(66,13+d),(66,19+d),(72,19+d),(61,30+d),(50,19+d),(56,19+d)],'O')
    c.outline();return c


def frame_generation(f,n):
    c=Canvas();t=f/n
    # Three generations of a family form a descending age sequence.
    for i,(x,y,skin,hair,col) in enumerate(((15,14,'S','N','P'),(40,25,'E','H','B'),(65,40,'S','A','G'))):
        c.rect(x-9,y,18,18,skin);c.rect(x-9,y,18,5,hair);c.rect(x-5,y+9,3,3,'K');c.rect(x+3,y+9,3,3,'K');c.rect(x-10,y+18,20,16,col)
        if i==0:line(c,[(x-7,y+8),(x+7,y+8)],'D',2)
    p=min(1,t*1.5);line(c,[(15,65),(15+round(50*p),65)],'O',3);x=15+round(50*p);poly(c,[(x-5,60),(x+4,65),(x-5,70)],'O')
    c.outline();return c

EXTENDED_FAMILY={
 'grandfather':(frame_grandfather,'A grandfather teaches a grandchild to plant a seedling.'),
 'grandmother':(frame_grandmother,'A grandmother offers a homemade biscuit to her grandchild.'),
 'aunt':(frame_aunt,'A family tree highlights the sister of a parent.'),
 'uncle':(frame_uncle,'A family tree highlights the brother of a parent.'),
 'cousin':(frame_cousin,'Two sibling parents each have a child; the children are connected as cousins.'),
 'son':(frame_son,'A parent stands beside a son, who is explicitly indicated.'),
 'daughter':(frame_daughter,'A parent helps a daughter arrange her hair, with the daughter explicitly indicated.'),
 'generation':(frame_generation,'Three age groups within one family illustrate successive generations.'),
}
