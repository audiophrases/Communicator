"""Individually authored geometry and measurement-unit scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_circle(f,n):
    c=Canvas();t=f/n
    # A compass traces the circumference of a circle around a fixed central point.
    cx=40;cy=40;r=28;pts=[(cx+round(r*cos(a*pi/64)),cy+round(r*sin(a*pi/64))) for a in range(129)];line(c,pts,'B',4);a=t*2*pi;x=cx+round(r*cos(a));y=cy+round(r*sin(a));line(c,[(cx,cy),(x,y)],'N',3);c.rect(cx-2,cy-2,5,5,'D');c.rect(x-3,y-3,7,7,'O');c.outline();return c


def frame_square(f,n):
    c=Canvas();t=f/n
    # Four equal sides and four right angles form a square.
    c.rect(15,15,50,50,'B');c.rect(20,20,40,40,'C');
    for x,y,sx,sy in ((23,23,1,1),(57,23,-1,1),(57,57,-1,-1),(23,57,1,-1)):
        line(c,[(x+sx*7,y),(x,y),(x,y+sy*7)],'W',2)
    pts=((15,15),(65,15),(65,65),(15,65),(15,15));u=t*4;i=int(u);v=u-i;x=round(pts[i][0]+v*(pts[i+1][0]-pts[i][0]));y=round(pts[i][1]+v*(pts[i+1][1]-pts[i][1]));c.rect(x-3,y-3,7,7,'Y');c.outline();return c


def frame_shape(f,n):
    c=Canvas();t=f/n
    # Three differently shaped pieces correspond to three matching openings.
    c.rect(5,37,70,37,'T');c.rect(9,43,17,25,'H');c.rect(32,43,17,25,'H');c.rect(55,43,17,25,'H');u=min(1,t*1.35);d=round(25*u);poly(c,[(17+round(8*cos(a*pi/12)),29+d+round(8*sin(a*pi/12))) for a in range(24)],'R');c.rect(33,21+d,15,16,'B');poly(c,[(63,20+d),(55,36+d),(71,36+d)],'G');c.outline();return c


def frame_metre(f,n):
    c=Canvas();t=f/n
    # A one-metre measuring stick is marked in ten equal decimetre sections.
    c.rect(8,29,64,20,'T');c.rect(8,29,64,4,'L')
    for i in range(11):x=10+i*6;c.rect(x,34,1,10 if i%5==0 else 6,'D')
    digit(c,25,7,1,'D',4);line(c,[(44,27),(44,12),(50,19),(56,12),(56,27)],'D',3);d=round(2*sin(t*2*pi));line(c,[(10,55),(10,60+d),(70,60+d),(70,55)],'O',2);poly(c,[(10,60+d),(16,56+d),(16,64+d)],'O');poly(c,[(70,60+d),(64,56+d),(64,64+d)],'O');c.outline();return c


def frame_kilometre(f,n):
    c=Canvas();t=f/n
    # A roadside kilometre marker establishes a one-kilometre distance.
    c.rect(5,5,70,69,'G');poly(c,[(28,5),(47,5),(72,74),(7,74)],'N');line(c,[(37,5),(39,74)],'W',1);c.rect(52,26,21,32,'W');c.rect(52,26,21,7,'R');digit(c,59,37,1,'D',3);line(c,[(55,53),(55,47),(59,50),(55,50),(59,54)],'D',1);line(c,[(61,54),(61,48),(64,51),(67,48),(67,54)],'D',1);c.rect(61,58,3,11,'D');y=10+round(39*t);x=30-round((y-10)*.2);c.rect(x,y,10,14,'B');c.rect(x+2,y+2,6,5,'C');c.outline();return c


def frame_mile(f,n):
    c=Canvas();t=f/n
    # A road sign reading one mile distinguishes this unit from the kilometre sign.
    c.rect(5,5,70,69,'C');c.rect(5,45,70,29,'G');c.rect(5,62,70,10,'N');c.rect(12,21,56,31,'B');c.rect(15,24,50,25,'W');digit(c,19,29,1,'D',3);line(c,[(34,43),(34,31),(40,37),(46,31),(46,43)],'D',2);c.rect(51,35,3,9,'D');c.rect(51,29,3,3,'D');c.rect(37,52,5,14,'N');x=7+round(48*t);c.rect(x,57,18,8,'R');c.rect(x+4,54,10,6,'R');c.rect(x+5,55,7,4,'C');c.rect(x+2,64,5,5,'D');c.rect(x+12,64,5,5,'D');c.outline();return c


def frame_exact(f,n):
    c=Canvas();t=f/n
    # A fitted component matches the dimensions of its opening with no gap.
    c.rect(8,36,64,36,'N');c.rect(29,36,22,22,'W');d=round(24*min(1,t*1.35));c.rect(29,12+d,22,22,'B');c.rect(32,15+d,16,3,'C');line(c,[(23,36),(23,58)],'O',2);line(c,[(57,36),(57,58)],'O',2)
    if t>.7:line(c,[(31,65),(37,70),(48,62)],'G',3)
    c.outline();return c


def frame_approximately(f,n):
    c=Canvas();t=f/n
    # A pointer wavers around a target reading, rather than landing on an exact value.
    c.rect(8,33,64,23,'W');c.rect(8,33,64,3,'N')
    for i in range(11):x=10+i*6;c.rect(x,38,1,12 if i%5==0 else 7,'D')
    c.rect(34,58,12,4,'Y');d=round(5*sin(t*2*pi));poly(c,[(35+d,13),(45+d,13),(45+d,23),(50+d,23),(40+d,33),(30+d,23),(35+d,23)],'O');line(c,[(26,68),(31,65),(36,68),(41,71),(46,68),(51,65),(56,68)],'B',2);c.outline();return c

NUMBERS_GEOMETRY={
 'circle':(frame_circle,'A moving compass radius traces a circular circumference.'),
 'square':(frame_square,'A square with four equal sides and marked right angles is traced around its perimeter.'),
 'shape':(frame_shape,'Circular, square and triangular pieces move toward their matching openings.'),
 'metre':(frame_metre,'A one-metre measuring stick has ten equal subdivisions and a 1 m notation.'),
 'kilometre':(frame_kilometre,'A roadside marker displaying one kilometre accompanies a road journey.'),
 'mile':(frame_mile,'A road sign displaying 1 mi accompanies a moving car.'),
 'exact':(frame_exact,'A component fits precisely into its matching opening.'),
 'approximately':(frame_approximately,'A measuring pointer varies slightly around a target reading.'),
}
