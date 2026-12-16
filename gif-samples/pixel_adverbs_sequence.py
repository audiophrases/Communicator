"""Individually authored sequence, time and consequence concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_firstly(f,n):
    c=Canvas();t=f/n
    # The first step in preparing a sandwich: place the bottom slice of bread.
    c.rect(5,58,70,12,'T')
    for x in (8,33,58):c.rect(x,15,15,4,'N')
    c.rect(8,15,15,4,'G');c.rect(13,3,5,9,'G');c.rect(10,6,3,3,'G')
    y=28+round(17*min(1,t*1.7));poly(c,[(9,y+7),(9,y+2),(15,y-3),(23,y-3),(29,y+2),(29,y+7),(26,y+7),(26,y+14),(12,y+14),(12,y+7)],'T')
    c.rect(14,y+3,10,8,'L')
    poly(c,[(34,43),(48,41),(52,47),(37,50)],'G');c.rect(35,51,16,5,'R')
    poly(c,[(57,40),(57,35),(63,30),(70,30),(76,35),(76,40),(73,40),(73,54),(60,54),(60,40)],'T');c.rect(62,38,9,12,'L')
    c.outline();return c


def frame_secondly(f,n):
    c=Canvas();t=f/n
    # The second step in planting a seed: add the seed after preparing the soil.
    for i,x in enumerate((5,30,55)):
        c.rect(x,20,20,48,'W');c.rect(x,20,20,5,'G' if i==1 else 'N')
        poly(c,[(x+2,46),(x+18,46),(x+15,64),(x+5,64)],'O');c.rect(x+2,44,16,5,'H')
    c.rect(36,5,9,3,'G');c.rect(42,8,3,4,'G');c.rect(36,12,9,3,'G');c.rect(36,15,3,4,'G')
    y=30+round(12*min(1,t*2));c.rect(38,y,5,4,'T')
    line(c,[(65,44),(65,32)],'G',2);poly(c,[(65,38),(58,31),(58,38)],'G');poly(c,[(65,35),(72,28),(72,35)],'G')
    c.outline();return c


def frame_originally(f,n):
    c=Canvas();t=f/n
    # A sequence shows the original unpainted chair before its later transformation.
    for x,col in ((8,'T'),(46,'B')):
        c.rect(x,16,24,24,col);c.rect(x+3,20,18,16,'L' if col=='T' else 'C')
        c.rect(x,40,28,8,col);c.rect(x+2,48,5,24,col);c.rect(x+21,48,5,24,col)
    d=round(2*sin(t*2*pi));poly(c,[(14,3+d),(25,3+d),(25,7+d),(30,7+d),(20,16+d),(9,7+d),(14,7+d)],'O')
    line(c,[(35,35),(43,35)],'D',2);poly(c,[(40,31),(45,35),(40,39)],'D')
    c.outline();return c


def frame_till(f,n):
    c=Canvas();t=f/n
    # A parking barrier stays closed until the clock reaches the marked time.
    c.rect(5,65,70,8,'N');c.rect(8,45,9,20,'T')
    p=max(0,min(1,(t-.65)*4));a=-p*pi/2
    x=13+round(48*cos(a));y=47+round(48*sin(a))
    line(c,[(13,47),(x,y)],'W',6)
    for i in range(1,5):
        xx=13+round(i*9*cos(a));yy=47+round(i*9*sin(a));c.rect(xx-3,yy-3,6,6,'R')
    cx,cy=53,21
    poly(c,[(cx+round(17*cos(i*pi/8)),cy+round(17*sin(i*pi/8))) for i in range(16)],'B')
    poly(c,[(cx+round(13*cos(i*pi/8)),cy+round(13*sin(i*pi/8))) for i in range(16)],'W')
    a=-pi/2+min(1,t/.65)*pi/2;line(c,[(cx,cy),(cx+round(10*cos(a)),cy+round(10*sin(a)))],'K',3)
    c.rect(64,19,4,4,'G');c.outline();return c


def frame_because_of(f,n):
    c=Canvas();t=f/n
    # Rain causes a puddle, which blocks a walking route.
    poly(c,[(8,22),(8,15),(16,7),(27,7),(33,12),(45,5),(56,12),(68,12),(74,22),(67,29),(15,29)],'N')
    for i in range(5):
        x=15+i*12;y=33+int((t*18+i*5)%21);line(c,[(x,y),(x-3,y+6)],'B',2)
    c.rect(5,65,70,8,'T');w=14+round(25*t)
    poly(c,[(40-w//2,60),(40+w//2,60),(45+w//2,66),(35-w//2,66)],'C')
    c.rect(7,39,9,9,'S');c.rect(6,48,11,12,'R');line(c,[(9,60),(8,70)],'D',3);line(c,[(14,60),(17,70)],'D',3)
    c.outline();return c


def frame_therefore(f,n):
    c=Canvas();t=f/n
    # A falling domino produces the next result in a clear cause-and-consequence chain.
    c.rect(4,68,72,6,'T')
    for i,x in enumerate((10,33,56)):
        a=min(1,max(0,t*3.8-i))*pi/2
        pts=[]
        for dx,dy in ((0,0),(9,0),(9,-28),(0,-28)):
            pts.append((x+round(dx*cos(a)-dy*sin(a)),67+round(dx*sin(a)+dy*cos(a))))
        poly(c,pts,('B','G','R')[i])
    line(c,[(17,16),(62,16)],'O',3);poly(c,[(59,10),(70,16),(59,22)],'O')
    c.outline();return c


def frame_instead_of(f,n):
    c=Canvas();t=f/n
    # A traveller rejects a car and selects a bicycle as an alternative.
    poly(c,[(5,23),(14,12),(29,12),(38,23),(38,36),(5,36)],'R');c.rect(16,15,12,7,'C');c.rect(9,32,8,8,'D');c.rect(26,32,8,8,'D')
    line(c,[(4,9),(38,40)],'R',3);line(c,[(38,9),(4,40)],'R',3)
    for x in (43,68):line(c,[(x+round(10*cos(i*pi/8)),61+round(10*sin(i*pi/8))) for i in range(17)],'D',2)
    line(c,[(43,61),(52,46),(58,61),(43,61),(61,46),(68,61)],'G',3);c.rect(48,42,10,3,'H');line(c,[(61,46),(64,40),(72,40)],'D',2)
    d=round(4*sin(t*2*pi));line(c,[(37,31),(49+d,35)],'O',3);poly(c,[(45+d,29),(55+d,37),(43+d,40)],'O')
    c.outline();return c


def frame_including(f,n):
    c=Canvas();t=f/n
    # A previously separate apple is added to a collection of fruit.
    c.rect(6,32,68,42,'T');c.rect(10,36,60,34,'L')
    for x,col in ((20,'O'),(40,'Y'),(59,'G')):
        poly(c,[(x-7,50),(x-4,44),(x+4,44),(x+7,50),(x+4,58),(x-4,58)],col)
    x=40;y=10+round(44*min(1,t*1.7));poly(c,[(x-8,y),(x-4,y-5),(x+4,y-5),(x+8,y),(x+5,y+8),(x-5,y+8)],'R');c.rect(x,y-8,3,4,'G')
    if t>.6:line(c,[(7,29),(7,75),(73,75),(73,29)],'O',2)
    c.outline();return c

SEQUENCE={
 'firstly':(frame_firstly,'The first step in preparing a sandwich is highlighted: placing the bottom slice of bread.'),
 'secondly':(frame_secondly,'The second step in planting a seed is highlighted: placing the seed into prepared soil.'),
 'originally':(frame_originally,'A chair in its original unpainted state appears before its later painted version.'),
 'till':(frame_till,'A parking barrier remains closed until a marked time is reached.'),
 'because of':(frame_because_of,'Falling rain creates a puddle that blocks a walking route.'),
 'therefore':(frame_therefore,'A falling domino produces a chain of subsequent results.'),
 'instead of':(frame_instead_of,'A bicycle is chosen as an alternative to a car.'),
 'including':(frame_including,'A previously separate apple is added to a collection of fruit.'),
}
