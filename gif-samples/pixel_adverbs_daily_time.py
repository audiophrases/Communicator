"""Individual semantic scenes for time, repetition and frequency. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_early(f,n):
    c=Canvas();t=f/n
    # A person arrives before a scheduled departure, comparing two clock faces.
    c.rect(5,5,70,69,'L');c.rect(5,63,70,11,'N')
    for x,col,hour in ((20,'G',8),(59,'D',9)):
        y=23
        for r,fill in ((16,col),(13,'W')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],fill)
        a=hour*pi/6-pi/2;line(c,[(x,y),(x+round(8*cos(a)),y+round(8*sin(a)))],'D',2);line(c,[(x,y),(x,y-11)],'D',1)
    x=12+round(8*min(1,t*1.6));c.rect(x-5,43,11,11,'S');c.rect(x-5,43,11,3,'H');c.rect(x-6,54,13,10,'B');c.rect(x-4,64,4,9,'D');c.rect(x+2,64,4,9,'D');c.rect(48,44,22,17,'B');c.rect(51,47,16,7,'C');c.rect(51,61,5,5,'D');c.rect(62,61,5,5,'D');c.outline();return c


def frame_late(f,n):
    c=Canvas();t=f/n
    # A late passenger runs after a bus that has already started leaving.
    c.rect(5,63,70,11,'N');c.rect(10,8,25,25,'D');c.rect(13,11,19,19,'W');line(c,[(22,20),(22,12)],'D',2);line(c,[(22,20),(29,25)],'R',2)
    x=43+round(7*t);c.rect(x,40,25,21,'Y');c.rect(x+3,43,19,8,'C');c.rect(x+3,58,6,7,'D');c.rect(x+16,58,6,7,'D');c.rect(x+21,54,4,4,'R')
    d=round(4*sin(t*8*pi));c.rect(16,35,12,12,'E');c.rect(16,35,12,4,'h');c.rect(14,47,16,13,'P');line(c,[(19,60),(11+d,69)],'D',4);line(c,[(26,60),(32-d,69)],'D',4);line(c,[(29,49),(37,44)],'E',4);line(c,[(13,49),(7,55)],'E',4);c.outline();return c


def frame_again(f,n):
    c=Canvas();t=f/n
    # A bouncing ball follows a closed repetition arrow, returning to its start.
    c.rect(9,65,62,5,'N');y=57-round(27*abs(sin(t*pi)));poly(c,[(40+round(10*cos(i*pi/16)),y+round(10*sin(i*pi/16))) for i in range(32)],'B');c.rect(35,y-5,5,4,'C')
    pts=[(40+round(29*cos(a*pi/24)),37+round(29*sin(a*pi/24))) for a in range(26,69)];line(c,pts,'O',3);x,y=pts[-1];poly(c,[(x,y),(x-10,y-2),(x-5,y+9)],'O');c.outline();return c


def frame_always(f,n):
    c=Canvas();t=f/n
    # Every day in a weekly calendar has the same completed routine.
    c.rect(6,7,68,66,'N');c.rect(9,10,62,60,'W');c.rect(9,10,62,10,'B');c.rect(17,5,4,10,'D');c.rect(59,5,4,10,'D')
    for i in range(7):
        x=13+(i%4)*14;y=25+(i//4)*21;c.rect(x,y,12,17,'L');line(c,[(x+2,y+8),(x+5,y+11),(x+10,y+4)],'G',2)
    i=min(6,int(t*7));x=13+(i%4)*14;y=25+(i//4)*21;line(c,[(x-1,y-1),(x+12,y-1),(x+12,y+17),(x-1,y+17),(x-1,y-1)],'O',1);c.outline();return c


def frame_never(f,n):
    c=Canvas();t=f/n
    # Repeated opportunities pass without a single occurrence.
    c.rect(6,9,68,62,'N');c.rect(9,12,62,56,'W');c.rect(9,12,62,10,'B')
    for i in range(6):
        x=15+(i%3)*20;y=27+(i//3)*19;c.rect(x,y,12,12,'L');line(c,[(x+2,y+2),(x+10,y+10)],'R',2);line(c,[(x+10,y+2),(x+2,y+10)],'R',2)
    d=round(2*sin(t*2*pi));line(c,[(30,66+d),(50,66+d)],'D',3);c.outline();return c


def frame_often(f,n):
    c=Canvas();t=f/n
    # Most opportunities in a series show the same recurring event, with occasional gaps.
    c.rect(6,9,68,62,'N');c.rect(9,12,62,56,'W');c.rect(9,12,62,10,'P')
    for i in range(8):
        x=14+(i%4)*14;y=29+(i//4)*19;c.rect(x,y,11,13,'L')
        if i not in (2,6):c.rect(x+2,y+2,7,9,'G');c.rect(x+3,y+3,5,3,'Y')
        else:c.rect(x+2,y+6,7,2,'N')
    i=min(7,int(t*8));x=14+(i%4)*14;y=29+(i//4)*19;c.rect(x,y+15,11,2,'O');c.outline();return c


def frame_sometimes(f,n):
    c=Canvas();t=f/n
    # A week includes some rainy days and some dry days, without a fixed pattern.
    c.rect(5,15,70,48,'N');c.rect(8,18,64,42,'L')
    for i in range(7):
        x=12+i*9;c.rect(x,23,7,30,'W')
        if i in (0,3,5):
            c.rect(x+1,28,5,5,'N');c.rect(x,31,7,3,'N');d=int((t*6+i)%6);c.rect(x+1,36+d,2,4,'B');c.rect(x+4,41-d,2,4,'C')
        else:c.rect(x+1,31,5,5,'Y');c.rect(x+2,37,3,2,'O')
    c.outline();return c


def frame_usually(f,n):
    c=Canvas();t=f/n
    # A usual morning routine occurs on most days, with one clearly visible exception.
    c.rect(6,6,68,68,'T');c.rect(9,9,62,62,'W');c.rect(9,9,62,10,'G')
    for i in range(7):
        x=13+(i%4)*14;y=25+(i//4)*21;c.rect(x,y,12,17,'L')
        if i!=5:
            c.rect(x+2,y+4,7,8,'B');c.rect(x+3,y+4,5,2,'T');line(c,[(x+9,y+6),(x+11,y+6),(x+11,y+10),(x+9,y+10)],'B',1)
        else:
            c.rect(x+2,y+4,8,8,'N');c.rect(x+3,y+5,6,6,'W');line(c,[(x+6,y+8),(x+6,y+5)],'D',1)
    d=round(2*sin(t*2*pi));line(c,[(12,65+d),(68,65+d)],'G',2);c.outline();return c

DAILY_TIME={
 'early':(frame_early,'A passenger arrives before the scheduled departure, shown by two different clock times.'),
 'late':(frame_late,'A passenger arrives after departure time and runs after a departing bus.'),
 'again':(frame_again,'A bouncing ball repeats its movement along a circular repetition arrow.'),
 'always':(frame_always,'Every day in a week shows the same completed routine.'),
 'never':(frame_never,'Every opportunity in a series is marked as not occurring.'),
 'often':(frame_often,'A recurring event occurs frequently, with occasional gaps.'),
 'sometimes':(frame_sometimes,'Rain occurs on some days but not others.'),
 'usually':(frame_usually,'A customary morning drink appears on most days with one exception.'),
}
