"""Anatomical location vocabulary: neck, shoulder and chest."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_neck(f,n):
    t=f/n;c=Canvas()
    poly(c,[(23,7),(56,7),(62,17),(61,35),(50,45),(30,45),(19,35),(18,17)],'S')
    poly(c,[(18,17),(23,7),(34,4),(51,4),(58,8),(62,17),(49,13),(36,15),(25,13)],'H')
    c.rect(28,23,5,4,'K');c.rect(47,23,5,4,'K')
    line(c,[(33,34),(40,37),(47,34)],'T',2)
    poly(c,[(30,43),(50,43),(50,55),(69,62),(76,75),(4,75),(11,62),(30,55)],'S')
    poly(c,[(4,75),(11,62),(26,56),(33,65),(47,65),(54,56),(69,62),(76,75)],'B')
    c.rect(32,45,16,12,'Y');c.rect(34,46,12,4,'L')
    d=round(3*sin(t*2*pi))
    poly(c,[(5+d,47),(20+d,47),(20+d,42),(29+d,51),(20+d,60),(20+d,55),(5+d,55)],'O')
    c.outline();return c


def frame_shoulder(f,n):
    t=f/n;c=Canvas()
    poly(c,[(29,5),(50,5),(56,12),(56,28),(48,37),(32,37),(24,28),(24,12)],'E')
    c.rect(24,5,32,8,'h');c.rect(31,20,4,4,'K');c.rect(46,20,4,4,'K')
    c.rect(33,35,14,9,'E')
    poly(c,[(33,42),(22,42),(10,48),(5,69),(21,73),(26,62),(26,77),(54,77),(54,62),(59,73),(75,69),(70,48),(58,42),(47,42)],'G')
    c.rect(29,48,22,25,'g')
    poly(c,[(10,48),(15,44),(23,44),(27,50),(23,57),(15,59),(8,55)],'Y')
    d=round(3*sin(t*2*pi))
    poly(c,[(4,24+d),(10,20+d),(17,34+d),(22,31+d),(21,44+d),(8,39+d),(12,36+d)],'O')
    c.outline();return c


def frame_chest(f,n):
    t=f/n;c=Canvas()
    # Front torso and upper arms establish location above the abdomen.
    poly(c,[(30,5),(50,5),(50,14),(65,19),(73,28),(74,59),(62,59),(58,42),(58,75),(22,75),(22,42),(18,59),(6,59),(7,28),(15,19),(30,14)],'B')
    poly(c,[(30,5),(50,5),(50,14),(40,20),(30,14)],'S')
    c.rect(23,59,34,14,'b')
    c.rect(24,24,32,26,'Y');c.rect(27,27,26,20,'L')
    line(c,[(40,28),(40,45)],'y',2)
    d=round(2*sin(t*2*pi))
    for x in (9,63):
        c.rect(x,26+d,7,3,'O');c.rect(x,47-d,7,3,'O');c.rect(x+(0 if x==9 else 4),29+d,3,18-2*d,'O')
    c.outline();return c


NOUNS_TORSO={
 'neck':(frame_neck,'A head and upper torso with the neck highlighted between them.'),
 'shoulder':(frame_shoulder,'An upper body with one shoulder highlighted at the junction of arm and torso.'),
 'chest':(frame_chest,'A frontal torso with the chest highlighted above the abdomen.'),
}
