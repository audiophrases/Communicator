"""Individually authored risk, safety and loss concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_danger(f,n):
    c=Canvas();t=f/n
    # An unstable rock above a path represents an immediate physical danger.
    poly(c,[(6,8),(32,8),(32,24),(24,30),(24,73),(6,73)],'N');line(c,[(8,31),(20,27),(24,15)],'D',2);poly(c,[(31,10),(43,7),(51,16),(49,28),(38,31),(29,22)],'T');c.rect(51,48,13,14,'E');c.rect(51,48,13,4,'h');c.rect(48,62,19,11,'B');d=round(3*sin(t*2*pi));poly(c,[(57,8),(73,37),(41,37)],'Y');line(c,[(57,17+d),(57,26+d)],'D',3);c.rect(56,30,3,3,'D');c.outline();return c


def frame_risk(f,n):
    c=Canvas();t=f/n
    # A person considers crossing a narrow bridge over a deep gap.
    poly(c,[(5,40),(22,40),(22,73),(5,73)],'T');poly(c,[(58,40),(75,40),(75,73),(58,73)],'T');c.rect(23,67,34,6,'B');c.rect(22,39,36,5,'H');c.rect(10,9,13,14,'S');c.rect(10,9,13,4,'H');c.rect(7,23,19,11,'G');line(c,[(13,34),(13,39)],'D',4);line(c,[(21,34),(25+round(4*sin(t*pi)),38)],'D',4);poly(c,[(42,6),(52,24),(32,24)],'Y');line(c,[(42,12),(42,17)],'D',2);c.rect(41,20,3,2,'D');c.outline();return c


def frame_warning(f,n):
    c=Canvas();t=f/n
    # A warning beacon flashes above a sign beside a damaged road.
    c.rect(6,61,68,12,'N');line(c,[(37,61),(32,66),(43,70),(41,73)],'K',2);c.rect(35,33,5,28,'H');poly(c,[(37,9),(63,48),(11,48)],'R');poly(c,[(37,17),(55,43),(19,43)],'W');c.rect(35,25,5,10,'D');c.rect(35,38,5,4,'D');col='Y' if int(t*6)%2 else 'O';c.rect(32,5,11,6,col)
    if int(t*6)%2:
        line(c,[(25,8),(19,5)],'Y',2);line(c,[(49,8),(55,5)],'Y',2)
    c.outline();return c


def frame_damage(f,n):
    c=Canvas();t=f/n
    # An otherwise intact window acquires a visible crack.
    c.rect(8,10,64,62,'T');c.rect(13,15,54,52,'C');c.rect(38,15,4,52,'T');c.rect(13,40,54,4,'T');c.rect(18,19,3,15,'W');c.rect(47,19,3,15,'W');pts=[(57,18),(54,25),(60,31),(49,37),(45,32)];k=min(4,int(t*5));
    if k>0:line(c,pts[:k+1],'D',2)
    if k>=3:line(c,[(60,31),(65,25)],'D',1)
    c.outline();return c


def frame_disaster(f,n):
    c=Canvas();t=f/n
    # Rising floodwater surrounds two buildings in a non-graphic disaster scene.
    c.rect(6,7,68,66,'L');
    for x,col in ((10,'R'),(43,'O')):
        c.rect(x,26,25,40,'T');poly(c,[(x-3,26),(x+12,12),(x+28,26)],col);c.rect(x+9,43,8,23,'H');c.rect(x+3,31,6,6,'C');c.rect(x+16,31,6,6,'C')
    y=58-round(20*min(1,t*1.35));c.rect(6,y,68,73-y,'B');pts=[(x,y+round(2*sin(x*.25-t*2*pi))) for x in range(6,74)];line(c,pts,'C',3);line(c,[(12,y+10),(25,y+10)],'W',1);line(c,[(49,y+15),(67,y+15)],'C',2);c.outline();return c


def frame_loss(f,n):
    c=Canvas();t=f/n
    # A coin slips through a hole in a pocket and falls away.
    c.rect(10,7,60,40,'B');c.rect(20,12,40,30,'b');line(c,[(22,13),(22,34),(40,43),(58,34),(58,13)],'N',2);poly(c,[(33,37),(42,34),(48,42),(40,48)],'K');u=min(1,t*1.35);y=20+round(43*u);poly(c,[(40+round(7*cos(a*pi/12)),y+round(7*sin(a*pi/12))) for a in range(24)],'Y');c.rect(39,y-4,2,9,'y');c.outline();return c


def frame_lack(f,n):
    c=Canvas();t=f/n
    # A row of four required supplies has only three objects available.
    c.rect(6,17,68,46,'W');
    for i,x in enumerate((10,26,42,58)):
        c.rect(x,23,12,31,'N');c.rect(x+2,25,8,27,'L');
        if i<3:c.rect(x+3,31,6,16,'B');c.rect(x+4,28,4,4,'D')
    d=round(3*sin(t*2*pi));line(c,[(57,20-d),(72,20-d),(72,56+d),(57,56+d)],'O',2);c.outline();return c


def frame_luck(f,n):
    c=Canvas();t=f/n
    # A person unexpectedly finds a coin along their route.
    c.rect(6,59,68,14,'T');c.rect(12,9,19,20,'S');c.rect(12,9,19,5,'H');c.rect(9,29,25,20,'P');line(c,[(16,49),(13,58)],'D',5);line(c,[(27,49),(31,58)],'D',5);u=min(1,t*1.35);line(c,[(33,33),(43,41),(46,44+round(11*u))],'S',4);y=53-round(6*u);poly(c,[(50+round(6*cos(a*pi/12)),y+round(6*sin(a*pi/12))) for a in range(24)],'Y');
    if u>.6:
        line(c,[(61,35),(61,43)],'Y',2);line(c,[(57,39),(65,39)],'Y',2);line(c,[(17,22),(21,25),(26,22)],'H',1)
    c.outline();return c

IDEAS_RISKS={
 'danger':(frame_danger,'An unstable rock threatens a person on the path below.'),
 'risk':(frame_risk,'A person considers crossing a narrow bridge over a gap.'),
 'warning':(frame_warning,'A flashing warning sign alerts travellers to road damage.'),
 'damage':(frame_damage,'A visible crack develops in a window.'),
 'disaster':(frame_disaster,'Rising floodwater surrounds buildings.'),
 'loss':(frame_loss,'A coin falls through a hole in a pocket.'),
 'lack':(frame_lack,'One required supply is missing from a set of four.'),
 'luck':(frame_luck,'A person unexpectedly discovers a coin.'),
}
