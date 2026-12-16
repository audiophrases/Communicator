"""Remaining description vocabulary, individually authored. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_based(f,n):
    c=Canvas();t=f/n
    # A model house rests on a solid foundation; the support is explicitly highlighted.
    c.rect(8,60,64,13,'N');c.rect(12,65,56,4,'n')
    d=round(8*(1-min(1,t*2)))
    c.rect(19,31-d,42,29,'T');poly(c,[(14,31-d),(40,12-d),(66,31-d)],'R')
    c.rect(27,38-d,10,10,'C');c.rect(43,43-d,11,17,'D')
    if t>.5:
        line(c,[(6,56),(6,75),(74,75),(74,56)],'O',2)
        line(c,[(15,59),(65,59)],'Y',3)
    c.outline();return c


def frame_crazy(f,n):
    c=Canvas();t=f/n
    # An absurd idea: a bicycle with square wheels cannot roll smoothly.
    d=round(3*sin(t*4*pi));x=23;y=51+d
    c.rect(x-13,y-13,26,26,'D');c.rect(x-9,y-9,18,18,'N')
    c.rect(47,y-13,26,26,'D');c.rect(51,y-9,18,18,'N')
    line(c,[(23,y),(35,30+d),(49,y),(23,y),(43,38+d),(60,y)],'R',3)
    line(c,[(49,y),(55,23+d),(66,23+d)],'D',3);c.rect(27,25+d,16,5,'H')
    line(c,[(9,70),(75,70)],'T',3)
    c.rect(36,5,8,3,'O');c.rect(41,8,3,7,'O');c.rect(37,15,7,3,'O');c.rect(37,21,3,3,'O')
    c.outline();return c


def frame_further(f,n):
    c=Canvas();t=f/n
    # A hiker continues beyond the first distance marker toward a more distant one.
    line(c,[(5,69),(21,54),(35,59),(49,38),(62,42),(75,20)],'T',9)
    for x,y,col in ((25,45,'B'),(69,12,'G')):
        c.rect(x,y,3,17,'D');poly(c,[(x+3,y),(x+14,y),(x+10,y+6),(x+3,y+8)],col)
    x=19+round(31*t);y=54-round(18*t)
    c.rect(x-4,y-15,9,9,'S');c.rect(x-5,y-16,11,4,'H');c.rect(x-4,y-6,10,10,'P');c.rect(x-8,y-5,4,8,'O')
    d=round(3*sin(t*4*pi));line(c,[(x-1,y+4),(x-4+d,y+12)],'D',3);line(c,[(x+4,y+4),(x+7-d,y+11)],'D',3)
    line(c,[(38,14),(57,14)],'O',3);poly(c,[(55,9),(64,14),(55,19)],'O')
    c.outline();return c


def frame_general(f,n):
    c=Canvas();t=f/n
    # The enclosing group applies to all of its different members, not one particular member.
    c.rect(7,14,66,54,'N');c.rect(12,19,56,44,'W')
    poly(c,[(17,34),(23,27),(29,34),(29,43),(17,43)],'B')
    poly(c,[(34,43),(40,27),(46,43)],'G');c.rect(51,29,12,14,'R')
    for x in (20,37,54):c.rect(x,51,7,6,'T')
    d=round(2*sin(t*2*pi));line(c,[(5,10+d),(5,5+d),(75,5+d),(75,10+d)],'O',3)
    line(c,[(5,71-d),(5,75-d),(75,75-d),(75,71-d)],'O',3)
    c.outline();return c


def frame_kind(f,n):
    c=Canvas();t=f/n
    # Different kinds of transport: vehicles grouped by distinct forms of travel.
    c.rect(5,6,70,21,'L');c.rect(5,30,70,21,'C');c.rect(5,54,70,21,'N')
    x=13+round(8*sin(t*2*pi));poly(c,[(x,17),(x+8,11),(x+24,11),(x+31,17),(x+38,17),(x+38,23),(x,23)],'R')
    c.rect(x+10,13,12,4,'C');c.rect(x+6,21,6,6,'K');c.rect(x+27,21,6,6,'K')
    x=20;poly(c,[(x,43),(x+37,43),(x+30,49),(x+7,49)],'T');c.rect(x+17,32,2,11,'D');poly(c,[(x+19,33),(x+19,42),(x+30,42)],'W')
    x=14+round(8*sin(t*2*pi+2));poly(c,[(x,64),(x+17,64),(x+26,56),(x+30,56),(x+26,64),(x+42,64),(x+48,68),(x+26,69),(x+17,74),(x+13,74),(x+17,69),(x,69)],'B')
    c.outline();return c


def frame_normal(f,n):
    c=Canvas();t=f/n
    # An instrument indicates a reading in the normal central range.
    poly(c,[(9,54),(9,29),(19,15),(40,8),(61,15),(71,29),(71,54)],'N');c.rect(9,54,62,14,'D')
    for i in range(9):
        a=pi+i*pi/8;x=40+round(23*cos(a));y=46+round(23*sin(a))
        c.rect(x-3,y-3,7,7,'G' if 3<=i<=5 else 'R')
    a=1.5*pi+.12*sin(t*2*pi);line(c,[(40,46),(40+round(19*cos(a)),46+round(19*sin(a)))],'K',3)
    c.rect(36,42,8,8,'B');line(c,[(30,59),(36,64),(49,53)],'G',3)
    c.outline();return c


def frame_ordinary(f,n):
    c=Canvas();t=f/n
    # An ordinary plain pencil contrasts with an elaborately decorated one.
    for x,col in ((20,'Y'),(49,'P')):
        c.rect(x,17,11,43,col);c.rect(x,12,11,5,'M');c.rect(x,17,11,4,'N');poly(c,[(x,60),(x+11,60),(x+5,73)],'T');poly(c,[(x+3,68),(x+8,68),(x+5,73)],'K')
    for y in range(24,56,8):c.rect(51,y,7,4,'Y');c.rect(54,y+1,3,2,'W')
    d=round(2*sin(t*2*pi));line(c,[(15-d,8),(15-d,76),(36+d,76),(36+d,8)],'O',2)
    c.outline();return c


def frame_unlikely(f,n):
    c=Canvas();t=f/n
    # Only one red ball among many blue balls: drawing red is unlikely.
    c.rect(8,15,64,49,'C');c.rect(12,19,56,41,'W')
    for i in range(12):
        x=19+(i%4)*14;y=25+(i//4)*14;col='R' if i==10 else 'B'
        poly(c,[(x-5,y-3),(x-3,y-5),(x+3,y-5),(x+5,y-3),(x+5,y+3),(x+3,y+5),(x-3,y+5),(x-5,y+3)],col)
    d=round(2*sin(t*2*pi));poly(c,[(42,75-d),(42,69-d),(38,69-d),(47,60-d),(56,69-d),(52,69-d),(52,75-d)],'O')
    c.outline();return c


def frame_usual(f,n):
    c=Canvas();t=f/n
    # The same morning routine recurs across three consecutive calendar days.
    for i in range(3):
        x=5+i*24;c.rect(x,12,22,47,'W');c.rect(x,12,22,7,'B')
        c.rect(x+7,24,8,8,'Y');c.rect(x+5,38,10,12,'T');line(c,[(x+15,40),(x+19,40),(x+19,46),(x+15,46)],'T',2)
        if i<=int(t*3):line(c,[(x+5,64),(x+10,69),(x+17,61)],'G',3)
    c.outline();return c


def frame_worst(f,n):
    c=Canvas();t=f/n
    # Three results are compared and the lowest-scoring result is singled out.
    c.rect(5,9,70,65,'W');line(c,[(11,60),(69,60)],'D',2)
    c.rect(15,18,13,42,'G');c.rect(34,33,13,27,'Y');c.rect(53,50,13,10,'R')
    d=round(2*sin(t*2*pi));poly(c,[(54,35+d),(65,35+d),(65,40+d),(71,40+d),(59,49+d),(48,40+d),(54,40+d)],'O')
    line(c,[(54,63),(66,72)],'R',3);line(c,[(66,63),(54,72)],'R',3)
    c.outline();return c

FINAL_DESCRIPTIONS={
 'based':(frame_based,'A model building settles onto its supporting foundation.'),
 'crazy':(frame_crazy,'A deliberately absurd bicycle has square wheels; avoids caricaturing mental illness.'),
 'further':(frame_further,'A hiker progresses beyond a nearby marker toward a more distant destination.'),
 'general':(frame_general,'An enclosing bracket applies to a whole collection of different objects.'),
 'kind':(frame_kind,'Three distinct kinds of transport, matching the Catalan sense tipus.'),
 'normal':(frame_normal,'An instrument needle remains in the normal central operating range.'),
 'ordinary':(frame_ordinary,'A plain everyday pencil contrasts with an elaborately decorated pencil.'),
 'unlikely':(frame_unlikely,'A single red ball among many blue balls makes selecting red unlikely.'),
 'usual':(frame_usual,'The same breakfast routine repeats across consecutive days.'),
 'worst':(frame_worst,'Three performance results are compared, and the lowest is identified.'),
}
