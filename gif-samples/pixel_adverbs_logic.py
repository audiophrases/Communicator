"""Individual visual metaphors for evidence, necessity and logical relations. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_according_to(f,n):
    c=Canvas();t=f/n
    # A traveller follows the directions supplied by a map.
    c.rect(5,8,35,47,'L');line(c,[(9,42),(18,28),(29,35),(35,15)],'B',3)
    c.rect(9,39,6,6,'R');c.rect(32,12,6,6,'G')
    line(c,[(47,67),(47,47),(65,47),(65,20)],'T',9)
    p=t*3;x=47;y=67
    if p<1:y-=round(20*p)
    elif p<2:x+=round(18*(p-1));y=47
    else:x=65;y=47-round(27*(p-2))
    c.rect(x-4,y-5,9,10,'P');c.rect(x-3,y-11,7,7,'S');c.rect(62,11,10,8,'G')
    line(c,[(38,31),(49,31)],'O',2);poly(c,[(46,26),(55,31),(46,36)],'O')
    c.outline();return c


def frame_actually(f,n):
    c=Canvas();t=f/n
    # A closed gift box suggests one thing, but opening it reveals the actual contents.
    c.rect(18,39,44,33,'B');c.rect(36,39,8,33,'Y')
    d=round(22*min(1,t*1.7));c.rect(14,32-d,52,10,'C');c.rect(36,32-d,8,10,'Y')
    poly(c,[(40,32-d),(27,27-d),(25,20-d),(33,20-d),(40,32-d),(47,20-d),(55,20-d),(53,27-d)],'Y')
    if t>.35:
        c.rect(26,35,28,8,'T');c.rect(30,26,20,13,'T');c.rect(32,21,6,6,'H');c.rect(44,21,6,6,'H');c.rect(34,30,3,3,'K');c.rect(44,30,3,3,'K')
    c.outline();return c


def frame_indeed(f,n):
    c=Canvas();t=f/n
    # A predicted matching result is confirmed by direct comparison.
    c.rect(6,7,30,56,'W');c.rect(44,7,30,56,'W')
    poly(c,[(21,17),(31,26),(28,43),(14,43),(11,26)],'P')
    poly(c,[(59,17),(69,26),(66,43),(52,43),(49,26)],'P')
    c.rect(35,29,10,3,'O');c.rect(35,36,10,3,'O')
    p=min(1,t*2);line(c,[(26,58),(34,66),(34+round(22*p),66-round(24*p))],'G',4)
    c.outline();return c


def frame_necessarily(f,n):
    c=Canvas();t=f/n
    # A gear train demonstrates an unavoidable mechanical consequence.
    for x,y,r,direction in ((23,31,16,1),(53,49,18,-1)):
        a=t*2*pi*direction
        pts=[]
        for i in range(32):
            q=i*pi/16+a;rr=r if i%4 in (0,1) else r-5
            pts.append((x+round(rr*cos(q)),y+round(rr*sin(q))))
        poly(c,pts,'B' if direction==1 else 'G');c.rect(x-4,y-4,9,9,'N')
        line(c,[(x,y),(x+round((r-5)*cos(a)),y+round((r-5)*sin(a)))],'W',2)
    line(c,[(9,67),(64,67)],'O',3);poly(c,[(60,61),(72,67),(60,73)],'O')
    c.outline();return c


def frame_nor(f,n):
    c=Canvas();t=f/n
    # Neither of two offered drinks is accepted.
    poly(c,[(10,24),(31,24),(28,55),(13,55)],'C');c.rect(14,35,13,16,'B')
    poly(c,[(49,24),(70,24),(67,55),(52,55)],'L');c.rect(53,35,13,16,'T')
    for i,x in enumerate((20,59)):
        if t>.2+i*.25:
            line(c,[(x-13,17),(x+13,61)],'R',4);line(c,[(x+13,17),(x-13,61)],'R',4)
    c.outline();return c


def frame_per(f,n):
    c=Canvas();t=f/n
    # Each of three people receives exactly one ticket.
    for i,x in enumerate((15,40,65)):
        c.rect(x-7,9,15,14,'S');c.rect(x-7,9,15,4,'H');c.rect(x-9,23,19,21,('B','G','P')[i])
        c.rect(x-4,17,3,3,'K');c.rect(x+3,17,3,3,'K')
        y=65-round(14*min(1,max(0,t*3-i)))
        c.rect(x-9,y,19,10,'Y');c.rect(x-5,y+3,11,2,'O')
    c.outline();return c


def frame_whether(f,n):
    c=Canvas();t=f/n
    # Two explicitly alternative outcomes: a lamp may be on or off.
    for i,x in enumerate((21,59)):
        y=36;poly(c,[(x-12,y-8),(x-7,y-14),(x+7,y-14),(x+12,y-8),(x+12,y+4),(x+5,y+12),(x+5,y+18),(x-5,y+18),(x-5,y+12),(x-12,y+4)],'Y' if i==0 else 'N')
        c.rect(x-6,y+18,12,6,'D')
    d=round(3*sin(t*2*pi));line(c,[(35,6+d),(35,3+d),(44,3+d),(47,7+d),(47,11+d),(41,16+d),(41,19+d)],'P',3);c.rect(39,23+d,5,4,'P')
    c.rect(13,66,16,5,'G');c.rect(19,61,4,15,'G');c.rect(51,66,16,5,'R')
    c.outline();return c


def frame_whenever(f,n):
    c=Canvas();t=f/n
    # A doorbell produces the same response each time it is pressed.
    c.rect(10,13,25,54,'T');c.rect(17,29,11,15,'N');c.rect(20,33,5,7,'Y')
    p=abs(sin(t*4*pi));x=39+round(6*(1-p));poly(c,[(x,34),(x+20,34),(x+27,43),(x+23,52),(x+10,47),(x+5,42),(x,42)],'S')
    c.rect(x-13,35,18,6,'S')
    if p>.7:
        for i in range(3):line(c,[(48+i*8,15),(52+i*8,20),(48+i*8,25)],'O',2)
    c.outline();return c

LOGIC_ADVERBS={
 'according to':(frame_according_to,'A traveller follows directions provided by a map.'),
 'actually':(frame_actually,'An opened gift box reveals its actual contents.'),
 'indeed':(frame_indeed,'Two matching results confirm an expectation.'),
 'necessarily':(frame_necessarily,'Meshing gears illustrate an unavoidable mechanical consequence.'),
 'nor':(frame_nor,'Neither of two offered drinks is accepted.'),
 'per':(frame_per,'One ticket is allocated to each person.'),
 'whether':(frame_whether,'Two alternatives, a lamp on or off, illustrate an unresolved choice.'),
 'whenever':(frame_whenever,'A doorbell responds each time it is pressed.'),
}
