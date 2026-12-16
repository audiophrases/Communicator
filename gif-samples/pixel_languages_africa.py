"""Individually drawn African national flags. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_western_europe import cloth
from math import sin,pi,cos


def frame_algeria(f,n):
    def paint(c,w,h):
        c.rect(0,0,30,h,'G');c.rect(30,0,30,h,'W')
        poly(c,[(28+round(10*cos(a*pi/24)),20+round(10*sin(a*pi/24))) for a in range(48)],'R')
        for y in range(9,31):
            for x in range(18,42):
                if (x-32)**2+(y-20)**2<=8**2:c.set(x,y,'G' if x<30 else 'W')
        pts=[]
        for i in range(10):
            a=i*pi/5;r=6 if i%2==0 else 2.4;pts.append((34+round(r*cos(a)),20+round(r*sin(a))))
        poly(c,pts,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_morocco(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'R');pts=[(30+round(11*cos(-pi/2+i*2*pi/5)),20+round(11*sin(-pi/2+i*2*pi/5))) for i in range(5)];line(c,[pts[i] for i in (0,2,4,1,3,0)],'G',2)
    return cloth(Canvas(),f,n,60,40,paint)


def frame_egypt(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,13,'R');c.rect(0,13,w,14,'W');c.rect(0,27,w,13,'K')
        # Simplified golden Eagle of Saladin.
        poly(c,[(24,16),(28,18),(29,15),(32,15),(33,18),(36,16),(35,23),(32,24),(31,26),(28,24),(25,23)],'Y');c.rect(29,19,3,4,'W');c.rect(29,19,3,1,'R');c.rect(29,22,3,1,'K');c.rect(26,25,8,1,'O')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_nigeria(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'G');c.rect(20,0,20,h,'W');c.rect(40,0,20,h,'G')
    return cloth(Canvas(),f,n,60,30,paint)


def frame_senegal(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'G');c.rect(20,0,20,h,'Y');c.rect(40,0,20,h,'R');pts=[]
        for i in range(10):
            a=-pi/2+i*pi/5;r=7 if i%2==0 else 2.8;pts.append((30+round(r*cos(a)),20+round(r*sin(a))))
        poly(c,pts,'G')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_south_africa(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,20,'R');c.rect(0,20,w,20,'b')
        poly(c,[(0,0),(35,14),(60,14),(60,26),(35,26),(0,40)],'W')
        poly(c,[(0,3),(34,16),(60,16),(60,24),(34,24),(0,37)],'G')
        poly(c,[(0,8),(25,20),(0,32)],'Y');poly(c,[(0,12),(18,20),(0,28)],'K')
    return cloth(Canvas(),f,n,60,40,paint)

LANGUAGES_AFRICA={
 'algeria':(frame_algeria,'Algerian national flag with green and white fields and a red crescent and star.'),
 'morocco':(frame_morocco,'Moroccan national flag with a green interlaced pentagram on red.'),
 'egypt':(frame_egypt,'Egyptian national flag with red, white and black bands and a simplified golden eagle.'),
 'nigeria':(frame_nigeria,'Nigerian national flag with green, white and green vertical bands.'),
 'senegal':(frame_senegal,'Senegalese national flag with green, yellow and red vertical bands and a green star.'),
 'south africa':(frame_south_africa,'South African national flag with its distinctive green Y-shaped band, black triangle and multicoloured fields.'),
}
