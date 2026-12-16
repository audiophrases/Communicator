"""Individually authored behaviour and everyday-life concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_behaviour(f,n):
    c=Canvas();t=f/n
    # Contrasting observable behaviours: littering versus using a bin.
    c.rect(6,7,32,66,'L');c.rect(42,7,32,66,'L');c.rect(6,65,68,8,'T')
    for x,col in ((16,'R'),(52,'G')):
        c.rect(x-6,13,13,14,'E');c.rect(x-6,13,13,4,'h');c.rect(x-8,27,17,19,col);c.rect(x-6,46,5,17,'D');c.rect(x+2,46,5,17,'D');line(c,[(x+7,31),(x+12,39)],'E',3)
    c.rect(62,48,11,17,'N');c.rect(60,46,15,3,'D');u=min(1,t*1.35);c.rect(28,40+round(20*u),5,5,'W');c.rect(64,39+round(11*u),5,5,'W');c.outline();return c


def frame_attitude(f,n):
    c=Canvas();t=f/n
    # Two people respond differently to the same difficult task.
    c.rect(31,35,18,24,'T');c.rect(34,39,12,16,'L');c.rect(6,67,68,6,'N')
    for x,skin,hair,col in ((17,'S','H','G'),(63,'E','h','P')):
        c.rect(x-9,15,19,21,skin);c.rect(x-9,15,19,6,hair);c.rect(x-5,25,3,3,'D');c.rect(x+3,25,3,3,'D');c.rect(x-11,36,23,20,col);c.rect(x-8,56,7,11,'D');c.rect(x+2,56,7,11,'D')
    line(c,[(12,29),(17,32),(22,29)],'H',1);line(c,[(58,32),(63,29),(68,32)],'H',1);d=round(4*sin(t*2*pi));line(c,[(28,40),(32,34-d),(35,30-d)],'S',3);line(c,[(52,40),(60,44),(68,40)],'E',4);line(c,[(73,40),(65,45),(56,40)],'E',4);c.outline();return c


def frame_habit(f,n):
    c=Canvas();t=f/n
    # The same daily toothbrushing routine is repeated across a week.
    c.rect(7,8,66,23,'W');c.rect(7,8,66,5,'B');k=min(6,int(t*7));
    for i in range(7):
        x=10+i*9;c.rect(x,17,7,10,'G' if i<=k else 'N')
        if i<=k:line(c,[(x+1,22),(x+3,24),(x+6,19)],'W',1)
    c.rect(23,35,30,25,'S');c.rect(23,35,30,6,'H');c.rect(29,45,4,3,'D');c.rect(43,45,4,3,'D');c.rect(33,52,13,5,'W');c.rect(19,60,38,13,'P');d=round(4*sin(t*6*pi));line(c,[(43+d,54),(62,54),(69,60)],'B',3);c.rect(33+d,51,13,3,'C');c.outline();return c


def frame_lifestyle(f,n):
    c=Canvas();t=f/n
    # A daily lifestyle is represented by meals, movement, work and rest.
    for x,y in ((6,6),(42,6),(6,42),(42,42)):c.rect(x,y,32,32,'L')
    c.rect(10,25,24,7,'W');poly(c,[(14,24),(17,15),(24,15),(28,24)],'G');c.rect(22,18,7,6,'R');c.rect(30,11,4,12,'C');
    c.rect(53,10,9,10,'E');c.rect(52,20,11,9,'B');d=round(3*sin(t*4*pi));line(c,[(54,29),(48+d,34)],'D',3);line(c,[(61,29),(67-d,34)],'D',3);line(c,[(52,22),(47,26)],'E',2);line(c,[(63,22),(68,18)],'E',2)
    c.rect(11,47,22,15,'D');c.rect(14,50,16,9,'C');c.rect(20,62,4,4,'D');c.rect(14,66,16,3,'N');c.rect(46,57,25,11,'B');c.rect(46,52,8,6,'W');c.rect(48,53,5,5,'S');c.rect(46,68,3,4,'H');c.rect(68,68,3,4,'H');x,y=((6,6),(42,6),(6,42),(42,42))[min(3,int(t*4))];line(c,[(x,y),(x+32,y),(x+32,y+32),(x,y+32),(x,y)],'O',2);c.outline();return c


def frame_manner(f,n):
    c=Canvas();t=f/n
    # A gentle versus abrupt way of closing the same type of door.
    u=min(1,t*1.35)
    for x,col in ((6,'B'),(42,'G')):
        c.rect(x,9,32,62,'T');c.rect(x+4,13,24,54,'L');q=min(1,u*2.7) if x==6 else u;w=8+round(16*q);poly(c,[(x+4,13),(x+4+w,16-round(3*q)),(x+4+w,64+round(3*q)),(x+4,67)],col);c.rect(x+w,38,3,4,'Y')
    if .25<u<.65:
        line(c,[(33,31),(39,25)],'O',2);line(c,[(34,39),(40,39)],'O',2);line(c,[(33,47),(39,53)],'O',2)
    c.outline();return c


def frame_care(f,n):
    c=Canvas();t=f/n
    # A person gently tends another person's bandaged hand.
    c.rect(8,8,23,23,'S');c.rect(8,8,23,6,'H');c.rect(6,31,27,34,'G');c.rect(49,8,23,23,'E');c.rect(49,8,23,6,'h');c.rect(47,31,27,34,'B');c.rect(6,65,68,8,'T');line(c,[(48,37),(43,47),(29,47)],'E',7);c.rect(30,42,12,11,'W');c.rect(35,42,2,11,'N');d=round(3*sin(t*2*pi));line(c,[(31,36),(38,39+d),(35,43)],'S',4);line(c,[(31,55),(36,54),(39,51)],'S',4);poly(c,[(40,31),(31,23),(31,18),(36,15),(40,19),(44,15),(49,18),(49,23)],'M');c.outline();return c


def frame_duty(f,n):
    c=Canvas();t=f/n
    # A scheduled classroom duty is performed by cleaning a board.
    c.rect(6,7,68,42,'T');c.rect(10,11,60,34,'g');u=min(1,t*1.35);w=round(36*(1-u));
    if w>0:
        c.rect(16,18,w,2,'W');c.rect(16,25,w,2,'W');c.rect(16,32,w,2,'W')
    x=18+round(36*u);c.rect(x-6,22,12,8,'Y');c.rect(48,44,16,15,'E');c.rect(48,44,16,5,'h');c.rect(45,59,22,14,'B');line(c,[(47,62),(38,43),(x,30)],'E',4);c.rect(8,53,22,19,'W');c.rect(8,53,22,4,'B');line(c,[(12,63),(15,67),(24,59)],'G',2);c.outline();return c


def frame_role(f,n):
    c=Canvas();t=f/n
    # Three participants have distinct roles in a shared group task.
    for i,(x,col,skin,hair) in enumerate(((15,'B','E','h'),(40,'G','S','H'),(65,'P','E','A'))):
        c.rect(x-8,8,17,19,skin);c.rect(x-8,8,17,5,hair);c.rect(x-11,27,23,20,col);c.rect(x-7,47,6,9,'D');c.rect(x+2,47,6,9,'D')
        c.rect(x-10,59,21,14,'W')
    c.rect(9,62,13,8,'N');c.rect(11,64,9,2,'D');line(c,[(35,69),(45,61)],'H',3);poly(c,[(60,68),(70,68),(70,63),(65,60),(60,63)],'R');k=min(2,int(t*3));x=15+k*25;line(c,[(x-11,57),(x+11,57),(x+11,74),(x-11,74),(x-11,57)],'O',2);c.outline();return c

IDEAS_BEHAVIOUR={
 'behaviour':(frame_behaviour,'Observable actions are contrasted through littering and using a bin.'),
 'attitude':(frame_attitude,'Two people show contrasting dispositions towards the same task.'),
 'habit':(frame_habit,'A repeated daily toothbrushing routine is recorded across a week.'),
 'lifestyle':(frame_lifestyle,'Meals, movement, work and rest represent aspects of everyday life.'),
 'manner':(frame_manner,'Two ways of closing a door illustrate how an action is performed.'),
 'care':(frame_care,'A person gently tends another person’s bandaged hand.'),
 'duty':(frame_duty,'An assigned classroom duty is performed by cleaning a board.'),
 'role':(frame_role,'Different members of a group have distinct task responsibilities.'),
}
