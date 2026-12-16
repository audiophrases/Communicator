"""Individually drawn symptoms and bodily discomfort. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_headache(f,n):
    c=Canvas();t=f/n
    poly(c,[(20,17),(29,10),(50,10),(61,20),(63,39),(57,50),(49,58),(31,58),(22,49),(17,37)],'S');poly(c,[(20,17),(29,10),(50,10),(61,20),(53,24),(42,18),(30,24),(18,27)],'H')
    line(c,[(26,32),(34,35)],'K',2);line(c,[(46,35),(54,32)],'K',2);line(c,[(27,40),(34,38)],'K',3);line(c,[(46,38),(53,40)],'K',3);line(c,[(34,50),(40,47),(46,50)],'K',2)
    poly(c,[(31,58),(49,58),(64,67),(68,76),(12,76),(16,67)],'B')
    line(c,[(17,67),(9,52),(19,35)],'S',8);line(c,[(63,67),(71,52),(61,35)],'S',8)
    d=round(2*sin(t*4*pi));poly(c,[(9,7),(15,12+d),(11,17),(19,22+d),(10,22),(13,17),(5,13)],'R');poly(c,[(67,7),(61,12-d),(65,17),(57,22-d),(66,22),(63,17),(71,13)],'R');c.outline();return c


def frame_stomach_ache(f,n):
    c=Canvas();t=f/n
    poly(c,[(26,6),(44,6),(53,15),(53,32),(45,39),(29,39),(21,30),(21,15)],'E');c.rect(22,7,30,7,'h');line(c,[(27,22),(33,25)],'K',2);line(c,[(41,25),(47,22)],'K',2);line(c,[(31,33),(37,30),(43,33)],'K',2)
    poly(c,[(29,39),(45,39),(58,45),(62,73),(14,73),(18,45)],'G');line(c,[(20,49),(24,62),(38,64)],'E',7);line(c,[(55,49),(51,63),(38,67)],'E',7)
    r=8+round(2*sin(t*4*pi));line(c,[(38+round(r*cos(i*pi/12)),58+round(r*sin(i*pi/12))) for i in range(25)],'R',2)
    poly(c,[(38,48),(33,58),(39,58),(35,68),(45,55),(39,55)],'Y');c.outline();return c


def frame_toothache(f,n):
    c=Canvas();t=f/n
    poly(c,[(8,15),(17,7),(32,7),(42,17),(44,36),(38,48),(31,54),(17,52),(8,41),(5,26)],'S');poly(c,[(8,15),(17,7),(32,7),(42,17),(35,20),(24,16),(15,23),(6,25)],'A');c.rect(15,28,4,4,'K');c.rect(31,28,4,4,'K');line(c,[(19,43),(26,39),(33,43)],'K',2)
    c.rect(12,54,24,21,'P');line(c,[(13,67),(9,54),(15,42)],'S',7);c.rect(11,37,8,7,'M')
    poly(c,[(49,17),(57,13),(63,16),(70,13),(77,18),(77,35),(72,45),(70,62),(65,64),(61,48),(56,48),(52,64),(47,59),(47,42),(43,33),(43,23)],'W');poly(c,[(48,20),(56,17),(61,21),(69,17),(73,21),(71,31),(49,31)],'L');c.rect(61,23,7,6,'H')
    d=round(2*sin(t*4*pi));poly(c,[(63,5+d),(59,12),(64,12),(60,20),(70,9),(65,9)],'R');c.outline();return c


def frame_cough(f,n):
    c=Canvas();t=f/n
    poly(c,[(9,14),(20,6),(36,9),(45,21),(51,28),(45,33),(44,44),(33,53),(18,50),(9,39)],'S');poly(c,[(9,14),(20,6),(36,9),(45,21),(34,17),(22,19),(10,25)],'H');line(c,[(32,25),(38,27)],'K',3);c.rect(40,36,7,6,'K')
    poly(c,[(18,50),(33,53),(45,63),(48,75),(5,75),(7,61)],'B');line(c,[(39,66),(49,57),(51,42)],'S',7)
    for i in range(3):
        x=54+int((t*20+i*7)%21);y=28+i*7;line(c,[(x,y),(x+3,y-2)],'C',2)
    d=round(3*sin(t*4*pi));line(c,[(54,14),(62+d,10)],'N',2);line(c,[(58,22),(70+d,20)],'N',2);c.outline();return c


def frame_fever(f,n):
    c=Canvas();t=f/n
    poly(c,[(7,17),(16,9),(34,9),(44,20),(45,42),(35,53),(16,53),(7,42)],'E');c.rect(8,10,35,7,'h');line(c,[(13,29),(21,32)],'K',2);line(c,[(30,32),(38,29)],'K',2);c.rect(15,35,8,5,'R');c.rect(30,35,8,5,'R');line(c,[(19,45),(26,41),(33,45)],'K',2);c.rect(10,53,32,21,'P')
    c.rect(55,7,13,49,'N');c.rect(59,11,5,45,'W');poly(c,[(53,54),(59,49),(65,49),(71,54),(71,66),(65,73),(59,73),(53,66)],'N');c.rect(58,57,8,11,'R');h=25+round(18*min(1,t*1.6));c.rect(60,55-h,3,h,'R')
    for y in range(14,48,8):c.rect(65,y,6,2,'D')
    y=20+round(3*sin(t*2*pi));poly(c,[(46,y),(42,y+6),(42,y+10),(46,y+13),(50,y+10),(50,y+6)],'C');c.outline();return c


def frame_dizzy(f,n):
    c=Canvas();t=f/n
    poly(c,[(23,28),(32,21),(48,21),(57,28),(59,45),(49,56),(31,56),(21,45)],'S');poly(c,[(23,28),(32,21),(48,21),(57,28),(50,33),(39,27),(29,32),(22,36)],'H');line(c,[(29,39),(35,35),(37,41),(32,44),(30,40)],'K',1);line(c,[(44,39),(50,35),(52,41),(47,44),(45,40)],'K',1);line(c,[(34,49),(40,47),(46,50)],'K',2)
    d=round(2*sin(t*2*pi));poly(c,[(31,56),(49,56),(60+d,64),(64+d,74),(16+d,74),(20+d,64)],'G')
    pts=[(40+round(30*cos(i*pi/24)),14+round(8*sin(i*pi/24))) for i in range(49)];line(c,pts,'O',2)
    for a in (t*2*pi,t*2*pi+2*pi/3,t*2*pi+4*pi/3):
        x=40+round(30*cos(a));y=14+round(8*sin(a));poly(c,[(x,y-5),(x+2,y-2),(x+5,y),(x+2,y+2),(x,y+5),(x-2,y+2),(x-5,y),(x-2,y-2)],'Y')
    c.outline();return c


def frame_pain(f,n):
    c=Canvas();t=f/n
    # A hand holds a painful forearm, with a localized pulse of red pain marks.
    poly(c,[(8,57),(17,43),(46,17),(57,10),(66,16),(67,26),(58,36),(29,64),(17,70)],'E');poly(c,[(13,58),(23,52),(48,28),(57,19),(62,25),(55,34),(28,62),(17,67)],'e')
    poly(c,[(52,73),(42,63),(32,49),(34,40),(40,36),(47,40),(57,53),(70,64),(72,74)],'S');line(c,[(37,44),(47,53)],'s',3);line(c,[(43,40),(53,49)],'s',3);c.rect(49,69,24,6,'B')
    d=round(3*sin(t*4*pi));poly(c,[(23,8),(18,23+d),(26,23+d),(20,40),(39,19),(30,19),(35,8)],'R');line(c,[(9,25),(15,29+d)],'O',3);line(c,[(38,7),(42,14+d)],'O',3);c.outline();return c


def frame_sick(f,n):
    c=Canvas();t=f/n
    # An unwell person lies in bed with a thermometer and a blanket.
    c.rect(5,29,70,42,'T');c.rect(8,33,64,33,'W');c.rect(5,25,5,49,'H');c.rect(70,50,5,24,'H');c.rect(14,29,27,22,'N');c.rect(17,32,21,16,'W')
    poly(c,[(18,24),(27,19),(39,22),(46,32),(44,43),(35,49),(24,46),(17,38)],'S');poly(c,[(18,24),(27,19),(39,22),(46,32),(34,29),(25,33),(18,30)],'H');line(c,[(25,35),(30,33)],'K',2);line(c,[(36,35),(41,33)],'K',2);c.rect(36,41,7,3,'K');line(c,[(41,42),(54,37)],'N',3);c.rect(52,36,4,3,'R')
    d=round(2*sin(t*2*pi));poly(c,[(36,49-d),(58,43-d),(70,50),(70,66),(13,66),(13,55)],'B');line(c,[(17,55),(43,51-d),(65,52)],'C',3);c.outline();return c

FOOD_SYMPTOMS={
 'headache':(frame_headache,'A person presses both temples with a painful expression and localized pain marks.'),
 'stomach ache':(frame_stomach_ache,'A person holds their abdomen, where pain is visibly localized.'),
 'toothache':(frame_toothache,'A person holds a painful cheek beside an enlarged damaged tooth.'),
 'cough':(frame_cough,'A person covers their mouth as a visible cough is expelled.'),
 'fever':(frame_fever,'A flushed unwell person is beside a thermometer showing a rising temperature.'),
 'dizzy':(frame_dizzy,'A disoriented person has swirling eyes and rotating stars above their head.'),
 'pain':(frame_pain,'A hand grips a sore forearm with localized pulsing pain marks.'),
 'sick':(frame_sick,'An unwell person lies in bed with a thermometer and blanket.'),
}
