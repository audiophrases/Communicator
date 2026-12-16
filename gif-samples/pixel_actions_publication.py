"""Individually drawn publication, announcement and explanation actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_advertise(f,n):
    c=Canvas();t=f/n
    # A product advertisement is installed on a prominent public billboard.
    c.rect(6,7,68,47,'D');c.rect(9,10,62,41,'Y');c.rect(17,54,6,19,'N');c.rect(57,54,6,19,'N');c.rect(10,73,60,3,'G');poly(c,[(15,24),(26,18),(36,24),(34,42),(17,42)],'R');c.rect(19,22,13,5,'M');c.rect(41,15,23,5,'D');c.rect(41,24,20,3,'H');c.rect(41,31,16,3,'H');c.rect(42,40,20,7,'P');d=round(2*sin(t*2*pi));line(c,[(12,13+d),(17,13+d)],'W',2);line(c,[(12,10+d),(12,16+d)],'W',2);c.outline();return c


def frame_announce(f,n):
    c=Canvas();t=f/n
    # A public announcement is delivered through a megaphone to several listeners.
    poly(c,[(7,14),(25,14),(47,5),(47,39),(25,30),(7,30)],'B');c.rect(7,14,7,16,'D');c.rect(17,30,9,13,'D');c.rect(44,8,7,28,'C')
    for i,x in enumerate((16,40,64)):
        c.rect(x-8,48,16,15,'S' if i!=1 else 'E');c.rect(x-8,48,16,4,('H','h','A')[i]);c.rect(x-5,54,3,3,'K');c.rect(x+3,54,3,3,'K');c.rect(x-10,63,20,12,('G','P','R')[i])
    for i,x in enumerate((54,63,72)):
        if int(t*6)%3>=i:line(c,[(x,10-i*2),(x+3,19),(x,30+i*2)],'O',2)
    c.outline();return c


def frame_publish(f,n):
    c=Canvas();t=f/n
    # A completed article moves from a private editor into a public webpage.
    c.rect(5,8,35,55,'N');c.rect(8,11,29,49,'W');c.rect(8,11,29,7,'B');c.rect(12,23,21,5,'D');c.rect(12,32,21,12,'C');c.rect(12,48,19,2,'N');c.rect(12,53,16,2,'N');c.rect(46,8,29,55,'D');c.rect(49,11,23,49,'W');c.rect(49,11,23,7,'G');c.rect(52,23,17,5,'N')
    if t>.35:
        c.rect(52,23,17,5,'B');c.rect(52,32,17,12,'C');c.rect(52,48,17,2,'N');c.rect(52,53,13,2,'N')
    x=26+round(21*min(1,t*1.5));line(c,[(x,69),(x+10,69)],'O',3);poly(c,[(x+7,64),(x+15,69),(x+7,74)],'O');c.outline();return c


def frame_show(f,n):
    c=Canvas();t=f/n
    # A person lifts an illustrated card so another person can see its contents.
    for x,skin,hair,shirt in ((8,'S','A','B'),(53,'E','h','G')):
        c.rect(x,26,19,20,skin);c.rect(x,26,19,5,hair);c.rect(x+4,35,3,3,'K');c.rect(x+12,35,3,3,'K');c.rect(x-2,46,23,29,shirt)
    d=round(15*(1-min(1,t*1.5)));c.rect(27,10+d,26,34,'N');c.rect(30,13+d,20,28,'W');c.rect(32,16+d,16,19,'C');poly(c,[(32,34+d),(40,22+d),(48,34+d)],'G');c.rect(43,18+d,4,4,'Y');line(c,[(26,54),(35,46+d),(32,39+d)],'S',5);c.outline();return c


def frame_mention(f,n):
    c=Canvas();t=f/n
    # A speaker briefly introduces one specific subject within a longer conversation.
    c.rect(8,42,25,24,'E');c.rect(8,42,25,6,'h');c.rect(14,52,4,3,'K');c.rect(25,52,4,3,'K');c.rect(5,66,31,9,'P');c.rect(47,42,25,24,'S');c.rect(47,42,25,6,'H');c.rect(53,52,4,3,'K');c.rect(64,52,4,3,'K');c.rect(44,66,31,9,'B');poly(c,[(6,6),(72,6),(76,12),(76,31),(70,36),(29,36),(19,44),(19,36),(6,31)],'W');c.rect(12,12,56,3,'N');c.rect(12,28,44,3,'N');c.rect(12,20,19,3,'N');c.rect(53,20,16,3,'N');c.rect(35,17,14,9,'C');d=round(2*sin(t*2*pi));line(c,[(33,16-d),(51,16-d),(51,27+d),(33,27+d),(33,16-d)],'O',2);c.outline();return c


def frame_refer(f,n):
    c=Canvas();t=f/n
    # A passage explicitly points to an earlier source document.
    c.rect(6,8,31,60,'N');c.rect(9,11,25,54,'W');c.rect(13,16,17,5,'B');c.rect(13,27,17,2,'N');c.rect(13,34,14,2,'N');c.rect(13,41,17,3,'O');c.rect(13,48,15,2,'N');c.rect(43,8,31,60,'D');c.rect(46,11,25,54,'W');c.rect(50,16,17,5,'P');c.rect(50,27,17,2,'N');c.rect(50,34,15,2,'N');c.rect(50,41,17,2,'N');c.rect(50,48,14,2,'N');d=round(4*sin(t*2*pi));line(c,[(31,42),(39+d,42),(39+d,24),(49,24)],'O',2);poly(c,[(46,19),(54,24),(46,29)],'O');c.outline();return c


def frame_confirm(f,n):
    c=Canvas();t=f/n
    # An existing appointment request is explicitly confirmed.
    c.rect(6,8,68,64,'D');c.rect(9,11,62,58,'W');c.rect(9,11,62,10,'B');c.rect(21,6,5,11,'N');c.rect(54,6,5,11,'N')
    for i in range(4):
        for j in range(3):c.rect(14+i*14,26+j*12,10,8,'N')
    c.rect(42,38,10,8,'Y');r=10+round(5*sin(t*pi));x=48;y=42;poly(c,[(x+round(r*cos(a*pi/16)),y+round(r*sin(a*pi/16))) for a in range(32)],'G');line(c,[(x-7,y),(x-2,y+5),(x+8,y-7)],'W',3);c.outline();return c


def frame_conclude(f,n):
    c=Canvas();t=f/n
    # Two pieces of evidence lead to a final conclusion below them.
    c.rect(8,7,27,25,'W');c.rect(45,7,27,25,'W');c.rect(12,11,19,4,'B');c.rect(12,19,16,2,'N');c.rect(12,25,19,2,'N');c.rect(49,11,19,4,'G');c.rect(49,19,15,2,'N');c.rect(49,25,19,2,'N');line(c,[(21,32),(21,42),(40,42),(59,42),(59,32)],'D',2);d=round(6*min(1,t*1.5));line(c,[(40,42),(40,43+d)],'O',3);poly(c,[(34,43+d),(46,43+d),(40,51+d)],'O');c.rect(18,57,44,17,'P');c.rect(23,61,23,3,'W');c.rect(23,67,17,2,'M')
    if t>.45:line(c,[(49,65),(53,69),(60,60)],'W',2)
    c.outline();return c

ACTIONS_PUBLICATION={
 'advertise':(frame_advertise,'A prominent public billboard promotes a particular product.'),
 'announce':(frame_announce,'A megaphone delivers a public announcement to multiple listeners.'),
 'publish':(frame_publish,'A completed article is transferred from a private editor into a public webpage.'),
 'show':(frame_show,'A person raises an illustrated card for another person to see.'),
 'mention':(frame_mention,'A specific subject is briefly highlighted within a longer conversation.'),
 'refer':(frame_refer,'A highlighted passage points explicitly to a separate source document.'),
 'confirm':(frame_confirm,'An existing appointment request receives a visible confirmation mark.'),
 'conclude':(frame_conclude,'Two pieces of evidence lead to a final concluding statement.'),
}
