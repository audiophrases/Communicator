"""Individually drawn social participation, membership and permission actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_join(f,n):
    c=Canvas();t=f/n
    # A new participant moves into the vacant position in a group of friends.
    for x,y,skin,hair,shirt in ((18,18,'S','A','B'),(45,18,'E','h','G'),(18,47,'E','H','P')):
        c.rect(x-8,y,16,16,skin);c.rect(x-8,y,16,4,hair);c.rect(x-5,y+7,3,3,'K');c.rect(x+2,y+7,3,3,'K');c.rect(x-10,y+16,20,13,shirt)
    u=min(1,t*1.5);x=68-round(23*u);y=47;c.rect(x-8,y,16,16,'S');c.rect(x-8,y,16,4,'H');c.rect(x-5,y+7,3,3,'K');c.rect(x+2,y+7,3,3,'K');c.rect(x-10,y+16,20,13,'R')
    if t<.65:line(c,[(62,38),(46,38)],'O',2);poly(c,[(46,33),(37,38),(46,43)],'O')
    c.outline();return c


def frame_participate(f,n):
    c=Canvas();t=f/n
    # Every member of a group contributes one piece to a shared project.
    c.rect(8,27,64,43,'T');c.rect(11,30,58,37,'L')
    for i,(x,y,skin,shirt) in enumerate(((15,7,'S','B'),(49,7,'E','G'),(15,57,'E','P'),(49,57,'S','R'))):
        c.rect(x,y,15,12,skin);c.rect(x,y,15,3,'H' if i%2==0 else 'h');c.rect(x-2,y+12,19,7,shirt)
    for i,(sx,sy,ex,ey,col) in enumerate(((22,22,32,40,'B'),(56,22,46,40,'G'),(22,57,32,53,'P'),(56,57,46,53,'R'))):
        u=min(1,max(0,t*2-i*.13));x=round(sx+(ex-sx)*u);y=round(sy+(ey-sy)*u);c.rect(x-6,y-5,12,10,col);c.rect(x-4,y-3,8,2,'W')
    c.outline();return c


def frame_attend(f,n):
    c=Canvas();t=f/n
    # An audience member arrives at an organized lecture and occupies a seat.
    c.rect(10,6,60,24,'D');c.rect(13,9,54,18,'G');c.rect(18,14,30,3,'W');c.rect(18,20,20,2,'W');c.rect(57,12,8,9,'S');c.rect(55,21,12,9,'B')
    for x,y in ((15,41),(35,41),(55,41),(15,61),(35,61),(55,61)):
        c.rect(x-6,y,14,12,'N');c.rect(x-5,y+3,12,8,'P')
        if (x,y)!=(55,61):c.rect(x-3,y-5,8,9,'E' if x==35 else 'S');c.rect(x-3,y-5,8,3,'H')
    x=71-round(16*min(1,t*1.5));c.rect(x-3,56,8,9,'S');c.rect(x-3,56,8,3,'A');c.rect(x-5,65,12,8,'B');c.outline();return c


def frame_invite(f,n):
    c=Canvas();t=f/n
    # An illustrated party invitation is handed to a prospective guest.
    c.rect(8,43,23,21,'S');c.rect(8,43,23,5,'A');c.rect(24,51,4,3,'K');c.rect(5,64,29,11,'B');c.rect(48,43,23,21,'E');c.rect(48,43,23,5,'h');c.rect(52,51,4,3,'K');c.rect(45,64,29,11,'G');x=18+round(20*min(1,t*1.5));c.rect(x,8,29,34,'N');c.rect(x+2,10,25,30,'W');c.rect(x+5,13,19,4,'M');poly(c,[(x+6,30),(x+12,21),(x+18,30)],'Y');c.rect(x+19,22,5,7,'R');line(c,[(x+21,29),(x+20,35)],'H',1);line(c,[(28,68),(35,50),(x+5,38)],'S',5);c.outline();return c


def frame_introduce(f,n):
    c=Canvas();t=f/n
    # A central person introduces two people who are meeting for the first time.
    for i,(x,skin,hair,shirt) in enumerate(((15,'S','H','B'),(40,'E','h','P'),(65,'S','A','G'))):
        c.rect(x-9,24,18,22,skin);c.rect(x-9,24,18,5,hair);c.rect(x-6,33,3,3,'K');c.rect(x+3,33,3,3,'K');line(c,[(x-4,41),(x,43),(x+4,41)],'K',1);c.rect(x-11,46,22,27,shirt)
    d=round(3*sin(t*2*pi));line(c,[(32,49),(26,44),(23,38+d)],'E',5);line(c,[(48,49),(54,44),(57,38-d)],'E',5);poly(c,[(27,5),(53,5),(57,10),(57,16),(50,20),(43,20),(40,25),(37,20),(27,20)],'W');c.rect(32,10,19,3,'B');c.outline();return c


def frame_allow(f,n):
    c=Canvas();t=f/n
    # An authorized gate opens to permit a person to enter.
    c.rect(5,5,70,69,'L');c.rect(8,12,15,55,'N');c.rect(57,12,15,55,'N');c.rect(8,12,15,5,'D');c.rect(57,12,15,5,'D');c.rect(5,67,70,7,'T');a=min(1,t*1.5)*pi/2;w=round(35*cos(a));poly(c,[(23,25),(23+w,25),(23+w,47),(23,47)],'R');c.rect(61,17,7,7,'G' if t>.35 else 'R');x=32;y=40+round(8*(1-min(1,t*1.4)));c.rect(x-6,y-10,13,13,'S');c.rect(x-6,y-10,13,4,'H');c.rect(x-8,y+3,17,14,'B');c.rect(x-5,y+17,5,8,'D');c.rect(x+2,y+17,5,8,'D');c.outline();return c


def frame_let(f,n):
    c=Canvas();t=f/n
    # An open hand releases a butterfly and lets it fly freely.
    poly(c,[(7,61),(16,47),(25,43),(32,46),(35,57),(44,47),(53,45),(62,49),(60,56),(48,69),(26,75),(7,70)],'S');line(c,[(15,63),(26,60),(34,64)],'s',2)
    u=min(1,t*1.4);x=36+round(22*u);y=41-round(22*u);d=round(4*sin(t*8*pi));poly(c,[(x,y),(x-13,y-12-d),(x-20,y-8-d),(x-16,y+5),(x-5,y+9)],'P');poly(c,[(x,y),(x+13,y-12-d),(x+18,y-8-d),(x+16,y+5),(x+5,y+9)],'M');c.rect(x-2,y-6,4,14,'D');line(c,[(x-1,y-6),(x-6,y-12)],'D',1);line(c,[(x+1,y-6),(x+6,y-12)],'D',1);c.outline();return c


def frame_belong(f,n):
    c=Canvas();t=f/n
    # A named personal possession is linked to its owner by a matching badge colour.
    c.rect(9,12,27,28,'E');c.rect(9,12,27,7,'h');c.rect(15,24,5,4,'K');c.rect(26,24,5,4,'K');c.rect(5,40,35,34,'B');c.rect(12,46,12,10,'Y');c.rect(15,49,6,3,'D');poly(c,[(49,30),(69,30),(75,43),(75,73),(44,73),(44,43)],'G');c.rect(52,22,14,9,'g');c.rect(50,49,19,16,'g');c.rect(62,34,10,10,'Y');c.rect(65,37,4,3,'D');d=round(3*sin(t*2*pi));line(c,[(25,51),(35,51),(48+d,39),(62,39)],'O',2);c.outline();return c

ACTIONS_SOCIAL_PARTICIPATION={
 'join':(frame_join,'A new participant moves into a vacant position among a group of friends.'),
 'participate':(frame_participate,'Each member contributes a piece to a shared group project.'),
 'attend':(frame_attend,'An audience member arrives and takes a seat at an organized lecture.'),
 'invite':(frame_invite,'One person offers an illustrated party invitation to a prospective guest.'),
 'introduce':(frame_introduce,'A central person introduces two people to one another.'),
 'allow':(frame_allow,'An authorized gate opens to permit entry.'),
 'let':(frame_let,'An open hand releases a butterfly and lets it fly freely.'),
 'belong':(frame_belong,'Matching badges link a personal bag to its owner, using the possession sense.'),
}
