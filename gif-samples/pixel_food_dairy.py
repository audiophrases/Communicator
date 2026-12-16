"""Individually drawn dairy products and eggs. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_milk(f,n):
    c=Canvas();t=f/n
    # A milk carton pours opaque white milk into a clear glass.
    poly(c,[(7,15),(16,6),(38,6),(47,15),(47,48),(38,56),(7,48)],'W');poly(c,[(7,15),(16,6),(38,6),(29,15)],'C');poly(c,[(29,15),(38,6),(47,15),(38,23)],'B');poly(c,[(38,23),(47,15),(47,48),(38,56)],'N');c.rect(9,24,27,17,'B')
    poly(c,[(15,29),(19,25),(25,28),(29,25),(33,29),(31,37),(18,37)],'W');c.rect(20,29,3,3,'K');c.rect(28,29,3,3,'K');c.rect(22,34,7,3,'M')
    c.rect(43,27,9,5,'C');c.rect(51,30,4,19,'W')
    poly(c,[(45,44),(73,44),(69,73),(49,73)],'N');poly(c,[(48,47),(70,47),(66,70),(52,70)],'C');h=5+round(15*min(1,t*1.7));c.rect(52,70-h,14,h,'W');c.rect(51,70-h,16,3,'W');c.rect(49,48,3,18,'L');c.outline();return c


def frame_cheese(f,n):
    c=Canvas();t=f/n
    # A triangular cheese wedge has characteristic rounded holes and a darker rind.
    poly(c,[(7,39),(48,9),(73,35),(73,63),(7,72)],'Y');poly(c,[(7,39),(48,9),(73,35),(39,48)],'L');poly(c,[(7,39),(39,48),(73,35),(73,63),(7,72)],'y')
    for x,y,r in ((24,49,6),(52,49,7),(39,62,4),(64,56,4)):
        poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*sin(i*pi/8))) for i in range(16)],'T');c.rect(x-r+2,y-r+2,r,3,'H')
    for x,y,r in ((42,25,5),(54,33,4),(25,35,3)):
        poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*.6*sin(i*pi/8))) for i in range(16)],'y')
    d=round(2*sin(t*2*pi));c.rect(47+d,14,4,2,'W');c.outline();return c


def frame_butter(f,n):
    c=Canvas();t=f/n
    # A butter block sits in an open wrapper; a knife lifts a small curl from it.
    poly(c,[(5,47),(25,30),(65,35),(76,55),(59,73),(12,70)],'N');poly(c,[(8,48),(25,35),(65,39),(72,56),(58,69),(14,66)],'W')
    poly(c,[(14,32),(48,23),(65,35),(65,58),(31,66),(14,54)],'Y');poly(c,[(14,32),(48,23),(65,35),(31,44)],'L');poly(c,[(31,44),(65,35),(65,58),(31,66)],'y');c.rect(18,39,5,12,'L')
    d=round(9*min(1,t*1.6));poly(c,[(30,29-d),(54,12-d),(60,14-d),(44,34-d),(34,37-d)],'N');line(c,[(57,14-d),(73,5)],'H',7);poly(c,[(31,30-d),(33,24-d),(43,22-d),(48,26-d),(44,32-d),(38,28-d),(34,31-d)],'Y')
    c.outline();return c


def frame_yoghurt(f,n):
    c=Canvas();t=f/n
    # An individual yoghurt pot with foil peeled back, showing thick yoghurt.
    poly(c,[(12,29),(67,29),(59,70),(20,70)],'B');poly(c,[(17,33),(62,33),(55,66),(24,66)],'W');c.rect(23,43,33,13,'C');c.rect(31,46,16,7,'R');c.rect(38,42,4,5,'G')
    poly(c,[(9,29),(18,20),(61,20),(70,29),(61,38),(18,38)],'N');poly(c,[(13,29),(22,24),(58,24),(66,29),(58,34),(22,34)],'W')
    d=round(3*sin(t*2*pi));poly(c,[(15,23),(21,10+d),(42,6+d),(57,13+d),(42,24),(25,26)],'C');line(c,[(21,11+d),(42,8+d),(52,13+d)],'W',2)
    line(c,[(49,30),(72,5)],'N',5);line(c,[(50,27),(72,5)],'W',2);c.outline();return c


def frame_cream(f,n):
    c=Canvas();t=f/n
    # Thick dairy cream pours slowly from a small jug onto strawberries.
    poly(c,[(7,18),(15,12),(37,15),(44,25),(42,43),(30,50),(11,43)],'N');poly(c,[(11,19),(17,16),(35,18),(39,25),(36,40),(29,45),(15,40)],'W');line(c,[(9,23),(3,24),(3,34),(9,35)],'B',4);poly(c,[(36,22),(49,25),(41,32)],'W')
    poly(c,[(5,57),(17,49),(65,49),(75,57),(68,70),(14,70)],'C')
    for x,y in ((23,54),(42,59),(58,52)):
        poly(c,[(x-9,y-7),(x-3,y-10),(x+6,y-9),(x+10,y-4),(x+7,y+6),(x,y+11),(x-7,y+5)],'R');poly(c,[(x-7,y-8),(x,y-13),(x+7,y-8)],'G');c.rect(x-4,y,2,2,'Y');c.rect(x+3,y+3,2,2,'Y')
    w=4+round(3*sin(t*pi));c.rect(43,30,w,21,'L');poly(c,[(36,51),(49,48),(58,51),(55,57),(43,59),(34,56)],'W');c.outline();return c


def frame_egg(f,n):
    c=Canvas();t=f/n
    # A whole egg beside a cracked shell and an uncooked yolk.
    poly(c,[(19,5),(26,6),(33,14),(39,27),(40,40),(34,51),(24,56),(13,53),(5,43),(5,31),(10,16)],'L');poly(c,[(27,9),(33,14),(39,27),(40,40),(34,51),(24,56),(13,53),(8,46),(22,47),(31,38),(33,25)],'T');c.rect(13,20,5,12,'W')
    poly(c,[(35,50),(44,46),(48,41),(57,44),(66,41),(74,48),(75,59),(69,70),(56,74),(41,71),(34,63)],'W');x=55;y=58
    poly(c,[(x+round(11*cos(i*pi/12)),y+round(10*sin(i*pi/12))) for i in range(24)],'Y');c.rect(50,52,7,4,'L')
    d=round(3*sin(t*2*pi));poly(c,[(45,14-d),(51,8-d),(62,9-d),(70,17-d),(72,27-d),(64,23-d),(59,30-d),(53,24-d),(47,30-d)],'T');c.rect(51,13-d,8,4,'L');c.outline();return c


def frame_ice_cream(f,n):
    c=Canvas();t=f/n
    # A waffle cone supports two scoops of ice cream with a melting drop.
    poly(c,[(19,39),(61,39),(43,76),(37,76)],'T');poly(c,[(40,39),(61,39),(43,76),(37,76)],'o')
    for x,y in ((22,43),(30,51),(38,59),(42,43),(49,51)):line(c,[(x,y),(x+9,y+7)],'H',2);line(c,[(x+9,y),(x,y+7)],'H',2)
    poly(c,[(12,36),(12,26),(19,18),(30,15),(43,18),(51,27),(57,35),(53,42),(43,44),(35,41),(25,44),(16,42)],'M');poly(c,[(19,19),(19,13),(27,6),(40,4),(51,10),(56,20),(53,29),(44,33),(34,29),(25,31)],'L');c.rect(29,9,8,5,'W');c.rect(19,26,8,4,'W');c.rect(44,23,6,6,'T')
    y=43+round(13*min(1,t*1.7));c.rect(51,40,4,5,'M');poly(c,[(53,y-4),(56,y),(56,y+3),(50,y+3),(50,y)],'M');c.outline();return c


def frame_chocolate(f,n):
    c=Canvas();t=f/n
    # A segmented chocolate bar is partially unwrapped and one square is broken off.
    poly(c,[(8,18),(44,7),(66,25),(66,55),(30,74),(8,57)],'B');poly(c,[(8,18),(44,7),(66,25),(30,41)],'C');poly(c,[(12,13),(43,4),(62,21),(62,51),(31,65),(12,49)],'H')
    for row in range(3):
        for col in range(2):
            x=15+col*17+row*4;y=16+row*13-col*5;poly(c,[(x,y),(x+13,y-4),(x+19,y+3),(x+6,y+8)],'T');line(c,[(x,y),(x+6,y+8),(x+6,y+11)],'H',2)
    poly(c,[(8,42),(30,57),(66,40),(66,55),(30,74),(8,57)],'B');poly(c,[(8,42),(30,57),(66,40),(66,45),(30,62)],'W')
    d=round(5*min(1,t*1.7));poly(c,[(54+d,5),(65+d,3),(72+d,10),(69+d,18),(58+d,20),(52+d,13)],'H');poly(c,[(55+d,6),(65+d,4),(70+d,10),(59+d,13)],'T');c.outline();return c

FOOD_DAIRY={
 'milk':(frame_milk,'A carton pours opaque white milk into a glass.'),
 'cheese':(frame_cheese,'A triangular yellow cheese wedge has characteristic holes and a darker rind.'),
 'butter':(frame_butter,'A knife lifts a curl from a yellow butter block resting in its wrapper.'),
 'yoghurt':(frame_yoghurt,'A yoghurt pot has its foil lid peeled back, showing thick yoghurt and a spoon.'),
 'cream':(frame_cream,'Thick dairy cream pours from a jug onto fresh strawberries.'),
 'egg':(frame_egg,'A whole egg sits beside a cracked shell and a raw yolk.'),
 'ice cream':(frame_ice_cream,'Two ice cream scoops sit in a waffle cone with a melting drop.'),
 'chocolate':(frame_chocolate,'A segmented chocolate bar is partially unwrapped with one piece broken off.'),
}
