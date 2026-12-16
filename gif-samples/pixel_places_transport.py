"""Individually drawn means of transport. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_car(f,n):
    c=Canvas();t=f/n
    c.rect(5,65,70,10,'N');d=round(14*t)
    for x in range(-10,80,23):c.rect(x-d,70,12,2,'W')
    poly(c,[(6,43),(17,37),(25,23),(49,23),(60,37),(71,41),(74,55),(69,60),(10,60),(6,54)],'R');poly(c,[(25,27),(36,27),(36,37),(19,37)],'C');poly(c,[(40,27),(47,27),(55,37),(40,37)],'C');c.rect(11,47,9,5,'r');c.rect(66,43,7,5,'Y');c.rect(7,44,5,5,'M');c.rect(43,42,7,2,'T');c.rect(9,56,62,4,'r')
    for x in (20,60):
        for r,col in ((10,'D'),(6,'N')):poly(c,[(x+round(r*cos(i*pi/12)),58+round(r*sin(i*pi/12))) for i in range(24)],col)
        a=t*2*pi;line(c,[(x-round(4*cos(a)),58-round(4*sin(a))),(x+round(4*cos(a)),58+round(4*sin(a)))],'W',2)
    c.outline();return c


def frame_bus(f,n):
    c=Canvas();t=f/n
    poly(c,[(5,19),(65,19),(74,28),(74,59),(5,59)],'Y');c.rect(9,24,57,20,'D')
    for x in (12,25,38,51):c.rect(x,27,10,14,'C');c.rect(x+1,28,3,11,'W')
    c.rect(60,25,10,18,'B');c.rect(43,46,16,13,'T');c.rect(50,46,2,13,'D');c.rect(5,49,69,5,'O');c.rect(67,50,6,5,'W')
    for x in (18,61):
        for r,col in ((9,'D'),(5,'N')):poly(c,[(x+round(r*cos(i*pi/12)),60+round(r*sin(i*pi/12))) for i in range(24)],col)
        a=t*2*pi;line(c,[(x-round(4*cos(a)),60-round(4*sin(a))),(x+round(4*cos(a)),60+round(4*sin(a)))],'W',2)
    c.rect(5,71,70,3,'N');c.outline();return c


def frame_bike(f,n):
    c=Canvas();t=f/n
    # A bicycle has two spoked wheels, a triangular frame, pedals and handlebars.
    for x in (18,62):
        y=53
        for r,col in ((16,'D'),(12,'W')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
        for i in range(6):a=t*2*pi+i*pi/3;line(c,[(x,y),(x+round(11*cos(a)),y+round(11*sin(a)))],'N',1)
        c.rect(x-2,y-2,5,5,'D')
    line(c,[(18,53),(31,28),(40,53),(18,53)],'R',4);line(c,[(31,28),(53,30),(40,53),(62,53),(53,30)],'R',4)
    line(c,[(31,28),(28,19)],'D',3);c.rect(20,16,16,4,'D');line(c,[(53,30),(49,13),(61,13)],'D',3);c.rect(58,11,8,4,'H')
    a=t*2*pi;line(c,[(40,53),(40+round(7*cos(a)),53+round(7*sin(a)))],'D',3);c.rect(37+round(7*cos(a)),52+round(7*sin(a)),7,3,'D');c.outline();return c


def frame_taxi(f,n):
    c=Canvas();t=f/n
    # A distinctive hired car has a roof sign and checkered side stripe.
    poly(c,[(5,43),(16,37),(24,25),(50,25),(60,37),(73,43),(73,59),(5,59)],'Y');poly(c,[(25,29),(36,29),(36,38),(19,38)],'C');poly(c,[(40,29),(48,29),(55,38),(40,38)],'C');c.rect(31,16,19,8,'D');c.rect(34,18,13,4,'Y')
    for i in range(12):c.rect(9+i*5,46+(i%2)*4,5,4,'D')
    c.rect(67,43,6,5,'W');c.rect(5,43,5,5,'R')
    for x in (18,61):
        for r,col in ((9,'D'),(5,'N')):poly(c,[(x+round(r*cos(i*pi/12)),59+round(r*sin(i*pi/12))) for i in range(24)],col)
        a=t*2*pi;line(c,[(x-round(4*cos(a)),59-round(4*sin(a))),(x+round(4*cos(a)),59+round(4*sin(a)))],'W',2)
    d=round(10*t);c.rect(5,72,70,3,'N');c.rect(5+d,70,18,2,'W');c.outline();return c


def frame_train(f,n):
    c=Canvas();t=f/n
    # A passenger train has connected carriages, windows and railway tracks.
    c.rect(5,69,70,4,'D');d=round(10*t)
    for x in range(-10,80,12):c.rect(x-d,67,5,8,'H')
    for x in (7,32):c.rect(x,25,23,34,'B');c.rect(x+3,29,17,14,'C');c.rect(x+11,29,2,14,'N');c.rect(x,48,23,4,'W');c.rect(x+5,59,5,7,'D');c.rect(x+15,59,5,7,'D');c.rect(x+23,48,3,4,'D')
    poly(c,[(57,25),(65,25),(74,39),(74,59),(57,59)],'B');poly(c,[(60,29),(65,29),(71,39),(60,39)],'C');c.rect(57,48,17,4,'W');c.rect(69,44,5,4,'Y');c.rect(60,59,8,7,'D');c.outline();return c


def frame_plane(f,n):
    c=Canvas();t=f/n
    # An airliner is seen from above, showing swept wings, tailplane and two engines.
    poly(c,[(40,4),(46,13),(47,31),(73,49),(73,56),(47,48),(45,64),(56,73),(56,76),(40,71),(24,76),(24,73),(35,64),(33,48),(7,56),(7,49),(33,31),(34,13)],'W');poly(c,[(40,4),(46,13),(47,31),(73,49),(73,56),(47,48),(45,64),(56,73),(56,76),(40,71)],'N');c.rect(36,14,8,5,'B')
    for x in (23,51):c.rect(x,38,7,14,'D');c.rect(x+1,40,5,10,'N');c.rect(x+1,38,5,3,'C')
    for y in range(22,61,6):c.rect(36,y,2,3,'B');c.rect(42,y,2,3,'B')
    for x in (12,65):y=8+round(20*t);line(c,[(x,y),(x,y+9)],'C',2)
    c.outline();return c


def frame_boat(f,n):
    c=Canvas();t=f/n
    # A small motorboat has a hull, cabin, rail and wake.
    c.rect(5,55,70,19,'B');d=round(2*sin(t*2*pi))
    poly(c,[(6,47+d),(74,47+d),(66,61+d),(53,66+d),(20,66+d)],'R');poly(c,[(9,49+d),(70,49+d),(65,54+d),(13,54+d)],'W');c.rect(24,28+d,30,19,'W');poly(c,[(19,28+d),(58,28+d),(51,19+d),(28,19+d)],'B');c.rect(28,32+d,10,10,'C');c.rect(41,32+d,10,10,'C');c.rect(36,8+d,3,12,'H');poly(c,[(39,8+d),(52,8+d),(52,15+d),(39,15+d)],'Y')
    for i in range(3):y=68+i*3;line(c,[(5,y),(14, y+round(2*sin(t*2*pi+i))),(24,y)],'C',2)
    c.outline();return c


def frame_underground(f,n):
    c=Canvas();t=f/n
    # A subway train travels beneath a visible street-level cross-section.
    c.rect(5,5,70,22,'C');c.rect(8,10,15,17,'T');c.rect(26,6,13,21,'N');c.rect(44,14,18,13,'T');c.rect(5,27,70,6,'N');c.rect(5,33,70,41,'H');poly(c,[(8,70),(8,52),(17,40),(63,40),(72,52),(72,70)],'D');c.rect(10,69,60,3,'N')
    x=11+round(17*t);poly(c,[(x,48),(x+32,48),(x+39,55),(x+39,67),(x,67)],'R');c.rect(x+3,51,9,8,'C');c.rect(x+15,51,9,8,'C');c.rect(x+28,52,7,7,'C');c.rect(x,61,39,3,'W');c.rect(x+4,67,5,3,'D');c.rect(x+28,67,5,3,'D')
    c.outline();return c

PLACES_TRANSPORT={
 'car':(frame_car,'A passenger car has a sloping roof, windows, lights and turning wheels.'),
 'bus':(frame_bus,'A large passenger bus has multiple windows, a boarding door and turning wheels.'),
 'bike':(frame_bike,'A bicycle has a triangular frame, handlebars, pedals and rotating spoked wheels.'),
 'taxi':(frame_taxi,'A yellow hired car has a roof sign and checkered side stripe.'),
 'train':(frame_train,'Connected passenger carriages travel along railway tracks.'),
 'plane':(frame_plane,'An airliner has swept wings, two engines and a tailplane.'),
 'boat':(frame_boat,'A small motorboat with a cabin travels on moving water.'),
 'underground':(frame_underground,'A subway train travels through a tunnel beneath a visible city street.'),
}
