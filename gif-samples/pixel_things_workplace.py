"""Individually drawn workplace and everyday communication concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_business(f,n):
    c=Canvas();t=f/n
    # A small business exchanges goods for money at its sales counter.
    c.rect(6,9,68,64,'T');c.rect(9,12,62,11,'D');c.rect(17,15,46,5,'L');c.rect(9,34,62,29,'W')
    for i in range(7):c.rect(5+i*10,24,10,12,'R' if i%2==0 else 'W')
    c.rect(12,40,15,12,'G');c.rect(31,40,12,12,'P');c.rect(49,39,13,13,'B');c.rect(8,55,64,8,'H');c.rect(10,64,60,8,'N')
    d=round(11*sin(t*pi));c.rect(46-d,59,15,8,'G');c.rect(49-d,61,9,4,'L');c.outline();return c


def frame_company(f,n):
    c=Canvas();t=f/n
    # An organized company occupies a multi-storey workplace with employees.
    c.rect(15,6,50,68,'N');c.rect(19,10,42,10,'B');c.rect(32,13,16,4,'W')
    for row in range(3):
        for col in range(3):
            x=20+col*14;y=25+row*13;c.rect(x,y,11,10,'D');c.rect(x+1,y+1,9,8,'C' if (row+col+int(t*4))%3 else 'Y')
    c.rect(31,64,18,10,'D');c.rect(33,65,6,9,'B');c.rect(41,65,6,9,'B');c.rect(7,74,66,3,'D');c.outline();return c


def frame_job(f,n):
    c=Canvas();t=f/n
    # A worker performs their regular job at a desk with equipment and paperwork.
    c.rect(12,12,24,24,'E');c.rect(12,12,24,6,'h');c.rect(17,23,4,4,'K');c.rect(28,23,4,4,'K');poly(c,[(16,36),(32,36),(43,46),(44,66),(5,66),(7,46)],'B')
    c.rect(46,17,28,25,'D');c.rect(49,20,22,19,'C');c.rect(57,42,6,9,'N');c.rect(51,50,18,4,'D');c.rect(6,55,68,8,'T');c.rect(9,63,5,12,'H');c.rect(65,63,5,12,'H')
    d=round(3*sin(t*4*pi));line(c,[(31,44),(40,49),(49+d,53)],'E',5);c.rect(43,51,21,4,'N');c.rect(15,53,14,5,'W');c.outline();return c


def frame_meeting(f,n):
    c=Canvas();t=f/n
    # Four participants sit around one shared conference table.
    for i,(x,y,skin,hair,shirt) in enumerate(((24,10,'S','A','B'),(56,10,'E','h','G'),(9,39,'E','H','P'),(71,39,'S','H','R'))):
        c.rect(x-8,y,16,15,skin);c.rect(x-8,y,16,4,hair);c.rect(x-5,y+7,3,3,'K');c.rect(x+2,y+7,3,3,'K');c.rect(x-10,y+15,20,19,shirt)
    poly(c,[(19,34),(61,34),(69,60),(11,60)],'T');c.rect(12,60,56,5,'H');c.rect(21,65,5,8,'H');c.rect(54,65,5,8,'H')
    c.rect(29,40,12,11,'W');c.rect(45,42,11,9,'L');d=round(3*sin(t*2*pi));line(c,[(25,27),(25+d,40)],'S',4);line(c,[(57,28),(51,39+d)],'E',4);c.outline();return c


def frame_question(f,n):
    c=Canvas();t=f/n
    c.rect(9,40,23,23,'S');c.rect(9,40,23,6,'H');c.rect(13,50,4,4,'K');c.rect(24,50,4,4,'K');c.rect(17,57,7,3,'K');poly(c,[(10,63),(31,63),(38,75),(3,75)],'B')
    poly(c,[(27,7),(71,7),(76,15),(76,41),(69,47),(43,47),(31,55),(34,47),(27,41)],'W');d=round(2*sin(t*2*pi));line(c,[(40,19+d),(45,14+d),(56,14+d),(62,20+d),(62,26+d),(52,33+d),(52,36+d)],'P',4);c.rect(50,40+d,5,4,'P');c.outline();return c


def frame_answer(f,n):
    c=Canvas();t=f/n
    # A response bubble appears after a question bubble.
    poly(c,[(5,8),(36,8),(40,13),(40,31),(33,36),(20,36),(12,44),(13,36),(5,30)],'W');line(c,[(14,15),(18,12),(26,12),(30,17),(30,22),(23,27)],'P',3);c.rect(21,30,4,3,'P')
    c.rect(48,49,22,20,'E');c.rect(48,49,22,5,'h');c.rect(52,58,4,3,'K');c.rect(62,58,4,3,'K');line(c,[(54,64),(59,66),(64,64)],'K',1);c.rect(43,69,32,7,'G')
    if t>.2:
        poly(c,[(39,12),(73,12),(77,18),(77,40),(70,45),(64,45),(60,52),(56,45),(39,45),(35,40),(35,18)],'L');line(c,[(44,28),(52,35),(67,20)],'G',4)
    c.outline();return c


def frame_advice(f,n):
    c=Canvas();t=f/n
    # A person points out the safer route to another person at a fork.
    c.rect(7,12,20,20,'S');c.rect(7,12,20,5,'H');c.rect(11,21,4,3,'K');c.rect(21,21,4,3,'K');c.rect(5,32,24,24,'B')
    c.rect(50,12,20,20,'E');c.rect(50,12,20,5,'h');c.rect(54,21,4,3,'K');c.rect(64,21,4,3,'K');c.rect(48,32,24,24,'P')
    d=round(3*sin(t*2*pi));line(c,[(25,36),(35,41),(46+d,33)],'S',4);c.rect(6,59,68,15,'T');line(c,[(38,73),(38,65),(20,60)],'W',3);line(c,[(38,65),(58,60)],'W',3);line(c,[(13,62),(18,67),(28,57)],'G',3);line(c,[(55,58),(65,68)],'R',3);line(c,[(65,58),(55,68)],'R',3);c.outline();return c


def frame_problem(f,n):
    c=Canvas();t=f/n
    # A blocked path creates a concrete obstacle requiring a solution.
    c.rect(8,7,64,66,'G');c.rect(28,7,24,66,'T');line(c,[(40,9),(40,25)],'W',2);line(c,[(40,57),(40,71)],'W',2)
    poly(c,[(20,45),(25,32),(39,27),(55,32),(62,43),(58,55),(43,59),(26,54)],'D');poly(c,[(25,32),(39,27),(55,32),(42,41)],'N');c.rect(34,62,12,7,'B')
    d=round(3*sin(t*2*pi));poly(c,[(32,19+d),(48,19+d),(48,13+d),(58,25+d),(48,37+d),(48,31+d),(32,31+d)],'O');c.outline();return c

THINGS_WORKPLACE={
 'business':(frame_business,'A small commercial shop exchanges goods and money at a sales counter.'),
 'company':(frame_company,'An organized company is represented by a multi-storey office building.'),
 'job':(frame_job,'A worker carries out their regular duties at a workstation.'),
 'meeting':(frame_meeting,'Four participants gather around a shared conference table.'),
 'question':(frame_question,'A speaker produces a speech bubble containing a question mark.'),
 'answer':(frame_answer,'A second speaker responds to a question with a confirmation bubble.'),
 'advice':(frame_advice,'One person points out the safer of two possible routes to another person.'),
 'problem':(frame_problem,'A large obstacle blocks a route and prevents progress.'),
}
