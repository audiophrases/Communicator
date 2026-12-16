"""Individually authored textual structures and writing materials. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_letter(f,n):
    c=Canvas();t=f/n
    # A handwritten personal letter emerges from its addressed envelope.
    d=round(19*min(1,t*1.7));y=27-d
    c.rect(19,y,42,45,'W');c.rect(25,y+7,17,3,'B');c.rect(46,y+6,10,2,'N')
    for i,w in enumerate((29,27,30,18)):c.rect(25,y+16+i*5,w,2,'D')
    line(c,[(42,y+37),(47,y+34),(49,y+39),(55,y+34)],'B',1)
    poly(c,[(7,39),(40,22),(73,39),(73,73),(7,73)],'T')
    # The upper flap stays behind the emerging sheet.
    c.rect(19,y,42,45,'W');c.rect(25,y+7,17,3,'B');c.rect(46,y+6,10,2,'N')
    for i,w in enumerate((29,27,30,18)):c.rect(25,y+16+i*5,w,2,'D')
    poly(c,[(7,39),(40,58),(73,39),(73,73),(7,73)],'L');line(c,[(7,73),(31,54)],'T',2);line(c,[(73,73),(49,54)],'T',2)
    c.rect(60,60,8,9,'R');c.outline();return c


def frame_text(f,n):
    c=Canvas();t=f/n
    # Several continuous lines of written language occupy a single document.
    c.rect(8,5,64,70,'N');c.rect(11,8,58,64,'W')
    for i,w in enumerate((42,47,38,46,43,29,44,32)):
        y=15+i*7;x=16
        for j in range(0,w,9):c.rect(x+j,y,min(6,w-j),3,'D')
    y=15+7*min(7,int(t*8));line(c,[(14,y),(14,y+3)],'O',2);c.rect(65,y,3,4,'O')
    c.outline();return c


def frame_phrase(f,n):
    c=Canvas();t=f/n
    # A small meaningful group of words is selected within a longer sentence.
    c.rect(5,13,70,53,'W');c.rect(5,13,70,5,'B')
    for x,w in ((10,10),(24,17),(45,12),(61,7)):
        c.rect(x,30,w,7,'D')
        for xx in range(x+3,x+w-1,4):c.rect(xx,32,1,3,'W')
    d=round(2*sin(t*2*pi));line(c,[(22-d,25),(59+d,25),(59+d,43),(22-d,43),(22-d,25)],'O',2)
    line(c,[(24,49),(24,54),(57,54),(57,49)],'G',2);c.outline();return c


def frame_clause(f,n):
    c=Canvas();t=f/n
    # A sentence contains two grammatical clauses, each with a subject and predicate.
    c.rect(5,7,70,65,'W');c.rect(5,7,70,5,'N')
    for y,col in ((22,'B'),(48,'G')):
        c.rect(13,y,17,11,col);c.rect(34,y,30,11,'D');c.rect(17,y+4,9,3,'W');c.rect(39,y+4,19,3,'W')
    c.rect(36,38,8,3,'O');d=round(2*sin(t*2*pi));y=17 if t<.5 else 43
    line(c,[(9-d,y),(69+d,y),(69+d,y+21),(9-d,y+21),(9-d,y)],'O',2)
    c.outline();return c


def frame_line(f,n):
    c=Canvas();t=f/n
    # A ruler guides the drawing of one long straight line on paper.
    c.rect(5,9,70,60,'W');c.rect(8,12,64,3,'N');c.rect(8,63,64,3,'N')
    c.rect(10,38,60,12,'T');c.rect(10,38,60,3,'Y')
    for x in range(13,69,5):c.rect(x,39,1,6 if x%10==3 else 3,'H')
    x=13+round(48*min(1,t*1.7));line(c,[(12,35),(x,35)],'B',3)
    poly(c,[(x,35),(x+8,15),(x+14,18),(x+6,38)],'Y');poly(c,[(x,35),(x+6,38),(x-2,41)],'T');c.rect(x-2,39,3,3,'K')
    c.outline();return c


def frame_list(f,n):
    c=Canvas();t=f/n
    # A vertical list contains distinct bullet points, progressively added.
    c.rect(10,5,60,70,'B');c.rect(13,8,54,64,'W');c.rect(20,14,39,5,'D')
    for i,w in enumerate((31,24,34,27,29)):
        if i<=int(t*5):y=26+i*8;c.rect(19,y,4,4,'B');c.rect(28,y+1,w,3,'D')
    c.outline();return c


def frame_section(f,n):
    c=Canvas();t=f/n
    # One named section includes its heading and associated content.
    c.rect(7,5,66,70,'N');c.rect(10,8,60,64,'W')
    for y,col in ((13,'B'),(33,'G'),(53,'P')):
        c.rect(15,y,50,5,col);c.rect(17,y+8,44,2,'D');c.rect(17,y+12,32,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(12-d,30),(68+d,30),(68+d,50),(12-d,50),(12-d,30)],'O',2)
    c.outline();return c


def frame_underline(f,n):
    c=Canvas();t=f/n
    # A pen draws an underline immediately below a selected word.
    c.rect(6,7,68,66,'W');c.rect(6,7,68,5,'N')
    for y in (22,48,59):
        for x,w in ((12,13),(29,19),(53,15)):c.rect(x,y,w,4,'D')
    c.rect(22,32,36,7,'B')
    for x in range(26,56,6):c.rect(x,34,2,3,'W')
    x=22+round(35*min(1,t*1.7));line(c,[(22,43),(x,43)],'R',3)
    poly(c,[(x,43),(x+10,23),(x+16,27),(x+6,46)],'R');poly(c,[(x,43),(x+6,46),(x-2,49)],'N');c.rect(x-2,47,3,3,'D')
    c.outline();return c

SCHOOL_TEXT={
 'letter':(frame_letter,'A handwritten personal letter emerges from an envelope; correspondence sense.'),
 'text':(frame_text,'A document contains multiple continuous lines of written language.'),
 'phrase':(frame_phrase,'A meaningful group of words is selected within a longer sentence.'),
 'clause':(frame_clause,'Two grammatical clauses each contain a subject and predicate.'),
 'line':(frame_line,'A ruler guides the drawing of a straight line on paper.'),
 'list':(frame_list,'Distinct bullet points progressively appear in a vertical list.'),
 'section':(frame_section,'One complete section is highlighted, including its heading and body.'),
 'underline':(frame_underline,'A pen draws a visible line immediately beneath a selected word.'),
}
