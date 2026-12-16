"""Individual relationship scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_couple(f,n):
    c=Canvas();t=f/n
    # Two partners stand together holding hands.
    for x,col,skin,hair in ((21,'B','E','h'),(59,'G','S','A')):
        poly(c,[(x-9,15),(x+9,15),(x+13,22),(x+13,34),(x+7,40),(x-7,40),(x-13,34),(x-13,22)],skin)
        c.rect(x-10,15,20,6,hair);c.rect(x-6,27,4,4,'K');c.rect(x+3,27,4,4,'K');line(c,[(x-6,34),(x,37),(x+6,34)],'K',2)
        c.rect(x-12,40,25,22,col);line(c,[(x-6,62),(x-6,73)],'D',5);line(c,[(x+6,62),(x+6,73)],'D',5)
    line(c,[(31,44),(40,53)],'E',5);line(c,[(49,44),(40,53)],'S',5)
    d=round(2*sin(t*2*pi));poly(c,[(40,9+d),(34,4+d),(29,7+d),(29,13+d),(40,23+d),(51,13+d),(51,7+d),(46,4+d)],'R')
    c.outline();return c


def frame_engaged(f,n):
    c=Canvas();t=f/n
    # An open jewellery box reveals an engagement ring offered between two hands.
    c.rect(18,36,44,31,'P');c.rect(23,40,34,21,'p')
    d=round(20*(1-min(1,t*1.7)));poly(c,[(18,36),(18,13+d),(62,13+d),(62,36)],'P');c.rect(23,18+d,34,max(2,13-d//2),'M')
    if t>.25:
        line(c,[(40+round(10*cos(i*pi/12)),47+round(8*sin(i*pi/12))) for i in range(25)],'Y',4)
        poly(c,[(32,36),(36,29),(44,29),(48,36),(40,43)],'C');line(c,[(36,32),(44,32)],'W',2)
    poly(c,[(3,60),(11,52),(18,55),(24,63),(20,71),(3,74)],'S');poly(c,[(77,60),(69,52),(62,55),(56,63),(60,71),(77,74)],'E')
    if t>.6:line(c,[(68,24),(68,36)],'Y',2);line(c,[(62,30),(74,30)],'Y',2)
    c.outline();return c


def frame_marriage(f,n):
    c=Canvas();t=f/n
    # Two wedding rings overlap, representing the continuing marriage bond.
    for x in (28,52):
        line(c,[(x+round(19*cos(i*pi/16)),40+round(24*sin(i*pi/16))) for i in range(33)],'y',9)
        line(c,[(x+round(19*cos(i*pi/16)),38+round(24*sin(i*pi/16))) for i in range(33)],'Y',5)
    d=round(2*sin(t*2*pi));line(c,[(62,8-d),(62,20+d)],'W',2);line(c,[(56-d,14),(68+d,14)],'W',2)
    c.outline();return c


def frame_marry(f,n):
    c=Canvas();t=f/n
    # Two partners exchange a wedding ring during their ceremony.
    c.rect(5,8,7,67,'T');c.rect(68,8,7,67,'T');c.rect(5,8,70,7,'T');c.rect(12,15,56,4,'G')
    c.rect(16,23,17,17,'E');c.rect(16,23,17,5,'h');c.rect(13,40,23,30,'D');poly(c,[(22,41),(27,41),(24,55)],'W')
    c.rect(47,23,17,17,'S');c.rect(47,23,17,5,'A');poly(c,[(49,21),(62,21),(70,51),(43,51)],'W');c.rect(48,27,16,13,'S');poly(c,[(48,40),(64,40),(68,71),(42,71)],'W')
    d=round(8*min(1,t*1.7));line(c,[(31,46),(35+d,53)],'E',5);line(c,[(49,46),(45,53)],'S',5)
    c.rect(35+d,50,5,4,'Y');c.outline();return c


def frame_divorced(f,n):
    c=Canvas();t=f/n
    # Two former partners are separated, with their wedding rings no longer linked.
    for x,col in ((18,'B'),(62,'P')):
        c.rect(x-8,14,17,17,'S');c.rect(x-8,14,17,5,'H');c.rect(x-4,23,3,3,'K');c.rect(x+3,23,3,3,'K');c.rect(x-11,31,23,20,col)
    d=round(11*min(1,t*1.7))
    for x in (29-d,51+d):line(c,[(x+round(9*cos(i*pi/8)),64+round(9*sin(i*pi/8))) for i in range(17)],'Y',4)
    line(c,[(40,9),(35,22),(44,35),(36,48),(43,73)],'R',3)
    c.outline();return c


def frame_single(f,n):
    c=Canvas();t=f/n
    # One person stands independently, without a partner in the relationship frame.
    c.rect(9,8,62,65,'N');c.rect(13,12,54,57,'W')
    poly(c,[(29,19),(51,19),(58,27),(58,42),(49,50),(31,50),(22,42),(22,27)],'E');c.rect(26,19,28,7,'h')
    c.rect(31,35,4,4,'K');c.rect(45,35,4,4,'K');line(c,[(33,43),(40,46),(47,43)],'K',2);c.rect(23,50,34,18,'G')
    d=round(2*sin(t*2*pi));line(c,[(5,19+d),(5,5+d),(75,5+d),(75,19+d)],'O',2)
    c.outline();return c


def frame_friendship(f,n):
    c=Canvas();t=f/n
    # Two friends support each other by joining hands in a warm handshake.
    poly(c,[(4,27),(20,27),(34,43),(25,57),(4,43)],'B')
    poly(c,[(76,27),(60,27),(46,43),(55,57),(76,43)],'G')
    d=round(3*sin(t*2*pi));poly(c,[(23,38+d),(32,34+d),(40,38+d),(46,35+d),(58,44+d),(54,53+d),(47,60+d),(36,56+d),(26,48+d)],'S')
    poly(c,[(31,39+d),(40,36+d),(45,39+d),(39,45+d),(47,49+d),(44,53+d),(36,49+d)],'E')
    line(c,[(40,50+d),(46,55+d)],'s',2);line(c,[(34,52+d),(40,57+d)],'s',2)
    poly(c,[(40,13),(33,7),(27,11),(27,17),(40,29),(53,17),(53,11),(47,7)],'R')
    c.outline();return c


def frame_romantic(f,n):
    c=Canvas();t=f/n
    # A candlelit dinner for two conveys a romantic setting.
    c.rect(7,51,66,8,'T');c.rect(13,59,5,15,'H');c.rect(62,59,5,15,'H')
    for x in (20,60):
        c.rect(x-10,46,20,5,'W');c.rect(x-5,40,10,7,'Y');c.rect(x-9,18,18,18,'S');c.rect(x-9,18,18,5,'H' if x==20 else 'A');c.rect(x-11,36,22,10,'P' if x==20 else 'B')
    c.rect(37,34,6,17,'W');d=round(2*sin(t*4*pi));poly(c,[(40,23+d),(44,29),(43,34),(37,34),(36,29)],'Y')
    poly(c,[(40,9),(34,4),(29,7),(29,12),(40,21),(51,12),(51,7),(46,4)],'R')
    c.outline();return c

RELATIONSHIPS={
 'couple':(frame_couple,'Two partners stand together and hold hands.'),
 'engaged':(frame_engaged,'An engagement ring is offered in an open jewellery box; the betrothed sense.'),
 'marriage':(frame_marriage,'Two linked wedding rings represent a marriage bond.'),
 'marry':(frame_marry,'Two partners exchange a wedding ring during their ceremony.'),
 'divorced':(frame_divorced,'Former partners and their wedding rings move apart.'),
 'single':(frame_single,'One person stands independently; the unmarried relationship-status sense.'),
 'friendship':(frame_friendship,'A warm handshake represents the bond of friendship.'),
 'romantic':(frame_romantic,'A candlelit dinner for two conveys a romantic atmosphere.'),
}
