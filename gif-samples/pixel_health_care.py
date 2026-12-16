"""Individually drawn medical care, safety and accident scenes."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_accident(f,n):
    c=Canvas();t=f/n
    c.rect(3,60,74,15,'D')
    for x in (8,33,58):c.rect(x,67,13,2,'W')
    d=round(13*min(1,t*3))
    x=4+d
    poly(c,[(x,44),(x+6,35),(x+19,35),(x+25,44),(x+29,45),(x+29,55),(x,55)],'B')
    c.rect(x+8,37,10,7,'C');c.rect(x+4,53,7,9,'K');c.rect(x+21,53,7,9,'K')
    x=48-d//2
    poly(c,[(x,45),(x+5,35),(x+20,35),(x+25,44),(x+28,45),(x+28,55),(x,55)],'R')
    c.rect(x+7,37,11,7,'C');c.rect(x+3,53,7,9,'K');c.rect(x+20,53,7,9,'K')
    if t>.35:
        poly(c,[(37,40),(30,28),(39,30),(43,16),(47,30),(56,25),(50,40),(45,46)],'Y')
        c.rect(41,25,4,10,'R')
    c.outline();return c


def frame_medical(f,n):
    c=Canvas();t=f/n
    # Medical professional with white coat and stethoscope.
    draw_portrait(c,29,6,shirt='W',shirt_sh='N',hair='h',expr='neutral')
    line(c,[(18,47),(18,58),(23,63),(30,63),(35,58),(35,47)],'D',2)
    line(c,[(27,63),(27,70),(41,70),(45,62)],'D',2)
    c.rect(42,58,7,7,'N')
    c.rect(52,12,23,26,'W');c.rect(60,15,7,20,'R');c.rect(55,22,17,7,'R')
    d=round(2*sin(t*2*pi));c.rect(55,47+d,17,20,'C');c.rect(58,50+d,11,14,'W')
    line(c,[(60,57+d),(63,60+d),(68,53+d)],'G',2)
    c.outline();return c


def frame_operation(f,n):
    c=Canvas();t=f/n
    # Two surgeons beside a covered patient under a surgical lamp.
    c.rect(8,51,64,15,'N');c.rect(12,66,5,9,'D');c.rect(63,66,5,9,'D')
    poly(c,[(10,44),(15,39),(23,39),(29,45),(25,51),(11,51)],'S')
    poly(c,[(27,44),(58,42),(69,49),(69,60),(25,60)],'C')
    for x in (15,58):
        c.rect(x-8,20,16,15,'E');c.rect(x-9,16,18,8,'G');c.rect(x-8,29,16,7,'C')
        c.rect(x-5,25,3,3,'K');c.rect(x+3,25,3,3,'K')
        poly(c,[(x-10,36),(x+10,36),(x+13,48),(x-13,48)],'g')
    c.rect(37,1,6,8,'D');poly(c,[(22,9),(58,9),(63,16),(55,20),(25,20),(17,16)],'N');c.rect(26,13,28,5,'Y')
    d=round(3*sin(t*2*pi));line(c,[(26,40),(34,46+d),(40,47+d)],'S',4);line(c,[(50,40),(46,46-d),(42,47-d)],'S',4)
    c.outline();return c


def frame_drug(f,n):
    c=Canvas();t=f/n
    # Medication container with dosage spoon and a capsule, not recreational use.
    c.rect(9,8,35,12,'W');c.rect(12,10,29,4,'N');c.rect(12,20,29,49,'O');c.rect(12,31,29,22,'W')
    c.rect(23,34,7,16,'R');c.rect(18,39,17,6,'R')
    d=round(3*sin(t*2*pi));poly(c,[(49,30+d),(54,25+d),(65,25+d),(71,31+d),(70,39+d),(64,44+d),(54,44+d),(48,38+d)],'W')
    poly(c,[(49,30+d),(54,25+d),(60,25+d),(60,44+d),(54,44+d),(48,38+d)],'B')
    poly(c,[(49,58),(55,52),(65,52),(71,58),(66,64),(56,64),(48,60)],'N');c.rect(39,57,15,4,'D')
    c.outline();return c


def frame_poison(f,n):
    c=Canvas();t=f/n
    # Hazardous liquid bottle with skull warning and one hanging droplet.
    c.rect(26,7,28,10,'D');c.rect(29,17,22,12,'P')
    poly(c,[(29,28),(15,39),(15,72),(65,72),(65,39),(51,28)],'g')
    c.rect(21,40,38,26,'Y')
    poly(c,[(32,45),(48,45),(52,50),(49,57),(46,57),(46,62),(34,62),(34,57),(31,56),(28,50)],'W')
    c.rect(33,49,5,5,'K');c.rect(42,49,5,5,'K');c.rect(39,56,3,3,'K')
    d=round(3*sin(t*2*pi));poly(c,[(69,29+d),(74,38+d),(73,43+d),(68,45+d),(64,41+d),(64,37+d)],'G')
    c.outline();return c


def frame_poisonous(f,n):
    c=Canvas();t=f/n
    # A specific toxic mushroom, not a generic danger category.
    poly(c,[(7,39),(10,28),(20,17),(31,12),(45,12),(59,19),(66,29),(69,39),(60,44),(17,44)],'R')
    for x,y in ((17,29),(29,20),(46,20),(55,30),(33,34)):c.rect(x,y,6,5,'W')
    poly(c,[(30,43),(46,43),(44,60),(50,69),(25,69),(31,60)],'W')
    c.rect(32,45,5,17,'N');c.rect(8,69,55,5,'G')
    d=round(2*sin(t*2*pi));poly(c,[(64,4+d),(76,24+d),(52,24+d)],'Y');c.rect(63,11+d,3,7,'K');c.rect(63,20+d,3,2,'K')
    c.outline();return c


def frame_safety(f,n):
    c=Canvas();t=f/n
    # Helmet protects a cyclist's head from an incoming impact.
    draw_portrait(c,35,21,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    poly(c,[(11,39),(12,23),(21,13),(36,9),(50,12),(60,21),(62,36),(48,31),(24,31)],'Y')
    for x in (24,35,46):c.rect(x,17,5,8,'y')
    line(c,[(19,36),(28,52),(37,55),(48,36)],'D',2)
    d=round(9*max(0,sin(t*2*pi)))
    poly(c,[(59,5+d),(71,4+d),(76,13+d),(66,19+d),(56,14+d)],'N')
    if d>5:line(c,[(52,7),(54,13),(49,16)],'O',3)
    c.outline();return c

HEALTH_CARE={
 'accident':(frame_accident,'Two cars collide unexpectedly, with a visible impact burst.'),
 'medical':(frame_medical,'A medical professional wears a white coat and stethoscope beside a healthcare sign.'),
 'operation':(frame_operation,'Surgeons work beside a draped patient beneath a surgical lamp.'),
 'drug':(frame_drug,'A medication bottle, capsule and measuring spoon convey the medicinal sense.'),
 'poison':(frame_poison,'A bottle of toxic liquid bears a skull hazard warning.'),
 'poisonous':(frame_poisonous,'A red spotted mushroom is associated with a toxicity warning; illustrative, not identification guidance.'),
 'safety':(frame_safety,'A protective helmet shields a cyclist from an approaching impact.'),
}
