"""Individual athletics and racing scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_athlete(f,n):
    c=Canvas();t=f/n
    # A track-and-field athlete prepares to throw a javelin.
    c.rect(6,68,68,6,'G');c.rect(29,10,14,15,'E');c.rect(29,10,14,5,'h');c.rect(25,25,22,22,'B');c.rect(31,30,10,9,'W');c.rect(34,32,4,5,'D');c.rect(27,47,18,8,'D');line(c,[(31,54),(17,60),(10,68)],'E',5);line(c,[(40,54),(51,63),(63,68)],'E',5);c.rect(7,67,13,5,'W');c.rect(58,67,13,5,'W');d=round(4*sin(t*2*pi));line(c,[(43,28),(51,17),(39,12+d)],'E',5);line(c,[(27,28),(18,39),(11,32)],'E',4);line(c,[(8,20+d),(69,5+d)],'N',3);poly(c,[(69,5+d),(60,4+d),(62,9+d)],'D');c.outline();return c


def frame_runner(f,n):
    c=Canvas();t=f/n
    # A single runner has alternating strides and visible running shoes.
    p=sin(t*2*pi);q=cos(t*2*pi);c.rect(38,9,15,15,'S');c.rect(38,9,15,5,'A');c.rect(49,16,2,2,'D');poly(c,[(35,24),(49,26),(44,46),(28,44)],'R');c.rect(29,43,16,10,'D');line(c,[(34,52),(34+round(13*p),61),(34+round(22*p),70-round(6*max(0,q)))],'S',6);line(c,[(42,52),(42-round(13*p),61),(42-round(22*p),70-round(6*max(0,-q)))],'S',6);c.rect(30+round(22*p),68-round(6*max(0,q)),11,5,'B');c.rect(38-round(22*p),68-round(6*max(0,-q)),11,5,'B');line(c,[(45,28),(46-round(12*p),38),(56-round(12*p),31)],'S',5);line(c,[(34,27),(24+round(11*p),35),(29+round(11*p),24)],'S',5);c.rect(5,74,70,2,'N');c.outline();return c


def frame_running(f,n):
    c=Canvas();t=f/n
    # A side-view runner travels across a track in a running gait.
    p=sin(t*6*pi);x=18+round(32*t);c.rect(5,56,70,18,'R');c.rect(5,57,70,2,'W');c.rect(5,71,70,2,'W');c.rect(x,14,11,12,'E');c.rect(x,14,11,4,'H');poly(c,[(x-3,26),(x+11,26),(x+7,44),(x-7,44)],'Y');line(c,[(x-2,44),(x-5+round(8*p),53),(x-10+round(9*p),63)],'D',5);line(c,[(x+6,44),(x+11-round(8*p),53),(x+14-round(8*p),63)],'D',5);line(c,[(x+8,28),(x+14-round(7*p),36),(x+18-round(7*p),28)],'E',4);line(c,[(x-3,28),(x-9+round(7*p),36),(x-5+round(7*p),42)],'E',4);c.outline();return c


def frame_track(f,n):
    c=Canvas();t=f/n
    # A top-down athletics track has four parallel oval lanes surrounding a field.
    for rx,ry,col in ((35,31,'R'),(31,27,'W'),(30,26,'R'),(25,21,'W'),(24,20,'R'),(19,15,'W'),(18,14,'G')):
        poly(c,[(40+round(rx*cos(a*pi/40)),40+round(ry*sin(a*pi/40))) for a in range(80)],col)
    a=t*2*pi;x=40+round(27*cos(a));y=40+round(23*sin(a));c.rect(x-2,y-2,5,5,'B');line(c,[(40,7),(40,25)],'Y',2);c.outline();return c


def frame_race(f,n):
    c=Canvas();t=f/n
    # Three runners move along parallel lanes toward a shared finish line.
    c.rect(5,8,70,65,'R')
    for y in (10,30,50,71):c.rect(5,y,70,2,'W')
    for y in range(9,72,6):c.rect(69,y,5,3,'D')
    for i,(y,col) in enumerate(((20,'B'),(40,'G'),(60,'P'))):
        x=14+round((46-i*8)*min(1,t*1.25));p=round(4*sin(t*8*pi+i));c.rect(x,y-8,6,6,'S');c.rect(x-2,y-2,9,8,col);line(c,[(x+1,y+5),(x-3+p,y+10)],'D',2);line(c,[(x+5,y+5),(x+9-p,y+10)],'D',2);line(c,[(x+5,y),(x+10-p,y-3)],'S',2)
    c.outline();return c


def frame_racing(f,n):
    c=Canvas();t=f/n
    # Racing cars approach a chequered finish across a marked motor-racing circuit.
    c.rect(5,5,70,69,'G');c.rect(5,12,70,52,'N');c.rect(5,12,70,3,'W');c.rect(5,61,70,3,'W')
    for x in range(7,70,12):c.rect(x,36,6,2,'W')
    for j in range(8):
        for i in range(2):c.rect(66+i*4,15+j*6,4,6,'D' if (i+j)%2 else 'W')
    for i,(y,col) in enumerate(((24,'R'),(47,'B'))):
        x=9+round((37-i*9)*min(1,t*1.25));poly(c,[(x,y-6),(x+12,y-6),(x+21,y-2),(x+21,y+3),(x+12,y+7),(x,y+7)],col);c.rect(x+7,y-4,7,9,'C');c.rect(x+2,y-9,6,4,'D');c.rect(x+15,y-9,5,4,'D');c.rect(x+2,y+7,6,4,'D');c.rect(x+15,y+7,5,4,'D')
    c.outline();return c


def frame_compete(f,n):
    c=Canvas();t=f/n
    # Two opposing teams pull the same rope in a tug-of-war contest.
    d=round(5*sin(t*2*pi));c.rect(5,70,70,4,'G');line(c,[(17,43),(63,43)],'H',3);c.rect(38+d,39,4,10,'R');c.rect(39,59,2,12,'W')
    for x,s,col,hair in ((15,-1,'B','H'),(65,1,'R','h')):
        xx=x+d;c.rect(xx-5,16,11,12,'S');c.rect(xx-5,16,11,4,hair);poly(c,[(xx-7,28),(xx+7,28),(xx+9*s,51),(xx-6,51)],col);line(c,[(xx-3,51),(xx+10*s,61),(xx+14*s,68)],'D',5);line(c,[(xx+4,51),(xx-8*s,63),(xx-11*s,68)],'D',5);line(c,[(xx-4*s,31),(xx-10*s,39),(xx-13*s,43)],'S',4)
    c.outline();return c


def frame_competitor(f,n):
    c=Canvas();t=f/n
    # One identified participant stands among three numbered competition entrants.
    from pixel_time_relative_days import digit
    for i,(x,col,hair) in enumerate(((16,'B','H'),(40,'G','h'),(64,'P','A'))):
        c.rect(x-6,14,13,14,'E');c.rect(x-6,14,13,5,hair);c.rect(x-9,28,19,23,col);c.rect(x-5,34,11,11,'W');digit(c,x-1,36,i+1,'D',1);c.rect(x-6,51,5,17,'D');c.rect(x+2,51,5,17,'D')
    d=round(2*sin(t*2*pi));line(c,[(29,9+d),(51,9+d),(51,73),(29,73),(29,9+d)],'O',2);c.outline();return c

FREE_ATHLETICS={
 'athlete':(frame_athlete,'A numbered track-and-field athlete prepares a javelin throw.'),
 'runner':(frame_runner,'A single prominent runner demonstrates an alternating running stride.'),
 'running':(frame_running,'A runner travels across a marked athletics track.'),
 'track':(frame_track,'A runner circulates around the lanes of an oval athletics track.'),
 'race':(frame_race,'Three runners race toward the same finish line.'),
 'racing':(frame_racing,'Two racing cars approach a chequered motor-racing finish.'),
 'compete':(frame_compete,'Two opponents compete in a tug-of-war contest.'),
 'competitor':(frame_competitor,'One numbered competition entrant is selected among three participants.'),
}
