"""Individually drawn national flags of the Americas. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_western_europe import cloth
from math import sin,pi,cos


def frame_canada(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'W');c.rect(0,0,15,h,'R');c.rect(45,0,15,h,'R');poly(c,[(30,3),(33,10),(36,8),(35,15),(41,12),(40,17),(44,18),(36,24),(37,26),(31,25),(31,28),(29,28),(29,25),(23,26),(24,24),(16,18),(20,17),(19,12),(25,15),(24,8),(27,10)],'R')
    return cloth(Canvas(),f,n,60,30,paint)


def frame_united_states(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'W')
        for i in range(13):
            if i%2==0:
                y=round(i*h/13);c.rect(0,y,w,round((i+1)*h/13)-y,'R')
        ch=round(h*7/13);c.rect(0,0,24,ch,'b')
        for row in range(9):
            count=6 if row%2==0 else 5
            for j in range(count):c.set(2+j*4+(2 if row%2 else 0),1+row*2,'W')
    return cloth(Canvas(),f,n,60,32,paint)


def frame_mexico(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'G');c.rect(20,0,20,h,'W');c.rect(40,0,20,h,'R');cx=30;cy=h//2
        # Simplified eagle, snake, cactus and wreath.
        poly(c,[(cx-7,cy-5),(cx-1,cy-2),(cx,cy-8),(cx+4,cy-7),(cx+7,cy-4),(cx+3,cy-3),(cx+5,cy+3),(cx-4,cy+3)],'H');c.rect(cx+3,cy-6,2,2,'Y');line(c,[(cx+6,cy-3),(cx+9,cy-1),(cx+6,cy+1)],'G',1);c.rect(cx-2,cy+3,5,5,'G');line(c,[(cx-7,cy+4),(cx-5,cy+8),(cx,cy+10),(cx+5,cy+8),(cx+7,cy+4)],'G',2);c.rect(cx-4,cy+8,8,2,'R')
    return cloth(Canvas(),f,n,60,34,paint)


def frame_brazil(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'G');poly(c,[(30,5),(54,21),(30,37),(6,21)],'Y');cx=30;cy=21;r=11
        poly(c,[(cx+round(r*cos(a*pi/36)),cy+round(r*sin(a*pi/36))) for a in range(72)],'b')
        for y in range(10,33):
            for x in range(19,42):
                if (x-cx)**2+(y-cy)**2<=r*r and abs(y-(19+(x-30)*.28))<1.6:c.set(x,y,'W')
        for x,y in ((23,24),(27,28),(31,24),(34,29),(37,25),(26,16),(32,30),(22,27),(36,22)):c.set(x,y,'W')
    return cloth(Canvas(),f,n,60,42,paint)


def frame_argentina(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,13,'C');c.rect(0,13,w,14,'W');c.rect(0,27,w,13,'C');cx=30;cy=20
        for i in range(16):
            a=i*pi/8;line(c,[(cx+round(4*cos(a)),cy+round(4*sin(a))),(cx+round(7*cos(a)),cy+round(7*sin(a)))],'Y',1)
        poly(c,[(cx+round(4*cos(a*pi/16)),cy+round(4*sin(a*pi/16))) for a in range(32)],'O');c.set(29,19,'H');c.set(31,19,'H');c.set(30,22,'H')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_chile(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,20,'W');c.rect(0,20,w,20,'R');c.rect(0,0,20,20,'b');pts=[]
        for i in range(10):
            a=-pi/2+i*pi/5;r=7 if i%2==0 else 2.8;pts.append((10+round(r*cos(a)),10+round(r*sin(a))))
        poly(c,pts,'W')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_colombia(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,20,'Y');c.rect(0,20,w,10,'b');c.rect(0,30,w,10,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_venezuela(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,13,'Y');c.rect(0,13,w,14,'b');c.rect(0,27,w,13,'R')
        for i in range(8):
            a=pi*.14+i*pi*.72/7;cx=30-round(18*cos(a));cy=31-round(15*sin(a));pts=[]
            for j in range(10):
                aa=-pi/2+j*pi/5;r=2 if j%2==0 else .8;pts.append((cx+round(r*cos(aa)),cy+round(r*sin(aa))))
            poly(c,pts,'W')
    return cloth(Canvas(),f,n,60,40,paint)

LANGUAGES_AMERICAS={
 'canada':(frame_canada,'Canadian national flag with red side bands and a stylized red maple leaf.'),
 'united states':(frame_united_states,'United States national flag with thirteen stripes and fifty star markers in a blue canton.'),
 'mexico':(frame_mexico,'Mexican national flag with green, white and red vertical bands and a simplified central coat of arms.'),
 'brazil':(frame_brazil,'Brazilian national flag with a yellow diamond and blue celestial globe on green.'),
 'argentina':(frame_argentina,'Argentine national flag with sky-blue and white horizontal bands and the Sun of May.'),
 'chile':(frame_chile,'Chilean national flag with a white star in a blue canton above a red lower band.'),
 'colombia':(frame_colombia,'Colombian national flag with yellow occupying the upper half and blue and red below.'),
 'venezuela':(frame_venezuela,'Venezuelan national flag with yellow, blue and red bands and an arc of eight white stars.'),
}
