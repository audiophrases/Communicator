"""Individually drawn astronomical and atmospheric concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_moon(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'D');x=40;y=39;r=26;poly(c,[(x+round(r*cos(a*pi/32)),y+round(r*sin(a*pi/32))) for a in range(64)],'W');poly(c,[(40,13),(53,17),(63,27),(66,39),(62,53),(51,62),(40,65),(48,52),(50,39),(47,26)],'N')
    for x,y,r in ((28,28,6),(44,48,8),(26,48,4),(48,24,4)):
        poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'N');line(c,[(x-r+1,y),(x,y+r-1),(x+r-1,y)],'D',1)
    for i,(x,y) in enumerate(((12,13),(68,10),(10,60),(70,67))):c.rect(x,y,2+(1 if int(t*4+i)%4==0 else 0),2,'Y')
    c.outline();return c


def frame_earth(f,n):
    c=Canvas();t=f/n
    # A rotating globe with recognizable continental masses and blue oceans.
    x=40;y=40;r=31;poly(c,[(x+round(r*cos(a*pi/40)),y+round(r*sin(a*pi/40))) for a in range(80)],'B');d=round(4*sin(t*2*pi));poly(c,[(15+d,22),(24+d,13),(37+d,14),(41+d,23),(33+d,30),(32+d,37),(24+d,39),(21+d,30)],'G');poly(c,[(31+d,38),(43+d,41),(46+d,49),(39+d,61),(33+d,67),(29+d,56)],'G');poly(c,[(47+d,20),(55+d,15),(64+d,22),(63+d,31),(54+d,33),(51+d,42),(43+d,36)],'G');poly(c,[(50+d,41),(61+d,37),(64+d,48),(57+d,58),(51+d,50)],'g');poly(c,[(19,18),(28,11),(42,10),(53,14),(43,17),(30,17)],'W');line(c,[(16,47),(21,57),(29,64)],'C',2);line(c,[(18+d,27),(27+d,24),(36+d,26)],'W',2);c.outline();return c


def frame_planet(f,n):
    c=Canvas();t=f/n
    # A ringed planet is seen against a dark background with a moving small moon.
    c.rect(5,5,70,69,'D');r=23;poly(c,[(40+round(r*cos(a*pi/32)),40+round(r*sin(a*pi/32))) for a in range(64)],'O');poly(c,[(19,31),(31,26),(51,26),(61,34),(62,42),(48,38),(32,38),(18,43)],'Y');poly(c,[(20,48),(34,46),(49,47),(58,53),(52,59),(36,62),(24,56)],'T');pts=[(40+round(34*cos(a*pi/40)),40+round(12*sin(a*pi/40))) for a in range(81)];line(c,pts,'L',3);line(c,[(17,31),(24,24),(35,18),(47,18),(57,24),(62,33)],'O',3);a=t*2*pi;x=40+round(31*cos(a));y=40+round(29*sin(a));c.rect(x-2,y-2,5,5,'N');c.rect(12,11,2,2,'W');c.rect(68,65,2,2,'W');c.outline();return c


def frame_space(f,n):
    c=Canvas();t=f/n
    # Deep space is illustrated with a star field, distant planet and small spacecraft.
    c.rect(5,5,70,69,'D');r=18;poly(c,[(24+round(r*cos(a*pi/24)),55+round(r*sin(a*pi/24))) for a in range(48)],'B');poly(c,[(12,45),(20,38),(32,41),(36,49),(26,54),(16,51)],'G');poly(c,[(28,56),(36,60),(29,69),(21,66)],'G')
    for i,(x,y) in enumerate(((10,10),(25,16),(40,9),(65,12),(69,32),(48,49),(66,66),(50,70))):c.rect(x,y,3 if int(t*5+i)%5==0 else 2,2,'W')
    d=round(8*sin(t*pi));x=46+d;y=32-d//2;poly(c,[(x-7,y+6),(x-4,y-6),(x+8,y-12),(x+10,y+1),(x+3,y+11)],'W');c.rect(x+1,y-4,5,5,'C');poly(c,[(x-7,y+3),(x-13,y+11),(x-5,y+10)],'R');poly(c,[(x+1,y+11),(x+1,y+17),(x+7,y+10)],'R');poly(c,[(x-7,y+9),(x-3,y+13),(x-13,y+19)],'O');c.outline();return c


def frame_sky(f,n):
    c=Canvas();t=f/n
    # A broad expanse of blue sky occupies almost the entire composition.
    c.rect(5,5,70,69,'C');c.rect(5,5,70,20,'B');c.rect(5,25,70,2,'b');d=round(6*sin(t*2*pi));poly(c,[(12+d,37),(15+d,29),(25+d,29),(30+d,23),(42+d,23),(49+d,31),(58+d,32),(61+d,39),(55+d,44),(15+d,44)],'W');poly(c,[(45-d//2,13),(51-d//2,8),(58-d//2,8),(64-d//2,14),(62-d//2,18),(47-d//2,18)],'W');poly(c,[(5,69),(20,64),(35,69),(50,66),(75,69),(75,74),(5,74)],'G');c.outline();return c


def frame_sunny(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');r=15;x=40;y=29;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'Y');d=round(3*sin(t*2*pi))
    for i in range(12):a=i*pi/6;line(c,[(x+round(20*cos(a)),y+round(20*sin(a))),(x+round((25+d)*cos(a)),y+round((25+d)*sin(a)))],'O',3)
    poly(c,[(5,62),(22,49),(39,58),(58,51),(75,60),(75,74),(5,74)],'G');c.rect(12,61,15,12,'L');poly(c,[(9,61),(19,53),(30,61)],'R');c.rect(18,66,5,7,'H');c.outline();return c


def frame_rise(f,n):
    c=Canvas();t=f/n
    # The sun visibly rises above a fixed horizon.
    c.rect(5,5,70,69,'C');c.rect(5,35,70,18,'L');u=min(1,t*1.4);y=61-round(34*u);r=16;poly(c,[(40+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'Y');c.rect(5,53,70,21,'B');line(c,[(5,53),(75,53)],'W',1);d=round(5*u);c.rect(34-d,57,12+2*d,3,'Y');c.rect(30-d,65,20+2*d,2,'L');c.outline();return c


def frame_shine(f,n):
    c=Canvas();t=f/n
    # Light from a lamp illuminates an otherwise dark surface.
    c.rect(5,5,70,69,'D');poly(c,[(15,13),(34,13),(41,25),(34,37),(15,37),(9,25)],'N');c.rect(13,17,18,16,'B');poly(c,[(34,16),(43,21),(43,29),(34,34)],'Y');d=round(4*sin(t*2*pi));poly(c,[(43,21),(73,8+d),(73,55-d),(43,29)],'y');poly(c,[(43,23),(73,17+d),(73,44-d),(43,27)],'Y');c.rect(68,8,7,48,'L');c.rect(65,19+d,3,21-d,'W');c.outline();return c

NATURE_SPACE={
 'moon':(frame_moon,'A cratered Moon appears in a dark starry sky.'),
 'earth':(frame_earth,'A blue globe with green continental landmasses represents planet Earth.'),
 'planet':(frame_planet,'A ringed planet with a small moving moon illustrates the astronomical category.'),
 'space':(frame_space,'A small spacecraft travels through a star field beside a distant planet.'),
 'sky':(frame_sky,'A wide blue sky with drifting clouds extends above a narrow horizon.'),
 'sunny':(frame_sunny,'A bright sun illuminates a clear outdoor landscape.'),
 'rise':(frame_rise,'The sun rises visibly above a fixed horizon.'),
 'shine':(frame_shine,'A lamp projects a bright beam onto a dark surface.'),
}
