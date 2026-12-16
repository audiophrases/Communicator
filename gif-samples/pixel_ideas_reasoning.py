"""Individually authored reasoning and evidence concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cause(f,n):
    c=Canvas();t=f/n
    # The initiating object is emphasised in a chain reaction.
    c.rect(6,64,68,7,'T');u=min(1,t*1.35);a=min(pi/2,u*pi)
    for i,x in enumerate((16,35,54)):
        q=max(0,min(pi/2,(u-i*.27)*pi*2));dx=round(20*sin(q));dy=round(20*cos(q));poly(c,[(x,63),(x+6,63),(x+6+dx,63-dy),(x+dx,63-dy)],'O' if i==0 else 'B')
    d=round(3*sin(t*2*pi));poly(c,[(10,19+d),(22,19+d),(22,30+d),(28,30+d),(16,42+d),(4,30+d),(10,30+d)],'Y');c.outline();return c


def frame_effect(f,n):
    c=Canvas();t=f/n
    # A stone causes expanding ripples on water; the resulting ripples are emphasised.
    c.rect(6,35,68,38,'B');c.rect(6,35,68,4,'C');u=min(1,t*1.35);y=10+round(28*min(1,u*2));poly(c,[(33,y),(41,y-3),(48,y+3),(45,y+10),(35,y+9)],'D')
    for i in range(3):
        q=u-i*.16
        if q>.35:
            r=min(30,round(10+25*(q-.35)));pts=[(40+round(r*cos(a*pi/24)),51+round(r*.3*sin(a*pi/24))) for a in range(49)];line(c,pts,'W' if i==0 else 'C',2)
    c.outline();return c


def frame_consequence(f,n):
    c=Canvas();t=f/n
    # An overturned cup leaves a spill on a table.
    c.rect(6,47,68,8,'T');c.rect(12,55,6,18,'H');c.rect(62,55,6,18,'H');u=min(1,t*1.35);a=u*pi/2;pts=[]
    for x,y in ((-10,-24),(10,-24),(8,0),(-8,0)):
        pts.append((25+round(x*cos(a)-y*sin(a)),46+round(x*sin(a)+y*cos(a))))
    poly(c,pts,'W');
    if u>.35:
        r=round(23*(u-.35)/.65);poly(c,[(48+round(r*cos(a*pi/24)),45+round(4*sin(a*pi/24))) for a in range(48)],'B')
    c.outline();return c


def frame_evidence(f,n):
    c=Canvas();t=f/n
    # A photograph and a matching footprint provide physical evidence.
    c.rect(7,8,35,33,'W');c.rect(11,12,27,23,'L');poly(c,[(21,16),(28,16),(31,23),(26,28),(20,26)],'D');c.rect(22,29,6,4,'D');c.rect(10,49,60,22,'T');poly(c,[(46,50),(53,49),(58,55),(55,62),(48,62),(43,57)],'D');c.rect(49,64,7,5,'D');d=round(3*sin(t*2*pi));pts=[(52+round(13*cos(a*pi/24)),56+d+round(13*sin(a*pi/24))) for a in range(49)];line(c,pts,'N',3);line(c,[(61,65+d),(70,74+d)],'H',4);line(c,[(38,29),(47,35),(51,42)],'G',2);c.outline();return c


def frame_clue(f,n):
    c=Canvas();t=f/n
    # A trail of footprints provides a clue that can be followed.
    c.rect(6,7,68,66,'L');k=min(3,int(t*4))
    for i,(x,y) in enumerate(((15,57),(29,44),(44,31),(59,18))):
        col='O' if i==k else 'T';poly(c,[(x-5,y-7),(x+2,y-9),(x+6,y-3),(x+4,y+3),(x-3,y+3)],col);c.rect(x-3,y+5,6,5,col)
    x,y=((15,57),(29,44),(44,31),(59,18))[k];pts=[(x+round(11*cos(a*pi/24)),y+round(13*sin(a*pi/24))) for a in range(49)];line(c,pts,'D',2);c.outline();return c


def frame_fact(f,n):
    c=Canvas();t=f/n
    # A countable observation is verified against a written numerical claim.
    c.rect(6,8,68,30,'L');
    for x in (18,40,62):
        poly(c,[(x-8,20),(x-4,15),(x+5,15),(x+8,22),(x+5,31),(x-5,31)],'R');line(c,[(x,16),(x+2,11),(x+6,11)],'G',2)
    c.rect(9,43,62,29,'W');line(c,[(20,49),(32,49),(32,56),(24,56),(32,56),(32,64),(20,64)],'D',3);d=round(2*sin(t*2*pi));line(c,[(46,55),(52,61),(65,48+d)],'G',4);c.outline();return c


def frame_truth(f,n):
    c=Canvas();t=f/n
    # A person's statement matches the actual object behind an opened screen.
    c.rect(6,7,68,66,'L');c.rect(9,12,23,21,'W');c.rect(15,17,11,11,'R');poly(c,[(15,33),(25,33),(20,39)],'W');c.rect(12,40,17,17,'E');c.rect(12,40,17,5,'h');c.rect(9,57,23,16,'B');c.rect(48,22,18,18,'R');u=min(1,t*1.35);w=round(26*(1-u));c.rect(44,17,w,29,'N');
    if u>.9:line(c,[(46,56),(53,63),(69,49)],'G',4)
    c.outline();return c


def frame_conclusion(f,n):
    c=Canvas();t=f/n
    # Separate observations lead to a final summarising statement.
    for i,x in enumerate((7,31,55)):
        c.rect(x,8,18,20,'W');c.rect(x+3,12,12,4,('B','G','P')[i]);c.rect(x+3,20,10,2,'N');line(c,[(x+9,28),(x+9,36),(40,36)],'N',2)
    c.rect(17,48,46,24,'W');u=min(1,t*1.35);y=36+round(10*u);line(c,[(40,36),(40,y)],'O',3);poly(c,[(35,y),(45,y),(40,y+6)],'O');c.rect(23,54,34,4,'D');c.rect(23,62,27,3,'N');c.outline();return c

IDEAS_REASONING={
 'cause':(frame_cause,'The initiating domino is highlighted in a chain reaction.'),
 'effect':(frame_effect,'Expanding ripples illustrate the effect of a stone entering water.'),
 'consequence':(frame_consequence,'An overturned cup leaves a spill as its consequence.'),
 'evidence':(frame_evidence,'A photograph and a corresponding footprint illustrate physical evidence.'),
 'clue':(frame_clue,'A trail of footprints provides clues to follow.'),
 'fact':(frame_fact,'Three visible objects match a verified numerical claim.'),
 'truth':(frame_truth,'A statement matches the actual object revealed behind a screen.'),
 'conclusion':(frame_conclusion,'Several observations lead to a final summarising statement.'),
}
