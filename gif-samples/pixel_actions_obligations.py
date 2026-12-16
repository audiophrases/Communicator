"""Individually drawn obligation, commitment and social responsibility concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_promise(f,n):
    c=Canvas();t=f/n
    # Two people make a commitment through a pinky promise.
    poly(c,[(4,45),(14,32),(25,32),(33,42),(33,53),(23,63),(4,63)],'S');poly(c,[(76,45),(66,32),(55,32),(47,42),(47,53),(57,63),(76,63)],'E');d=round(8*(1-min(1,t*1.5)));line(c,[(28,40),(29,27),(35,20),(40-d,27),(40-d,39)],'S',7);line(c,[(52,40),(51,27),(45,20),(40+d,27),(40+d,39)],'E',7);c.rect(8,51,17,7,'s');c.rect(55,51,17,7,'e')
    if t>.6:line(c,[(29,11),(36,17),(50,5)],'G',3)
    c.outline();return c


def frame_warn(f,n):
    c=Canvas();t=f/n
    # A person warns another about a slippery surface before they reach it.
    c.rect(5,66,70,8,'N');poly(c,[(48,65),(55,57),(68,57),(75,65)],'C');c.rect(8,32,19,21,'S');c.rect(8,32,19,5,'H');c.rect(20,41,4,3,'K');c.rect(6,53,23,20,'B');line(c,[(27,57),(35,46),(42,49)],'S',5);c.rect(50,27,17,18,'E');c.rect(50,27,17,5,'h');c.rect(54,34,3,3,'K');c.rect(48,45,21,12,'G');line(c,[(52,56),(51,65)],'D',4);line(c,[(64,56),(68,65)],'D',4);d=round(2*sin(t*4*pi));poly(c,[(40,5+d),(57,29+d),(23,29+d)],'Y');c.rect(38,13+d,4,8,'D');c.rect(38,24+d,4,3,'D');c.outline();return c


def frame_require(f,n):
    c=Canvas();t=f/n
    # A checklist explicitly requires a missing document before completion.
    c.rect(6,8,43,65,'N');c.rect(9,11,37,59,'W');c.rect(17,5,21,10,'D');c.rect(15,22,8,8,'N');c.rect(15,37,8,8,'N');c.rect(15,52,8,8,'N');line(c,[(16,25),(19,28),(25,20)],'G',2);line(c,[(16,40),(19,43),(25,35)],'G',2)
    for y in (25,40,55):c.rect(28,y,13,3,'D')
    d=round(3*sin(t*2*pi));c.rect(52,37+d,21,30,'L');c.rect(55,41+d,15,4,'B');c.rect(55,50+d,12,2,'N');c.rect(55,56+d,15,2,'N');line(c,[(51,30),(38,30),(38,48)],'O',2);poly(c,[(33,45),(43,45),(38,53)],'O');c.outline();return c


def frame_depend(f,n):
    c=Canvas();t=f/n
    # A hanging object depends physically on its supporting rope.
    c.rect(7,6,66,9,'H');c.rect(34,12,12,7,'D');d=round(3*sin(t*2*pi));line(c,[(40,18),(40+d,45)],'T',4);poly(c,[(23+d,44),(57+d,44),(62+d,51),(58+d,72),(22+d,72),(18+d,51)],'B');c.rect(27+d,49,26,4,'C');c.rect(32+d,57,16,8,'N');line(c,[(9,25),(24,25),(24,36),(38+d,36)],'O',2);poly(c,[(34+d,31),(42+d,36),(34+d,41)],'O');c.outline();return c


def frame_behave(f,n):
    c=Canvas();t=f/n
    # A pupil waits quietly for their turn instead of interrupting another speaker.
    c.rect(5,64,70,10,'T');c.rect(8,32,20,20,'S');c.rect(8,32,20,5,'A');c.rect(12,40,3,3,'K');c.rect(21,40,3,3,'K');c.rect(6,52,24,12,'B');c.rect(48,33,23,20,'E');c.rect(48,33,23,5,'h');c.rect(52,41,4,3,'K');c.rect(63,41,4,3,'K');c.rect(46,53,27,11,'G');d=round(2*sin(t*2*pi));line(c,[(26,56),(34,43),(33+d,24)],'S',5);c.rect(29+d,18,8,9,'S');poly(c,[(42,5),(72,5),(76,11),(76,23),(66,27),(58,33),(55,27),(42,23)],'W');c.rect(47,12,22,3,'B');c.rect(47,18,15,2,'N');line(c,[(8,11),(14,17),(25,6)],'G',3);c.outline();return c


def frame_ignore(f,n):
    c=Canvas();t=f/n
    # A person continues reading while deliberately ignoring a phone notification.
    c.rect(8,13,29,30,'E');c.rect(8,13,29,7,'h');c.rect(15,26,4,4,'K');c.rect(26,26,4,4,'K');c.rect(5,43,35,31,'P');poly(c,[(7,47),(22,51),(39,47),(39,69),(22,74),(7,69)],'W');line(c,[(22,51),(22,74)],'N',2);c.rect(50,32,22,40,'D');c.rect(53,36,16,30,'C');c.rect(59,68,5,2,'N');d=round(2*sin(t*8*pi));c.rect(57,41,8,8,'R');c.rect(60,43,2,4,'W');line(c,[(46+d,39),(43+d,45),(46+d,51)],'O',2);line(c,[(75-d,39),(77-d,45),(75-d,51)],'O',2);c.outline();return c


def frame_complain(f,n):
    c=Canvas();t=f/n
    # A customer points out a broken product to a shop assistant.
    for x,skin,hair,shirt in ((8,'S','H','R'),(49,'E','h','G')):
        c.rect(x,26,23,24,skin);c.rect(x,26,23,6,hair);c.rect(x+5,36,4,3,'K');c.rect(x+15,36,4,3,'K');c.rect(x-2,50,27,20,shirt)
    line(c,[(14,45),(20,42),(26,45)],'K',2);c.rect(5,68,70,7,'T');poly(c,[(33,48),(46,48),(46,66),(33,66)],'C');line(c,[(38,48),(42,54),(37,59),(41,66)],'D',2);d=round(3*sin(t*2*pi));line(c,[(28,53),(34,44),(39+d,48)],'S',5);poly(c,[(10,5),(42,5),(47,11),(47,19),(32,24),(24,28),(22,24),(10,19)],'W');c.rect(26,9,4,8,'R');c.rect(26,19,4,3,'R');c.outline();return c


def frame_bother(f,n):
    c=Canvas();t=f/n
    # A person repeatedly interrupts another person who is working at a desk.
    c.rect(6,14,24,25,'S');c.rect(6,14,24,6,'A');c.rect(12,24,4,3,'K');c.rect(22,24,4,3,'K');c.rect(5,39,28,30,'O');c.rect(47,22,23,24,'E');c.rect(47,22,23,6,'h');c.rect(52,32,4,3,'K');c.rect(62,32,4,3,'K');line(c,[(53,42),(64,42)],'K',2);c.rect(45,46,29,23,'B');c.rect(38,56,35,8,'T');c.rect(44,40,17,16,'N');c.rect(47,43,11,10,'D');c.rect(7,69,67,5,'N');d=round(3*sin(t*4*pi));line(c,[(29,44),(37,32),(43,29+d)],'S',5);line(c,[(35,16+d),(35,23+d)],'R',2);c.rect(34,26+d,3,3,'R');c.outline();return c

ACTIONS_OBLIGATIONS={
 'promise':(frame_promise,'Two people make a commitment through a pinky promise.'),
 'warn':(frame_warn,'A person warns another of a slippery surface before they reach it.'),
 'require':(frame_require,'A checklist indicates that a missing document is required for completion.'),
 'depend':(frame_depend,'A hanging object depends on its supporting rope.'),
 'behave':(frame_behave,'A pupil waits for their turn to speak instead of interrupting.'),
 'ignore':(frame_ignore,'A person continues reading despite a distracting phone notification.'),
 'complain':(frame_complain,'A dissatisfied customer points out a broken product to a shop assistant.'),
 'bother':(frame_bother,'A person repeatedly interrupts someone who is trying to work.'),
}
