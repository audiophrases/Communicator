"""Individually authored school reasoning and problem-solving scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_analyse(f,n):
    c=Canvas();t=f/n
    # A magnifier examines the individual components of a complex diagram.
    c.rect(6,5,68,70,'W');c.rect(6,5,68,5,'B')
    for x,y,col in ((22,28,'G'),(58,28,'P'),(22,57,'B'),(58,57,'O')):
        c.rect(x-8,y-7,16,14,col);c.rect(x-5,y-3,10,2,'W');c.rect(x-5,y+2,7,2,'W')
    line(c,[(30,28),(50,28)],'N',2);line(c,[(22,35),(22,50)],'N',2);line(c,[(58,35),(58,50)],'N',2);line(c,[(30,57),(50,57)],'N',2)
    x=40+round(18*cos(t*2*pi));y=42+round(15*sin(t*2*pi));r=13
    line(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(25)],'D',3);line(c,[(x+9,y+9),(x+18,y+18)],'T',5)
    c.outline();return c


def frame_analysis(f,n):
    c=Canvas();t=f/n
    # A report breaks collected information into a chart and separate findings.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W');c.rect(16,13,48,5,'D')
    line(c,[(17,23),(17,48),(61,48)],'D',2)
    for i,(h,col) in enumerate(((12,'B'),(23,'G'),(17,'P'),(28,'O'))):
        if i<=int(t*4):c.rect(22+i*10,47-h,7,h,col)
    for i in range(3):c.rect(17,54+i*5,4,3,('B','G','P')[i]);c.rect(25,54+i*5,34-i*5,2,'N')
    c.outline();return c


def frame_compare(f,n):
    c=Canvas();t=f/n
    # Two objects are examined side by side for similarities and differences.
    c.rect(5,10,30,54,'N');c.rect(8,13,24,48,'W');c.rect(45,10,30,54,'N');c.rect(48,13,24,48,'W')
    poly(c,[(13,27),(20,21),(27,27),(25,45),(15,45)],'R');poly(c,[(53,24),(60,18),(67,24),(65,45),(55,45)],'G')
    c.rect(11,49,18,3,'N');c.rect(51,49,18,3,'N')
    y=20+round(30*min(1,t*1.7));line(c,[(33,y),(47,y)],'O',2);poly(c,[(36,y-4),(29,y),(36,y+4)],'O');poly(c,[(44,y-4),(51,y),(44,y+4)],'O')
    c.rect(10,69,20,3,'R');c.rect(50,69,20,3,'G');c.outline();return c


def frame_difference(f,n):
    c=Canvas();t=f/n
    # Two nearly identical patterns differ in one specific element.
    for x in (5,43):
        c.rect(x,10,32,55,'N');c.rect(x+3,13,26,49,'W');c.rect(x+10,20,12,10,'B');poly(c,[(x+9,43),(x+16,31),(x+23,43)],'G')
    c.rect(15,49,12,9,'R');poly(c,[(59,46),(66,53),(59,60),(52,53)],'P')
    d=round(2*sin(t*2*pi));line(c,[(10-d,45),(32+d,45),(32+d,63),(10-d,63),(10-d,45)],'O',2);line(c,[(49-d,45),(69+d,45),(69+d,63),(49-d,63),(49-d,45)],'O',2)
    c.outline();return c


def frame_check(f,n):
    c=Canvas();t=f/n
    # A magnifier checks an answer against its matching reference before confirming it.
    c.rect(5,7,32,49,'W');c.rect(43,7,32,49,'W');c.rect(5,7,32,5,'B');c.rect(43,7,32,5,'G')
    for x in (11,49):
        c.rect(x,20,18,3,'D');c.rect(x,29,14,3,'N');c.rect(x,38,19,3,'D')
    x=21+round(37*min(1,t*1.7));y=34;r=12
    line(c,[(x+round(r*cos(i*pi/12)),y+round(r*sin(i*pi/12))) for i in range(25)],'D',3);line(c,[(x-8,y+9),(x-15,y+17)],'T',5)
    if t>.55:line(c,[(28,64),(35,71),(50,57)],'G',4)
    c.outline();return c


def frame_guess(f,n):
    c=Canvas();t=f/n
    # A person chooses a possible answer to an unknown question without certainty.
    c.rect(9,12,24,24,'E');c.rect(9,12,24,7,'h');c.rect(14,24,4,4,'K');c.rect(26,24,4,4,'K');line(c,[(17,31),(23,33),(28,31)],'K',1);c.rect(7,36,29,36,'B')
    poly(c,[(44,5),(75,5),(75,36),(60,36),(49,45),(49,36),(44,36)],'W');line(c,[(53,15),(53,11),(64,11),(68,15),(68,20),(60,26),(60,29)],'D',3);c.rect(58,32,5,4,'D')
    for i,x in enumerate((42,54,66)):c.rect(x,53,10,13,('G','P','R')[i])
    x=42+12*min(2,int(t*3));line(c,[(30,43),(40,49),(x+5,57)],'E',5);line(c,[(x-2,49),(x+12,49),(x+12,69),(x-2,69),(x-2,49)],'O',2)
    c.outline();return c


def frame_discover(f,n):
    c=Canvas();t=f/n
    # An explorer brushes away soil to reveal a previously hidden fossil.
    c.rect(5,17,70,57,'T');c.rect(5,17,70,9,'H')
    for x,y in ((11,32),(61,39),(22,64),(67,61),(9,52)):c.rect(x,y,5,3,'H')
    d=round(20*min(1,t*1.7));c.rect(25,32,32,30,'L');c.rect(34,40,17,5,'N');c.rect(39,44,5,13,'N');c.rect(30,46,9,3,'N');c.rect(44,49,9,3,'N')
    if d<20:c.rect(25+d,32,32-d,30,'T')
    x=23+d;line(c,[(x,34),(x+12,8)],'H',5);poly(c,[(x-5,28),(x+7,33),(x+4,44),(x-9,38)],'Y')
    c.outline();return c


def frame_discovery(f,n):
    c=Canvas();t=f/n
    # A newly uncovered fossil rests on an excavation tray, with a reveal highlight.
    poly(c,[(8,20),(65,20),(74,33),(68,72),(12,72),(5,33)],'T');c.rect(13,28,54,35,'L')
    points=[(40+round((2+i*.55)*cos(i*.3)),46+round((2+i*.55)*sin(i*.3))) for i in range(43)]
    line(c,points,'N',5);line(c,points,'D',1)
    d=round(3*sin(t*2*pi));line(c,[(17,6),(17,18+d)],'Y',2);line(c,[(11,12),(23,12)],'Y',2);line(c,[(65,5),(65,17-d)],'O',2);line(c,[(59,11),(71,11)],'O',2)
    c.outline();return c

SCHOOL_REASONING={
 'analyse':(frame_analyse,'A moving magnifier examines the separate components of a complex diagram.'),
 'analysis':(frame_analysis,'An analysis report organizes collected information into a chart and findings.'),
 'compare':(frame_compare,'Two objects are examined side by side for similarities and differences.'),
 'difference':(frame_difference,'Two patterns differ in one explicitly highlighted element.'),
 'check':(frame_check,'A response is checked against a reference before confirmation.'),
 'guess':(frame_guess,'A person selects a possible answer to an unknown question.'),
 'discover':(frame_discover,'An explorer removes soil to uncover a previously hidden fossil.'),
 'discovery':(frame_discovery,'A newly uncovered spiral fossil rests on an excavation tray.'),
}
