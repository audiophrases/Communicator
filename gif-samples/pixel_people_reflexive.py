"""Individually authored reflexive pronoun scenes. Grammatical distinction remains pending visual and learner review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_myself(f,n):
    c=Canvas();t=f/n
    # First-person view: the narrator sees and points to their own reflection.
    c.rect(12,4,56,62,'T');c.rect(16,8,48,54,'C');line(c,[(20,10),(28,10),(20,18)],'W',2)
    c.rect(29,15,22,22,'E');c.rect(29,15,22,6,'h');c.rect(34,26,4,4,'K');c.rect(44,26,4,4,'K');c.rect(25,37,30,25,'B')
    d=round(4*sin(t*2*pi));line(c,[(50,43),(48,51),(40,47+d)],'E',5)
    poly(c,[(76,76),(63,76),(56,65),(44,61+d),(40,55+d),(45,52+d),(58,57),(68,64)],'E');c.rect(63,70,13,7,'B')
    c.outline();return c


def frame_yourself(f,n):
    c=Canvas();t=f/n
    # The person being addressed independently fastens their own jacket.
    poly(c,[(28,7),(52,7),(60,15),(60,31),(52,40),(28,40),(20,31),(20,15)],'S');c.rect(24,7,32,7,'H');c.rect(30,23,4,4,'K');c.rect(46,23,4,4,'K');line(c,[(32,32),(40,35),(48,32)],'K',2)
    poly(c,[(28,40),(52,40),(66,51),(62,74),(18,74),(14,51)],'G');line(c,[(40,43),(40,74)],'g',3)
    y=67-round(18*min(1,t*1.7));c.rect(37,y,6,6,'N');line(c,[(20,50),(28,61),(40,y)],'S',6);line(c,[(60,51),(53,65),(42,69)],'S',6)
    poly(c,[(6,8),(13,8),(13,13),(20,13),(13,20),(6,13)],'O');c.outline();return c


def frame_himself(f,n):
    c=Canvas();t=f/n
    # A man shaves his own face while looking into a bathroom mirror.
    c.rect(6,5,49,66,'T');c.rect(10,9,41,58,'C');c.rect(20,16,23,26,'E');c.rect(20,16,23,7,'h');c.rect(24,29,4,4,'K');c.rect(35,29,4,4,'K')
    c.rect(21,35,21,6,'W');c.rect(25,41,13,4,'W');c.rect(18,45,28,21,'G')
    d=round(7*min(1,t*1.7));line(c,[(43,50),(45,43),(37,40-d)],'E',5);c.rect(35,32-d,5,10,'B');c.rect(31,30-d,13,4,'N')
    poly(c,[(58,28),(71,28),(77,36),(77,49),(69,55),(58,49),(54,36)],'E');c.rect(58,28,15,6,'h');c.rect(55,55,22,20,'G')
    line(c,[(58,59),(50,49),(58,43-d)],'E',5);c.outline();return c


def frame_herself(f,n):
    c=Canvas();t=f/n
    # A woman independently combs her own hair.
    poly(c,[(22,9),(51,9),(62,20),(62,51),(52,59),(19,59),(12,48),(12,20)],'A')
    poly(c,[(23,19),(49,19),(55,29),(52,42),(43,49),(31,49),(22,42),(19,29)],'S');c.rect(27,30,5,4,'K');c.rect(44,30,5,4,'K');line(c,[(29,41),(37,44),(45,41)],'K',2)
    c.rect(17,49,42,24,'P');d=round(13*min(1,t*1.7));y=18+d
    line(c,[(57,57),(69,42),(62,y+7)],'S',7);c.rect(56,y,9,22,'B')
    for i in range(5):c.rect(52,y+i*4,5,2,'B')
    c.outline();return c


def frame_itself(f,n):
    c=Canvas();t=f/n
    # A small cleaning robot operates by itself, with no person controlling it.
    c.rect(5,57,70,16,'T');line(c,[(5,63),(75,63)],'H',2)
    x=25+round(25*min(1,t*1.6));poly(c,[(x-16,38),(x+16,38),(x+22,46),(x+22,57),(x+14,63),(x-14,63),(x-22,57),(x-22,46)],'N');c.rect(x-12,41,24,10,'D');c.rect(x-4,44,8,4,'G');c.rect(x-18,59,9,6,'K');c.rect(x+9,59,9,6,'K')
    for xx in (11,18,29,40,52,65):
        if xx>x+15:c.rect(xx,68,4,3,'H')
    line(c,[(40,8),(53,8),(59,14),(59,23),(52,30),(38,30)],'G',3);poly(c,[(42,24),(32,30),(42,36)],'G')
    c.outline();return c


def frame_ourselves(f,n):
    c=Canvas();t=f/n
    # Two narrators see themselves together in a shared mirror.
    c.rect(5,4,70,55,'T');c.rect(9,8,62,47,'C');line(c,[(13,11),(22,11),(13,20)],'W',2)
    for i,(x,col,skin,hair) in enumerate(((24,'B','E','h'),(56,'G','S','A'))):
        c.rect(x-8,15,17,17,skin);c.rect(x-8,15,17,5,hair);c.rect(x-4,24,3,3,'K');c.rect(x+3,24,3,3,'K');c.rect(x-10,32,21,22,col)
        d=round(2*sin(t*2*pi+i));line(c,[(x+7,36),(x,44+d)],skin,5)
        poly(c,[(x-9,60),(x+9,60),(x+14,68),(x+14,75),(x-14,75),(x-14,68)],hair)
    c.outline();return c


def frame_themselves(f,n):
    c=Canvas();t=f/n
    # Three people independently put on their own identical safety helmets.
    for i,(x,col,skin,hair) in enumerate(((14,'B','E','h'),(40,'G','S','H'),(66,'P','E','h'))):
        c.rect(x-8,25,17,18,skin);c.rect(x-8,25,17,5,hair);c.rect(x-4,34,3,3,'K');c.rect(x+3,34,3,3,'K');c.rect(x-10,43,21,29,col)
        y=9+round(13*min(1,t*1.7));poly(c,[(x-10,y+7),(x-6,y),(x+6,y),(x+10,y+7),(x+10,y+10),(x-10,y+10)],'Y');c.rect(x-12,y+9,24,4,'O');line(c,[(x-8,46),(x-11,34),(x-9,y+10)],skin,4);line(c,[(x+8,46),(x+11,34),(x+9,y+10)],skin,4)
    c.outline();return c

REFLEXIVE_PEOPLE={
 'myself':(frame_myself,'The narrator sees and indicates their own reflection in a mirror.'),
 'yourself':(frame_yourself,'The addressee independently fastens their own jacket.'),
 'himself':(frame_himself,'A man shaves his own face.'),
 'herself':(frame_herself,'A woman combs her own hair.'),
 'itself':(frame_itself,'A cleaning robot operates independently; by itself sense.'),
 'ourselves':(frame_ourselves,'Two first-person narrators see themselves together in a mirror.'),
 'themselves':(frame_themselves,'Three people each put on their own safety helmet.'),
}
