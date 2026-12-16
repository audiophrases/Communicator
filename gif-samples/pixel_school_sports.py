"""Individually authored sports vocabulary. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ball(f,n):
    c=Canvas();t=f/n
    # A colourful round playground ball rotates, showing its curved panels.
    x,y,r=40,39,30
    poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],'B')
    pts=[]
    for i in range(17):
        a=-pi/2+i*pi/16;pts.append((40+round(17*cos(a)*sin(t*2*pi)),39+round(29*sin(a))))
    line(c,pts,'Y',6)
    pts=[(40+round(29*cos(i*pi/16)),39+round(9*sin(i*pi/16)*cos(t*2*pi))) for i in range(33)]
    line(c,pts,'R',5);c.rect(23,20,8,4,'W');c.rect(20,25,4,5,'C')
    c.outline();return c


def frame_football(f,n):
    c=Canvas();t=f/n
    # Association football: a player kicks a patterned ball toward a net.
    c.rect(5,68,70,6,'G');line(c,[(49,18),(73,18),(73,67)],'N',4);line(c,[(49,18),(49,67)],'N',3)
    for y in range(24,67,8):line(c,[(51,y),(71,y)],'N',1)
    for x in (56,64):line(c,[(x,20),(x,67)],'N',1)
    c.rect(12,9,17,18,'E');c.rect(12,9,17,5,'h');c.rect(24,19,3,3,'K');c.rect(10,27,21,23,'R');c.rect(10,46,21,8,'W')
    d=round(8*sin(t*pi));line(c,[(15,53),(11,61),(11,67)],'E',5);line(c,[(26,53),(33,58-d),(41,62-d)],'E',5);c.rect(7,65,11,4,'D');c.rect(38,59-d,9,5,'D')
    line(c,[(12,31),(6,40),(10,46)],'E',4);line(c,[(29,31),(37,37),(41,30)],'E',4)
    x=39+round(25*min(1,max(0,(t-.2)*1.6)));y=60-round(13*sin(t*pi));r=7
    poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*sin(i*pi/8))) for i in range(16)],'W');poly(c,[(x-3,y-2),(x+1,y-4),(x+4,y),(x+1,y+4),(x-3,y+3)],'D');c.rect(x-6,y-2,2,4,'D');c.outline();return c


def frame_tennis(f,n):
    c=Canvas();t=f/n
    # A tennis racket meets a yellow tennis ball above a court line.
    c.rect(5,65,70,9,'G');line(c,[(6,69),(74,69)],'W',2)
    x,y=48,25
    pts=[(x+round(20*cos(i*pi/16)),y+round(22*sin(i*pi/16))) for i in range(33)]
    line(c,pts,'B',5)
    for xx in range(33,65,7):
        h=round(20*(max(0,1-((xx-x)/18)**2))**.5);line(c,[(xx,y-h),(xx,y+h)],'N',1)
    for yy in range(9,43,7):
        w=round(18*(max(0,1-((yy-y)/20)**2))**.5);line(c,[(x-w,yy),(x+w,yy)],'N',1)
    line(c,[(42,46),(26,65)],'B',6);line(c,[(29,61),(20,72)],'D',8)
    bx=9+round(25*sin(t*pi));by=20+round(7*sin(t*2*pi));poly(c,[(bx+round(7*cos(i*pi/8)),by+round(7*sin(i*pi/8))) for i in range(16)],'Y');line(c,[(bx-5,by-4),(bx-1,by),(bx-2,by+5)],'W',2);c.outline();return c


def frame_swimming(f,n):
    c=Canvas();t=f/n
    # A swimmer performs a front-crawl stroke in a marked pool lane.
    c.rect(5,20,70,54,'C');c.rect(5,20,70,5,'B');c.rect(5,70,70,4,'B')
    for i in range(8):c.rect(6+i*9,26,6,3,'W');c.rect(6+i*9,63,6,3,'W')
    poly(c,[(20,44),(37,39),(52,43),(58,51),(42,57),(23,53)],'E');poly(c,[(19,45),(34,42),(36,55),(20,53)],'B')
    c.rect(55,37,15,16,'E');poly(c,[(54,37),(60,32),(69,34),(72,42),(55,44)],'P');c.rect(61,44,8,3,'D')
    a=t*2*pi;line(c,[(47,45),(47+round(16*cos(a)),32+round(7*sin(a))),(47+round(23*cos(a)),39+round(10*sin(a)) )],'E',5)
    d=round(4*sin(a));line(c,[(23,47),(13,42+d),(6,47+d)],'E',4);line(c,[(23,52),(13,55-d),(6,51-d)],'E',4)
    for i in range(4):x=12+i*16;y=59+round(2*sin(a+i));c.rect(x,y,10,2,'W')
    c.outline();return c


def frame_team(f,n):
    c=Canvas();t=f/n
    # Players wear matching uniforms and gather their hands in a team huddle.
    for i,(x,y) in enumerate(((15,12),(40,7),(65,12),(20,44),(60,44))):
        skin=('E','S','S','E','S')[i];c.rect(x-7,y,15,15,skin);c.rect(x-7,y,15,5,('h','H','A','h','H')[i]);c.rect(x-4,y+8,3,3,'K');c.rect(x+3,y+8,3,3,'K');c.rect(x-10,y+15,21,18,'B');c.rect(x-10,y+17,21,4,'W')
    d=round(5*(1-min(1,t*1.7)))
    for x,y,skin in ((25,34,'E'),(40,34,'S'),(55,34,'S'),(29,60,'E'),(51,60,'S')):line(c,[(x,y),(40+(x-40)*d//10,46+(y-46)*d//10)],skin,5)
    c.rect(36,43,9,7,'Y');c.outline();return c


def frame_player(f,n):
    c=Canvas();t=f/n
    # A numbered sports player prepares to play, with a ball at their feet.
    c.rect(29,5,23,23,'S');c.rect(29,5,23,6,'H');c.rect(34,17,4,4,'K');c.rect(45,17,4,4,'K')
    poly(c,[(29,28),(51,28),(62,37),(55,47),(51,43),(51,56),(29,56),(29,43),(25,47),(18,37)],'G');c.rect(29,53,22,10,'D');c.rect(32,32,16,16,'W');line(c,[(36,35),(45,35),(39,45)],'G',3)
    line(c,[(20,39),(14,48)],'S',5);line(c,[(60,39),(65,48)],'S',5)
    line(c,[(34,63),(33,71)],'S',5);line(c,[(46,63),(47,71)],'S',5);c.rect(28,71,12,5,'D');c.rect(43,71,12,5,'D')
    x=65+round(3*sin(t*2*pi));y=68;poly(c,[(x+round(7*cos(i*pi/8)),y+round(7*sin(i*pi/8))) for i in range(16)],'W');c.rect(x-2,y-2,5,5,'D');c.outline();return c


def frame_match(f,n):
    c=Canvas();t=f/n
    # Two opposing teams contest a match beneath a scoreboard.
    c.rect(15,5,50,17,'D');c.rect(19,8,18,11,'B');c.rect(43,8,18,11,'R');c.rect(38,11,3,3,'W');c.rect(38,16,3,2,'W');c.rect(24,10,3,7,'W');c.rect(48,10,7,7,'W');c.rect(50,12,3,3,'R')
    c.rect(5,27,70,47,'G');line(c,[(40,28),(40,73)],'W',1);line(c,[(6,29),(74,29),(74,72),(6,72),(6,29)],'W',1)
    for i,(x,y,col) in enumerate(((17,39,'B'),(25,60,'B'),(35,47,'B'),(63,39,'R'),(55,60,'R'),(45,47,'R'))):
        d=round(3*sin(t*2*pi+i));c.rect(x-3+d,y-5,7,7,'S');c.rect(x-5+d,y+2,11,9,col);c.rect(x-4+d,y+11,3,6,'D');c.rect(x+2+d,y+11,3,6,'D')
    x=40+round(11*sin(t*2*pi));c.rect(x-3,53,7,7,'W');c.rect(x,55,2,2,'D');c.outline();return c


def frame_score(f,n):
    c=Canvas();t=f/n
    # A ball crosses the goal line and the scoreboard increases by one.
    c.rect(17,5,46,17,'D');c.rect(20,8,18,11,'B');c.rect(42,8,18,11,'R');c.rect(39,11,2,5,'W')
    if t<.58:c.rect(25,10,8,7,'W');c.rect(27,12,4,3,'B')
    else:line(c,[(26,12),(30,10),(30,17)],'W',2)
    c.rect(47,10,8,7,'W');c.rect(49,12,4,3,'R')
    c.rect(5,65,70,8,'G');line(c,[(42,30),(72,30),(72,65)],'N',4);line(c,[(42,30),(42,65)],'N',4)
    for x in (49,57,65):line(c,[(x,31),(x,64)],'N',1)
    for y in (38,46,54,62):line(c,[(44,y),(71,y)],'N',1)
    x=12+round(44*min(1,t*1.5));y=60-round(12*sin(t*pi));poly(c,[(x+round(7*cos(i*pi/8)),y+round(7*sin(i*pi/8))) for i in range(16)],'W');c.rect(x-2,y-2,5,5,'D')
    if t>.7:line(c,[(8,37),(14,43),(25,31)],'Y',4)
    c.outline();return c

SCHOOL_SPORTS={
 'ball':(frame_ball,'A round playground ball rotates to reveal its colourful curved panels.'),
 'football':(frame_football,'An association football player kicks a patterned ball toward a goal.'),
 'tennis':(frame_tennis,'A stringed tennis racket meets a yellow tennis ball above a court.'),
 'swimming':(frame_swimming,'A swimmer performs a front-crawl stroke in a marked pool lane.'),
 'team':(frame_team,'Players wearing matching uniforms gather their hands in a team huddle.'),
 'player':(frame_player,'A numbered sports player stands ready with a ball at their feet.'),
 'match':(frame_match,'Two opposing teams contest a match beneath a scoreboard.'),
 'score':(frame_score,'A ball crosses the goal line and the scoreboard increases by one; score a goal sense.'),
}
