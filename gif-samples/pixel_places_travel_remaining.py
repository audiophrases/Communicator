"""Individually drawn travel infrastructure and journey concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_port(f,n):
    c=Canvas();t=f/n
    # A working harbour contains a moored cargo ship, quay and loading crane.
    c.rect(5,5,70,69,'C');c.rect(5,38,70,36,'B');c.rect(5,34,19,40,'T');c.rect(5,34,19,5,'N');c.rect(10,12,5,25,'D');line(c,[(12,13),(36,13),(27,22),(12,22)],'Y',4);c.rect(8,10,9,7,'Y');d=round(4*sin(t*2*pi));line(c,[(34,15),(34,31+d)],'D',1);c.rect(29,31+d,10,8,'R');poly(c,[(28,52),(74,52),(67,65),(38,65)],'D');c.rect(37,43,15,9,'G');c.rect(53,43,13,9,'R');c.rect(61,33,10,10,'W');c.rect(63,35,6,4,'B');line(c,[(25,43),(30,52)],'H',2);line(c,[(25,61),(36,62)],'H',2);x=30+int(t*28);c.rect(x,70,12,2,'C');c.outline();return c


def frame_railway(f,n):
    c=Canvas();t=f/n
    # Parallel steel rails and sleepers extend toward the horizon, with a train in the distance.
    c.rect(5,5,70,69,'C');c.rect(5,29,70,45,'G');poly(c,[(34,26),(46,26),(73,74),(7,74)],'N');
    for i in range(7):
        y=30+round((i/6)**1.5*41);w=8+round((y-26)*1.13);c.rect(40-w//2,y,w,2+(y-26)//20,'H')
    line(c,[(36,26),(15,74)],'D',3);line(c,[(44,26),(65,74)],'D',3);d=round(4*sin(t*pi));c.rect(34-d//2,13+d,12+d,13+d,'R');c.rect(36-d//2,15+d,8+d,5,'C');c.rect(36-d//2,25+d,3,3,'Y');c.rect(42,25+d,3,3,'Y');c.outline();return c


def frame_parking(f,n):
    c=Canvas();t=f/n
    # An overhead car manoeuvres into one of three marked parking spaces.
    c.rect(5,5,70,69,'D');c.rect(8,8,64,5,'N');
    for x in (9,29,49,71):c.rect(x,13,2,36,'W')
    c.rect(14,17,11,26,'B');c.rect(16,21,7,5,'C');c.rect(16,35,7,5,'N');c.rect(54,17,12,27,'R');c.rect(56,21,8,5,'C');c.rect(56,35,8,5,'N');y=46-round(29*min(1,t*1.4));c.rect(34,y,12,26,'Y');c.rect(36,y+4,8,6,'C');c.rect(36,y+18,8,5,'N');c.rect(33,y+4,2,5,'K');c.rect(45,y+4,2,5,'K');c.rect(33,y+18,2,5,'K');c.rect(45,y+18,2,5,'K');c.outline();return c


def frame_gate(f,n):
    c=Canvas();t=f/n
    # A hinged metal garden gate swings open between two fixed fence posts.
    c.rect(5,65,70,9,'G');c.rect(9,17,8,52,'T');c.rect(63,17,8,52,'T');c.rect(7,14,12,6,'H');c.rect(61,14,12,6,'H');w=round(45*cos(min(1,t*1.3)*pi/2));line(c,[(17,25),(17+w,29),(17+w,60),(17,64),(17,25)],'D',3)
    for i in range(1,7):x=17+round(i*w/7);line(c,[(x,26+round(i*4/7)),(x,64-round(i*4/7))],'N',2)
    if w>8:c.rect(17+w-6,43,5,4,'Y')
    c.outline();return c


def frame_fence(f,n):
    c=Canvas();t=f/n
    # Repeated wooden pickets form a continuous boundary across a garden.
    c.rect(5,5,70,69,'C');c.rect(5,49,70,25,'G');c.rect(6,35,68,6,'H');c.rect(6,53,68,6,'H');
    for x in (8,21,34,47,60):poly(c,[(x,20),(x+5,12),(x+10,20),(x+10,69),(x,69)],'T');line(c,[(x+2,24),(x+2,65)],'L',1)
    d=round(3*sin(t*2*pi));poly(c,[(45+d,10),(50+d,6),(62+d,6),(68+d,11),(64+d,15),(47+d,15)],'W');c.outline();return c


def frame_path(f,n):
    c=Canvas();t=f/n
    # A narrow winding footpath links the foreground with a distant woodland opening.
    c.rect(5,5,70,69,'G');poly(c,[(35,5),(44,5),(49,19),(38,33),(40,43),(59,59),(58,74),(28,74),(35,61),(20,46),(23,33),(39,18)],'T');line(c,[(36,5),(41,18),(26,35),(27,45),(44,61),(43,73)],'L',2)
    for x,y in ((12,15),(65,20),(12,58),(67,53)):
        c.rect(x-2,y+5,4,10,'H');poly(c,[(x,y-8),(x-7,y+6),(x+7,y+6)],'g')
    u=t;x=43-round(16*sin(u*pi));y=66-round(38*u);c.rect(x-1,y,3,4,'H');c.rect(x+3,y-5,3,4,'H');c.outline();return c


def frame_cross(f,n):
    c=Canvas();t=f/n
    # A pedestrian walks across a marked crossing between opposite pavements.
    c.rect(5,5,70,69,'D');c.rect(5,5,70,14,'N');c.rect(5,62,70,12,'N');
    for x in range(10,72,12):c.rect(x,21,7,39,'W')
    x=39;y=7+round(37*min(1,t*1.3));d=round(3*sin(t*6*pi));c.rect(x-6,y,12,11,'E');c.rect(x-6,y,12,4,'h');c.rect(x-8,y+11,16,14,'B');line(c,[(x-4,y+24),(x-5+d,y+31)],'D',4);line(c,[(x+4,y+24),(x+5-d,y+31)],'D',4);line(c,[(x-8,y+13),(x-12,y+19+d)],'E',3);line(c,[(x+8,y+13),(x+12,y+19-d)],'E',3);c.outline();return c


def frame_step(f,n):
    c=Canvas();t=f/n
    # A shoe moves from a lower floor onto one raised stair tread.
    poly(c,[(5,59),(38,59),(38,35),(75,35),(75,73),(5,73)],'N');c.rect(38,35,37,5,'W');c.rect(5,59,33,5,'W');c.rect(38,40,5,19,'D');u=min(1,t*1.4);x=9+round(35*u);y=43-round(24*u+10*sin(u*pi));poly(c,[(x,y),(x+13,y),(x+15,y+9),(x+24,y+12),(x+24,y+17),(x,y+17)],'B');c.rect(x,y+14,24,4,'D');c.outline();return c

PLACES_TRAVEL_REMAINING={
 'port':(frame_port,'A working harbour contains a moored cargo ship, quay and loading crane.'),
 'railway':(frame_railway,'Parallel steel railway tracks and sleepers extend toward a distant train.'),
 'parking':(frame_parking,'A car moves into an available marked parking space.'),
 'gate':(frame_gate,'A hinged garden gate swings open between fixed fence posts.'),
 'fence':(frame_fence,'Repeated wooden pickets form a continuous boundary across a garden.'),
 'path':(frame_path,'A narrow winding footpath leads through a wooded landscape.'),
 'cross':(frame_cross,'A pedestrian moves across a marked crossing between opposite pavements.'),
 'step':(frame_step,'A shoe moves onto one raised stair tread.'),
}
