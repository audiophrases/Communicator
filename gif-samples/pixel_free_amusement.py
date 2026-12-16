"""Individually authored amusement and social interaction scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_laughter(f,n):
    c=Canvas();t=f/n;d=round(2*sin(t*6*pi))
    poly(c,[(15,24+d),(19,12+d),(31,7+d),(47,7+d),(60,14+d),(65,27+d),(61,47+d),(51,56+d),(30,56+d),(18,47+d)],'S');poly(c,[(15,25+d),(14,15+d),(24,6+d),(45,5+d),(60,11+d),(65,23+d),(53,18+d),(40,16+d),(26,19+d)],'H');line(c,[(24,30+d),(29,26+d),(34,30+d)],'D',3);line(c,[(46,30+d),(51,26+d),(56,30+d)],'D',3);poly(c,[(27,36+d),(53,36+d),(50,46+d),(42,51+d),(34,49+d)],'r');c.rect(30,37+d,20,4,'W');c.rect(35,47+d,12,3,'M');poly(c,[(29,56+d),(51,56+d),(64,74),(16,74)],'B');line(c,[(10,30),(6,25)],'O',2);line(c,[(70,31),(74,25)],'O',2);c.outline();return c


def frame_joke(f,n):
    c=Canvas();t=f/n
    # One speaker tells a playful story, causing a second person to laugh.
    for x,col,skin,hair in ((18,'G','E','h'),(61,'P','S','A')):
        c.rect(x-8,34,17,18,skin);c.rect(x-8,34,17,5,hair);c.rect(x-11,52,23,20,col);c.rect(x-4,42,3,3,'D');c.rect(x+3,42,3,3,'D')
    c.rect(12,46,12,3+round(2*sin(t*4*pi)),'H');poly(c,[(8,7),(45,7),(51,12),(51,25),(29,25),(21,33),(21,25),(8,25)],'W');c.rect(13,13,28,2,'N');c.rect(13,18,21,2,'N')
    if t>.35:
        line(c,[(54,42),(57,39),(59,42)],'D',2);line(c,[(63,42),(66,39),(68,42)],'D',2);c.rect(56,46,11,4,'r');c.rect(57,46,9,2,'W');d=round(3*sin(t*6*pi));line(c,[(70,34+d),(74,29+d)],'O',2)
    else:c.rect(57,47,9,2,'H')
    c.outline();return c


def frame_comedy(f,n):
    c=Canvas();t=f/n
    # A comic stage character slips on a banana peel in a harmless slapstick gag.
    c.rect(5,5,70,69,'L');c.rect(5,65,70,9,'T');c.rect(6,5,8,60,'R');c.rect(66,5,8,60,'R');u=sin(t*pi);x=38+round(8*u);y=10+round(7*u);c.rect(x-7,y,15,15,'S');c.rect(x-8,y-2,17,5,'B');c.rect(x-10,y+15,21,23,'G');line(c,[(x-5,y+38),(x-12-round(5*u),y+49),(x-6-round(9*u),64)],'D',5);line(c,[(x+6,y+38),(x+12,y+46),(x+17,y+43-round(8*u))],'D',5);line(c,[(x-10,y+18),(x-17,y+7)],'S',4);line(c,[(x+10,y+18),(x+17,y+5)],'S',4);poly(c,[(35,64),(30,59),(26,64),(34,67),(40,60),(44,64),(38,68)],'Y');c.outline();return c


def frame_entertain(f,n):
    c=Canvas();t=f/n
    # A juggler keeps three objects in motion before a small audience.
    c.rect(5,5,70,69,'L');c.rect(5,54,70,4,'T');c.rect(34,22,12,13,'E');c.rect(34,22,12,4,'h');c.rect(30,35,20,18,'P');line(c,[(30,37),(23,33),(16,39)],'E',4);line(c,[(50,37),(57,33),(64,39)],'E',4)
    for i,col in enumerate(('R','B','Y')):
        a=t*2*pi+i*2*pi/3;x=40+round(22*sin(a));y=23-round(14*cos(a));c.rect(x-4,y-4,9,9,col);c.rect(x-2,y-2,3,3,'W')
    for x,col in ((13,'G'),(31,'B'),(49,'O'),(67,'P')):
        c.rect(x-4,60,9,8,'S');c.rect(x-4,60,9,3,'H');c.rect(x-6,68,13,6,col)
    c.outline();return c


def frame_entertainment(f,n):
    c=Canvas();t=f/n
    # A film, live music and a tabletop game represent three leisure entertainment options.
    c.rect(7,8,29,25,'D');c.rect(10,11,23,19,'C');poly(c,[(18,15),(18,26),(28,21)],'W');c.rect(44,8,29,25,'P');d=round(3*sin(t*2*pi));c.rect(57,12+d,3,14,'Y');c.rect(57,12+d,10,3,'Y');c.rect(51,23+d,9,6,'Y');c.rect(7,43,66,29,'T');c.rect(11,46,58,23,'W')
    for j in range(3):
        for i in range(8):
            if (i+j)%2==0:c.rect(12+i*7,47+j*7,7,7,'N')
    x=16+round(35*t);c.rect(x,51,7,10,'R');c.rect(x+14,58,7,10,'B');c.outline();return c


def frame_kiss(f,n):
    c=Canvas();t=f/n;d=round(6*sin(pi*t))
    # Two adults lean toward one another for a brief affectionate kiss.
    for x,s,skin,hair,col in ((24+d,1,'S','A','P'),(56-d,-1,'E','h','B')):
        poly(c,[(x-11,25),(x-7,16),(x+7,16),(x+11,25),(x+11,41),(x+6,47),(x-7,47),(x-11,39)],skin);c.rect(x-10,15,21,7,hair);c.rect(x-10*s-1,21,4,12,hair);c.rect(x+4*s-1,29,3,2,'D');poly(c,[(x+10*s,32),(x+14*s,36),(x+10*s,38)],skin);c.rect(x+9*s-1,40,4,2,'r');poly(c,[(x-8,47),(x+8,47),(x+14,72),(x-14,72)],col)
    if d>4:poly(c,[(33,9),(37,5),(40,8),(44,5),(48,9),(48,14),(40,21),(33,14)],'R')
    c.outline();return c


def frame_hit(f,n):
    c=Canvas();t=f/n
    # A padded mallet strikes the head of a peg in a wooden pegboard.
    c.rect(12,59,56,12,'T');c.rect(17,63,46,5,'H');u=max(0,1-abs(t-.42)*2.8);d=round(18*u);c.rect(35,35+round(10*min(1,max(0,(t-.4)*3))),10,25-round(10*min(1,max(0,(t-.4)*3))),'B');c.rect(22,9+d,34,14,'N');c.rect(22,9+d,7,14,'D');c.rect(49,9+d,7,14,'D');line(c,[(53,16+d),(72,28+d)],'H',6)
    if u>.8:line(c,[(28,40),(22,34)],'O',2);line(c,[(52,40),(58,34)],'O',2)
    c.outline();return c

FREE_AMUSEMENT={
 'laughter':(frame_laughter,'A laughing face has closed smiling eyes and repeated open-mouth laughter.'),
 'joke':(frame_joke,'A speaker tells a joke and the listener begins laughing.'),
 'comedy':(frame_comedy,'A comic stage character performs a harmless slapstick banana-peel gag.'),
 'entertain':(frame_entertain,'A juggler actively entertains a watching audience.'),
 'entertainment':(frame_entertainment,'Film, music and a tabletop game illustrate different entertainment options.'),
 'kiss':(frame_kiss,'Two adults lean toward each other for an affectionate kiss.'),
 'hit':(frame_hit,'A padded mallet strikes a peg and drives it into a pegboard.'),
}
