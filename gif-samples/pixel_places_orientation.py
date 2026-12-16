"""Individually drawn spatial orientation concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def compass(c,active,t):
    # Four cardinal directions on a compass rose, with the intended bearing highlighted.
    for r,col in ((34,'D'),(30,'L')):
        poly(c,[(40+round(r*cos(i*pi/24)),40+round(r*sin(i*pi/24))) for i in range(48)],col)
    for i in range(4):
        a=i*pi/2-pi/2;dx=sin(a);dy=-cos(a)
        x=40+round(21*cos(a));y=40+round(21*sin(a));col='R' if i==active else 'N'
        tip=(40+round((26+2*sin(t*2*pi) if i==active else 24)*cos(a)),40+round((26+2*sin(t*2*pi) if i==active else 24)*sin(a)))
        poly(c,[tip,(40+round(7*dx),40+round(7*dy)),(40-round(7*dx),40-round(7*dy))],col)
    c.rect(37,37,7,7,'D')
    # Compact cardinal letters, drawn by hand for unambiguous English orientation.
    line(c,[(37,13),(37,5),(43,13),(43,5)],'D',1)
    line(c,[(74,36),(68,36),(68,44),(74,44)],'D',1);line(c,[(68,40),(73,40)],'D',1)
    line(c,[(43,67),(37,67),(37,71),(43,71),(43,75),(37,75)],'D',1)
    line(c,[(5,36),(6,44),(9,40),(12,44),(13,36)],'D',1)


def frame_north(f,n):
    c=Canvas();compass(c,0,f/n);c.outline();return c


def frame_east(f,n):
    c=Canvas();compass(c,1,f/n);c.outline();return c


def frame_south(f,n):
    c=Canvas();compass(c,2,f/n);c.outline();return c


def frame_west(f,n):
    c=Canvas();compass(c,3,f/n);c.outline();return c


def frame_up(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*2*pi))
    poly(c,[(40,6+d),(69,34+d),(51,34+d),(51,72+d),(29,72+d),(29,34+d),(11,34+d)],'B');line(c,[(34,39+d),(34,66+d)],'C',3);c.outline();return c


def frame_down(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*2*pi))
    poly(c,[(40,73+d),(69,45+d),(51,45+d),(51,7+d),(29,7+d),(29,45+d),(11,45+d)],'P');line(c,[(34,13+d),(34,40+d)],'M',3);c.outline();return c


def frame_high(f,n):
    c=Canvas();t=f/n
    c.rect(5,69,70,6,'G');c.rect(36,12,23,57,'N');c.rect(39,15,17,5,'C');c.rect(39,25,17,5,'C');c.rect(39,35,17,5,'C');c.rect(39,45,17,5,'C');c.rect(39,55,17,5,'C')
    c.rect(9,53,18,16,'T');poly(c,[(6,53),(18,43),(30,53)],'R');c.rect(16,60,6,9,'H')
    d=round(2*sin(t*2*pi));line(c,[(67,67),(67,14+d)],'O',3);poly(c,[(61,21+d),(67,8+d),(73,21+d)],'O');c.rect(35,10,25,3,'Y');c.outline();return c


def frame_long(f,n):
    c=Canvas();t=f/n
    # A long measuring ribbon is compared with a short ribbon, on a shared baseline.
    c.rect(7,22,65,13,'Y');c.rect(7,22,65,3,'L')
    for i in range(13):c.rect(9+i*5,25,1,7 if i%2==0 else 4,'H')
    c.rect(7,47,25,10,'N');c.rect(7,47,25,2,'W');line(c,[(7,14),(7,40)],'D',1);line(c,[(72,14),(72,40)],'D',1)
    d=round(2*sin(t*2*pi));line(c,[(13,13+d),(66,13+d)],'O',3);poly(c,[(8,13+d),(18,7+d),(18,19+d)],'O');poly(c,[(72,13+d),(62,7+d),(62,19+d)],'O');c.outline();return c

ORIENTATION={
 'north':(frame_north,'A compass rose highlights the north bearing and the letter N.'),
 'east':(frame_east,'A compass rose highlights the east bearing and the letter E.'),
 'south':(frame_south,'A compass rose highlights the south bearing and the letter S.'),
 'west':(frame_west,'A compass rose highlights the west bearing and the letter W.'),
 'up':(frame_up,'A prominent arrow points upward.'),
 'down':(frame_down,'A prominent arrow points downward.'),
 'high':(frame_high,'A tall building stands above a small house, with its vertical height highlighted.'),
 'long':(frame_long,'A long measuring ribbon is contrasted with a shorter ribbon.'),
}
