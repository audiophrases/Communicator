"""Individually authored logical connectors. Abstract meanings require later visual comprehension review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_if(f,n):
    c=Canvas();t=f/n
    # A conditional relationship: pressing a switch enables a lamp to light.
    c.rect(6,23,26,38,'N');c.rect(9,26,20,32,'W');c.rect(14,32,10,20,'D')
    active=t>.38;c.rect(15,43 if active else 33,8,8,'G' if active else 'R')
    line(c,[(33,42),(47,42)],'O',3);poly(c,[(43,36),(51,42),(43,48)],'O')
    poly(c,[(56,17),(68,17),(75,25),(75,36),(68,44),(68,51),(56,51),(56,44),(49,36),(49,25)],'Y' if active else 'N');c.rect(56,51,12,8,'D');c.rect(59,59,6,3,'N')
    if active:
        line(c,[(62,5),(62,12)],'O',2);line(c,[(43,16),(49,20)],'O',2);line(c,[(76,16),(79,12)],'O',2)
    c.outline();return c


def frame_unless(f,n):
    c=Canvas();t=f/n
    # A route remains open except when an obstacle blocks it.
    c.rect(5,45,70,25,'N');c.rect(5,56,70,3,'W');c.rect(35,21,6,49,'D')
    closed=t>.45
    if closed: c.rect(12,26,55,7,'R');c.rect(12,26,8,7,'W');c.rect(29,26,8,7,'W');c.rect(46,26,8,7,'W')
    else: c.rect(35,5,7,24,'G')
    x=8+round((17 if closed else 52)*min(1,t*1.6));c.rect(x,47,12,9,'B');c.rect(x+2,43,7,5,'C');c.rect(x+1,55,3,4,'D');c.rect(x+8,55,3,4,'D')
    if closed:line(c,[(55,8),(69,20)],'R',3);line(c,[(69,8),(55,20)],'R',3)
    else:line(c,[(54,15),(60,20),(72,7)],'G',3)
    c.outline();return c


def frame_although(f,n):
    c=Canvas();t=f/n
    # Despite rain, a cheerful person continues an outdoor walk.
    poly(c,[(8,20),(8,13),(17,7),(27,7),(35,13),(43,13),(49,20),(45,25),(12,25)],'N')
    for i,x in enumerate((12,25,38,51,64)):
        y=28+int((t*18+i*4)%18);line(c,[(x,y),(x-3,y+7)],'B',2)
    x=27+round(13*t);c.rect(x-7,35,15,16,'S');c.rect(x-7,35,15,5,'H');c.rect(x-4,43,3,3,'K');c.rect(x+3,43,3,3,'K');line(c,[(x-3,48),(x,50),(x+3,48)],'K',1);c.rect(x-9,51,19,12,'G')
    d=round(4*sin(t*8*pi));line(c,[(x-4,63),(x-4+d,74)],'D',4);line(c,[(x+4,63),(x+4-d,74)],'D',4)
    c.outline();return c


def frame_however(f,n):
    c=Canvas();t=f/n
    # A planned outdoor activity is contrasted with an unexpected change in weather.
    c.rect(6,8,30,51,'C');c.rect(6,47,30,12,'G');c.rect(12,14,10,10,'Y');c.rect(14,39,14,7,'R');c.rect(20,35,4,4,'R')
    c.rect(44,8,30,51,'N');c.rect(44,47,30,12,'G');poly(c,[(47,22),(49,15),(58,12),(67,15),(72,22)],'D')
    for i,x in enumerate((50,58,66)):
        y=27+int((t*12+i*4)%11);line(c,[(x,y),(x-2,y+5)],'B',2)
    line(c,[(25,68),(56,68)],'O',3);poly(c,[(52,63),(63,68),(52,73)],'O');c.outline();return c


def frame_instead(f,n):
    c=Canvas();t=f/n
    # One intended choice is rejected and replaced by an alternative.
    c.rect(7,12,28,44,'W');c.rect(12,19,18,24,'R');c.rect(15,22,12,5,'M');c.rect(45,12,28,44,'W');c.rect(50,19,18,24,'G');c.rect(53,22,12,5,'L')
    if t>.15:line(c,[(12,45),(30,55)],'R',3);line(c,[(30,45),(12,55)],'R',3)
    x=21+round(38*min(1,t*1.7));line(c,[(21,65),(x,65)],'O',3);poly(c,[(x-5,60),(x+4,65),(x-5,70)],'O')
    if t>.55:line(c,[(50,48),(55,53),(67,43)],'G',3)
    c.outline();return c


def frame_so(f,n):
    c=Canvas();t=f/n
    # A cause produces a consequence: a tilted watering can wets a dry plant's soil.
    poly(c,[(7,12),(30,12),(30,33),(7,33)],'B');line(c,[(8,14),(3,14),(3,29),(8,29)],'B',3);poly(c,[(30,18),(43,29),(39,34),(28,27)],'B');c.rect(13,15,12,4,'C')
    for i in range(3):
        y=35+int((t*18+i*6)%20);c.rect(40+i*3,y,3,5,'C')
    poly(c,[(29,56),(63,56),(59,73),(33,73)],'T');c.rect(28,53,36,6,'H' if t<.4 else 'D');line(c,[(46,53),(46,33)],'G',3)
    d=round(7*min(1,t*1.7));poly(c,[(46,44),(33,43-d),(33,49),(46,48)],'G');poly(c,[(46,37),(59,36-d),(60,43),(46,43)],'G')
    c.outline();return c


def frame_or(f,n):
    c=Canvas();t=f/n
    # A decision branches to two distinct possible choices.
    c.rect(29,6,22,16,'N');c.rect(32,9,16,10,'W');line(c,[(40,22),(40,35),(19,35),(19,46)],'D',3);line(c,[(40,35),(61,35),(61,46)],'D',3)
    for x,col in ((19,'B'),(61,'R')):
        c.rect(x-13,48,26,25,'W');c.rect(x-8,53,16,15,col)
    x=19 if t<.5 else 61;line(c,[(x-15,45),(x+15,45),(x+15,75),(x-15,75),(x-15,45)],'O',2)
    c.outline();return c


def frame_while(f,n):
    c=Canvas();t=f/n
    # Two distinct activities happen simultaneously on a shared timeline.
    c.rect(5,8,33,48,'W');c.rect(42,8,33,48,'W')
    c.rect(15,13,13,13,'S');c.rect(15,13,13,4,'H');c.rect(13,26,17,14,'B');poly(c,[(9,35),(21,39),(34,35),(34,49),(21,52),(9,49)],'N');line(c,[(21,39),(21,52)],'D',1)
    c.rect(51,13,13,13,'E');c.rect(51,13,13,4,'h');c.rect(49,26,17,14,'G');c.rect(47,43,24,10,'T');d=round(3*sin(t*4*pi));line(c,[(65,32),(62,39),(55+d,46)],'E',4);line(c,[(55+d,46),(61+d,37)],'Y',2)
    for y,col in ((62,'B'),(70,'G')):c.rect(8,y,64,3,'N');c.rect(8,y,1+round(63*t),3,col)
    c.outline();return c

SCHOOL_CONNECTORS={
 'if':(frame_if,'A condition activates a lamp; conditional relationship.'),
 'unless':(frame_unless,'A route remains open except when a barrier blocks it.'),
 'although':(frame_although,'A person continues a pleasant walk despite rain.'),
 'however':(frame_however,'A planned sunny outdoor activity contrasts with unexpected rain.'),
 'instead':(frame_instead,'An intended choice is rejected in favour of a replacement.'),
 'so':(frame_so,'Watering produces a visible consequence for a plant; result connector.'),
 'or':(frame_or,'A decision branches into two alternative choices.'),
 'while':(frame_while,'Two different activities occur simultaneously on a shared timeline.'),
}
