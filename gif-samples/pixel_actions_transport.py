"""Transport actions with distinct human activities and vehicle cues."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi,cos


def wheel(c,x,y,r=8):
    poly(c,[(x-r//2,y-r),(x+r//2,y-r),(x+r,y-r//2),(x+r,y+r//2),(x+r//2,y+r),(x-r//2,y+r),(x-r,y+r//2),(x-r,y-r//2)],'K')
    c.rect(x-3,y-3,7,7,'N');c.rect(x-1,y-1,3,3,'n')


def frame_drive(f,n):
    t=f/n;c=Canvas()
    x=round(4+10*progress(t,.05,.85));y=43
    c.rect(3,68,74,7,'n')
    poly(c,[(x,y),(x+10,y-4),(x+20,y-21),(x+42,y-21),(x+51,y-4),(x+61,y),(x+61,y+17),(x,y+17)],'B')
    poly(c,[(x+14,y-5),(x+23,y-17),(x+40,y-17),(x+48,y-5)],'C')
    c.rect(x+34,y-16,9,10,'S');c.rect(x+34,y-17,9,4,'H');c.rect(x+40,y-12,2,2,'K')
    line(c,[(x+39,y-7),(x+45,y-5)],'S',3)
    c.rect(x+46,y-10,3,6,'K');c.rect(x+28,y-18,2,13,'b')
    c.rect(x+4,y+3,52,3,'C');c.rect(x+56,y+3,5,5,'Y');c.rect(x+1,y+3,4,5,'R')
    wheel(c,x+13,y+18);wheel(c,x+48,y+18)
    for i in range(3):
        xx=round(7+i*25-20*t)%74;c.rect(xx,72,min(10,77-xx),2,'W')
    c.outline();return c


def frame_ride(f,n):
    t=f/n;c=Canvas()
    x=round(15+9*progress(t,.05,.85));y=60
    c.rect(3,72,74,4,'n')
    wheel(c,x,y,10);wheel(c,x+37,y,10)
    line(c,[(x,y),(x+15,y-20),(x+22,y),(x,y)],'G',3)
    line(c,[(x+15,y-20),(x+30,y-20),(x+22,y),(x+37,y),(x+30,y-20),(x+28,y-28)],'g',3)
    c.rect(x+10,y-23,12,3,'K');c.rect(x+26,y-29,9,3,'K')
    hx=x+18;hy=y-46
    c.rect(hx-6,hy,12,13,'S');c.rect(hx-7,hy-3,14,5,'H');c.rect(hx+3,hy+5,3,2,'K')
    poly(c,[(hx-6,hy+13),(hx+6,hy+12),(hx+4,y-22),(hx-8,y-22)],'P')
    line(c,[(hx+4,hy+15),(hx+9,hy+22),(x+31,y-28)],'S',4)
    k=round(7*sin(t*4*pi));j=round(6*cos(t*4*pi))
    line(c,[(hx-4,y-23),(x+23+k,y-15),(x+22+j,y-4)],'n',5)
    line(c,[(hx-3,y-23),(x+17-k,y-16),(x+22-j,y+1)],'K',5)
    c.outline();return c


def frame_travel(f,n):
    t=f/n;c=Canvas()
    # Two distinct locations connected by a moving suitcase and a route.
    poly(c,[(3,45),(14,30),(25,45)],'R');c.rect(6,45,17,19,'T');c.rect(12,53,6,11,'b')
    c.rect(57,27,19,37,'B');c.rect(59,29,15,3,'C')
    for yy in (35,43,51):
        for xx in (60,68):c.rect(xx,yy,4,5,'W')
    line(c,[(25,65),(32,56),(44,56),(52,65)],'n',2)
    p=progress(t,.1,.8);x=round(27+20*p);y=round(46-8*sin(pi*p))
    c.rect(x-7,y,14,18,'O');c.rect(x-5,y+2,10,3,'Y');c.rect(x-3,y-5,6,5,'K');c.rect(x-1,y-3,2,3,'W')
    c.rect(x-5,y+18,3,3,'K');c.rect(x+3,y+18,3,3,'K')
    poly(c,[(28,12),(28,17),(46,17),(46,21),(54,14),(46,7),(46,12)],'G')
    c.outline();return c


ACTION_TRANSPORT={
 'drive':(frame_drive,'A visible driver steers a moving car along a road.'),
 'ride':(frame_ride,'A cyclist grips the handlebars and pedals a bicycle.'),
 'travel':(frame_travel,'A suitcase moves along a route from a house toward another destination.'),
}
