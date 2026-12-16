"""Individual ordinal and repetition concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_first(f,n):
    c=Canvas();t=f/n
    # A winner stands on the tallest podium block, marked with the numeral one.
    c.rect(8,49,21,24,'N');c.rect(29,38,22,35,'Y');c.rect(51,56,21,17,'T');digit(c,35,48,1,'D',3);digit(c,15,57,2,'D',2);digit(c,58,60,3,'D',2);c.rect(34,7,12,12,'E');c.rect(34,7,12,4,'h');c.rect(32,19,16,13,'B');c.rect(35,32,4,6,'D');c.rect(42,32,4,6,'D');d=round(3*sin(t*2*pi));line(c,[(33,21),(26,16-d),(25,9-d)],'E',4);line(c,[(47,21),(54,16-d),(55,9-d)],'E',4);c.outline();return c


def frame_third(f,n):
    c=Canvas();t=f/n
    # Three racing boats approach the finish at different positions; boat three is selected.
    c.rect(5,5,70,69,'B');c.rect(5,27,70,2,'C');c.rect(5,49,70,2,'C');c.rect(69,5,5,69,'W')
    for i in range(7):c.rect(69,5+i*10,5,5,'D')
    for i,(x,y,col) in enumerate(((48,15,'R'),(33,37,'G'),(18,59,'Y'))):
        d=round(3*sin(t*2*pi+i));poly(c,[(x+d-10,y-5),(x+d+7,y-5),(x+d+14,y),(x+d+7,y+5),(x+d-10,y+5)],col);c.rect(x+d-5,y-3,7,6,'W');digit(c,x+d-3,y-2,i+1,'D',1)
    line(c,[(7,52),(7,69),(36,69)],'O',2);c.outline();return c


def frame_fourth(f,n):
    c=Canvas();t=f/n
    # The fourth railway carriage is highlighted within a numbered line of five carriages.
    c.rect(5,51,70,4,'D');c.rect(5,62,70,4,'D')
    for x in range(6,75,7):c.rect(x,51,3,15,'H')
    for i in range(5):
        x=6+i*14;c.rect(x,32,12,17,'Y' if i==3 else 'B');c.rect(x+2,35,8,5,'C');digit(c,x+4,42,i+1,'D',1);c.rect(x+1,48,4,5,'K');c.rect(x+8,48,4,5,'K')
    d=round(2*sin(t*2*pi));poly(c,[(48,10+d),(56,10+d),(56,19+d),(61,19+d),(52,29+d),(43,19+d),(48,19+d)],'O');c.outline();return c


def frame_fifth(f,n):
    c=Canvas();t=f/n
    # Five books occupy a shelf; the fifth book is lifted slightly for identification.
    c.rect(5,65,70,9,'H')
    for i,col in enumerate(('B','G','R','P','Y')):
        x=8+i*13;y=24-(round(5*(1+sin(t*2*pi))) if i==4 else 0);c.rect(x,y,11,39,col);c.rect(x+2,y+4,7,3,'W');digit(c,x+4,y+12,i+1,'D',1);c.rect(x+1,y+34,9,2,'L')
    line(c,[(60,10),(73,10),(73,14)],'O',2);c.outline();return c


def frame_once(f,n):
    c=Canvas();t=f/n
    # One rubber stamp makes exactly one visible imprint on a sheet.
    c.rect(10,47,60,26,'W');c.rect(13,50,54,20,'L');u=min(1,t*1.6);d=round(19*sin(pi*u));c.rect(35,7+d,10,16,'H');c.rect(25,23+d,30,10,'T');c.rect(27,32+d,26,5,'D');
    if t>.35:
        c.rect(30,53,20,13,'B');digit(c,37,55,1,'W',2)
    c.outline();return c


def frame_twice(f,n):
    c=Canvas();t=f/n
    # Two distinct bell strikes are recorded as two completed marks.
    d=round(3*sin(t*8*pi));poly(c,[(24+d,46),(28+d,18),(34+d,11),(46+d,11),(52+d,18),(56+d,46)],'Y');c.rect(22+d,44,36,5,'O');c.rect(37+d,49,6,6,'H');c.rect(37,6,6,6,'T');
    for i in range(2):
        x=17+i*29;c.rect(x,61,17,12,'N');
        if t>(.15+i*.43):line(c,[(x+3,66),(x+7,70),(x+14,63)],'G',2)
    c.outline();return c

NUMBERS_ORDINALS={
 'first':(frame_first,'A winner stands on podium position number one.'),
 'third':(frame_third,'The third-placed racing boat is highlighted behind two leading boats.'),
 'fourth':(frame_fourth,'The fourth of five numbered railway carriages is highlighted.'),
 'fifth':(frame_fifth,'The fifth of five numbered books is lifted from a shelf.'),
 'once':(frame_once,'One stamp produces exactly one numbered impression.'),
 'twice':(frame_twice,'Two completed marks record two bell strikes.'),
}
