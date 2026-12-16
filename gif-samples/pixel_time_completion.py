"""Individual completion and relative recency concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_dayparts import clock
from pixel_time_relative_days import digit,calendar_card
from math import sin,pi,cos


def frame_already(f,n):
    c=Canvas();t=f/n
    # An assignment is complete well before the expected deadline.
    c.rect(6,10,33,49,'W');c.rect(10,15,25,6,'B')
    for y in (28,34,40,46):c.rect(11,y,23,2,'N')
    line(c,[(13,51),(18,55),(29,47)],'G',3);clock(c,58,27,12,0,15);c.rect(7,66,66,5,'N');c.rect(25,62,4,13,'G');c.rect(64,60,4,15,'R');d=round(2*sin(t*2*pi));poly(c,[(22,53+d),(32,53+d),(27,62+d)],'O');c.outline();return c


def frame_yet(f,n):
    c=Canvas();t=f/n
    # A parcel is expected, but the delivery box is still empty at the present moment.
    c.rect(6,15,35,22,'T');c.rect(6,15,35,5,'H');c.rect(21,15,6,22,'Y');poly(c,[(48,37),(69,37),(74,46),(69,70),(48,70),(44,46)],'B');poly(c,[(48,37),(69,37),(74,46),(63,51),(44,46)],'N');c.rect(49,44,19,5,'D');c.rect(49,53,19,12,'C');clock(c,59,19,10,15,13);d=round(2*sin(t*2*pi));line(c,[(15,48+d),(15,44+d),(22,41+d),(29,44+d),(29,49+d),(22,54+d),(22,59+d)],'P',4);c.rect(20,64+d,5,5,'P');c.outline();return c


def frame_eventually(f,n):
    c=Canvas();t=f/n
    # A seed grows through successive stages and eventually becomes a flowering plant.
    for x in (6,30,54):c.rect(x,54,20,16,'T');c.rect(x,54,20,4,'H')
    c.rect(14,59,5,4,'Y');line(c,[(40,54),(40,35)],'g',3);poly(c,[(40,44),(33,35),(30,38),(33,46)],'G');poly(c,[(40,40),(47,30),(50,34),(46,43)],'G');line(c,[(64,54),(64,22)],'g',3);poly(c,[(64,45),(55,36),(52,40),(58,48)],'G');poly(c,[(64,35),(71,28),(74,31),(70,39)],'G');u=max(0,min(1,(t-.45)*2.5));r=round(3+6*u)
    for i in range(5):a=i*pi*2/5;x=64+round(r*cos(a));y=18+round(r*sin(a));c.rect(x-3,y-3,7,7,'M')
    c.rect(62,16,5,5,'Y');c.rect(7,74,66,2,'N');c.rect(7,74,max(1,round(66*t)),2,'B');c.outline();return c


def frame_finally(f,n):
    c=Canvas();t=f/n
    # Several unsuccessful key attempts precede the successful opening of a lock.
    for x in (8,29):
        c.rect(x,14,9,9,'N');c.rect(x+3,23,3,17,'N');c.rect(x+3,32,8,4,'N');line(c,[(x,44),(x+12,56)],'R',2);line(c,[(x+12,44),(x,56)],'R',2)
    d=round(12*min(1,t*1.35));line(c,[(53,34),(53,18-d//3),(58,12-d//3),(66,12-d//3),(70,18-d//3),(70,24-d//3)],'N',5);c.rect(47,34,29,25,'Y');c.rect(59,42,5,8,'D');line(c,[(52,66),(58,72),(72,62)],'G',3);c.outline();return c


def frame_last(f,n):
    c=Canvas();t=f/n
    # The preceding week is highlighted while the present week remains separately marked.
    for j in range(2):
        y=12+j*29;c.rect(6,y,68,25,'W');c.rect(6,y,68,6,'N' if j==0 else 'B')
        for i in range(7):c.rect(9+i*9,y+10,7,10,'Y' if j==0 else 'C')
    d=round(2*sin(t*2*pi));line(c,[(6,10+d),(6,6+d),(74,6+d),(74,10+d)],'O',2);c.rect(6,69,68,4,'N');c.outline();return c


def frame_latest(f,n):
    c=Canvas();t=f/n
    # The newest update arrives after two earlier dated versions and receives a highlight.
    for i in range(3):
        x=6+i*24;y=19-i*4;c.rect(x,y,21,49,'W');c.rect(x,y,21,8,('N','T','B')[i]);digit(c,x+3,y+11,1,'D',2);digit(c,x+12,y+11,3+i,'D',2);c.rect(x+3,y+26,15,3,'N');c.rect(x+3,y+32,15,3,'N');c.rect(x+3,y+39,10,3,'C')
    d=round(2*sin(t*2*pi));line(c,[(53,9+d),(62,4+d),(72,9+d)],'Y',3);c.rect(54,69,20,4,'G');c.outline();return c

TIME_COMPLETION={
 'already':(frame_already,'An assignment is completed before its expected deadline.'),
 'yet':(frame_yet,'An expected parcel has not arrived yet, shown by an empty delivery box and question mark.'),
 'eventually':(frame_eventually,'A seed develops through successive stages and eventually produces a flower.'),
 'finally':(frame_finally,'Two failed attempts precede the successful opening of a lock.'),
 'last':(frame_last,'The preceding week is highlighted in contrast with the current week.'),
 'latest':(frame_latest,'The most recently dated version is highlighted among three successive updates.'),
}
