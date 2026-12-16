"""Individually drawn weather phenomena. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_sun(f,n):
    c=Canvas();t=f/n
    x=y=40;r=21;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'O');r=18;poly(c,[(x+round(r*cos(a*pi/24)),y+round(r*sin(a*pi/24))) for a in range(48)],'Y');line(c,[(28,30),(33,25),(40,24)],'L',3)
    d=round(3*sin(t*2*pi))
    for i in range(12):a=i*pi/6;line(c,[(40+round(26*cos(a)),40+round(26*sin(a))),(40+round((33+d)*cos(a)),40+round((33+d)*sin(a)))],'Y',4)
    c.outline();return c


def frame_cloud(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*2*pi))
    # A single large cumulus cloud with softly rounded, stepped contours.
    poly(c,[(7+d,46),(7+d,36),(14+d,27),(24+d,25),(28+d,15),(39+d,10),(50+d,13),(57+d,24),(66+d,25),(73+d,34),(73+d,46),(66+d,54),(15+d,54)],'N');poly(c,[(11+d,38),(11+d,33),(18+d,28),(28+d,28),(32+d,18),(40+d,14),(49+d,17),(54+d,28),(64+d,29),(69+d,36),(66+d,44),(15+d,44)],'W');c.outline();return c


def frame_rain(f,n):
    c=Canvas();t=f/n
    poly(c,[(8,29),(8,20),(16,14),(26,14),(32,6),(44,5),(54,13),(65,13),(73,22),(73,32),(65,37),(16,37)],'N');poly(c,[(12,23),(17,18),(29,18),(35,10),(45,9),(53,18),(64,17),(69,23),(65,29),(16,29)],'W')
    for i,x in enumerate((13,25,37,49,61,72)):
        y=40+int((t*32+i*7)%29);line(c,[(x,y),(x-4,y+6)],'B',3)
    c.rect(8,73,64,3,'C');c.outline();return c


def frame_snow(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,69,'C');poly(c,[(5,59),(22,49),(39,58),(54,46),(75,59),(75,74),(5,74)],'W')
    for i,(x,y) in enumerate(((15,14),(39,9),(64,18),(26,38),(52,38))):
        y=y+round(5*sin(t*2*pi+i));x=x+round(2*sin(t*2*pi+i))
        for k in range(6):
            a=k*pi/3;xx=x+round(8*cos(a));yy=y+round(8*sin(a));line(c,[(x,y),(xx,yy)],'W',2);line(c,[(xx,yy),(xx+round(3*cos(a+2.3)),yy+round(3*sin(a+2.3)))],'W',1)
    c.outline();return c


def frame_fog(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,70,'L');c.rect(5,56,70,19,'N');poly(c,[(7,48),(23,19),(44,48)],'n');poly(c,[(34,48),(55,12),(73,48)],'N');c.rect(11,38,12,25,'D');poly(c,[(8,38),(17,27),(26,38)],'D');c.rect(59,42,5,22,'D');poly(c,[(52,42),(62,25),(72,42)],'n')
    for i,y in enumerate((24,35,46,57,67)):
        d=round(5*sin(t*2*pi+i));c.rect(max(5,8+d),y,62,7,'W');c.rect(max(5,13-d),y+5,53,4,'N')
    c.outline();return c


def frame_wind(f,n):
    c=Canvas();t=f/n
    # Strong airflow visibly bends a tree and sends fallen leaves across the scene.
    d=round(4*sin(t*2*pi));line(c,[(23,73),(22,51),(28+d,30)],'H',8);poly(c,[(17+d,43),(12+d,30),(20+d,15),(38+d,10),(54+d,21),(56+d,33),(45+d,43)],'G');line(c,[(25,50),(39+d,30)],'H',3)
    for i,y in enumerate((11,46,58)):
        x=8+round(10*sin(t*2*pi+i));line(c,[(x,y),(x+18,y),(x+28,y-4),(x+43,y-4)],'C',2)
    for i in range(3):
        x=43+int((t*24+i*9)%25);y=38+i*10;poly(c,[(x,y),(x+7,y-3),(x+5,y+4)],'T')
    c.rect(5,73,70,3,'G');c.outline();return c


def frame_storm(f,n):
    c=Canvas();t=f/n
    c.rect(5,5,70,70,'D');poly(c,[(7,26),(12,16),(24,15),(30,7),(45,7),(53,14),(65,14),(73,23),(70,33),(13,33)],'n')
    if int(t*5)%3!=1:poly(c,[(39,29),(54,29),(44,43),(56,43),(31,68),(39,49),(28,49)],'Y')
    for i,x in enumerate((11,21,62,72)):
        y=36+int((t*27+i*8)%29);line(c,[(x,y),(x-4,y+7)],'C',2)
    c.outline();return c


def frame_weather(f,n):
    c=Canvas();t=f/n
    # A weather report combines distinct forecast conditions in three adjacent panels.
    c.rect(5,8,70,64,'D');c.rect(8,11,64,58,'W');c.rect(8,11,64,10,'B')
    for i in range(3):
        x=11+i*20;c.rect(x,25,18,29,'L');c.rect(x+2,59,14,3,'N')
        if i==0:
            poly(c,[(x+9+round(6*cos(a*pi/12)),39+round(6*sin(a*pi/12))) for a in range(24)],'Y')
            for k in range(4):a=k*pi/2;line(c,[(x+9+round(7*cos(a)),39+round(7*sin(a))),(x+9+round(9*cos(a)),39+round(9*sin(a)))],'O',1)
        elif i==1:poly(c,[(x+1,43),(x+1,37),(x+5,33),(x+9,35),(x+12,32),(x+16,37),(x+17,43)],'N')
        else:
            c.rect(x+2,32,14,7,'N')
            for j in range(3):y=42+int((t*9+j*3)%8);line(c,[(x+4+j*5,y),(x+2+j*5,y+3)],'B',2)
    c.outline();return c

NATURE_WEATHER={
 'sun':(frame_sun,'A bright golden solar disk has gently expanding rays.'),
 'cloud':(frame_cloud,'A single white cumulus cloud drifts gently.'),
 'rain':(frame_rain,'Repeated blue raindrops fall from a rain cloud.'),
 'snow':(frame_snow,'Distinct six-branched snowflakes drift over snow-covered ground.'),
 'fog':(frame_fog,'Layers of low mist obscure buildings, trees and distant mountains.'),
 'wind':(frame_wind,'Strong airflow bends a tree and blows fallen leaves sideways.'),
 'storm':(frame_storm,'Dark storm clouds release rain and intermittent lightning.'),
 'weather':(frame_weather,'A forecast display presents sunny, cloudy and rainy conditions together.'),
}
