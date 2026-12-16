"""Individually authored geographical and directional concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_border(f,n):
    c=Canvas();t=f/n
    c.rect(6,7,68,66,'L');poly(c,[(6,7),(39,7),(34,21),(43,34),(36,48),(42,61),(38,73),(6,73)],'G');poly(c,[(39,7),(74,7),(74,73),(38,73),(42,61),(36,48),(43,34),(34,21)],'B');pts=[(39,7),(34,21),(43,34),(36,48),(42,61),(38,73)];line(c,pts,'W',4)
    for i in range(len(pts)-1):
        x,y=pts[i];xx,yy=pts[i+1]
        for k in (0,.5):
            a=round(x+(xx-x)*k);b=round(y+(yy-y)*k);c.rect(a-1,b,3,3,'D')
    y=12+round(50*t);x=39+round(3*sin(y*.3));c.rect(x-4,y,8,4,'Y');c.outline();return c


def frame_continent(f,n):
    c=Canvas();t=f/n
    # A simplified globe highlights the connected African landmass.
    cx=40;cy=40;r=33;poly(c,[(cx+round(r*cos(a*pi/36)),cy+round(r*sin(a*pi/36))) for a in range(72)],'B');poly(c,[(25,12),(37,10),(48,16),(55,20),(46,24),(36,21),(26,26),(18,23)],'N');poly(c,[(26,28),(45,27),(57,37),(50,47),(44,48),(41,61),(34,69),(29,58),(29,46),(19,39),(20,32)],'Y');poly(c,[(59,49),(63,48),(62,59),(58,63)],'G');poly(c,[(57,22),(69,29),(73,40),(65,45),(56,36),(51,31)],'N');d=round(2*sin(t*2*pi));line(c,[(15-d,29),(11-d,29),(11-d,68),(26-d,68)],'O',2);line(c,[(60+d,29),(64+d,29),(64+d,68),(48+d,68)],'O',2);c.outline();return c


def frame_flag(f,n):
    c=Canvas();t=f/n;c.rect(11,7,5,66,'N');c.rect(9,5,9,7,'Y');c.rect(5,70,19,4,'D');upper=[];lower=[]
    for i in range(11):
        x=16+i*5;y=15+round(5*sin(t*2*pi-i*.5)*i/10);upper.append((x,y));lower.append((x,y+32))
    poly(c,upper+lower[::-1],'P');line(c,[(x,y+16) for x,y in upper],'Y',5);c.outline();return c


def frame_northern(f,n):
    c=Canvas();t=f/n
    # The upper geographical region is highlighted relative to the equator.
    for y in range(8,73):
        for x in range(8,73):
            if (x-40)**2+(y-40)**2<=32**2:c.set(x,y,'C' if y<40 else 'B')
    poly(c,[(18,23),(24,17),(39,17),(45,26),(37,34),(29,31),(23,39),(17,31)],'G');poly(c,[(45,43),(58,44),(58,53),(51,66),(45,60),(39,49)],'N');line(c,[(9,40),(71,40)],'W',2);d=round(3*sin(t*2*pi));poly(c,[(36,22+d),(36,13+d),(31,13+d),(40,5+d),(49,13+d),(44,13+d),(44,22+d)],'O');c.outline();return c


def frame_southern(f,n):
    c=Canvas();t=f/n
    for y in range(8,73):
        for x in range(8,73):
            if (x-40)**2+(y-40)**2<=32**2:c.set(x,y,'B' if y<40 else 'C')
    poly(c,[(18,23),(25,16),(37,17),(46,26),(38,34),(27,31),(20,37)],'N');poly(c,[(43,44),(58,43),(59,52),(51,65),(44,61),(39,49)],'G');line(c,[(9,40),(71,40)],'W',2);d=round(3*sin(t*2*pi));poly(c,[(36,56+d),(44,56+d),(44,65+d),(49,65+d),(40,74+d),(31,65+d),(36,65+d)],'O');c.outline();return c


def frame_eastern(f,n):
    c=Canvas();t=f/n
    # A conventional north-up world map highlights its eastern side.
    c.rect(6,10,68,60,'B');c.rect(40,10,34,60,'C');poly(c,[(10,19),(23,14),(34,19),(30,28),(22,30),(25,38),(17,35),(12,28)],'N');poly(c,[(25,38),(34,42),(33,51),(28,62),(24,55)],'N');poly(c,[(44,17),(62,15),(72,22),(66,31),(60,28),(54,40),(48,32),(41,26)],'G');poly(c,[(45,36),(54,39),(51,54),(46,60),(41,48)],'G');poly(c,[(60,51),(70,51),(71,60),(61,63)],'G');line(c,[(40,11),(40,69)],'W',2);d=round(3*sin(t*2*pi));poly(c,[(49+d,34),(61+d,34),(61+d,29),(70+d,39),(61+d,49),(61+d,44),(49+d,44)],'O');c.outline();return c


def frame_western(f,n):
    c=Canvas();t=f/n
    c.rect(6,10,68,60,'B');c.rect(6,10,34,60,'C');poly(c,[(10,19),(23,14),(34,19),(30,28),(22,30),(25,38),(17,35),(12,28)],'G');poly(c,[(25,38),(34,42),(33,51),(28,62),(24,55)],'G');poly(c,[(44,17),(62,15),(72,22),(66,31),(60,28),(54,40),(48,32),(41,26)],'N');poly(c,[(45,36),(54,39),(51,54),(46,60),(41,48)],'N');poly(c,[(60,51),(70,51),(71,60),(61,63)],'N');line(c,[(40,11),(40,69)],'W',2);d=round(3*sin(t*2*pi));poly(c,[(31+d,34),(19+d,34),(19+d,29),(10+d,39),(19+d,49),(19+d,44),(31+d,44)],'O');c.outline();return c

LANGUAGES_GEOGRAPHY={
 'border':(frame_border,'A marked geographical boundary separates two territories.'),
 'continent':(frame_continent,'A simplified globe highlights Africa as an example of a continent.'),
 'flag':(frame_flag,'A generic flag waves from a flagpole.'),
 'northern':(frame_northern,'The northern half of a north-up globe is highlighted.'),
 'southern':(frame_southern,'The southern half of a north-up globe is highlighted.'),
 'eastern':(frame_eastern,'The eastern side of a conventional world-map layout is highlighted.'),
 'western':(frame_western,'The western side of a conventional world-map layout is highlighted.'),
}
