"""Individually drawn national flags with subtle cloth motion. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi

# Shared flag geometry preserves the actual national designs; each country has
# its own explicitly drawn heraldry, proportions and colour arrangement.
def cloth(c,f,n,w,h,paint):
    from PIL import Image
    flag=Canvas();paint(flag,w,h)
    x0=12;y0=13+(40-h)//2
    c.rect(7,8,4,65,'N');c.rect(6,5,6,6,'Y');c.rect(4,72,10,3,'D')
    for x in range(w):
        d=round(2*sin(f/n*2*pi-x*.12)*x/max(1,w-1))
        strip=flag.im.crop((x,0,x+1,h));c.im.alpha_composite(strip,(x0+x,y0+d))
    c.outline();return c


def frame_france(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'b');c.rect(20,0,20,h,'W');c.rect(40,0,20,h,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_germany(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,12,'K');c.rect(0,12,w,12,'R');c.rect(0,24,w,12,'Y')
    return cloth(Canvas(),f,n,60,36,paint)


def frame_italy(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'G');c.rect(20,0,20,h,'W');c.rect(40,0,20,h,'R')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_belgium(f,n):
    def paint(c,w,h):
        c.rect(0,0,18,h,'K');c.rect(18,0,18,h,'Y');c.rect(36,0,18,h,'R')
    return cloth(Canvas(),f,n,54,46,paint)


def frame_netherlands(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,13,'R');c.rect(0,13,w,14,'W');c.rect(0,27,w,13,'b')
    return cloth(Canvas(),f,n,60,40,paint)


def frame_ireland(f,n):
    def paint(c,w,h):
        c.rect(0,0,20,h,'G');c.rect(20,0,20,h,'W');c.rect(40,0,20,h,'O')
    return cloth(Canvas(),f,n,60,30,paint)


def frame_uk(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,h,'b')
        poly(c,[(0,0),(7,0),(60,26),(60,30),(53,30),(0,4)],'W')
        poly(c,[(53,0),(60,0),(60,4),(7,30),(0,30),(0,26)],'W')
        poly(c,[(0,0),(0,2),(27,16),(30,14)],'R')
        poly(c,[(60,30),(60,28),(33,14),(30,16)],'R')
        poly(c,[(0,30),(5,30),(30,17),(27,15)],'R')
        poly(c,[(60,0),(55,0),(30,13),(33,15)],'R')
        c.rect(25,0,10,h,'W');c.rect(0,10,w,10,'W');c.rect(27,0,6,h,'R');c.rect(0,12,w,6,'R')
    return cloth(Canvas(),f,n,60,30,paint)


def frame_spain(f,n):
    def paint(c,w,h):
        c.rect(0,0,w,10,'R');c.rect(0,10,w,20,'Y');c.rect(0,30,w,10,'R')
        # Simplified royal crown and quartered shield, placed toward the hoist.
        poly(c,[(15,13),(15,10),(17,12),(19,10),(21,12),(23,10),(23,13)],'R');c.rect(15,14,9,2,'O');c.rect(16,16,7,9,'W');c.rect(16,16,3,4,'R');c.rect(20,20,3,4,'R');c.rect(20,16,3,4,'O');c.rect(16,20,3,4,'Y');c.rect(19,19,2,3,'B');c.rect(13,17,2,8,'W');c.rect(25,17,2,8,'W');c.rect(13,25,14,1,'R')
    return cloth(Canvas(),f,n,60,40,paint)

LANGUAGES_WESTERN_EUROPE={
 'france':(frame_france,'French national flag: vertical blue, white and red tricolour.'),
 'germany':(frame_germany,'German national flag: horizontal black, red and gold tricolour.'),
 'italy':(frame_italy,'Italian national flag: vertical green, white and red tricolour.'),
 'belgium':(frame_belgium,'Belgian national flag: vertical black, yellow and red tricolour.'),
 'netherlands':(frame_netherlands,'Dutch national flag: horizontal red, white and blue tricolour.'),
 'ireland':(frame_ireland,'Irish national flag: vertical green, white and orange tricolour.'),
 'united kingdom':(frame_uk,'United Kingdom flag with superimposed crosses of the Union Flag.'),
 'spain':(frame_spain,'Spanish national flag with red and yellow bands and a simplified coat of arms.'),
}
