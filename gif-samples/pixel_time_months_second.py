"""Individually drawn July through December scenes. Calendar numbers establish exact identity; seasonal motifs are illustrative. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_months_first import month_header
from math import sin,pi,cos


def frame_july(f,n):
    c=Canvas();t=f/n;month_header(c,7,f,n)
    # A summer swimming pool with a person swimming beneath bright sunshine.
    c.rect(5,31,70,43,'T');c.rect(9,39,62,31,'W');c.rect(12,42,56,25,'B');c.rect(14,44,52,21,'C');c.rect(59,32,12,8,'Y');x=22+round(22*t);y=54;poly(c,[(x,y),(x+18,y-3),(x+25,y+1),(x+15,y+6),(x,y+5)],'S');c.rect(x+17,y-5,9,8,'E');c.rect(x+18,y-5,7,3,'H');d=round(4*sin(t*4*pi));line(c,[(x+14,y),(x+7,y-7+d),(x+1,y-4+d)],'S',4)
    for i in range(3):xx=14+int((t*15+i*17)%42);c.rect(xx,62,9,2,'W')
    c.outline();return c


def frame_august(f,n):
    c=Canvas();t=f/n;month_header(c,8,f,n)
    # A ripe sunflower turns gently toward the summer sun.
    c.rect(5,31,70,43,'C');c.rect(5,65,70,9,'G');d=round(3*sin(t*2*pi));x=37+d;y=47;line(c,[(39,72),(x,49)],'g',4);poly(c,[(39,65),(24,56),(16,58),(27,67)],'G');poly(c,[(39,60),(50,52),(63,54),(52,63)],'G')
    for i in range(10):a=i*pi/5;xx=x+round(10*cos(a));yy=y+round(10*sin(a));c.rect(xx-4,yy-4,9,9,'Y')
    poly(c,[(x+round(8*cos(a*pi/12)),y+round(8*sin(a*pi/12))) for a in range(24)],'H');c.rect(x-3,y-3,3,3,'T');c.rect(x+2,y+2,3,3,'T');c.rect(63,33,10,10,'Y');c.outline();return c


def frame_september(f,n):
    c=Canvas();t=f/n;month_header(c,9,f,n)
    # The return to school is illustrated by a pencil and notebook entering a backpack.
    c.rect(17,44,46,29,'B');poly(c,[(17,44),(23,38),(57,38),(63,44)],'b');line(c,[(31,39),(31,33),(49,33),(49,39)],'D',3);c.rect(22,52,36,17,'C');c.rect(28,57,24,2,'B');d=round(12*min(1,t*1.35));c.rect(24,30+d,22,18,'R');c.rect(26,32+d,3,14,'W');c.rect(32,34+d,10,2,'L');line(c,[(49,30+d),(54,48+d)],'Y',4);poly(c,[(52,47+d),(57,46+d),(56,52+d)],'H');c.outline();return c


def frame_october(f,n):
    c=Canvas();t=f/n;month_header(c,10,f,n)
    # Autumn leaves fall beside a large orange pumpkin.
    c.rect(5,31,70,43,'L');c.rect(5,68,70,6,'T');c.rect(16,39,6,30,'H');line(c,[(19,48),(9,36)],'H',3);line(c,[(19,46),(32,34)],'H',3)
    for x,y in ((10,35),(22,35),(31,37),(14,44),(28,44)):c.rect(x-3,y-3,7,7,'O')
    for i in range(3):u=(t+i/3)%1;x=26+i*7+round(4*sin(u*pi));y=45+round(18*u);poly(c,[(x,y),(x+5,y+2),(x+3,y+6),(x-2,y+4)],'R')
    for x in (47,55,63):poly(c,[(x+round(10*cos(a*pi/12)),61+round(10*sin(a*pi/12))) for a in range(24)],'O' if x==55 else 'o')
    c.rect(53,46,5,7,'G');line(c,[(56,48),(62,43),(66,46)],'g',2);c.outline();return c


def frame_november(f,n):
    c=Canvas();t=f/n;month_header(c,11,f,n)
    # Chestnuts roast over a small brazier, an illustrative late-autumn scene.
    c.rect(8,63,64,10,'N');poly(c,[(17,49),(63,49),(57,64),(23,64)],'D');c.rect(22,53,36,6,'n');line(c,[(24,63),(20,72)],'H',3);line(c,[(56,63),(60,72)],'H',3)
    for x in (23,35,47,59):poly(c,[(x-5,49),(x-6,43),(x,37),(x+6,43),(x+5,49)],'H');c.rect(x-3,45,7,4,'T');line(c,[(x-2,41),(x+2,43)],'L',1)
    for i in range(3):u=(t+i/3)%1;x=29+i*10+round(3*sin(u*pi));y=41-round(10*u);line(c,[(x,y),(x+2,y-3)],'N',2)
    c.outline();return c


def frame_december(f,n):
    c=Canvas();t=f/n;month_header(c,12,f,n)
    # Winter holiday lights illuminate a decorated evergreen tree.
    c.rect(5,31,70,43,'D');c.rect(5,69,70,5,'N');c.rect(36,61,8,11,'H');poly(c,[(40,31),(25,48),(55,48)],'G');poly(c,[(40,40),(19,58),(61,58)],'g');poly(c,[(40,48),(12,68),(68,68)],'G');poly(c,[(40,30),(42,35),(47,35),(43,38),(45,42),(40,39),(35,42),(37,38),(33,35),(38,35)],'Y')
    for i,(x,y) in enumerate(((32,46),(48,49),(23,58),(40,58),(56,61),(33,65))):c.rect(x-2,y-2,5,5,'Y' if (int(t*6)+i)%3==0 else ('R' if i%2 else 'M'))
    c.rect(9,64,12,9,'P');c.rect(14,64,2,9,'Y');c.rect(60,64,13,9,'R');c.rect(65,64,3,9,'W');c.outline();return c

TIME_MONTHS_SECOND={
 'july':(frame_july,'Month 07 is selected above a summer swimming pool with a moving swimmer.'),
 'august':(frame_august,'Month 08 is selected above a sunflower in summer sunshine.'),
 'september':(frame_september,'Month 09 is selected above a notebook and pencil being packed for school.'),
 'october':(frame_october,'Month 10 is selected above falling autumn leaves and a pumpkin.'),
 'november':(frame_november,'Month 11 is selected above chestnuts roasting on a brazier.'),
 'december':(frame_december,'Month 12 is selected above an evergreen decorated with blinking holiday lights.'),
}
