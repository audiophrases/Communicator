"""Individual semantic scenes for probability, certainty and near completion. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_almost(f,n):
    c=Canvas();t=f/n
    # A nearly completed jigsaw has just one empty space; its last piece approaches but never enters.
    c.rect(6,17,49,56,'T');c.rect(10,21,41,48,'L')
    for x,y,col in ((11,22,'B'),(31,22,'R'),(11,45,'G')):
        c.rect(x,y,19,21,col);c.rect(x+6,y+5,7,5,'C' if col=='B' else 'Y')
    c.rect(31,45,19,21,'D');c.rect(29,52,5,7,'D')
    x=57-round(4*t);y=10+round(22*t);c.rect(x,y,19,21,'P');c.rect(x-4,y+7,5,7,'P')
    c.outline();return c


def frame_nearly(f,n):
    c=Canvas();t=f/n
    # A runner approaches but does not yet cross a finish line.
    c.rect(5,58,70,16,'T');c.rect(5,69,70,2,'W');c.rect(66,8,4,50,'D')
    for i in range(3):
        for j in range(3):c.rect(48+i*6,10+j*6,6,6,'K' if (i+j)%2==0 else 'W')
    x=20+round(25*t);y=16
    c.rect(x-6,y,13,13,'S');c.rect(x-6,y,13,4,'H');c.rect(x+2,y+7,3,3,'K');c.rect(x-7,y+13,15,17,'B')
    d=round(8*sin(t*4*pi));line(c,[(x-3,46),(x-7+d,53),(x-12+d,63)],'D',5);line(c,[(x+4,46),(x+8-d,52),(x+12-d,63)],'D',5)
    line(c,[(x+6,32),(x+13,38),(x+16,31)],'S',4);line(c,[(x-5,33),(x-13,39)],'S',4)
    c.outline();return c


def frame_hardly(f,n):
    c=Canvas();t=f/n
    # A nearly empty battery provides barely enough power for a dim bulb.
    c.rect(9,43,48,25,'D');c.rect(57,49,6,13,'N');c.rect(13,47,40,17,'W');c.rect(14,48,4,15,'R')
    line(c,[(13,43),(13,20),(31,20)],'D',3);line(c,[(52,43),(52,29),(43,29)],'D',3)
    col='Y' if f%5==0 else 'N';poly(c,[(28,8),(39,8),(46,15),(46,23),(39,29),(39,34),(28,34),(28,29),(22,23),(22,15)],col)
    c.rect(28,34,11,6,'D');c.rect(31,40,5,3,'n')
    c.outline();return c


def frame_perhaps(f,n):
    c=Canvas();t=f/n
    # An undecided person considers two possible destinations at a fork.
    line(c,[(40,73),(40,47),(15,23)],'T',9);line(c,[(40,47),(65,23)],'T',9)
    c.rect(5,9,20,13,'B');poly(c,[(5,9),(15,2),(25,9)],'R');c.rect(57,6,17,17,'G');c.rect(62,23,6,7,'H')
    c.rect(34,45,13,12,'S');c.rect(34,45,13,4,'H');c.rect(32,57,17,14,'P')
    d=round(5*sin(t*2*pi));line(c,[(34,18+d),(34,14+d),(39,10+d),(45,10+d),(49,14+d),(49,19+d),(42,25+d),(42,29+d)],'P',3);c.rect(40,34+d,5,5,'P')
    c.outline();return c


def frame_possibly(f,n):
    c=Canvas();t=f/n
    # A coin flips between two equally possible outcomes.
    c.rect(5,58,70,15,'T');c.rect(9,62,27,7,'B');c.rect(44,62,27,7,'R')
    y=32-round(16*sin(pi*t));w=max(3,round(16*abs(cos(t*4*pi))))
    poly(c,[(40-w,y-12),(40-w//2,y-17),(40+w//2,y-17),(40+w,y-12),(40+w,y+12),(40+w//2,y+17),(40-w//2,y+17),(40-w,y+12)],'Y')
    if w>8:
        if cos(t*4*pi)>0:c.rect(37,y-9,6,18,'O')
        else:line(c,[(32,y-7),(48,y+7)],'O',3)
    line(c,[(20,50),(20,41)],'B',2);line(c,[(60,50),(60,41)],'R',2)
    c.outline();return c


def frame_certainly(f,n):
    c=Canvas();t=f/n
    # A matching key opens a lock, confirming a known result.
    c.rect(45,34,28,34,'Y');line(c,[(50,34),(50,20),(56,13),(65,13),(70,20),(70,34)],'D',5);c.rect(57,46,5,11,'K')
    x=9+round(27*min(1,t*2));c.rect(x,43,14,14,'N');c.rect(x+4,47,6,6,'W');c.rect(x+14,48,19,5,'N');c.rect(x+25,52,5,5,'N')
    if t>.5:line(c,[(50,7),(56,13),(70,2)],'G',4)
    c.outline();return c


def frame_definitely(f,n):
    c=Canvas();t=f/n
    # A final choice is confirmed with a solid stamp on a ballot.
    c.rect(8,12,52,61,'W');c.rect(8,12,52,6,'B')
    for y in (25,42,59):c.rect(16,y,10,10,'N');c.rect(32,y+3,20,3,'D')
    y=6+round(23*min(1,t*2));c.rect(47,y,22,10,'T');c.rect(53,y-5,10,8,'H');c.rect(43,y+10,30,7,'D')
    if t>.5:line(c,[(17,45),(21,49),(28,40)],'G',3)
    c.outline();return c


def frame_surely(f,n):
    c=Canvas();t=f/n
    # Dark rain clouds and falling droplets support a confident prediction of rain.
    poly(c,[(9,31),(9,20),(18,13),(30,14),(37,5),(51,7),(58,17),(68,17),(75,25),(72,36),(16,36)],'N')
    for i in range(6):
        x=14+i*10;y=40+int((t*28+i*7)%29);line(c,[(x,y),(x-3,y+6)],'B',3)
    c.rect(58,59,17,15,'G');line(c,[(61,66),(65,70),(73,61)],'W',3)
    c.outline();return c

PROBABILITY={
 'almost':(frame_almost,'A jigsaw is almost complete, with its last piece still outside.'),
 'nearly':(frame_nearly,'A runner is nearly at the finish line, but has not crossed it.'),
 'hardly':(frame_hardly,'A depleted battery has barely enough energy for a dim bulb.'),
 'perhaps':(frame_perhaps,'A person hesitates between two possible destinations.'),
 'possibly':(frame_possibly,'A flipping coin illustrates two possible outcomes.'),
 'certainly':(frame_certainly,'A matching key confirms that a lock can be opened.'),
 'definitely':(frame_definitely,'A final decision is confirmed on a ballot.'),
 'surely':(frame_surely,'Visible rain clouds and droplets support a confident expectation.'),
}
