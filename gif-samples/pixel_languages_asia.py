"""Individually drawn Asian and Oceanian national flags. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_western_europe import cloth
from math import sin,pi,cos


def frame_china(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'R')
        for cx,cy,r,angle in ((10,10,7,-pi/2),(21,4,2.7,2.6),(25,9,2.7,3.0),(25,16,2.7,3.5),(21,21,2.7,4.0)):
            pts=[]
            for i in range(10):
                a=angle+i*pi/5;rr=r if i%2==0 else r*.39;pts.append((cx+round(rr*cos(a)),cy+round(rr*sin(a))))
            poly(c,pts,'Y')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_japan(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'W');poly(c,[(30+round(12*cos(a*pi/36)),20+round(12*sin(a*pi/36))) for a in range(72)],'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_india(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,13,'O');c.rect(0,13,w,14,'W');c.rect(0,27,w,13,'G');line(c,[(30+round(6*cos(a*pi/36)),20+round(6*sin(a*pi/36))) for a in range(73)],'b',1)
        for i in range(24):
            a=i*pi/12;line(c,[(30,20),(30+round(5*cos(a)),20+round(5*sin(a)))],'b',1)
        c.set(30,20,'b')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_pakistan(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'G');c.rect(0,0,15,h,'W');poly(c,[(35+round(12*cos(a*pi/36)),21+round(12*sin(a*pi/36))) for a in range(72)],'W');poly(c,[(40+round(10*cos(a*pi/36)),16+round(10*sin(a*pi/36))) for a in range(72)],'G');pts=[]
        for i in range(10):
            a=-pi/2+i*pi/5;r=6 if i%2==0 else 2.4;pts.append((45+round(r*cos(a)),11+round(r*sin(a))))
        poly(c,pts,'W')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_bangladesh(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'G');poly(c,[(27+round(12*cos(a*pi/36)),18+round(12*sin(a*pi/36))) for a in range(72)],'R')
    return cloth(Canvas(),f,n,60,36,paint)


def frame_south_korea(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'W');cx=30;cy=20;r=10;angle=.56
        for y in range(10,31):
            for x in range(20,41):
                dx=x-cx;dy=y-cy
                if dx*dx+dy*dy<=r*r:
                    u=dx*cos(angle)+dy*sin(angle);v=-dx*sin(angle)+dy*cos(angle);red=v<0
                    if (u+5)**2+v*v<=25:red=True
                    if (u-5)**2+v*v<=25:red=False
                    c.set(x,y,'R' if red else 'B')
        for x,y,a,pattern in ((12,9,-.9,(0,0,0)),(48,9,.9,(1,0,1)),(12,31,.9,(0,1,0)),(48,31,-.9,(1,1,1))):
            for j,broken in enumerate(pattern):
                off=(j-1)*3;px=x-off*sin(a);py=y+off*cos(a)
                for lo,hi in ((-5,-1),(1,5)) if broken else ((-5,5),):line(c,[(round(px+lo*cos(a)),round(py+lo*sin(a))),(round(px+hi*cos(a)),round(py+hi*sin(a)))],'K',2)
    return cloth(Canvas(),f,n,60,40,paint)


def frame_philippines(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,15,'B');c.rect(0,15,w,15,'R');poly(c,[(0,0),(26,15),(0,30)],'W');cx=10;cy=15
        poly(c,[(cx+round(4*cos(a*pi/16)),cy+round(4*sin(a*pi/16))) for a in range(32)],'Y')
        for i in range(8):
            a=i*pi/4;line(c,[(cx+round(4*cos(a)),cy+round(4*sin(a))),(cx+round(6*cos(a)),cy+round(6*sin(a)))],'Y',1)
        for cx,cy in ((3,5),(3,25),(21,15)):
            pts=[]
            for i in range(10):
                a=-pi/2+i*pi/5;r=2.5 if i%2==0 else 1;pts.append((cx+round(r*cos(a)),cy+round(r*sin(a))))
            poly(c,pts,'Y')
    return cloth(Canvas(),f,n,60,30,paint)


def frame_australia(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'b');poly(c,[(0,0),(4,0),(30,12),(30,15),(26,15),(0,3)],'W');poly(c,[(26,0),(30,0),(30,3),(4,15),(0,15),(0,12)],'W');line(c,[(0,0),(30,15)],'R',1);line(c,[(30,0),(0,15)],'R',1);c.rect(12,0,6,15,'W');c.rect(0,5,30,5,'W');c.rect(14,0,2,15,'R');c.rect(0,7,30,2,'R')
        for cx,cy,r,points in ((15,23,5,7),(45,5,3,7),(38,15,3,7),(53,12,3,7),(45,25,3,7),(50,18,2,5)):
            pts=[]
            for i in range(points*2):
                a=-pi/2+i*pi/points;rr=r if i%2==0 else r*.4;pts.append((cx+round(rr*cos(a)),cy+round(rr*sin(a))))
            poly(c,pts,'W')
    return cloth(Canvas(),f,n,60,30,paint)

LANGUAGES_ASIA={
 'china':(frame_china,'Chinese national flag with one large and four small golden stars on red.'),
 'japan':(frame_japan,'Japanese national flag with a central red disc on white.'),
 'india':(frame_india,'Indian national flag with saffron, white and green bands and the Ashoka Chakra.'),
 'pakistan':(frame_pakistan,'Pakistani national flag with a white hoist stripe and white crescent and star on green.'),
 'bangladesh':(frame_bangladesh,'Bangladeshi national flag with a slightly hoist-offset red disc on green.'),
 'south korea':(frame_south_korea,'South Korean national flag with red-blue taegeuk and four black trigrams.'),
 'philippines':(frame_philippines,'Philippine national flag in peacetime configuration with blue above red and a white triangle containing a sun and three stars.'),
 'australia':(frame_australia,'Australian national flag with Union Flag canton, Commonwealth Star and Southern Cross.'),
}
