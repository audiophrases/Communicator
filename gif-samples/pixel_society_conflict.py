"""Individual, non-graphic conflict and peace vocabulary scenes. Pending review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_peace(f,n):
    c=Canvas();t=f/n
    for x,col,skin,hair in ((16,'B','E','h'),(64,'G','S','H')):
        c.rect(x-8,20,17,19,skin);c.rect(x-8,20,17,5,hair);c.rect(x-11,39,23,23,col);c.rect(x-8,62,7,11,'D');c.rect(x+2,62,7,11,'D')
    u=min(1,t*1.35);d=round(11*u);line(c,[(25,43),(30,49),(28+d,47)],'E',5);line(c,[(55,43),(50,49),(52-d,47)],'S',5)
    if u>.95:c.rect(37,44,7,6,'E');c.rect(40,45,5,4,'S')
    poly(c,[(29,15),(35,9),(41,15),(47,9),(53,15),(41,26)],'W');c.outline();return c


def frame_fight(f,n):
    c=Canvas();t=f/n
    for x,col,skin in ((20,'B','E'),(60,'P','S')):
        c.rect(x-8,12,17,18,skin);c.rect(x-8,12,17,5,'H');c.rect(x-11,30,23,25,col);c.rect(x-8,55,7,17,'D');c.rect(x+2,55,7,17,'D');c.rect(x-4,24,9,2,'H')
    d=round(6*sin(t*4*pi));line(c,[(29,34),(34,31),(37+d,36)],'E',5);line(c,[(51,34),(46,31),(43-d,39)],'S',5);line(c,[(12,35),(9,45),(14,48)],'E',4);line(c,[(68,35),(71,45),(66,48)],'S',4);c.outline();return c


def frame_fighting(f,n):
    c=Canvas();t=f/n;c.rect(6,7,68,66,'L');d=round(4*sin(t*4*pi))
    for x,col,skin,s in ((23+d,'B','E',1),(57-d,'R','S',-1)):
        c.rect(x-7,17,15,16,skin);c.rect(x-7,17,15,5,'H');c.rect(x-9,33,19,21,col);line(c,[(x-4,54),(x-8,62),(x-11,72)],'D',5);line(c,[(x+4,54),(x+8,62),(x+11,72)],'D',5);line(c,[(x+s*8,37),(x+s*13,29),(x+s*15,37)],skin,5);line(c,[(x-s*8,37),(x-s*10,44)],skin,4)
    c.outline();return c


def frame_attack(f,n):
    c=Canvas();t=f/n;c.rect(58,9,5,64,'T');c.rect(69,9,5,64,'T');c.rect(58,23,16,4,'T');c.rect(58,48,16,4,'T');d=round(7*sin(t*pi));x=10+d;c.rect(x,40,24,15,'H');c.rect(x+20,29,17,20,'T');poly(c,[(x+21,30),(x+24,18),(x+29,31)],'H');poly(c,[(x+30,30),(x+34,20),(x+37,32)],'H');c.rect(x+30,35,3,3,'K');c.rect(x+34,41,7,5,'D');line(c,[(x+3,42),(x-4,35),(x-4,28)],'H',4);line(c,[(x+6,53),(x+3,65),(x+10,69)],'H',4);line(c,[(x+19,53),(x+28,59),(x+35,59)],'H',4);c.outline();return c


def frame_violent(f,n):
    c=Canvas();t=f/n;c.rect(9,39,62,7,'T');c.rect(13,46,5,27,'H');c.rect(62,46,5,27,'H');u=min(1,t*1.35);a=round(14*u);poly(c,[(15,7+a),(30,9+a),(34,20+a),(20,25+a)],'E');poly(c,[(19,17+a),(40,17+a),(45,24+a),(39,32+a),(22,30+a)],'E')
    if u<.8:c.rect(38,28,21,11,'C');c.rect(41,24,15,5,'C')
    else:
        for x,y in ((35,33),(46,31),(57,34),(61,27)):poly(c,[(x,y),(x+5,y-3),(x+7,y+3)],'C')
        line(c,[(32,35),(29,29)],'O',2);line(c,[(61,23),(66,18)],'O',2)
    c.outline();return c


def frame_war(f,n):
    c=Canvas();t=f/n;c.rect(5,53,70,20,'T');c.rect(8,28,20,25,'N');poly(c,[(8,28),(16,19),(20,23),(28,19),(28,28)],'D');c.rect(12,35,5,8,'K');c.rect(20,41,5,12,'K');c.rect(47,30,25,23,'N');poly(c,[(47,30),(54,17),(58,25),(66,20),(72,30)],'D');c.rect(51,37,5,7,'K');c.rect(63,40,5,13,'K');poly(c,[(25,53),(34,45),(42,49),(47,53)],'D')
    for i in range(3):
        y=31-7*i-round(3*t);x=38+round(4*sin(t*2*pi+i));poly(c,[(x-6,y),(x-4,y-5),(x+4,y-5),(x+8,y),(x+5,y+5),(x-5,y+5)],'n')
    c.rect(13,63,54,3,'H');c.outline();return c


def frame_battle(f,n):
    c=Canvas();t=f/n;c.rect(6,7,68,66,'L');c.rect(7,33,66,14,'T');d=round(7*sin(t*pi))
    for i in range(3):
        y=16+i*20
        for x,col,s in ((15+d,'B',1),(65-d,'R',-1)):
            c.rect(x-4,y,9,9,'N');c.rect(x-6,y+9,13,10,col);c.rect(x+s*7-1,y+4,3,13,'D')
    line(c,[(40,9),(40,71)],'W',1);c.outline();return c


def frame_army(f,n):
    c=Canvas();t=f/n;p=round(2*sin(t*6*pi))
    for y in (8,39):
        for x in (15,40,65):
            c.rect(x-5,y,11,11,'E');c.rect(x-6,y,13,4,'g');c.rect(x-7,y+11,15,12,'G');line(c,[(x-4,y+23),(x-4+p,y+32)],'D',3);line(c,[(x+4,y+23),(x+4-p,y+32)],'D',3)
    c.outline();return c


def frame_soldier(f,n):
    c=Canvas();t=f/n;c.rect(28,10,24,23,'E');poly(c,[(25,16),(27,9),(35,5),(46,5),(53,10),(55,16)],'G');c.rect(26,16,28,4,'g');c.rect(33,24,3,3,'D');c.rect(44,24,3,3,'D');c.rect(36,29,8,2,'H');c.rect(24,33,32,28,'G');c.rect(24,52,32,5,'g');c.rect(36,52,8,5,'T');c.rect(27,61,11,12,'D');c.rect(42,61,11,12,'D');c.rect(29,38,10,7,'g');c.rect(43,38,10,7,'g');d=round(3*sin(t*2*pi));line(c,[(24,38),(17,48),(18,58)],'G',7);line(c,[(56,38),(63,29),(57,17+d)],'G',7);c.rect(54,13+d,8,6,'E');c.outline();return c

SOCIETY_CONFLICT={
 'peace':(frame_peace,'Two people reconcile and shake hands.'),
 'fight':(frame_fight,'A fictional non-graphic physical confrontation.'),
 'fighting':(frame_fighting,'Two fictional people struggle in a non-graphic confrontation.'),
 'attack':(frame_attack,'A dog lunges toward a protective barrier.'),
 'violent':(frame_violent,'A forceful destructive action breaks an object.'),
 'war':(frame_war,'A fictional town shows damage associated with war.'),
 'battle':(frame_battle,'Opposing fictional formations face one another in a schematic field.'),
 'army':(frame_army,'A group of uniformed personnel marches in formation.'),
 'soldier':(frame_soldier,'One uniformed soldier raises a hand in salute.'),
}
