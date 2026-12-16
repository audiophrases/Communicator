"""Individual water, winter and expedition activity illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_sail(f,n):
    c=Canvas();t=f/n
    # A sailboat travels across water under wind power.
    c.rect(5,53,70,21,'B');x=19+round(22*t);d=round(2*sin(t*4*pi));line(c,[(x+14,11+d),(x+14,54+d)],'H',3);poly(c,[(x+12,14+d),(x+12,46+d),(x-7,46+d)],'W');poly(c,[(x+17,19+d),(x+17,46+d),(x+29,46+d)],'Y');poly(c,[(x-10,52+d),(x+31,52+d),(x+24,62+d),(x-3,62+d)],'R')
    for i in range(4):
        xx=7+i*17;line(c,[(xx,68),(xx+5,66),(xx+11,68)],'C',2)
    c.outline();return c


def frame_sailing(f,n):
    c=Canvas();t=f/n
    # Two dinghies lean with the wind on a recreational sailing course.
    c.rect(5,5,70,69,'C');c.rect(5,52,70,22,'B');p=round(3*sin(t*2*pi))
    for x,y,col,s in ((23,42,'R',1),(56,57,'Y',-1)):
        line(c,[(x,y),(x+s*p,y-31)],'H',2);poly(c,[(x+s*p,y-30),(x,y-4),(x-15,y-4)],'W');poly(c,[(x+s*p+3,y-25),(x+3,y-4),(x+14,y-4)],col);poly(c,[(x-17,y),(x+17,y),(x+11,y+7),(x-11,y+7)],col);c.rect(x+3,y-9,6,6,'E');c.rect(x+2,y-9,8,2,'D')
    for i in range(4):x=8+i*17;line(c,[(x,70),(x+5,68),(x+10,70)],'W',1)
    c.outline();return c


def frame_row(f,n):
    c=Canvas();t=f/n
    # A seated rower sweeps a pair of oars through the water.
    c.rect(5,40,70,34,'B');poly(c,[(6,49),(73,49),(64,64),(17,64)],'T');c.rect(27,46,22,4,'H');c.rect(32,13,14,15,'S');c.rect(32,13,14,5,'A');poly(c,[(30,28),(45,28),(49,47),(29,47)],'G');line(c,[(38,46),(49,50),(56,46)],'D',5);a=t*2*pi;x=40+round(10*cos(a));y=34+round(5*sin(a));line(c,[(31,31),(26,38),(x,y)],'S',4);line(c,[(44,31),(49,39),(x,y)],'S',4);line(c,[(x,y),(14,65)],'H',3);line(c,[(x,y),(65,65)],'H',3);poly(c,[(14,61),(7,66),(11,73),(18,67)],'Y');poly(c,[(65,61),(72,66),(68,73),(61,67)],'Y');c.outline();return c


def frame_ski(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');poly(c,[(5,40),(75,64),(75,74),(5,74)],'W');x=19+round(22*t);y=10+round(8*t);p=round(2*sin(t*4*pi));c.rect(x,y,12,12,'S');c.rect(x-1,y-2,14,5,'R');c.rect(x+7,y+3,6,3,'D');poly(c,[(x,y+12),(x+13,y+15),(x+7,y+31),(x-8,y+28)],'B');line(c,[(x-3,y+29),(x+8,y+39+p),(x+5,y+46)],'D',5);line(c,[(x+4,y+30),(x+14,y+38-p),(x+12,y+46)],'D',5);line(c,[(x-11,y+44),(x+23,y+53),(x+27,y+51)],'R',3);line(c,[(x-10,y+39),(x+24,y+48),(x+28,y+46)],'Y',2);line(c,[(x+10,y+17),(x+18,y+25)],'S',4);line(c,[(x+18,y+24),(x+11,y+46)],'N',2);c.outline();return c


def frame_skiing(f,n):
    c=Canvas();t=f/n
    # A skier descends a marked snowy course between slalom gates.
    c.rect(5,5,70,69,'W');poly(c,[(5,5),(21,5),(7,28)],'B');poly(c,[(56,5),(75,5),(75,25)],'N');line(c,[(22,15),(49,30),(25,49),(53,70)],'C',4)
    for x,y,col in ((18,25,'R'),(52,42,'B'),(20,59,'R')):
        c.rect(x,y-12,2,16,'D');c.rect(x+9,y-12,2,16,'D');c.rect(x+2,y-12,7,9,col)
    u=t*2*pi;x=39+round(14*sin(u));y=19+round(37*t);c.rect(x-4,y-8,9,9,'S');c.rect(x-5,y-9,11,4,'Y');c.rect(x-6,y+1,13,11,'P');line(c,[(x-3,y+12),(x-5,y+19)],'D',3);line(c,[(x+3,y+12),(x+6,y+19)],'D',3);line(c,[(x-11,y+17),(x+9,y+22)],'R',2);line(c,[(x-9,y+14),(x+11,y+19)],'B',2);c.outline();return c


def frame_flying(f,n):
    c=Canvas();t=f/n
    # A hang glider crosses the sky with its pilot suspended underneath.
    c.rect(5,5,70,69,'C');poly(c,[(5,68),(23,45),(40,68)],'N');poly(c,[(31,73),(56,41),(75,68),(75,73)],'B');x=28+round(21*t);d=round(3*sin(t*2*pi));poly(c,[(x,13+d),(x-24,33+d),(x,26+d),(x+24,33+d)],'Y');poly(c,[(x,13+d),(x,26+d),(x+24,33+d)],'O');line(c,[(x-14,29+d),(x,47+d),(x+14,29+d)],'D',2);c.rect(x-4,38+d,8,8,'E');poly(c,[(x-5,46+d),(x+6,46+d),(x+16,53+d),(x+6,56+d)],'G');line(c,[(x-4,48+d),(x-9,37+d)],'E',2);c.outline();return c


def frame_expedition(f,n):
    c=Canvas();t=f/n
    # An equipped team follows a route toward a remote summit and its destination flag.
    c.rect(5,5,70,69,'L');poly(c,[(6,50),(31,17),(43,38),(61,7),(75,40),(75,74),(6,74)],'N');poly(c,[(50,22),(61,7),(69,24),(62,20),(57,25)],'W');line(c,[(13,69),(33,58),(27,47),(45,37),(59,23)],'Y',4);c.rect(60,4,2,18,'D');poly(c,[(62,5),(73,8),(62,13)],'R')
    for i in range(3):
        u=max(0,min(1,t*.8+i*.18));x=13+round(30*u);y=58-round(25*u)+i*2;c.rect(x-3,y-7,7,8,'S');c.rect(x-4,y-8,9,3,'Y');c.rect(x-4,y+1,9,11,'B');c.rect(x-8,y+2,5,9,'R');p=round(2*sin(t*6*pi+i));line(c,[(x-2,y+12),(x-4+p,y+18)],'D',2);line(c,[(x+2,y+12),(x+4-p,y+18)],'D',2)
    c.outline();return c

FREE_ADVENTURE_SPORTS={
 'sail':(frame_sail,'A wind-powered sailboat travels across water.'),
 'sailing':(frame_sailing,'Two crewed sailing dinghies lean with the wind on a recreational sailing course.'),
 'row':(frame_row,'A seated rower moves two oars through the water.'),
 'ski':(frame_ski,'A skier bends their knees and glides downhill on skis.'),
 'skiing':(frame_skiing,'A skier descends a snowy slalom course between marked gates.'),
 'flying':(frame_flying,'A hang glider carries its suspended pilot through the sky.'),
 'expedition':(frame_expedition,'An equipped team follows a planned route toward a remote mountain summit.'),
}
