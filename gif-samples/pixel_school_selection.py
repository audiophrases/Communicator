"""Individually authored alternatives and selection concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_either(f,n):
    c=Canvas();t=f/n
    # Either of two alternatives is acceptable, but only one is selected at a time.
    for x,col in ((8,'B'),(44,'G')):
        c.rect(x,12,28,34,'N');c.rect(x+3,15,22,28,'W');c.rect(x+8,21,12,16,col)
        line(c,[(x+6,53),(x+11,58),(x+23,48)],'G',3)
    x=22 if t<.5 else 58
    poly(c,[(x-5,72),(x+5,72),(x+5,66),(x+10,66),(x,58),(x-10,66),(x-5,66)],'O')
    c.outline();return c


def frame_neither(f,n):
    c=Canvas();t=f/n
    # Neither of two possible choices is accepted.
    for i,(x,col) in enumerate(((8,'R'),(44,'B'))):
        c.rect(x,11,28,36,'N');c.rect(x+3,14,22,30,'W');c.rect(x+8,21,12,16,col)
        if t>.12+i*.25:
            line(c,[(x+7,53),(x+21,67)],'R',4);line(c,[(x+21,53),(x+7,67)],'R',4)
    c.outline();return c


def frame_any(f,n):
    c=Canvas();t=f/n
    # Any one item from an assortment can be chosen, with no particular preference.
    for i,(x,col) in enumerate(((8,'R'),(32,'B'),(56,'G'))):
        c.rect(x,20,16,24,col);c.rect(x+3,23,10,5,'L');c.rect(x+4,33,8,7,'W')
    x=16+24*min(2,int(t*3));line(c,[(x-10,16),(x+10,16),(x+10,48),(x-10,48),(x-10,16)],'O',2)
    poly(c,[(x-4,69),(x+4,69),(x+4,58),(x+8,58),(x,49),(x-8,58),(x-4,58)],'O')
    c.outline();return c


def frame_another(f,n):
    c=Canvas();t=f/n
    # A second matching object is added to an object already present.
    c.rect(6,63,68,8,'T')
    for x in (12,):
        c.rect(x,31,20,32,'B');c.rect(x+3,34,14,6,'b');line(c,[(x+20,38),(x+25,38),(x+25,49),(x+20,49)],'B',3)
    d=round(14*(1-min(1,t*1.7)));x=45;y=31-d;c.rect(x,y,20,32,'B');c.rect(x+3,y+3,14,6,'b');line(c,[(x+20,y+7),(x+25,y+7),(x+25,y+18),(x+20,y+18)],'B',3)
    c.rect(36,10,4,14,'G');c.rect(31,15,14,4,'G');c.outline();return c


def frame_other(f,n):
    c=Canvas();t=f/n
    # Attention moves away from one object to the other distinct object.
    c.rect(5,9,32,55,'N');c.rect(8,12,26,49,'W');c.rect(14,26,14,20,'R')
    c.rect(43,9,32,55,'N');c.rect(46,12,26,49,'W');poly(c,[(59,22),(68,36),(59,50),(50,36)],'B')
    d=round(2*sin(t*2*pi));line(c,[(45-d,14),(72+d,14),(72+d,60),(45-d,60),(45-d,14)],'O',2)
    line(c,[(29,71),(60,71)],'O',3);poly(c,[(56,66),(68,71),(56,76)],'O');c.outline();return c


def frame_else(f,n):
    c=Canvas();t=f/n
    # A person seeks an additional, different possibility beyond two already considered.
    for x,col in ((8,'R'),(32,'B')):c.rect(x,13,16,21,col);line(c,[(x+3,39),(x+7,43),(x+14,36)],'G',2)
    c.rect(56,13,16,21,'N');c.rect(59,16,10,15,'W');line(c,[(61,19),(66,19),(67,22),(64,26)],'D',1);c.rect(63,28,2,2,'D')
    c.rect(29,51,21,20,'S');c.rect(29,51,21,5,'H');c.rect(34,61,3,3,'K');c.rect(44,61,3,3,'K');c.rect(27,71,25,5,'P')
    d=round(3*sin(t*2*pi));line(c,[(49,53),(58,45),(64,37+d)],'O',2);poly(c,[(59,40+d),(69,40+d),(64,33+d)],'O');c.outline();return c


def frame_except(f,n):
    c=Canvas();t=f/n
    # A group includes every item except one clearly excluded item.
    for i in range(6):
        x=10+(i%3)*22;y=10+(i//3)*22
        if i!=5:c.rect(x,y,14,14,'G');c.rect(x+3,y+3,8,3,'W')
    d=round(22*min(1,t*1.7));c.rect(54,32+d,14,14,'R');c.rect(57,35+d,8,3,'M')
    line(c,[(6,6),(72,6),(72,28),(49,28),(49,50),(6,50),(6,6)],'G',2)
    if t>.5:line(c,[(34,58),(43,67)],'R',3);line(c,[(43,58),(34,67)],'R',3)
    c.outline();return c


def frame_own(f,n):
    c=Canvas();t=f/n
    # Two people have individually identified belongings, with one owner's possession emphasized.
    for x,skin,hair,col in ((18,'E','h','B'),(62,'S','H','G')):
        c.rect(x-8,7,17,18,skin);c.rect(x-8,7,17,5,hair);c.rect(x-4,17,3,3,'K');c.rect(x+3,17,3,3,'K');c.rect(x-11,25,23,22,col)
        c.rect(x-10,51,21,22,col);c.rect(x-6,48,13,5,col);c.rect(x-6,56,13,12,'W');c.rect(x-3,60,7,4,col)
    d=round(2*sin(t*2*pi));line(c,[(4-d,3),(32+d,3),(32+d,76),(4-d,76),(4-d,3)],'O',2)
    line(c,[(18,45),(18,51)],'Y',3);c.outline();return c

SCHOOL_SELECTION={
 'either':(frame_either,'Either of two acceptable alternatives can be selected individually.'),
 'neither':(frame_neither,'Neither of two alternatives is accepted.'),
 'any':(frame_any,'Any one of several different items can be selected.'),
 'another':(frame_another,'A second matching object is added to the first.'),
 'other':(frame_other,'Attention shifts from one object to the other distinct object.'),
 'else':(frame_else,'A person considers an additional possibility beyond existing choices.'),
 'except':(frame_except,'Every item belongs to a group except one visibly excluded item.'),
 'own':(frame_own,'A person and their personally identified belonging are highlighted together.'),
}
