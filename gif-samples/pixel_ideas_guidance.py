"""Individually authored guidance, perception and abstract experience concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_recommendation(f,n):
    c=Canvas();t=f/n
    # A reader recommends one particular book to another person.
    for x,skin,hair,col in ((16,'E','h','G'),(64,'S','H','P')):
        c.rect(x-8,12,17,19,skin);c.rect(x-8,12,17,5,hair);c.rect(x-11,31,23,26,col);c.rect(x-8,57,7,16,'D');c.rect(x+2,57,7,16,'D');c.rect(x-4,21,3,3,'D');c.rect(x+3,21,3,3,'D')
    c.rect(27,30,26,34,'B');c.rect(30,33,20,27,'W');c.rect(33,38,14,12,'C');poly(c,[(34,48),(39,41),(46,48)],'G');c.rect(33,54,14,2,'N');d=round(3*sin(t*2*pi));line(c,[(27,37),(31,28),(39,27+d)],'E',4);line(c,[(53,39),(48,49),(52,56)],'S',4);poly(c,[(40,5+d),(43,12+d),(51,12+d),(45,17+d),(47,24+d),(40,20+d),(33,24+d),(35,17+d),(29,12+d),(37,12+d)],'Y');c.outline();return c


def frame_suggestion(f,n):
    c=Canvas();t=f/n
    # A participant offers a new idea during a shared planning discussion.
    c.rect(7,53,66,8,'T');c.rect(10,61,5,12,'H');c.rect(65,61,5,12,'H');c.rect(8,28,18,19,'S');c.rect(8,28,18,5,'A');c.rect(6,47,22,6,'P');c.rect(54,28,18,19,'E');c.rect(54,28,18,5,'h');c.rect(52,47,22,6,'B');c.rect(28,48,25,9,'W');c.rect(32,51,17,2,'N');c.rect(26,7,29,25,'W');poly(c,[(29,32),(39,32),(26,39)],'W');d=round(2*sin(t*2*pi));poly(c,[(40,10+d),(47,14+d),(47,20+d),(43,24+d),(37,24+d),(33,20+d),(33,14+d)],'Y');c.rect(37,25+d,6,3,'D');line(c,[(25,48),(31,42),(32,34)],'S',4);line(c,[(54,48),(48,51)],'E',3);c.outline();return c


def frame_tip(f,n):
    c=Canvas();t=f/n
    # A practical gardening tip demonstrates watering near the roots.
    c.rect(7,8,66,65,'W');c.rect(7,8,66,6,'B');c.rect(12,18,56,4,'N');c.rect(38,57,25,7,'T');poly(c,[(41,64),(60,64),(57,72),(44,72)],'H');line(c,[(50,57),(50,32)],'g',3);poly(c,[(50,44),(39,35),(36,41),(50,50)],'G');poly(c,[(50,40),(61,30),(64,37),(50,46)],'G');c.rect(14,32,18,15,'B');line(c,[(14,35),(9,35),(9,44),(14,44)],'b',3);line(c,[(31,37),(42,49)],'B',4);d=round(5*(t%1));
    for i in range(3):c.rect(42+i*2,49+d+i,2,3,'C')
    c.rect(15,57,13,13,'L');line(c,[(17,63),(20,67),(26,59)],'G',2);c.outline();return c


def frame_trick(f,n):
    c=Canvas();t=f/n
    # A magician performs a harmless disappearing-coin trick under a cup.
    c.rect(6,56,68,8,'T');c.rect(12,64,5,9,'H');c.rect(63,64,5,9,'H');u=min(1,t*1.35);h=round(24*sin(pi*u));
    for x in (10,34,58):
        y=36-h if x==34 else 36;poly(c,[(x+3,y),(x+15,y),(x+18,y+20),(x,y+20)],'R');c.rect(x+3,y,12,3,'r')
    if u<.53:poly(c,[(43+round(5*cos(a*pi/12)),50+round(4*sin(a*pi/12))) for a in range(24)],'Y')
    d=round(3*sin(t*2*pi));line(c,[(30,10),(43,10),(43,33-h)],'S',5);c.rect(40,29-h,7,7,'S');
    if .45<u<.75:line(c,[(61,15+d),(61,23+d)],'O',2);line(c,[(57,19+d),(65,19+d)],'O',2)
    c.outline();return c


def frame_impression(f,n):
    c=Canvas();t=f/n
    # An initial meeting leaves a mental impression of a friendly greeting.
    c.rect(9,34,19,20,'E');c.rect(9,34,19,5,'h');c.rect(6,54,25,19,'B');c.rect(14,43,3,3,'D');c.rect(23,43,3,3,'D');c.rect(52,34,19,20,'S');c.rect(52,34,19,5,'H');c.rect(49,54,25,19,'G');line(c,[(56,48),(61,51),(66,48)],'H',1);d=round(4*sin(t*4*pi));line(c,[(51,57),(44,46),(44+d,35)],'S',4);c.rect(8,6,38,23,'W');c.rect(15,11,13,13,'S');c.rect(15,11,13,4,'H');line(c,[(17,19),(21,22),(25,19)],'H',1);poly(c,[(36,23),(30,17),(31,13),(36,15),(41,13),(42,17)],'M');c.rect(17,30,5,4,'W');c.outline();return c


def frame_reality(f,n):
    c=Canvas();t=f/n
    # A fantasy image contrasts with the actual ordinary object being observed.
    c.rect(6,8,32,64,'L');c.rect(42,8,32,64,'L');c.rect(9,13,26,22,'W');poly(c,[(13,28),(13,19),(18,19),(18,14),(25,14),(25,19),(31,19),(31,28)],'P');c.rect(20,23,5,5,'W');c.rect(10,41,20,21,'S');c.rect(10,41,20,5,'H');c.rect(8,62,24,10,'B');c.rect(47,41,22,24,'T');poly(c,[(45,41),(58,29),(71,41)],'R');c.rect(55,53,6,12,'H');c.rect(49,45,5,5,'C');c.rect(63,45,5,5,'C');u=min(1,t*1.35);y=10+round(10*u);line(c,[(48,y),(53,y+5),(68,y-2)],'G',3);c.outline();return c


def frame_sense(f,n):
    c=Canvas();t=f/n
    # Sight, hearing, smell, taste and touch are represented by distinct sensory organs.
    c.rect(6,7,68,66,'L');k=min(4,int(t*5));
    poly(c,[(10,19),(17,13),(27,13),(34,19),(27,25),(17,25)],'W');c.rect(20,15,7,8,'B');c.rect(22,17,3,4,'D');
    poly(c,[(51,12),(62,12),(67,18),(65,26),(59,32),(54,27),(57,22),(54,18)],'S');line(c,[(58,16),(62,19),(59,24)],'s',2);
    poly(c,[(36,29),(43,29),(44,38),(50,45),(44,49),(34,47),(37,39)],'S');line(c,[(36,45),(40,43)],'s',2);
    poly(c,[(9,55),(16,50),(23,52),(30,50),(37,55),(30,62),(16,62)],'R');c.rect(16,54,14,3,'W');poly(c,[(18,58),(29,58),(28,65),(20,65)],'M');
    poly(c,[(47,69),(47,56),(44,49),(48,47),(52,53),(52,42),(56,42),(56,51),(58,39),(62,39),(62,51),(65,43),(68,44),(67,57),(64,69)],'E');
    x,y,w,h=((8,10,28,18),(49,9,21,25),(31,27,22,23),(7,48,32,20),(43,38,27,33))[k];line(c,[(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)],'O',2);c.outline();return c


def frame_spirit(f,n):
    c=Canvas();t=f/n
    # A symbolic inner light rises from a person, representing the non-material sense of spirit.
    c.rect(27,42,26,21,'E');c.rect(27,42,26,6,'h');c.rect(32,51,4,3,'D');c.rect(44,51,4,3,'D');c.rect(23,63,34,10,'B');d=round(4*sin(t*2*pi));y=15+d;poly(c,[(40,y-8),(50,y+2),(53,y+13),(48,y+21),(40,y+25),(32,y+21),(27,y+13),(30,y+2)],'C');poly(c,[(40,y),(45,y+9),(45,y+15),(40,y+19),(35,y+15),(35,y+9)],'W');
    for x,yy in ((18,18),(62,18),(20,33),(60,33)):
        r=2+int(t*4+x)%2;line(c,[(x-r,yy),(x+r,yy)],'Y',1);line(c,[(x,yy-r),(x,yy+r)],'Y',1)
    c.outline();return c

IDEAS_GUIDANCE={
 'recommendation':(frame_recommendation,'A reader recommends a particular book to another person.'),
 'suggestion':(frame_suggestion,'A participant offers a new idea during a planning discussion.'),
 'tip':(frame_tip,'A practical gardening tip illustrates watering near the roots.'),
 'trick':(frame_trick,'A magician performs a disappearing-coin trick.'),
 'impression':(frame_impression,'A friendly initial meeting leaves a positive mental impression.'),
 'reality':(frame_reality,'A fantasy image is contrasted with an actual ordinary house.'),
 'sense':(frame_sense,'Five sensory organs illustrate the senses.'),
 'spirit':(frame_spirit,'Symbolic inner light represents the non-material sense of spirit.'),
}
