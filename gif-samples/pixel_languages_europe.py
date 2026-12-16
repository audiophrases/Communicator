"""Individually drawn European national flags. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_western_europe import cloth
from math import sin,pi,cos


def frame_portugal(f,n):
    def paint(c,w,h):
        c.rect(0,0,24,h,'G');c.rect(24,0,36,h,'R');poly(c,[(24+round(10*cos(a*pi/24)),20+round(10*sin(a*pi/24))) for a in range(48)],'Y');line(c,[(15,20),(33,20)],'O',1);line(c,[(24,10),(24,30)],'O',1);c.rect(19,13,10,12,'R');c.rect(21,15,6,8,'W');c.rect(23,16,2,2,'B');c.rect(21,19,2,2,'B');c.rect(25,19,2,2,'B');c.rect(23,21,2,2,'B')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_andorra(f,n):
    def paint(c,w,h):
        c.rect(0,0,19,h,'B');c.rect(19,0,22,h,'Y');c.rect(41,0,19,h,'R');poly(c,[(23,12),(37,12),(37,23),(34,27),(30,29),(26,27),(23,23)],'T');c.rect(25,14,10,10,'Y');c.rect(25,14,4,4,'R');c.rect(31,20,4,4,'R');c.rect(31,14,1,4,'R');c.rect(34,14,1,4,'R');c.rect(25,20,1,4,'R');c.rect(28,20,1,4,'R')
    return cloth(Canvas(),f,n,60,42,paint)


def frame_poland(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,19,'W');c.rect(0,19,w,19,'R')
    return cloth(Canvas(),f,n,60,38,paint)


def frame_romania(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'b');c.rect(20,0,20,h,'Y');c.rect(40,0,20,h,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_ukraine(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,20,'B');c.rect(0,20,w,20,'Y')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_russia(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,13,'W');c.rect(0,13,w,14,'B');c.rect(0,27,w,13,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_greece(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'W')
        for i in range(9):
            if i%2==0:
                y=round(i*h/9);c.rect(0,y,w,round((i+1)*h/9)-y,'B')
        s=round(h*5/9);c.rect(0,0,s,s,'B');a=round(s*2/5);b=round(s/5);c.rect(a,0,b,s,'W');c.rect(0,a,s,b,'W')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_turkey(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'R');poly(c,[(22+round(10*cos(a*pi/24)),20+round(10*sin(a*pi/24))) for a in range(48)],'W');poly(c,[(25+round(8*cos(a*pi/24)),20+round(8*sin(a*pi/24))) for a in range(48)],'R');pts=[]
        for i in range(10):
            a=pi+i*pi/5;r=6 if i%2==0 else 2.4;pts.append((36+round(r*cos(a)),20+round(r*sin(a))))
        poly(c,pts,'W')
    return cloth(Canvas(),f,n,60,40,paint)

LANGUAGES_EUROPE={
 'portugal':(frame_portugal,'Portuguese national flag with green and red fields and a simplified armillary sphere and shield.'),
 'andorra':(frame_andorra,'Andorran national flag with blue, yellow and red vertical bands and a simplified central shield.'),
 'poland':(frame_poland,'Polish national flag with white above red.'),
 'romania':(frame_romania,'Romanian national flag with blue, yellow and red vertical bands.'),
 'ukraine':(frame_ukraine,'Ukrainian national flag with blue above yellow.'),
 'russia':(frame_russia,'Russian national flag with horizontal white, blue and red bands.'),
 'greece':(frame_greece,'Greek national flag with nine alternating stripes and a white cross in a blue canton.'),
 'turkey':(frame_turkey,'Turkish national flag with a white crescent and five-pointed star on red.'),
}
