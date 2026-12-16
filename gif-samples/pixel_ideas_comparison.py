"""Individually authored comparison and evaluation concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_comparison(f,n):
    c=Canvas();t=f/n
    # Two objects are compared against the same measuring scale.
    c.rect(6,7,68,66,'L');c.rect(10,12,8,57,'Y')
    for y in range(14,68,6):c.rect(10,y,6 if y%12==2 else 4,2,'D')
    c.rect(24,36,16,31,'B');c.rect(48,20,16,47,'G');line(c,[(18,36),(40,36)],'N',1);line(c,[(18,20),(64,20)],'N',1)
    d=round(3*sin(t*2*pi));line(c,[(68,20),(68,36)],'O',2);line(c,[(64,20+d),(72,20+d)],'O',2);line(c,[(64,36-d),(72,36-d)],'O',2);c.outline();return c


def frame_similarity(f,n):
    c=Canvas();t=f/n
    # Two distinct leaves share the same overall shape and vein structure.
    for x,col in ((21,'G'),(59,'Y')):
        poly(c,[(x,8),(x+13,20),(x+12,39),(x,55),(x-12,39),(x-13,20)],col);line(c,[(x,13),(x,64)],'H',2)
        for y in (22,32,42):line(c,[(x-9,y-4),(x,y+3),(x+9,y-4)],'T',1)
    d=round(3*sin(t*2*pi));line(c,[(33,31+d),(47,31+d)],'B',3);line(c,[(33,39+d),(47,39+d)],'B',3);c.outline();return c


def frame_contrast(f,n):
    c=Canvas();t=f/n
    # A bright light form contrasts strongly with a dark one.
    c.rect(6,8,34,64,'K');c.rect(40,8,34,64,'W');d=round(3*sin(t*2*pi));
    for x,col in ((23,'W'),(57,'K')):
        poly(c,[(x+round(13*cos(a*pi/24)),37+d+round(13*sin(a*pi/24))) for a in range(48)],col)
    c.rect(37,13,6,9,'Y');c.rect(37,57,6,9,'Y');c.outline();return c


def frame_advantage(f,n):
    c=Canvas();t=f/n
    # One runner begins farther along the same race course, with a head start.
    c.rect(5,9,70,62,'T');line(c,[(6,40),(74,40)],'W',2);line(c,[(17,10),(17,70)],'W',2);line(c,[(66,10),(66,70)],'W',2);d=round(6*sin(t*pi));
    for x,y,col in ((24+d,20,'B'),(44+d,47,'G')):
        c.rect(x-4,y,9,9,'E');c.rect(x-5,y+9,11,10,col);p=round(3*sin(t*6*pi));line(c,[(x-2,y+19),(x-6+p,y+25)],'D',3);line(c,[(x+2,y+19),(x+7-p,y+25)],'D',3)
    line(c,[(24,7),(44,7)],'Y',2);poly(c,[(40,4),(48,7),(40,10)],'Y');c.outline();return c


def frame_disadvantage(f,n):
    c=Canvas();t=f/n
    # One route has an extra obstacle, making it less favourable.
    c.rect(5,8,70,65,'L');line(c,[(10,26),(70,26)],'T',6);line(c,[(10,55),(70,55)],'T',6);c.rect(37,44,13,16,'D');c.rect(37,44,13,4,'N');u=min(1,t*1.35);x=12+round(49*u);c.rect(x,16,9,9,'G');xx=12+round(20*u);c.rect(xx,45,9,9,'B');line(c,[(54,40),(65,40)],'R',3);line(c,[(56,36),(63,44)],'R',3);line(c,[(63,36),(56,44)],'R',3);c.outline();return c


def frame_benefit(f,n):
    c=Canvas();t=f/n
    # A shaded resting area provides a tangible benefit on a sunny day.
    c.rect(7,8,66,65,'L');poly(c,[(60+round(8*cos(a*pi/12)),19+round(8*sin(a*pi/12))) for a in range(24)],'Y');c.rect(18,35,5,35,'H');poly(c,[(7,36),(12,17),(24,10),(37,18),(43,36)],'G');c.rect(9,65,41,7,'N');c.rect(23,54,24,5,'T');c.rect(25,59,3,7,'H');c.rect(42,59,3,7,'H');u=min(1,t*1.35);x=61-round(25*u);c.rect(x-4,38,9,9,'S');c.rect(x-5,47,11,12,'B');line(c,[(x-2,59),(x-3,65)],'D',3);line(c,[(x+3,59),(x+4,65)],'D',3);c.outline();return c


def frame_quality(f,n):
    c=Canvas();t=f/n
    # A well-made stitched object undergoes a careful inspection.
    c.rect(8,15,44,52,'B');c.rect(12,19,36,44,'b');c.rect(16,23,28,36,'B');
    for y in range(24,59,5):c.rect(17,y,3,2,'W');c.rect(40,y,3,2,'W')
    d=round(4*sin(t*2*pi));x=44;y=30+d;pts=[(x+round(15*cos(a*pi/24)),y+round(15*sin(a*pi/24))) for a in range(49)];line(c,pts,'N',3);line(c,[(55,y+11),(70,y+26)],'H',5);line(c,[(54,62),(59,67),(70,56)],'G',3);c.outline();return c


def frame_standard(f,n):
    c=Canvas();t=f/n
    # A manufactured object is measured against a common reference specification.
    c.rect(7,9,66,63,'W');c.rect(7,9,66,7,'B');c.rect(14,24,52,10,'Y');
    for x in range(16,66,5):c.rect(x,24,2,6 if x%10==6 else 3,'D')
    c.rect(21,40,37,22,'N');c.rect(24,43,31,16,'C');d=round(2*sin(t*2*pi));line(c,[(21,35),(21,42+d)],'O',2);line(c,[(58,35),(58,42+d)],'O',2);line(c,[(59,62),(63,66),(70,56)],'G',3);c.outline();return c

IDEAS_COMPARISON={
 'comparison':(frame_comparison,'Two objects are measured against the same scale.'),
 'similarity':(frame_similarity,'Two leaves share a recognisable shape and vein pattern.'),
 'contrast':(frame_contrast,'Light and dark shapes are presented in opposing fields.'),
 'advantage':(frame_advantage,'One runner has a head start on the same course.'),
 'disadvantage':(frame_disadvantage,'One of two routes contains an additional obstacle.'),
 'benefit':(frame_benefit,'A person moves into a shaded resting area on a sunny day.'),
 'quality':(frame_quality,'A neatly stitched object is examined for workmanship.'),
 'standard':(frame_standard,'A manufactured object is checked against a reference measurement.'),
}
