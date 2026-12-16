"""Individually drawn transformation and causal-action scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_increase(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,68,66,'W');line(c,[(13,14),(13,65),(67,65)],'D',2)
    for i,h in enumerate((12,25,43)):
        x=19+i*16;hh=max(2,round(h*min(1,t*1.6+i*.08)));c.rect(x,64-hh,12,hh,'G');c.rect(x+2,65-hh,8,3,'C')
    line(c,[(19,42),(35,30),(51,14)],'O',3);poly(c,[(43,13),(56,10),(53,24)],'O');c.outline();return c


def frame_reduce(f,n):
    c=Canvas();t=f/n
    # The amount of water in a graduated vessel is progressively reduced.
    poly(c,[(14,9),(66,9),(60,66),(54,73),(26,73),(20,66)],'N');poly(c,[(18,13),(62,13),(56,65),(52,69),(28,69),(24,65)],'W');h=48-round(33*min(1,t*1.4));poly(c,[(24,68-h),(56,68-h),(54,68),(26,68)],'B');line(c,[(25,68-h),(55,68-h)],'C',2)
    for y in range(19,65,10):c.rect(51,y,10,2,'D')
    line(c,[(8,20),(8,52)],'O',3);poly(c,[(3,48),(13,48),(8,59)],'O');c.outline();return c


def frame_expand(f,n):
    c=Canvas();t=f/n
    # A balloon expands as air is pumped into it.
    u=min(1,t*1.4);r=10+round(17*u);x=40;y=35;poly(c,[(x+round(r*cos(a*pi/24)),y+round((r+3)*sin(a*pi/24))) for a in range(48)],'M');poly(c,[(36,y+r),(44,y+r),(47,y+r+5),(33,y+r+5)],'m');line(c,[(40,y+r+5),(40,74),(66,74),(66,57)],'D',3);c.rect(61,49,10,14,'B');c.rect(58,46,16,5,'N');line(c,[(x-r//2,y-r//2),(x-r//2+5,y-r//2-4)],'L',3);c.outline();return c


def frame_become(f,n):
    c=Canvas();t=f/n
    # A caterpillar becomes a butterfly through a distinct chrysalis stage.
    stage=min(2,int(t*3));line(c,[(8,66),(72,66)],'H',4)
    if stage==0:
        for i in range(5):x=15+i*11;y=53-(i%2)*3;c.rect(x,y,13,12,'G');c.rect(x+3,y+3,7,4,'Y');c.rect(x+4,y+11,3,5,'g')
        c.rect(63,47,10,15,'G');c.rect(68,51,3,3,'K')
    elif stage==1:
        line(c,[(40,9),(40,17)],'H',2);poly(c,[(34,16),(46,16),(54,27),(51,43),(40,57),(29,43),(26,27)],'g');line(c,[(32,27),(48,27)],'G',3);line(c,[(31,36),(49,36)],'Y',2)
    else:
        d=round(4*sin(t*12*pi));poly(c,[(39,34),(20,11),(8,16),(7,32),(21,43),(12,54),(25,65),(39,47)],'O');poly(c,[(41,34),(60+d,11),(72+d,16),(73+d,32),(59+d,43),(68+d,54),(55+d,65),(41,47)],'O');c.rect(37,23,6,36,'D');line(c,[(39,24),(31,12)],'D',2);line(c,[(41,24),(49,12)],'D',2);c.rect(16,23,9,10,'Y');c.rect(56+d,23,9,10,'Y')
    c.outline();return c


def frame_appear(f,n):
    c=Canvas();t=f/n
    # A previously empty stage reveals a rabbit from behind a curtain.
    c.rect(5,5,70,69,'P');c.rect(8,9,64,55,'D');c.rect(8,64,64,10,'T');d=round(23*min(1,t*1.4));c.rect(8,9,31-d,55,'R');c.rect(41+d,9,31-d,55,'R');c.rect(10,9,4,55,'r');c.rect(66,9,4,55,'r')
    if t>.35:
        c.rect(29,23,8,23,'W');c.rect(43,23,8,23,'W');c.rect(31,27,3,14,'M');c.rect(45,27,3,14,'M');poly(c,[(27,44),(33,38),(47,38),(53,44),(53,56),(47,62),(33,62),(27,56)],'W');c.rect(32,47,4,4,'K');c.rect(44,47,4,4,'K');c.rect(38,53,4,3,'M')
    c.outline();return c


def frame_disappear(f,n):
    c=Canvas();t=f/n
    # A sinking orange disk disappears completely below a horizon.
    c.rect(5,5,70,69,'C');x=40;y=21+round(43*min(1,t*1.3));r=17;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'O');c.rect(5,44,70,30,'B');c.rect(5,44,70,3,'D')
    for i,(x,y) in enumerate(((12,52),(43,59),(19,68))):d=round(3*sin(t*2*pi+i));c.rect(x+d,y,22,2,'C')
    c.outline();return c


def frame_affect(f,n):
    c=Canvas();t=f/n
    # One falling domino changes the position of its neighbours.
    c.rect(5,71,70,4,'N')
    for i in range(4):
        x=10+i*18;y=68;u=min(1,max(0,t*2.7-i*.35));a=u*1.25;h=37;w=10;vx=round(h*sin(a));vy=-round(h*cos(a));wx=round(w*cos(a));wy=round(w*sin(a));col=('R','B','G','P')[i];poly(c,[(x,y),(x+wx,y+wy),(x+wx+vx,y+wy+vy),(x+vx,y+vy)],col);line(c,[(x+round(vx*.5),y+round(vy*.5)),(x+wx+round(vx*.5),y+wy+round(vy*.5))],'W',2)
    c.outline();return c


def frame_prevent(f,n):
    c=Canvas();t=f/n
    # A barrier prevents a rolling ball from reaching a fragile vase.
    c.rect(5,66,70,5,'N');poly(c,[(57,31),(70,31),(66,40),(71,55),(67,65),(60,65),(56,55),(61,40)],'C');c.rect(57,30,13,4,'B');c.rect(40,24,7,42,'D');c.rect(35,62,17,5,'D');x=12+round(17*min(1,t*1.6));y=55;r=10;poly(c,[(x+round(r*cos(a*pi/20)),y+round(r*sin(a*pi/20))) for a in range(40)],'R');line(c,[(x-4,y-5),(x+2,y-7)],'M',2)
    if t>.55:line(c,[(29,12),(35,18),(48,6)],'G',3)
    c.outline();return c

ACTIONS_TRANSFORMATIONS={
 'increase':(frame_increase,'A series of bars grows in height, illustrating increasing quantity.'),
 'reduce':(frame_reduce,'The visible liquid level in a graduated container decreases.'),
 'expand':(frame_expand,'A balloon increases in physical size as it fills with air.'),
 'become':(frame_become,'A caterpillar changes through a chrysalis stage into a butterfly.'),
 'appear':(frame_appear,'An initially empty stage reveals a rabbit as its curtains open.'),
 'disappear':(frame_disappear,'An orange disk gradually vanishes below a horizon.'),
 'affect':(frame_affect,'One falling domino changes the positions of neighbouring dominoes.'),
 'prevent':(frame_prevent,'A barrier stops a rolling ball before it reaches a fragile vase.'),
}
