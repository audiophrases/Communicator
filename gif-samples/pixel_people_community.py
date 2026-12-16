"""Individually authored community roles and everyday social relationships. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_classmate(f,n):
    c=Canvas();t=f/n
    # Two pupils sit at neighboring classroom desks and work on the same exercise.
    c.rect(8,5,64,16,'g');c.rect(12,9,24,2,'W');c.rect(12,14,17,2,'W')
    for x,col,skin,hair in ((21,'B','E','h'),(59,'G','S','A')):
        c.rect(x-8,25,17,17,skin);c.rect(x-8,25,17,5,hair);c.rect(x-4,34,3,3,'K');c.rect(x+3,34,3,3,'K')
        c.rect(x-11,42,23,17,col);c.rect(x-16,54,32,6,'T');c.rect(x-14,60,4,14,'H');c.rect(x+10,60,4,14,'H')
        poly(c,[(x-9,48),(x+6,48),(x+11,54),(x-7,54)],'W')
        d=round(3*sin(t*2*pi+x));line(c,[(x+8,45),(x+4,51),(x-2+d,51)],skin,4)
        line(c,[(x-2+d,51),(x+3+d,44)],'Y',2)
    c.outline();return c


def frame_colleague(f,n):
    c=Canvas();t=f/n
    # Two coworkers discuss a shared document at an office desk.
    for x,col,skin,hair in ((19,'D','S','H'),(61,'B','E','h')):
        poly(c,[(x-8,9),(x+8,9),(x+13,17),(x+13,31),(x+7,38),(x-7,38),(x-13,31),(x-13,17)],skin)
        c.rect(x-10,9,20,6,hair);c.rect(x-5,23,3,3,'K');c.rect(x+3,23,3,3,'K');c.rect(x-12,38,25,25,col)
    c.rect(4,63,72,8,'T');c.rect(9,71,5,5,'H');c.rect(66,71,5,5,'H')
    poly(c,[(26,53),(51,53),(57,64),(22,64)],'W');c.rect(30,56,17,2,'N');c.rect(28,60,13,2,'N')
    d=round(3*sin(t*2*pi));line(c,[(28,43),(34,48),(39+d,57)],'S',5);line(c,[(50,44),(45,51),(48,57)],'E',5)
    c.outline();return c


def frame_flatmate(f,n):
    c=Canvas();t=f/n
    # A shared apartment contains two separate bedrooms and one common living area.
    c.rect(5,5,70,69,'T');c.rect(9,9,62,61,'L');c.rect(38,9,4,29,'D');c.rect(9,36,22,4,'D');c.rect(49,36,22,4,'D')
    for x,col in ((12,'B'),(48,'G')):
        c.rect(x,12,18,21,'T');c.rect(x+2,14,14,6,'W');c.rect(x+2,21,14,10,col)
    c.rect(14,48,17,13,'P');c.rect(14,46,17,5,'p');c.rect(52,48,15,13,'P');c.rect(52,46,15,5,'p');c.rect(33,50,16,10,'H')
    for x,dx,skin,col in ((26,1,'S','B'),(54,-1,'E','G')):
        xx=x+round(5*min(1,t*1.6))*dx;y=43
        c.rect(xx-3,y-3,7,7,skin);c.rect(xx-4,y+4,9,9,col)
    c.outline();return c


def frame_neighbor(f,n):
    c=Canvas();t=f/n
    # People in adjacent homes greet one another across a shared garden boundary.
    for x,col in ((5,'R'),(46,'B')):
        c.rect(x,26,29,39,'T');poly(c,[(x-2,26),(x+14,11),(x+31,26)],col);c.rect(x+5,31,9,10,'C');c.rect(x+17,42,9,23,'D')
    c.rect(5,66,70,7,'G');c.rect(38,43,3,30,'H')
    for x,skin,col in ((28,'S','G'),(51,'E','P')):
        c.rect(x-5,41,11,11,skin);c.rect(x-5,41,11,4,'H');c.rect(x-6,52,13,13,col);line(c,[(x-3,65),(x-3,73)],'D',3);line(c,[(x+3,65),(x+3,73)],'D',3)
    d=round(3*sin(t*2*pi));line(c,[(33,54),(36,43+d)],'S',3);line(c,[(46,54),(43,43-d)],'E',3)
    c.outline();return c


def frame_neighbour(f,n):
    c=Canvas();t=f/n
    # Two occupants of neighboring apartments wave from side-by-side balconies.
    c.rect(5,7,70,67,'T');c.rect(38,7,4,67,'H')
    for x,skin,col,hair in ((10,'E','G','h'),(45,'S','P','A')):
        c.rect(x,12,25,44,'B');c.rect(x+3,15,19,38,'C');c.rect(x+6,23,13,13,skin);c.rect(x+6,23,13,4,hair)
        c.rect(x+9,30,3,3,'K');c.rect(x+15,30,3,3,'K');c.rect(x+4,36,17,17,col)
        c.rect(x-2,51,29,4,'D');c.rect(x-2,64,29,4,'D')
        for xx in range(x,x+26,6):c.rect(xx,54,2,10,'D')
    d=round(3*sin(t*2*pi));line(c,[(28,39),(33,29+d)],'E',4);line(c,[(49,39),(44,29-d)],'S',4)
    c.outline();return c


def frame_stranger(f,n):
    c=Canvas();t=f/n
    # Two unfamiliar pedestrians pass one another; a question mark indicates unknown identity.
    for x,col,skin,hair in ((18,'B','S','H'),(61,'G','E','h')):
        c.rect(x-8,27,17,17,skin);c.rect(x-8,27,17,5,hair);c.rect(x-4,36,3,3,'K');c.rect(x+3,36,3,3,'K');c.rect(x-10,44,21,17,col)
        d=round(3*sin(t*4*pi+x));line(c,[(x-5,61),(x-7+d,73)],'D',5);line(c,[(x+5,61),(x+7-d,73)],'D',5)
    line(c,[(34,10),(34,6),(44,6),(48,10),(48,15),(41,21),(41,25)],'P',3);c.rect(39,29,5,5,'P')
    c.outline();return c


def frame_guest(f,n):
    c=Canvas();t=f/n
    # An invited guest arrives at an open front door carrying a small gift.
    c.rect(43,7,30,66,'T');c.rect(48,12,20,56,'D');poly(c,[(48,12),(61,19),(61,61),(48,68)],'H')
    x=18+round(6*min(1,t*1.7));c.rect(x-8,18,17,17,'E');c.rect(x-8,18,17,5,'h');c.rect(x+3,27,3,3,'K');c.rect(x-10,35,21,25,'B')
    line(c,[(x-5,60),(x-5,73)],'D',6);line(c,[(x+5,60),(x+5,73)],'D',6)
    c.rect(x+10,42,18,15,'R');c.rect(x+16,42,5,15,'Y');c.rect(x+8,39,22,4,'M');line(c,[(x+7,40),(x+11,50)],'E',5)
    c.outline();return c


def frame_host(f,n):
    c=Canvas();t=f/n
    # The host of a home opens the door and extends an inviting arm toward a visitor.
    c.rect(6,7,32,66,'T');c.rect(11,12,22,56,'Y');c.rect(11,12,6,56,'H')
    c.rect(22,18,18,18,'S');c.rect(22,18,18,5,'A');c.rect(26,27,3,3,'K');c.rect(35,27,3,3,'K');line(c,[(26,32),(31,34),(36,32)],'K',1);c.rect(20,36,23,25,'P')
    line(c,[(25,61),(25,73)],'D',6);line(c,[(36,61),(36,73)],'D',6)
    c.rect(59,29,13,13,'E');c.rect(59,29,13,4,'h');c.rect(56,42,19,21,'G');line(c,[(61,63),(61,73)],'D',5);line(c,[(70,63),(70,73)],'D',5)
    d=round(3*sin(t*2*pi));line(c,[(40,40),(49,47),(53,41+d)],'S',5)
    poly(c,[(31,4),(43,4),(43,8),(48,8),(37,17),(26,8),(31,8)],'O');c.outline();return c

COMMUNITY_PEOPLE={
 'classmate':(frame_classmate,'Two classmates work on the same exercise at neighboring classroom desks.'),
 'colleague':(frame_colleague,'Two colleagues discuss a shared document at an office desk.'),
 'flatmate':(frame_flatmate,'Two occupants share one apartment, with separate bedrooms and a common living area.'),
 'neighbor':(frame_neighbor,'People living in adjacent houses greet one another across their garden boundary.'),
 'neighbour':(frame_neighbour,'Residents of adjacent apartments greet one another from neighboring balconies.'),
 'stranger':(frame_stranger,'Two unfamiliar pedestrians pass, with a question mark indicating unknown identity.'),
 'guest':(frame_guest,'An invited guest arrives at an open door carrying a gift.'),
 'host':(frame_host,'The host is highlighted while welcoming a visitor into their home.'),
}
