"""Individually authored public-facing professions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_lawyer(f,n):
    c=Canvas();t=f/n
    # A lawyer presents documents in a courtroom beside a symbol of justice.
    c.rect(6,7,68,66,'L');c.rect(9,8,7,35,'T');c.rect(64,8,7,35,'T');c.rect(25,11,16,17,'E');c.rect(25,11,16,5,'h');c.rect(20,28,26,28,'D');poly(c,[(27,28),(39,28),(33,45)],'W');c.rect(31,30,4,12,'B');c.rect(7,56,66,17,'H');c.rect(10,52,60,6,'T');d=round(4*sin(t*2*pi));c.rect(44,34-d,19,23,'W');c.rect(47,38-d,13,2,'N');c.rect(47,44-d,10,2,'N');line(c,[(43,33),(47,45),(49,47-d)],'E',4);c.rect(55,12,2,18,'O');c.rect(46,15,20,2,'O');line(c,[(48,17),(44,24),(52,24),(48,17)],'D',1);line(c,[(64,17),(60,24),(68,24),(64,17)],'D',1);c.outline();return c


def frame_detective(f,n):
    c=Canvas();t=f/n
    # A detective studies a footprint through a moving magnifying glass.
    c.rect(7,8,15,16,'S');c.rect(5,7,21,6,'H');c.rect(9,3,13,6,'H');poly(c,[(7,24),(22,24),(29,54),(5,54)],'T');c.rect(8,54,7,18,'D');c.rect(19,54,7,18,'D');c.rect(36,8,38,64,'L');
    for i,(x,y) in enumerate(((47,22),(62,42),(47,59))):
        c.rect(x-4,y-8,8,12,'N');c.rect(x-3,y+6,6,5,'N')
    x=45+round(14*t);y=20+round(23*t);line(c,[(23,29),(30,40),(x-10,y+12)],'S',4);line(c,[(x-8,y+9),(x-21,y+24)],'H',5);line(c,[(x+round(12*cos(a*pi/24)),y+round(12*sin(a*pi/24))) for a in range(49)],'B',3);c.outline();return c


def frame_officer(f,n):
    c=Canvas();t=f/n
    # A uniformed officer directs vehicles at a road crossing.
    c.rect(5,44,70,30,'N');c.rect(5,67,70,3,'W');c.rect(30,13,16,15,'E');c.rect(27,10,22,6,'B');c.rect(32,5,12,6,'B');c.rect(36,11,4,4,'Y');c.rect(27,28,23,22,'B');c.rect(31,32,5,5,'Y');c.rect(31,50,7,20,'D');c.rect(41,50,7,20,'D');d=round(4*sin(t*2*pi));line(c,[(28,31),(18,25),(18,12+d)],'E',5);line(c,[(49,31),(59,34),(68,30-d)],'E',5);x=7+round(9*t);c.rect(x,51,17,8,'R');c.rect(x+4,47,10,6,'C');c.rect(x+2,58,4,5,'D');c.rect(x+12,58,4,5,'D');c.outline();return c


def frame_journalist(f,n):
    c=Canvas();t=f/n
    # A journalist takes notes during an interview with a source.
    c.rect(5,5,70,69,'L');c.rect(11,12,15,16,'S');c.rect(11,12,15,5,'A');c.rect(8,28,21,25,'P');c.rect(55,12,15,16,'E');c.rect(55,12,15,5,'h');c.rect(52,28,21,25,'G');d=round(3*sin(t*4*pi));c.rect(59,23,7,2+d//2,'H');c.rect(6,53,68,20,'T');c.rect(20,50,30,20,'W');c.rect(24,54,22,2,'N');c.rect(24,59,round(22*t),2,'D');x=26+round(17*t);line(c,[(27,31),(34,42),(x,58)],'S',4);line(c,[(x,61),(x+6,48)],'B',2);line(c,[(53,34),(46,28),(43,18+d)],'E',4);c.outline();return c


def frame_reporter(f,n):
    c=Canvas();t=f/n
    # A field reporter speaks into a microphone in front of a news camera.
    c.rect(5,5,70,69,'C');c.rect(5,58,70,16,'N');c.rect(14,12,18,19,'E');c.rect(14,12,18,6,'h');c.rect(10,31,26,28,'B');c.rect(20,31,7,14,'W');c.rect(14,59,9,13,'D');c.rect(26,59,9,13,'D');h=2+round(3*(.5+.5*sin(t*6*pi)));c.rect(20,24,7,h,'H');line(c,[(35,36),(42,30),(32,26)],'E',4);line(c,[(33,25),(39,37)],'D',4);c.rect(28,20,8,8,'N');c.rect(30,29,8,6,'R');c.rect(53,26,19,17,'D');c.rect(47,29,8,10,'N');c.rect(58,22,8,5,'D');line(c,[(61,43),(52,72)],'H',3);line(c,[(61,43),(70,72)],'H',3);c.rect(65,28,4,4,'R' if int(t*4)%2 else 'W');c.outline();return c


def frame_agent(f,n):
    c=Canvas();t=f/n
    # An estate agent presents a house brochure and hands over a key.
    c.rect(8,9,17,17,'E');c.rect(8,9,17,5,'h');c.rect(6,26,22,29,'D');c.rect(14,26,6,18,'W');c.rect(16,28,3,13,'R');c.rect(9,55,7,17,'N');c.rect(20,55,7,17,'N');c.rect(40,8,32,45,'W');poly(c,[(44,25),(56,15),(68,25)],'R');c.rect(47,25,18,18,'T');c.rect(54,34,6,9,'H');c.rect(43,47,26,2,'N');d=round(9*t);line(c,[(27,31),(36,41),(43+d,54)],'E',4);c.rect(43+d,51,14,4,'Y');c.rect(54+d,54,3,5,'Y');c.rect(39+d,48,7,10,'O');c.rect(41+d,50,3,5,'L');c.outline();return c


def frame_client(f,n):
    c=Canvas();t=f/n
    # A client receives professional advice across a desk.
    for x,col,skin,hair in ((17,'P','S','A'),(62,'D','E','h')):
        c.rect(x-7,12,15,17,skin);c.rect(x-7,12,15,5,hair);c.rect(x-10,29,21,26,col);c.rect(x-7,55,7,17,'N');c.rect(x+3,55,7,17,'N')
    c.rect(23,47,34,25,'T');c.rect(21,45,38,5,'H');c.rect(31,36,19,13,'W');c.rect(34,39,13,2,'N');d=round(4*sin(t*2*pi));line(c,[(52,33),(44,29),(39,37+d)],'E',4);line(c,[(28,34),(35,40),(39,39)],'S',4);c.outline();return c

WORK_PUBLIC_PROFESSIONS={
 'lawyer':(frame_lawyer,'A lawyer presents documents in a courtroom beside scales of justice.'),
 'detective':(frame_detective,'A detective examines a trail of footprints with a magnifying glass.'),
 'officer':(frame_officer,'A uniformed police officer directs traffic at a crossing.'),
 'journalist':(frame_journalist,'A journalist interviews a source and records notes.'),
 'reporter':(frame_reporter,'A field reporter delivers news into a microphone in front of a camera.'),
 'agent':(frame_agent,'An estate agent presents a house brochure and key.'),
 'client':(frame_client,'A client consults a professional across a desk.'),
}
