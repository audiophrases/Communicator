"""Individually authored contrast, exception and outcome scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_despite(f,n):
    c=Canvas();t=f/n
    # A runner continues despite heavy rain.
    poly(c,[(6,16),(14,7),(27,7),(34,13),(43,5),(54,8),(60,14),(70,14),(75,23),(66,28),(12,28)],'N')
    for i in range(7):
        x=8+i*10;y=30+int((t*27+i*5)%34);line(c,[(x,y),(x-3,y+6)],'B',2)
    x=25+round(22*t);y=29;c.rect(x-6,y,13,12,'S');c.rect(x-6,y,13,4,'H');c.rect(x-7,y+12,15,16,'R')
    d=round(6*sin(t*4*pi));line(c,[(x-3,57),(x-8+d,64),(x-12+d,73)],'D',5);line(c,[(x+4,57),(x+8-d,64),(x+12-d,73)],'D',5)
    line(c,[(x+6,44),(x+14,48),(x+16,40)],'S',4);line(c,[(x-6,43),(x-14,50)],'S',4)
    c.outline();return c


def frame_though(f,n):
    c=Canvas();t=f/n
    # A small plant flowers even though the ground around it is cracked and dry.
    c.rect(5,52,70,21,'T')
    for pts in [[(9,53),(17,60),(11,70)],[(24,53),(29,64),(23,72)],[(52,53),(48,62),(58,72)],[(69,53),(61,62),(72,69)]]:line(c,pts,'H',2)
    h=round(24*min(1,t*1.6));y=51-h;line(c,[(39,55),(39,y)],'G',4)
    poly(c,[(39,47),(26,39),(24,47),(39,51)],'g')
    poly(c,[(39,41),(50,33),(56,36),(39,46)],'G')
    for dx,dy in ((-6,0),(6,0),(0,-6),(0,6)):c.rect(35+dx,y-4+dy,9,9,'M')
    c.rect(36,y-3,7,7,'Y');c.outline();return c


def frame_unlike(f,n):
    c=Canvas();t=f/n
    # A fish swims in water whereas a bird flies in the air.
    c.rect(4,42,72,32,'B');line(c,[(4,42),(76,42)],'C',3)
    x=25+round(8*sin(t*2*pi));poly(c,[(x-12,57),(x-5,49),(x+8,49),(x+15,57),(x+8,65),(x-5,65)],'O');poly(c,[(x-12,57),(x-21,49),(x-21,65)],'Y');c.rect(x+7,53,4,4,'K')
    x=54;y=20;d=round(6*sin(t*4*pi));poly(c,[(x-13,y),(x-3,y-7),(x+8,y-4),(x+13,y+2),(x+6,y+9),(x-6,y+8)],'G')
    poly(c,[(x-4,y),(x-15,y-13+d),(x+4,y-5)],'g');poly(c,[(x+12,y),(x+20,y+3),(x+12,y+6)],'O');c.rect(x+5,y-3,3,3,'K')
    c.outline();return c


def frame_similarly(f,n):
    c=Canvas();t=f/n
    # Two distinct vehicles perform the same turning movement in parallel.
    for yy,col in ((8,'R'),(43,'B')):
        line(c,[(7,yy+22),(38,yy+22),(60,yy+5),(74,yy+5)],'N',10)
        x=15+round(41*t);y=yy+22-round(15*t)
        poly(c,[(x-10,y),(x-5,y-7),(x+6,y-7),(x+11,y),(x+14,y),(x+14,y+8),(x-10,y+8)],col)
        c.rect(x-3,y-5,8,4,'C');c.rect(x-7,y+6,5,5,'K');c.rect(x+7,y+6,5,5,'K')
    c.rect(32,36,16,2,'O');c.rect(32,40,16,2,'O');c.outline();return c


def frame_fortunately(f,n):
    c=Canvas();t=f/n
    # A falling flowerpot narrowly misses a pedestrian and lands safely behind them.
    c.rect(4,10,24,7,'T');c.rect(4,17,5,55,'H')
    p=min(1,t*1.5);x=18;y=18+round(40*p)
    poly(c,[(x-8,y),(x+8,y),(x+5,y+12),(x-5,y+12)],'O');c.rect(x-9,y,18,3,'o');line(c,[(x,y),(x,y-9)],'G',3)
    poly(c,[(x,y-4),(x-7,y-12),(x-9,y-7)],'G')
    x=40+round(15*t);c.rect(x-6,30,13,12,'S');c.rect(x-6,30,13,4,'H');c.rect(x-8,42,17,16,'B')
    d=round(3*sin(t*4*pi));line(c,[(x-4,58),(x-7+d,71)],'D',5);line(c,[(x+4,58),(x+7-d,71)],'D',5)
    if t>.7:line(c,[(48,12),(54,18),(67,5)],'G',3)
    c.outline();return c


def frame_unfortunately(f,n):
    c=Canvas();t=f/n
    # A carefully prepared picnic is interrupted by an unexpected rainstorm.
    c.rect(5,51,70,22,'G');poly(c,[(12,45),(64,45),(72,70),(8,70)],'W')
    for y in (50,60):
        for x in range(14,63,12):c.rect(x,y,6,6,'R')
    c.rect(22,40,21,15,'T');c.rect(22,38,21,5,'H');line(c,[(27,38),(27,32),(37,32),(37,38)],'H',2)
    if t>.25:
        poly(c,[(7,19),(15,10),(28,10),(35,15),(43,6),(55,10),(61,16),(73,16),(76,25),(11,28)],'N')
        for i in range(6):
            x=13+i*11;y=31+int((t*28+i*6)%20);line(c,[(x,y),(x-3,y+6)],'B',2)
    c.outline();return c


def frame_sadly(f,n):
    c=Canvas();t=f/n
    # A child looks sadly at a broken toy.
    poly(c,[(17,9),(38,9),(46,17),(46,33),(38,42),(17,42),(9,33),(9,17)],'S');c.rect(13,9,29,7,'H')
    line(c,[(16,23),(23,20)],'K',2);line(c,[(31,20),(38,23)],'K',2);c.rect(19,27,4,4,'K');c.rect(34,27,4,4,'K')
    line(c,[(20,37),(28,33),(36,37)],'K',2);c.rect(11,42,35,28,'P')
    y=31+round(8*t);c.rect(19,y,3,5,'C')
    c.rect(48,53,24,9,'B');c.rect(49,62,7,7,'D');c.rect(65,62,7,7,'D');poly(c,[(50,44),(59,40),(60,51),(50,51)],'R');poly(c,[(64,40),(72,46),(72,51),(65,51)],'R')
    c.outline();return c


def frame_anyway(f,n):
    c=Canvas();t=f/n
    # A traveller takes a detour around an obstruction and continues toward the destination.
    line(c,[(5,40),(75,40)],'N',12);line(c,[(17,40),(17,18),(61,18),(61,40)],'T',9)
    c.rect(33,31,15,18,'R');c.rect(33,34,15,4,'W');c.rect(33,42,15,4,'W')
    pts=[(7,40),(17,40),(17,18),(61,18),(61,40),(74,40)];p=t*5;i=int(p);q=p-i;x=round(pts[i][0]*(1-q)+pts[i+1][0]*q);y=round(pts[i][1]*(1-q)+pts[i+1][1]*q)
    c.rect(x-5,y-5,10,10,'B');c.rect(x-2,y-2,4,4,'C');c.rect(66,56,10,15,'G');poly(c,[(63,56),(71,49),(79,56)],'G')
    c.outline();return c

CONTRAST_ADVERBS={
 'despite':(frame_despite,'A runner continues despite heavy rain.'),
 'though':(frame_though,'A plant flowers even though the ground is dry.'),
 'unlike':(frame_unlike,'A fish swims in water, unlike a bird flying in the air.'),
 'similarly':(frame_similarly,'Two different vehicles perform the same movement in parallel.'),
 'fortunately':(frame_fortunately,'A falling flowerpot narrowly misses a pedestrian.'),
 'unfortunately':(frame_unfortunately,'An unexpected rainstorm interrupts a prepared picnic.'),
 'sadly':(frame_sadly,'A child sheds a tear while looking sadly at a broken toy.'),
 'anyway':(frame_anyway,'A traveller continues to their destination by taking a detour around an obstacle.'),
}
