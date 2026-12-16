"""Individually authored transactions and commercial services. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_delivery(f,n):
    c=Canvas();t=f/n
    # A courier carries a parcel from a delivery van to a residential doorstep.
    c.rect(5,37,29,25,'B');c.rect(8,40,22,17,'C');c.rect(7,60,8,8,'D');c.rect(25,60,8,8,'D');c.rect(54,19,20,50,'T');poly(c,[(50,19),(64,6),(78,19)],'R');c.rect(60,40,10,29,'H');c.rect(53,69,21,4,'N');u=min(1,t*1.35);x=30+round(18*u);c.rect(x-4,29,10,12,'E');c.rect(x-4,29,10,4,'h');c.rect(x-6,41,13,16,'G');d=round(3*sin(t*8*pi)) if u<1 else 0;line(c,[(x-3,57),(x-3+d,69)],'D',4);line(c,[(x+4,57),(x+4-d,69)],'D',4);c.rect(x+2,43,13,12,'T');c.rect(x+7,43,3,12,'L');c.outline();return c


def frame_exchange(f,n):
    c=Canvas();t=f/n
    # A book and a toy are exchanged between two owners.
    c.rect(5,13,12,22,'P');c.rect(63,45,12,22,'B');c.rect(17,19,9,10,'S');c.rect(54,51,9,10,'E');u=min(1,t*1.4);x=23+round(29*u);c.rect(x,15,16,19,'G');c.rect(x+3,18,10,3,'W');c.rect(x,32,16,3,'L');x=57-round(29*u);c.rect(x-8,48,17,13,'R');c.rect(x-5,44,11,6,'C');c.rect(x-7,59,5,5,'D');c.rect(x+3,59,5,5,'D');poly(c,[(29,7),(51,7),(51,3),(60,10),(51,17),(51,13),(29,13)],'O');poly(c,[(51,68),(29,68),(29,64),(20,71),(29,78),(29,74),(51,74)],'O');c.outline();return c


def frame_refund(f,n):
    c=Canvas();t=f/n
    # A returned purchase is accompanied by money moving back to the customer.
    c.rect(5,42,19,26,'B');c.rect(56,42,19,26,'P');c.rect(12,21,12,15,'S');c.rect(56,21,12,15,'E');c.rect(12,21,12,4,'H');c.rect(56,21,12,4,'h');c.rect(25,47,30,22,'T');c.rect(25,45,30,5,'H');u=min(1,t*1.35);x=25+round(22*u);c.rect(x,34,13,12,'G');c.rect(x+5,34,3,12,'L');x=52-round(24*u);c.rect(x-7,8,15,12,'Y');c.rect(x-4,11,9,5,'O');poly(c,[(48,24),(31,24),(31,20),(23,27),(31,34),(31,30),(48,30)],'G');c.outline();return c


def frame_rent(f,n):
    c=Canvas();t=f/n
    # A house key is supplied in return for recurring monthly payments.
    c.rect(9,24,33,45,'T');poly(c,[(5,24),(25,8),(46,24)],'R');c.rect(20,44,12,25,'H');c.rect(13,30,9,9,'C');c.rect(47,8,27,32,'W');c.rect(47,8,27,7,'B');digit(c,52,19,3,'D',2);digit(c,62,19,0,'D',2);d=round(3*sin(t*2*pi));c.rect(49,54+d,22,6,'Y');c.rect(65,59+d,5,6,'Y');c.rect(50,49+d,10,14,'O');c.rect(52,52+d,6,6,'L');c.outline();return c


def frame_service(f,n):
    c=Canvas();t=f/n
    # A mechanic performs a bicycle repair for a customer.
    for x in (20,56):
        pts=[(x+round(15*cos(a*pi/24)),56+round(15*sin(a*pi/24))) for a in range(49)];line(c,pts,'D',3);line(c,[(x-11,56),(x+11,56)],'N',1);line(c,[(x,45),(x,67)],'N',1)
    line(c,[(20,56),(34,33),(46,56),(20,56),(44,35),(56,56)],'B',3);line(c,[(44,35),(43,27),(51,27)],'D',2);c.rect(29,30,12,3,'D');c.rect(57,6,13,15,'E');c.rect(57,6,13,5,'H');c.rect(55,21,18,19,'G');d=round(3*sin(t*2*pi));line(c,[(56,27),(48,32),(39,35+d)],'E',4);line(c,[(33,31+d),(42,39+d)],'N',4);c.rect(31,28+d,6,6,'N');c.outline();return c


def frame_stamp(f,n):
    c=Canvas();t=f/n
    # A postage stamp is affixed to the corner of an addressed envelope.
    c.rect(6,29,68,43,'W');line(c,[(7,30),(40,53),(73,30)],'N',2);line(c,[(7,71),(29,53)],'N',2);line(c,[(73,71),(51,53)],'N',2);c.rect(14,47,23,3,'D');c.rect(14,54,18,2,'N');u=min(1,t*1.35);y=5+round(29*u);c.rect(53,y,18,21,'W');c.rect(55,y+2,14,17,'P');poly(c,[(56,y+14),(61,y+7),(68,y+14)],'C');c.rect(57,y+4,3,3,'Y');
    for yy in range(y+1,y+21,4):c.rect(52,yy,2,2,'N');c.rect(70,yy,2,2,'N')
    c.outline();return c


def frame_second_hand(f,n):
    c=Canvas();t=f/n
    # A previously owned chair transfers from one owner to another.
    c.rect(5,7,17,17,'S');c.rect(5,7,17,5,'H');c.rect(3,24,21,18,'G');c.rect(58,7,17,17,'E');c.rect(58,7,17,5,'h');c.rect(56,24,21,18,'B');u=min(1,t*1.35);x=11+round(37*u);c.rect(x,45,18,15,'T');c.rect(x,59,23,5,'H');c.rect(x+2,63,4,10,'T');c.rect(x+17,63,4,10,'T');line(c,[(x+4,49),(x+9,52),(x+14,49)],'t',1);poly(c,[(29,28),(45,28),(45,23),(54,32),(45,41),(45,36),(29,36)],'O');c.outline();return c

NUMBERS_TRANSACTIONS={
 'delivery':(frame_delivery,'A courier carries a parcel from a delivery van to a home.'),
 'exchange':(frame_exchange,'Two owners exchange a book and a toy.'),
 'refund':(frame_refund,'A product is returned while money moves back to the customer.'),
 'rent':(frame_rent,'A house key and a monthly payment represent rental rather than purchase.'),
 'service':(frame_service,'A mechanic performs a bicycle repair as a service.'),
 'stamp':(frame_stamp,'A postage stamp is affixed to an addressed envelope.'),
 'second-hand':(frame_second_hand,'A previously owned chair passes from one owner to another.'),
}
