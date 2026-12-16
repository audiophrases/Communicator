"""Individually authored educational diagrams and visual information. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_chart(f,n):
    c=Canvas();t=f/n
    # A bar chart displays contrasting measured quantities on common axes.
    c.rect(6,5,68,70,'W');c.rect(6,5,68,5,'B')
    for y in (22,34,46,58):line(c,[(18,y),(69,y)],'N',1)
    line(c,[(17,15),(17,64),(70,64)],'D',3)
    for i,(h,col) in enumerate(((24,'B'),(42,'G'),(32,'P'),(48,'O'))):
        hh=max(1,round(h*min(1,t*1.7)));x=23+i*12;c.rect(x,62-hh,8,hh,col)
        c.rect(x+1,68,6,2,'D')
    c.outline();return c


def frame_diagram(f,n):
    c=Canvas();t=f/n
    # A labelled-style diagram shows the parts of a flowering plant and their connections.
    c.rect(7,5,66,70,'W');c.rect(7,5,66,5,'N')
    c.rect(22,57,38,5,'T');line(c,[(40,58),(40,25)],'G',4)
    poly(c,[(40,43),(24,31),(23,39),(31,47)],'G');poly(c,[(40,36),(56,25),(59,34),(48,42)],'g')
    for x,y in ((35,15),(45,15),(30,24),(50,24),(40,30)):c.rect(x-4,y-4,9,9,'M')
    c.rect(36,20,9,9,'Y');line(c,[(40,62),(31,69)],'H',2);line(c,[(40,62),(49,69)],'H',2)
    for i,(pts,x,y) in enumerate((([(45,19),(59,15),(69,15)],58,12),([(29,39),(17,38),(11,38)],10,35),([(44,65),(57,66),(69,66)],58,63))):
        col='O' if i==min(2,int(t*3)) else 'D';line(c,pts,col,2);c.rect(x,y,10,2,col)
    c.outline();return c


def frame_column(f,n):
    c=Canvas();t=f/n
    # A single vertical column is highlighted in a grid of tabular data.
    c.rect(7,8,66,64,'D');c.rect(10,11,60,58,'W');c.rect(10,11,60,10,'B')
    for x in (29,50):c.rect(x,11,2,58,'D')
    for y in (21,33,45,57):c.rect(10,y,60,2,'D')
    for y in (25,37,49,61):
        for x in (15,35,55):c.rect(x,y,10,3,'N')
    d=round(2*sin(t*2*pi));line(c,[(28-d,5),(52+d,5),(52+d,75),(28-d,75),(28-d,5)],'O',2)
    c.outline();return c


def frame_reference(f,n):
    c=Canvas();t=f/n
    # A numbered citation points back to its corresponding source book.
    c.rect(5,6,42,45,'W');c.rect(5,6,42,4,'B')
    for y in (17,23,29,35,41):c.rect(10,y,27,2,'D')
    c.rect(38,23,6,6,'O');c.rect(40,24,2,4,'W')
    c.rect(48,43,26,30,'G');c.rect(51,46,20,24,'g');c.rect(54,50,14,5,'W');c.rect(54,59,11,2,'W');c.rect(54,64,8,2,'W')
    d=round(3*sin(t*2*pi));line(c,[(44,29),(60,29),(60,38+d)],'O',2);poly(c,[(55,35+d),(65,35+d),(60,43+d)],'O')
    c.outline();return c


def frame_example(f,n):
    c=Canvas();t=f/n
    # A category of shapes is illustrated by one concrete specimen.
    c.rect(6,7,68,22,'W');c.rect(6,7,68,4,'B')
    for x in (14,35,56):c.rect(x,15,10,10,'G')
    poly(c,[(33,34),(47,34),(47,42),(54,42),(40,53),(26,42),(33,42)],'O')
    d=round(2*sin(t*2*pi));c.rect(29,55+d,22,18,'G');c.rect(32,58+d,16,12,'g')
    c.outline();return c


def frame_definition(f,n):
    c=Canvas();t=f/n
    # A vocabulary word is connected to its explanatory dictionary entry.
    c.rect(6,7,68,66,'N');c.rect(9,10,62,60,'W');c.rect(15,16,24,6,'B');c.rect(43,17,18,3,'N')
    c.rect(15,29,50,3,'D');c.rect(15,36,45,3,'D');c.rect(15,43,28,3,'D')
    c.rect(15,54,18,11,'C');poly(c,[(18,64),(23,56),(30,64)],'G');c.rect(38,57,25,2,'N');c.rect(38,62,18,2,'N')
    d=round(2*sin(t*2*pi));line(c,[(12-d,26),(68+d,26),(68+d,49),(12-d,49),(12-d,26)],'O',2)
    c.outline();return c


def frame_define(f,n):
    c=Canvas();t=f/n
    # A term receives a precise explanation, illustrated by a triangle's three sides.
    c.rect(7,5,66,70,'W');c.rect(7,5,66,5,'B');poly(c,[(15,37),(31,14),(47,37)],'C')
    for i,(a,b) in enumerate((((15,37),(31,14)),((31,14),(47,37)),((47,37),(15,37)))):
        line(c,[a,b],'O' if i<=int(t*3) else 'D',3)
    c.rect(54,18,12,4,'B');c.rect(54,25,12,3,'N');c.rect(54,31,9,3,'N')
    for i,w in enumerate((48,39,46)):
        if t>.18+i*.18:c.rect(15,48+i*7,w,3,'D')
    c.outline();return c


def frame_meaning(f,n):
    c=Canvas();t=f/n
    # A written word connects to the actual object it represents: a sun.
    c.rect(10,7,60,24,'W');c.rect(10,7,60,4,'B')
    line(c,[(29,15),(19,15),(19,20),(29,20),(29,25),(19,25)],'D',2)
    line(c,[(35,15),(35,25),(45,25),(45,15)],'D',2)
    line(c,[(51,25),(51,15),(61,25),(61,15)],'D',2)
    line(c,[(40,32),(40,43)],'O',3);poly(c,[(34,39),(46,39),(40,48)],'O')
    x,y=40,62;r=10;poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*sin(i*pi/8))) for i in range(16)],'Y')
    d=round(2*sin(t*2*pi))
    for i in range(8):a=i*pi/4;line(c,[(x+round(12*cos(a)),y+round(12*sin(a))),(x+round((15+d)*cos(a)),y+round((15+d)*sin(a)))],'O',2)
    c.outline();return c

SCHOOL_VISUALS={
 'chart':(frame_chart,'A bar chart compares measured quantities on common axes.'),
 'diagram':(frame_diagram,'A diagram identifies the parts of a flowering plant using connecting lines.'),
 'column':(frame_column,'One vertical column is highlighted within a data table.'),
 'reference':(frame_reference,'A numbered citation points back to its original source book.'),
 'example':(frame_example,'One concrete specimen illustrates a category.'),
 'definition':(frame_definition,'A dictionary entry explains the meaning of its vocabulary term.'),
 'define':(frame_define,'A precise explanation identifies the three sides of a triangle.'),
 'meaning':(frame_meaning,'The written word SUN is connected with the object it represents.'),
}
