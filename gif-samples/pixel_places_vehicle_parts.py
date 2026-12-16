"""Individually drawn vehicle components and driving-related concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_wheel(f,n):
    c=Canvas();t=f/n
    # A complete spoked wheel rotates around its central hub.
    for r,col in ((32,'D'),(27,'N'),(23,'W')):
        poly(c,[(40+round(r*cos(a*pi/40)),40+round(r*sin(a*pi/40))) for a in range(80)],col)
    for i in range(8):
        a=i*pi/4+t*2*pi;line(c,[(40,40),(40+round(23*cos(a)),40+round(23*sin(a)))],'N',4)
    poly(c,[(40+round(9*cos(a*pi/16)),40+round(9*sin(a*pi/16))) for a in range(32)],'D');c.rect(37,37,7,7,'N');c.outline();return c


def frame_tyre(f,n):
    c=Canvas();t=f/n
    # An unmounted rubber tyre has a hollow centre, thick sidewall and patterned tread.
    poly(c,[(34+round(27*cos(a*pi/40)),40+round(32*sin(a*pi/40))) for a in range(80)],'D');poly(c,[(47+round(27*cos(a*pi/40)),40+round(32*sin(a*pi/40))) for a in range(80)],'D');poly(c,[(47+round(23*cos(a*pi/40)),40+round(28*sin(a*pi/40))) for a in range(80)],'K');poly(c,[(47+round(14*cos(a*pi/32)),40+round(19*sin(a*pi/32))) for a in range(64)],'N');poly(c,[(51+round(11*cos(a*pi/32)),40+round(16*sin(a*pi/32))) for a in range(64)],'W')
    for i in range(7):
        y=12+int((t*12+i*9)%57);x=34-round(24*(max(0,1-((y-40)/32)**2)**.5));line(c,[(x,y),(x+8,y+3),(x+14,y)],'n',3)
    c.outline();return c


def frame_engine(f,n):
    c=Canvas();t=f/n
    # A cutaway engine shows a moving piston, connecting rod and rotating crankshaft.
    c.rect(8,13,64,59,'D');c.rect(12,17,56,51,'N');c.rect(21,8,38,38,'n');c.rect(27,12,26,34,'K');a=t*2*pi;x=40+round(10*cos(a));y=57+round(8*sin(a));py=20+round(8*sin(a));c.rect(29,py,22,12,'W');c.rect(29,py+3,22,2,'D');c.rect(29,py+7,22,2,'D');line(c,[(40,py+10),(x,y)],'N',6);poly(c,[(40+round(13*cos(b*pi/16)),56+round(13*sin(b*pi/16))) for b in range(32)],'D');line(c,[(40,56),(x,y)],'W',5);c.rect(x-3,y-3,7,7,'O');c.rect(5,27,9,13,'T');c.rect(67,21,8,12,'T');c.outline();return c


def frame_petrol(f,n):
    c=Canvas();t=f/n
    # A petrol pump and nozzle supply fuel into a car's filler opening.
    c.rect(6,10,26,56,'R');c.rect(9,14,20,18,'W');c.rect(12,18,14,7,'D');c.rect(10,36,18,7,'Y');c.rect(5,66,29,6,'D');line(c,[(32,19),(39,19),(39,56),(45,60),(50,56),(50,45)],'K',4);poly(c,[(47,43),(57,37),(65,43),(65,49),(53,49),(49,54),(44,50)],'N');c.rect(57,28,18,34,'B');c.rect(63,35,12,14,'b');c.rect(58,40,9,9,'D');d=round(4*sin(t*2*pi));c.rect(50+d,42,4,3,'Y');c.outline();return c


def frame_fuel(f,n):
    c=Canvas();t=f/n
    # Liquid fuel is poured from a portable jerrycan into a tank.
    poly(c,[(8,20),(20,13),(36,13),(42,23),(42,49),(12,57),(6,47)],'R');poly(c,[(20,13),(20,6),(34,6),(39,13),(32,13),(30,10),(24,10),(24,13)],'D');line(c,[(14,28),(34,44)],'r',3);line(c,[(32,25),(16,47)],'r',3);poly(c,[(36,15),(49,18),(49,24),(41,25)],'N');c.rect(43,54,30,18,'D');c.rect(53,45,11,11,'N');c.rect(55,45,7,4,'K')
    for i in range(6):
        y=25+int((t*29+i*6)%20);x=48+round((y-25)*.46);c.rect(x,y,3,4,'Y')
    c.outline();return c


def frame_driving(f,n):
    c=Canvas();t=f/n
    # Driver's-eye view: both hands steer a car along the road ahead.
    c.rect(5,5,70,69,'C');poly(c,[(5,35),(30,22),(50,22),(75,35),(75,74),(5,74)],'G');d=round(3*sin(t*2*pi));poly(c,[(32+d,22),(48+d,22),(74,74),(6,74)],'N');line(c,[(32+d,22),(6,74)],'W',2);line(c,[(48+d,22),(74,74)],'W',2)
    for i in range(3):y=24+int((t*18+i*16)%42);c.rect(39+d//2,y,3,3+(y-24)//9,'Y')
    c.rect(5,54,70,20,'D');pts=[(40+round(22*cos(a*pi/32)),55+round(17*sin(a*pi/32))) for a in range(65)];line(c,pts,'K',6);line(c,[(23,53),(40,60),(57,53)],'K',5);line(c,[(40,60),(40,70)],'K',5);c.rect(34,54,12,10,'N');line(c,[(8,74),(18,58),(23,49+d)],'S',8);line(c,[(72,74),(62,58),(57,49-d)],'S',8);c.outline();return c


def frame_speed(f,n):
    c=Canvas();t=f/n
    # A speedometer needle sweeps from the low to the high end of its scale.
    r=33;poly(c,[(40+round(r*cos(a*pi/40)),40+round(r*sin(a*pi/40))) for a in range(80)],'D');poly(c,[(40+round(28*cos(a*pi/40)),40+round(28*sin(a*pi/40))) for a in range(80)],'W');
    for i in range(9):
        a=pi*.82+i*pi*1.36/8;line(c,[(40+round(22*cos(a)),40+round(22*sin(a))),(40+round(26*cos(a)),40+round(26*sin(a)))],'R' if i>5 else 'D',2)
    a=pi*.82+pi*1.36*min(1,t*1.3);line(c,[(40,40),(40+round(23*cos(a)),40+round(23*sin(a)))],'R',4);c.rect(36,36,9,9,'D');c.rect(27,55,26,9,'N');c.rect(30,58,4,3,'D');c.rect(38,58,4,3,'D');c.rect(46,58,4,3,'D');c.outline();return c


def frame_seat(f,n):
    c=Canvas();t=f/n
    # A vehicle seat is shown in profile with headrest, backrest, cushion and seat rails.
    c.rect(5,68,70,6,'N');c.rect(22,61,36,6,'D');c.rect(27,56,5,8,'N');c.rect(48,56,5,8,'N');poly(c,[(19,21),(32,20),(37,46),(61,46),(66,53),(62,60),(27,60),(23,51)],'B');poly(c,[(23,24),(28,24),(33,49),(57,49),(61,53),(31,54)],'C');c.rect(20,5,13,13,'B');c.rect(23,18,3,5,'N');c.rect(28,18,3,5,'N');d=round(3*sin(t*2*pi));poly(c,[(43,28+d),(52,28+d),(52,35+d),(58,35+d),(47,45+d),(36,35+d),(43,35+d)],'O');c.outline();return c

PLACES_VEHICLE_PARTS={
 'wheel':(frame_wheel,'A complete spoked wheel rotates around its central hub.'),
 'tyre':(frame_tyre,'An unmounted rubber tyre displays a hollow centre, thick sidewall and patterned tread.'),
 'engine':(frame_engine,'A simplified cutaway engine shows a moving piston connected to a rotating crankshaft.'),
 'petrol':(frame_petrol,'A petrol pump supplies fuel through a nozzle inserted into a car.'),
 'fuel':(frame_fuel,'Liquid fuel is poured from a portable jerrycan into a tank.'),
 'driving':(frame_driving,'A driver steers a car in a first-person view of the road ahead.'),
 'speed':(frame_speed,'A speedometer needle moves from a low reading to a high reading.'),
 'seat':(frame_seat,'A vehicle seat in profile displays its headrest, backrest, cushion and mounting rails.'),
}
