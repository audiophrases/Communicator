"""Individually authored visual properties and spatial descriptions. Review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_clear(f,n):
    c=Canvas();t=f/n
    # Transparent window reveals a sharply defined landscape beyond it.
    c.rect(8,8,64,64,'T');c.rect(13,13,54,54,'C')
    d=round(2*sin(t*2*pi));c.rect(49,20+d,10,10,'Y')
    poly(c,[(15,48),(30,28),(45,48),(55,38),(65,51),(65,65),(15,65)],'G')
    poly(c,[(15,56),(31,48),(49,57),(65,49),(65,65),(15,65)],'g')
    c.rect(38,13,4,54,'T');c.rect(13,38,54,4,'T')
    line(c,[(17,19),(25,15)],'W',2);line(c,[(45,19),(53,15)],'W',2)
    c.outline();return c


def frame_central(f,n):
    c=Canvas();t=f/n
    # The middle building of a small symmetrical town is specifically highlighted.
    for x,y in ((6,12),(53,12),(6,50),(53,50)):
        c.rect(x,y+9,21,18,'N');poly(c,[(x-2,y+9),(x+10,y),(x+23,y+9)],'D');c.rect(x+8,y+18,5,9,'n')
    c.rect(25,34,30,12,'Y');c.rect(35,25,10,30,'Y')
    c.rect(30,31,20,20,'B');poly(c,[(27,32),(40,22),(53,32)],'R');c.rect(37,41,7,10,'W')
    d=round(2*sin(t*2*pi));line(c,[(29-d,19),(51+d,19)],'O',2);line(c,[(29-d,57),(51+d,57)],'O',2)
    c.outline();return c


def frame_connected(f,n):
    c=Canvas();t=f/n
    # Two distinct plugs join in the middle; current subsequently passes through.
    d=round(10*min(1,t*3));x=10+d;z=60-d
    line(c,[(3,25),(8,25),(8,40),(x,40)],'B',5)
    line(c,[(77,55),(72,55),(72,40),(z+10,40)],'R',5)
    c.rect(x,28,17,24,'B');c.rect(x+4,30,10,6,'C')
    c.rect(x+17,33,10,4,'N');c.rect(x+17,43,10,4,'N')
    c.rect(z,28,17,24,'R');c.rect(z,33,4,4,'K');c.rect(z,43,4,4,'K')
    if t>.5:
        q=round((t-.5)*100);c.rect(9+q,38,5,4,'Y')
    c.outline();return c


def frame_covered(f,n):
    c=Canvas();t=f/n
    # A protective cloth is pulled over a rectangular piece of furniture.
    c.rect(16,35,48,29,'T');c.rect(22,39,36,19,'t');c.rect(20,64,6,9,'T');c.rect(54,64,6,9,'T')
    x=13+round(50*min(1,t*2));poly(c,[(9,31),(x,31),(x+3,47),(x,63),(max(8,x-7),58),(9,64)],'B')
    for a in range(13,x,10):line(c,[(a,35),(a+2,46),(a,59)],'b',2)
    c.outline();return c


def frame_deep(f,n):
    c=Canvas();t=f/n
    # Cutaway view of a deep well, with a bucket descending far below ground.
    c.rect(4,17,21,57,'T');c.rect(55,17,21,57,'T')
    c.rect(25,20,30,54,'D');c.rect(25,63,30,11,'B');line(c,[(27,65),(36,62),(44,65),(53,62)],'C',2)
    c.rect(18,9,44,7,'N');c.rect(19,15,7,9,'n');c.rect(54,15,7,9,'n')
    y=28+round(24*t);line(c,[(40,16),(40,y)],'Y',2)
    poly(c,[(33,y),(47,y),(45,y+10),(35,y+10)],'N');line(c,[(33,y),(40,y-5),(47,y)],'W',2)
    line(c,[(11,25),(11,65)],'O',3);poly(c,[(6,58),(16,58),(11,68)],'O')
    c.outline();return c


def frame_enormous(f,n):
    c=Canvas();t=f/n
    # A tiny person provides scale beside an enormous elephant.
    poly(c,[(15,25),(23,16),(47,14),(65,22),(70,37),(66,53),(58,54),(58,69),(45,69),(44,53),(31,53),(30,69),(17,69),(16,47),(10,40)],'N')
    poly(c,[(16,27),(8,29),(6,40),(12,49),(12,59),(19,64),(25,60),(20,57),(18,43)],'N')
    poly(c,[(21,23),(34,22),(38,37),(32,47),(21,43)],'n');c.rect(13,31,4,4,'K')
    d=round(2*sin(t*2*pi));line(c,[(66,37),(73,42+d),(74,51+d)],'n',3)
    c.rect(69,57,6,6,'S');c.rect(69,63,6,8,'G');line(c,[(70,71),(68,76)],'D',2);line(c,[(74,71),(76,76)],'D',2)
    c.outline();return c


def frame_fixed(f,n):
    c=Canvas();t=f/n
    # A securely mounted shelf remains stationary while a load presses down.
    c.rect(8,8,12,66,'N');c.rect(20,44,52,9,'T');c.rect(20,50,52,4,'t')
    poly(c,[(20,53),(45,53),(20,70)],'D');c.rect(21,55,4,4,'W');c.rect(21,64,4,4,'W')
    y=13+round(9*min(1,t*3));c.rect(33,y,25,22,'B');c.rect(36,y+3,19,4,'C')
    if t>.45:line(c,[(61,25),(65,30),(74,19)],'G',3)
    c.outline();return c


def frame_complex(f,n):
    c=Canvas();t=f/n
    # Interlocking gears rotate together in a multi-part mechanism.
    for x,y,r,phase,col,shade in ((24,25,16,0,'B','b'),(51,39,18,1,'O','o'),(22,57,13,2,'P','p')):
        pts=[]
        for i in range(32):
            a=i*pi/16+phase+(t*pi/2 if phase%2==0 else -t*pi/2);rr=r if i%4 in (1,2) else r-5
            pts.append((x+round(rr*cos(a)),y+round(rr*sin(a))))
        poly(c,pts,col);poly(c,[(x+round((r-8)*cos(i*pi/8)),y+round((r-8)*sin(i*pi/8))) for i in range(16)],shade)
        c.rect(x-3,y-3,7,7,'N')
    c.outline();return c

PROPERTIES={
 'clear':(frame_clear,'A transparent window offers an unobstructed view of a landscape.'),
 'central':(frame_central,'The building at the exact center of a symmetrical town is highlighted.'),
 'connected':(frame_connected,'Two plugs join and allow current to pass through the connection.'),
 'covered':(frame_covered,'A cloth is drawn across a piece of furniture to cover it.'),
 'deep':(frame_deep,'A bucket descends into a deep well shown in cross section.'),
 'enormous':(frame_enormous,'An elephant towers over a tiny nearby person to establish enormous scale.'),
 'fixed':(frame_fixed,'A shelf is securely fixed to a wall with a bracket and screws.'),
 'complex':(frame_complex,'Three interlocking toothed gears rotate as parts of a complex mechanism.'),
}
