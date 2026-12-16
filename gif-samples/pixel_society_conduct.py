"""Individually authored conduct and consequence illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cheat(f,n):
    c=Canvas();t=f/n
    # A player secretly consults a concealed card during a card game.
    c.rect(6,7,68,66,'L');c.rect(12,10,19,18,'S');c.rect(12,10,19,5,'H');c.rect(49,10,19,18,'E');c.rect(49,10,19,5,'h');c.rect(9,28,25,25,'B');c.rect(46,28,25,25,'P');c.rect(8,42,64,28,'G');c.rect(30,46,12,17,'W');c.rect(33,50,5,5,'R');c.rect(44,49,12,17,'W');c.rect(47,53,5,5,'D');d=round(7*sin(t*pi));c.rect(13,31+d,13,16,'W');poly(c,[(19,34+d),(24,39+d),(19,44+d),(14,39+d)],'R');line(c,[(13,30),(10,35),(14,39+d)],'S',4);c.rect(17,19,3,2,'D');c.rect(25,19,3,2,'D');c.outline();return c


def frame_steal(f,n):
    c=Canvas();t=f/n
    # An unattended purse is taken from a bench without permission.
    c.rect(5,7,70,66,'L');c.rect(7,42,43,9,'T');c.rect(7,52,43,5,'H');c.rect(10,57,5,15,'H');c.rect(42,57,5,15,'H');u=min(1,t*1.35);x=22+round(28*u);y=27-round(8*u);c.rect(x,y,18,14,'P');c.rect(x+4,y-5,10,5,'p');c.rect(x+7,y+3,4,4,'Y');poly(c,[(72,6),(72,18),(x+12,y+4),(x+7,y+1),(x+9,y-6),(x+16,y-7)],'E');c.outline();return c


def frame_thief(f,n):
    c=Canvas();t=f/n
    # A person leaves with someone else's bicycle; a broken ownership link supplies context.
    c.rect(6,7,68,66,'L');c.rect(8,10,24,16,'W');c.rect(12,14,7,8,'N');c.rect(22,14,6,2,'N');c.rect(22,19,6,2,'N');line(c,[(20,27),(20,32),(30,32)],'R',2);line(c,[(25,27),(33,35)],'R',2)
    u=min(1,t*1.35);d=round(12*u);x=35+d;c.rect(x-5,12,11,12,'E');c.rect(x-5,12,11,4,'H');c.rect(x-8,24,16,19,'B');line(c,[(x+6,30),(x+12,39)],'E',3);p=round(3*sin(t*6*pi));line(c,[(x-4,43),(x-7+p,55),(x-9+p,68)],'D',4);line(c,[(x+4,43),(x+7-p,55),(x+9-p,68)],'D',4)
    for cx in (x-12,x+16):
        pts=[(cx+round(9*cos(a*pi/12)),62+round(9*sin(a*pi/12))) for a in range(25)];line(c,pts,'K',2)
    line(c,[(x-12,62),(x-2,46),(x+6,62),(x-12,62),(x+16,62),(x+8,40)],'R',2);line(c,[(x+4,40),(x+12,40)],'D',2);c.outline();return c


def frame_commit(f,n):
    c=Canvas();t=f/n
    # The crime-related sense of commit: a person deliberately damages a wall with graffiti.
    c.rect(6,8,68,65,'N');
    for y in range(9,73,13):
        c.rect(6,y,68,2,'n')
        for x in range(9+(y%2)*7,73,17):c.rect(x,y,2,13,'n')
    c.rect(11,26,17,17,'S');c.rect(11,26,17,5,'H');c.rect(8,43,23,20,'B');c.rect(11,63,8,9,'D');c.rect(22,63,8,9,'D');u=min(1,t*1.35);pts=[(40,25),(56,21),(49,38),(65,42),(43,53)];k=min(4,int(u*5));
    if k>0:line(c,pts[:k+1],'P',4)
    x,y=pts[k];line(c,[(29,46),(34,39),(x,y)],'S',4);c.rect(x-2,y-2,5,9,'B');c.rect(x-1,y-4,3,3,'D');c.outline();return c


def frame_punish(f,n):
    c=Canvas();t=f/n
    # A fictional classroom rule violation results in a temporary loss of a game privilege.
    c.rect(6,7,68,66,'L');c.rect(9,10,27,24,'G');c.rect(12,14,21,3,'W');c.rect(12,21,17,2,'W');c.rect(12,28,14,2,'W');c.rect(48,10,18,19,'E');c.rect(48,10,18,5,'h');c.rect(45,29,24,24,'B');c.rect(11,40,17,17,'S');c.rect(11,40,17,5,'H');c.rect(8,57,23,15,'P');u=min(1,t*1.35);x=33+round(18*u);c.rect(x,51,17,11,'D');c.rect(x+2,55,5,2,'W');c.rect(x+4,53,2,6,'W');c.rect(x+11,54,3,3,'R');line(c,[(46,33),(40,43),(x+8,51)],'E',4);c.outline();return c


def frame_punishment(f,n):
    c=Canvas();t=f/n
    # A written consequence is linked to a completed rule-violation report.
    c.rect(6,8,30,30,'W');c.rect(6,8,30,6,'B');c.rect(11,19,19,3,'N');c.rect(11,25,16,2,'N');line(c,[(25,30),(30,35)],'R',2);line(c,[(30,30),(25,35)],'R',2);c.rect(44,42,30,31,'W');c.rect(44,42,30,6,'R');c.rect(49,52,20,3,'N');c.rect(49,59,15,2,'N');c.rect(49,65,19,2,'N');d=round(4*sin(t*2*pi));line(c,[(37,25),(41,25),(41,51),(44+d,51)],'O',3);poly(c,[(40+d,46),(48+d,51),(40+d,56)],'O');c.outline();return c


def frame_victim(f,n):
    c=Canvas();t=f/n
    # A harmed person receives assistance after an incident; no graphic injury is shown.
    c.rect(8,8,27,20,'C');c.rect(8,8,27,3,'T');poly(c,[(17,13),(24,11),(27,20),(19,25),(14,19)],'D');c.rect(16,38,19,19,'E');c.rect(16,38,19,5,'h');c.rect(19,47,3,3,'D');c.rect(29,47,3,3,'D');line(c,[(22,54),(26,51),(30,54)],'H',1);c.rect(12,57,27,15,'B');c.rect(47,32,20,20,'S');c.rect(47,32,20,6,'H');c.rect(43,52,28,20,'G');d=round(4*sin(t*2*pi));line(c,[(44,56),(39,50),(34,53+d)],'S',4);c.rect(36,60,12,11,'W');c.rect(39,62,6,7,'N');c.outline();return c

SOCIETY_CONDUCT={
 'cheat':(frame_cheat,'A player secretly consults a concealed card during a game.'),
 'steal':(frame_steal,'Someone takes an unattended purse without permission.'),
 'thief':(frame_thief,'A person takes another person’s bicycle, with ownership context indicated symbolically.'),
 'commit':(frame_commit,'A person commits an act of property damage, illustrating the offence-related sense.'),
 'punish':(frame_punish,'An adult temporarily removes a game privilege following a classroom rule violation.'),
 'punishment':(frame_punishment,'A documented consequence follows a rule violation.'),
 'victim':(frame_victim,'A person affected by a harmful incident receives assistance.'),
}
