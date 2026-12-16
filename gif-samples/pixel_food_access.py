"""Individually drawn accessibility, assistance and physical conditions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ramp(f,n):
    c=Canvas();t=f/n
    # An inclined ramp connects two levels, with a small wheeled chair ascending it.
    poly(c,[(5,69),(5,63),(57,30),(74,30),(74,69)],'N');line(c,[(5,63),(57,30),(74,30)],'D',3);c.rect(5,69,69,5,'D')
    x=16+round(29*t);y=56-round(18*t);line(c,[(x-5,y-23),(x-1,y-23),(x-1,y-9),(x+10,y-9),(x+13,y)],'D',3);c.rect(x-4,y-22,4,12,'B');c.rect(x-1,y-13,12,4,'B')
    for r,col in ((9,'D'),(6,'W')):poly(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(24)],col)
    a=t*2*pi;line(c,[(x- round(5*cos(a)),y-round(5*sin(a))),(x+round(5*cos(a)),y+round(5*sin(a)))],'N',2);c.rect(x+11,y-1,5,5,'D')
    line(c,[(18,20),(46,5)],'O',3);poly(c,[(39,3),(50,3),(44,13)],'O');c.outline();return c


def frame_accessible(f,n):
    c=Canvas();t=f/n
    # An accessible entrance has a wide opening, level threshold and wheelchair access sign.
    c.rect(6,7,68,60,'T');c.rect(18,12,44,55,'D');c.rect(22,16,36,51,'C');c.rect(18,67,44,5,'G');c.rect(5,72,70,4,'N')
    d=round(13*min(1,t*1.7));c.rect(22,16,15-d,51,'B');c.rect(43+d,16,15-d,51,'B');c.rect(24,18,3,44,'W');c.rect(53+d//3,18,3,44,'W')
    c.rect(8,12,15,20,'B');c.rect(13,15,4,4,'W');line(c,[(15,20),(15,25),(20,25),(22,29)],'W',2);line(c,[(15+round(5*cos(i*pi/12)),25+round(5*sin(i*pi/12))) for i in range(5,20)],'W',2)
    if t>.5:line(c,[(29,52),(37,60),(51,43)],'G',4)
    c.outline();return c


def frame_glasses(f,n):
    c=Canvas();t=f/n
    # A pair of spectacles features two clear lenses, a bridge and folding temples.
    d=round(3*sin(t*2*pi));line(c,[(9,31),(6,15+d),(16,8+d)],'D',4);line(c,[(71,31),(74,15+d),(64,8+d)],'D',4)
    for x in (23,57):
        poly(c,[(x-16,29),(x-12,24),(x+12,24),(x+16,29),(x+14,51),(x+8,58),(x-8,58),(x-14,51)],'D');poly(c,[(x-12,30),(x-9,28),(x+9,28),(x+12,31),(x+10,49),(x+6,54),(x-6,54),(x-10,49)],'C');line(c,[(x-9,34),(x-3,29)],'W',3)
    line(c,[(39,34),(40,30),(41,34)],'D',5);c.outline();return c


def frame_pregnant(f,n):
    c=Canvas();t=f/n
    # Side-profile figure with a visibly rounded pregnant abdomen and a supporting hand.
    poly(c,[(24,8),(36,5),(47,11),(51,22),(55,27),(50,31),(49,39),(39,45),(27,43),(19,34),(19,18)],'S');poly(c,[(24,8),(36,5),(47,11),(50,20),(37,16),(28,22),(26,40),(19,38),(19,18)],'H');c.rect(45,23,3,3,'K');line(c,[(49,34),(46,35)],'r',1)
    d=round(sin(t*2*pi));poly(c,[(28,43),(39,43),(46,48),(60,52),(67,62),(64,72),(23,72),(20,55)],'P');poly(c,[(46,48),(60,52),(67,62+d),(64,72),(44,72),(50,64)],'M');line(c,[(26,49),(34,60),(51,65+d)],'S',6);c.rect(26,72,11,5,'D');c.rect(44,72,11,5,'D');c.outline();return c


def frame_temperature(f,n):
    c=Canvas();t=f/n
    # A thermometer displays varying temperatures between cold and hot reference symbols.
    c.rect(31,7,18,49,'N');c.rect(36,12,8,44,'W');poly(c,[(27,55),(33,49),(47,49),(53,55),(53,67),(47,74),(33,74),(27,67)],'N');c.rect(33,56,14,12,'R');h=12+round(27*(.5+.5*sin(t*2*pi)));c.rect(38,56-h,4,h,'R')
    for y in range(14,50,7):c.rect(45,y,8,2,'D')
    x,y=65,19;c.rect(x-5,y-5,10,10,'Y');
    for i in range(8):a=i*pi/4;line(c,[(x+round(8*cos(a)),y+round(8*sin(a))),(x+round(12*cos(a)),y+round(12*sin(a)))],'O',2)
    for i in range(3):a=i*pi/3;line(c,[(14-round(10*cos(a)),52-round(10*sin(a))),(14+round(10*cos(a)),52+round(10*sin(a)))],'B',2)
    c.outline();return c


def frame_sore(f,n):
    c=Canvas();t=f/n
    # A person rubs a tender shoulder, showing localized soreness rather than an open injury.
    poly(c,[(26,8),(38,5),(50,10),(56,21),(56,35),(47,44),(33,44),(23,35),(21,20)],'E');poly(c,[(26,8),(38,5),(50,10),(56,21),(44,18),(33,20),(23,25),(21,20)],'h');line(c,[(29,26),(35,29)],'K',2);line(c,[(44,29),(50,26)],'K',2);line(c,[(34,37),(40,34),(46,37)],'K',2)
    poly(c,[(33,44),(47,44),(61,48),(73,66),(68,75),(12,75),(7,66),(19,49)],'B');c.rect(56,49,12,12,'r')
    d=round(3*sin(t*2*pi));line(c,[(20,66),(34,65),(57,54+d)],'E',7);c.rect(56,50+d,8,7,'E');line(c,[(64,43),(69,39+d)],'R',2);line(c,[(70,47),(75,45+d)],'R',2);c.outline();return c


def frame_hurt(f,n):
    c=Canvas();t=f/n
    # A person accidentally bumps a shin against the corner of a low table.
    c.rect(47,30,28,8,'T');c.rect(49,38,7,36,'H');c.rect(69,38,6,36,'H');c.rect(5,73,70,3,'N')
    x=21+round(5*min(1,t*1.7));c.rect(x-8,8,17,17,'S');c.rect(x-8,8,17,5,'H');c.rect(x+3,17,3,3,'K');c.rect(x-10,25,21,24,'G');line(c,[(x-5,49),(x-8,61),(x-11,71)],'D',6);line(c,[(x+5,49),(x+16,58),(x+19,70)],'D',6);line(c,[(x+9,31),(x+17,42)],'S',5)
    if t>.3:
        d=round(2*sin(t*4*pi));poly(c,[(48,47),(51,54+d),(59,52),(55,59+d),(61,64),(53,64),(50,71),(46,64),(39,66),(43,59),(38,54),(45,55)],'Y');line(c,[(x-3,21),(x+3,23)],'K',2)
    c.outline();return c


def frame_urgent(f,n):
    c=Canvas();t=f/n
    # A rapidly moving clock hand and an exclamation mark signal immediate priority.
    x,y=29,40
    for r,col in ((25,'D'),(21,'W')):poly(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(48)],col)
    for i in range(12):a=i*pi/6;c.rect(x+round(17*cos(a))-1,y+round(17*sin(a))-1,2,2,'N')
    a=t*2*pi-pi/2;line(c,[(29,40),(29+round(16*cos(a)),40+round(16*sin(a)))],'R',3);line(c,[(29,40),(19,30)],'D',3);c.rect(27,38,5,5,'D')
    d=round(2*sin(t*4*pi));poly(c,[(58,11-d),(73,11-d),(70,47),(61,47)],'R');c.rect(60,55,12,12,'R');c.outline();return c

FOOD_ACCESS={
 'ramp':(frame_ramp,'An inclined ramp connects two levels as a wheeled chair moves upward.'),
 'accessible':(frame_accessible,'An entrance opens widely and has a level threshold and wheelchair access sign.'),
 'glasses':(frame_glasses,'A pair of spectacles has two clear lenses, a bridge and folding temples.'),
 'pregnant':(frame_pregnant,'A side-profile person has a rounded pregnant abdomen supported by a hand.'),
 'temperature':(frame_temperature,'A thermometer indicates changing temperature between hot and cold reference symbols.'),
 'sore':(frame_sore,'A person rubs a tender shoulder with localized soreness.'),
 'hurt':(frame_hurt,'A person accidentally bumps their shin against a table, producing a pain reaction.'),
 'urgent':(frame_urgent,'A rapidly moving clock hand and prominent exclamation mark signal immediate priority.'),
}
