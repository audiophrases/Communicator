"""Individual semantic scenes for everyday judgments and certainty. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_right(f,n):
    c=Canvas();t=f/n
    # Correct placement of a geometric piece into its matching opening.
    c.rect(8,28,64,43,'T');c.rect(12,32,56,35,'L');c.rect(17,38,19,19,'D');poly(c,[(53,36),(66,58),(40,58)],'D')
    d=round(20*(1-min(1,t*1.6)));c.rect(17,38-d,19,19,'B');c.rect(20,41-d,13,4,'C')
    if t>.55:line(c,[(44,17),(51,24),(66,9)],'G',4)
    c.outline();return c


def frame_wrong(f,n):
    c=Canvas();t=f/n
    # A circular key cannot fit a square opening in a shape sorter.
    c.rect(9,43,62,29,'T');c.rect(13,46,54,22,'L');c.rect(30,48,20,18,'D');d=round(7*sin(t*pi));x,y=40,24+d
    for r,col in ((13,'b'),(10,'B')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    c.rect(34,19+d,6,3,'C');line(c,[(59,9),(73,23)],'R',4);line(c,[(73,9),(59,23)],'R',4);c.outline();return c


def frame_important(f,n):
    c=Canvas();t=f/n
    # An essential appointment is prominently flagged among ordinary calendar entries.
    c.rect(8,7,64,66,'N');c.rect(12,11,56,58,'W');c.rect(12,11,56,10,'B');c.rect(20,4,5,12,'D');c.rect(55,4,5,12,'D')
    for i in range(16):x=16+(i%4)*13;y=25+(i//4)*10;c.rect(x,y,10,7,'N')
    c.rect(42,45,10,7,'Y');d=round(2*sin(t*2*pi));line(c,[(47,45),(47,30-d)],'D',2);poly(c,[(48,28-d),(66,28-d),(62,34-d),(66,40-d),(48,40-d)],'R');c.outline();return c


def frame_useful(f,n):
    c=Canvas();t=f/n
    # A screwdriver solves a practical problem by tightening a loose screw.
    c.rect(9,48,62,25,'T');c.rect(9,48,62,5,'L');line(c,[(15,58),(66,58)],'H',1);d=round(8*(1-min(1,t*1.6)));c.rect(37,39-d,6,19,'N');c.rect(32,36-d,16,5,'D');c.rect(37,37-d,6,2,'W');c.rect(38,23-d,4,14,'N');poly(c,[(32,7-d//2),(48,7-d//2),(51,14-d//2),(47,26-d),(33,26-d),(29,14-d//2)],'G');c.rect(34,10-d//2,4,11,'C')
    if t>.65:line(c,[(54,24),(60,30),(72,16)],'G',3)
    c.outline();return c


def frame_special(f,n):
    c=Canvas();t=f/n
    # One carefully wrapped gift stands apart from ordinary parcels.
    for x in (6,54):c.rect(x,40,20,28,'T');c.rect(x,40,20,4,'H');c.rect(x+8,40,4,28,'L')
    c.rect(24,30,32,41,'P');c.rect(21,27,38,7,'p');c.rect(37,30,6,41,'Y');c.rect(21,29,38,4,'Y');poly(c,[(40,27),(24,17),(26,10),(34,12),(40,20),(46,12),(54,10),(56,17)],'Y');c.rect(37,21,6,7,'O')
    d=round(2*sin(t*2*pi));line(c,[(13,11+d),(13,21+d)],'Y',2);line(c,[(8,16+d),(18,16+d)],'Y',2);line(c,[(67,13-d),(67,23-d)],'Y',2);line(c,[(62,18-d),(72,18-d)],'Y',2);c.outline();return c


def frame_possible(f,n):
    c=Canvas();t=f/n
    # A gap can be crossed using a bridge; the moving figure demonstrates feasibility.
    c.rect(5,45,24,29,'T');c.rect(51,45,24,29,'T');c.rect(5,40,24,5,'G');c.rect(51,40,24,5,'G');c.rect(29,63,22,11,'B');line(c,[(24,43),(56,43)],'H',7);line(c,[(24,40),(56,40)],'L',3)
    x=17+round(43*min(1,t*1.4));c.rect(x-5,16,11,11,'S');c.rect(x-5,16,11,3,'H');c.rect(x-6,27,13,9,'B');d=round(3*sin(t*6*pi));line(c,[(x-3,36),(x-3+d,43)],'D',3);line(c,[(x+3,36),(x+3-d,43)],'D',3)
    if t>.65:line(c,[(51,12),(57,18),(70,5)],'G',3)
    c.outline();return c


def frame_sure(f,n):
    c=Canvas();t=f/n
    # A person confidently points to a verified answer.
    c.rect(7,15,32,32,'S');c.rect(7,15,32,7,'H');c.rect(12,30,5,5,'K');c.rect(29,30,5,5,'K');line(c,[(16,40),(23,43),(30,40)],'K',2);c.rect(5,47,36,26,'B');line(c,[(38,53),(48,43),(53,30)],'S',6)
    c.rect(49,6,25,26,'N');c.rect(52,9,19,20,'W');d=round(2*sin(t*2*pi));line(c,[(54,19+d),(59,24+d),(69,12+d)],'G',3);c.outline();return c


def frame_real(f,n):
    c=Canvas();t=f/n
    # A tangible apple is contrasted with a flat illustration of an apple.
    c.rect(5,9,32,50,'N');c.rect(8,12,26,44,'W');line(c,[(22,22),(22,18)],'H',2);line(c,[(22,23),(15,20),(11,26),(12,35),(18,42),(22,41),(26,42),(32,35),(33,27),(29,20),(22,23)],'R',2)
    poly(c,[(57,24),(49,19),(43,23),(40,34),(44,46),(51,53),(57,51),(64,53),(71,46),(75,34),(72,23),(65,19)],'R');poly(c,[(66,21),(72,25),(75,34),(71,46),(64,53),(57,51),(63,43),(65,32)],'r');c.rect(56,12,4,13,'H');poly(c,[(60,17),(66,9),(73,11),(70,17)],'G');c.rect(46,27,5,10,'M');d=round(2*sin(t*2*pi));line(c,[(48,64+d),(55,71+d),(70,56+d)],'G',3);c.outline();return c

DAILY_JUDGMENT={
 'right':(frame_right,'A correctly matched shape fits into its opening, representing correct rather than a direction.'),
 'wrong':(frame_wrong,'A circular piece cannot fit a square opening, representing an incorrect choice.'),
 'important':(frame_important,'A particular appointment receives a prominent priority flag on a calendar.'),
 'useful':(frame_useful,'A screwdriver performs a practical task by tightening a loose screw.'),
 'special':(frame_special,'A carefully decorated gift stands apart from ordinary parcels.'),
 'possible':(frame_possible,'A bridge makes it possible for a person to cross an otherwise impassable gap.'),
 'sure':(frame_sure,'A confident person points to a verified answer.'),
 'real':(frame_real,'A tangible three-dimensional apple is contrasted with its flat illustration.'),
}
