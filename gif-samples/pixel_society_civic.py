"""Individually authored civic institutions and democratic participation scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_government(f,n):
    c=Canvas();t=f/n
    # A governmental institution contains several officials working around a common table.
    poly(c,[(6,21),(40,5),(74,21)],'N');c.rect(9,21,62,7,'T');c.rect(12,28,5,39,'N');c.rect(63,28,5,39,'N');c.rect(6,67,68,6,'D');c.rect(20,50,40,13,'T')
    for x,col,skin in ((25,'B','E'),(40,'D','S'),(55,'P','E')):
        c.rect(x-4,32,9,10,skin);c.rect(x-4,32,9,3,'H');c.rect(x-6,42,13,10,col)
    d=round(3*sin(t*2*pi));line(c,[(45,44),(51,39+d)],'S',3);c.rect(32,53,16,6,'W');c.outline();return c


def frame_president(f,n):
    c=Canvas();t=f/n
    # A head of state delivers an address beside a symbolic national flag.
    c.rect(6,6,68,68,'L');c.rect(9,9,3,43,'N');c.rect(12,10,20,15,'B');c.rect(12,15,20,5,'Y');c.rect(35,12,23,23,'E');c.rect(35,12,23,6,'h');c.rect(40,23,3,3,'D');c.rect(51,23,3,3,'D');c.rect(43,29,7,2+round(2*(.5+.5*sin(t*6*pi))),'H');c.rect(31,35,31,24,'D');poly(c,[(40,35),(53,35),(47,53)],'W');c.rect(45,37,4,13,'R');c.rect(21,51,51,12,'H');c.rect(27,63,39,11,'T');c.rect(42,53,10,8,'Y');line(c,[(61,51),(61,39),(57,33)],'D',2);c.rect(54,30,7,5,'N');c.outline();return c


def frame_politician(f,n):
    c=Canvas();t=f/n
    # A political representative listens to constituents during a public discussion.
    c.rect(6,7,68,66,'L');c.rect(30,10,20,21,'S');c.rect(30,10,20,6,'A');c.rect(26,31,28,26,'D');poly(c,[(35,31),(45,31),(40,46)],'W');c.rect(6,57,68,7,'T');c.rect(30,50,20,7,'W')
    for i,(x,col) in enumerate(((15,'G'),(65,'B'))):
        c.rect(x-6,43,13,13,'E');c.rect(x-6,43,13,4,'H');c.rect(x-9,64,19,10,col)
        d=round(4*sin(t*2*pi+i));line(c,[(x,57),(x+(-1 if i else 1)*8,46+d)],'E',4)
    c.outline();return c


def frame_politics(f,n):
    c=Canvas();t=f/n
    # Two groups of representatives debate a proposed public decision in an assembly.
    c.rect(5,6,70,68,'L');c.rect(31,9,18,14,'T');c.rect(36,5,8,7,'N');c.rect(36,14,8,7,'W')
    for i in range(3):
        y=30+i*14
        for x,col in ((15,'B'),(65,'G')):
            c.rect(x-5,y,11,9,'S' if i%2 else 'E');c.rect(x-5,y,11,3,'H');c.rect(x-9,y+9,19,5,col)
    k=int(t*4)%2;x=7 if k==0 else 49;c.rect(x,12,24,12,'W');c.rect(x+4,16,16,2,'N');poly(c,[(x+8,24),(x+15,24),(x+11,29)],'W');c.outline();return c


def frame_political(f,n):
    c=Canvas();t=f/n
    # A public-policy debate is represented by contrasting proposals and civic institutions.
    c.rect(6,7,68,66,'W');poly(c,[(24,18),(40,7),(56,18)],'T');c.rect(26,18,28,5,'N');c.rect(29,23,4,17,'N');c.rect(38,23,4,17,'N');c.rect(47,23,4,17,'N');c.rect(24,40,32,4,'D');c.rect(8,51,27,19,'B');c.rect(45,51,27,19,'G');c.rect(12,55,19,3,'W');c.rect(12,61,14,2,'W');c.rect(49,55,19,3,'W');c.rect(49,61,14,2,'W');d=round(3*sin(t*2*pi));line(c,[(22,50),(22,46),(35+d,44)],'O',2);line(c,[(58,50),(58,46),(45-d,44)],'O',2);c.outline();return c


def frame_vote(f,n):
    c=Canvas();t=f/n
    # A hand places a marked ballot into a ballot box.
    c.rect(10,44,60,29,'B');c.rect(10,44,60,7,'b');c.rect(25,46,30,3,'K');u=min(1,t*1.35);y=10+round(29*u);c.rect(28,y,24,25,'W');c.rect(32,y+4,6,6,'N');line(c,[(32,y+6),(35,y+9),(40,y+2)],'G',2);c.rect(41,y+5,7,2,'D');c.rect(32,y+14,6,6,'N');c.rect(41,y+15,7,2,'D');poly(c,[(28,y),(22,y-4),(22,max(4,y-8)),(43,max(4,y-8)),(48,y),(42,y+3)],'S');c.rect(10,51,60,22,'B');c.rect(28,57,24,10,'W');line(c,[(32,61),(37,65),(46,57)],'G',2);c.outline();return c


def frame_election(f,n):
    c=Canvas();t=f/n
    # Citizens cast ballots and the counted results accumulate for competing candidates.
    c.rect(6,7,68,66,'L');c.rect(8,8,64,29,'W');line(c,[(12,13),(12,33),(68,33)],'D',1);u=min(1,t*1.35)
    for x,h,col in ((20,18,'B'),(36,12,'G'),(52,8,'P')):d=round(h*u);c.rect(x,33-d,10,d,col)
    c.rect(49,50,23,22,'B');c.rect(53,50,15,3,'K');c.rect(29,40,14,12,'W');line(c,[(31,44),(34,48),(40,41)],'G',2);x=29+round(16*u);y=40+round(8*u);c.rect(x,y,14,12,'W');c.rect(x+3,y+3,8,2,'N');c.rect(9,41,12,13,'E');c.rect(9,41,12,4,'h');c.rect(6,54,18,18,'P');line(c,[(23,56),(30,49),(x,y+5)],'E',3);c.outline();return c


def frame_campaign(f,n):
    c=Canvas();t=f/n
    # A coordinated civic campaign distributes posters and addresses a gathering.
    c.rect(6,7,68,66,'L');c.rect(9,10,25,32,'W');c.rect(9,10,25,7,'B');c.rect(17,21,9,9,'S');c.rect(15,30,13,7,'P');c.rect(13,39,17,2,'N');c.rect(47,10,25,32,'W');c.rect(47,10,25,7,'B');c.rect(55,21,9,9,'S');c.rect(53,30,13,7,'P');c.rect(51,39,17,2,'N');c.rect(29,45,17,15,'E');c.rect(29,45,17,4,'h');c.rect(26,60,23,13,'G');d=round(4*sin(t*2*pi));line(c,[(46,61),(55,53),(58,43+d)],'E',4);poly(c,[(55,40+d),(68,35+d),(68,49+d),(55,45+d)],'N');c.outline();return c

SOCIETY_CIVIC={
 'government':(frame_government,'Government officials work together inside a civic institution.'),
 'president':(frame_president,'A head of state delivers a public address beside a symbolic flag.'),
 'politician':(frame_politician,'A political representative listens to constituents during a public discussion.'),
 'politics':(frame_politics,'Representatives debate a public decision in an assembly.'),
 'political':(frame_political,'Contrasting public proposals are linked to a civic institution.'),
 'vote':(frame_vote,'A person places a marked ballot into a ballot box.'),
 'election':(frame_election,'Votes are cast and counted for competing candidates.'),
 'campaign':(frame_campaign,'A civic campaign distributes posters and addresses the public.'),
}
