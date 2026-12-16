"""Everyday actions with distinct objects and observable results."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def frame_cook(f,n):
    t=f/n;c=Canvas()
    c.rect(6,63,68,11,'n');c.rect(18,60,44,4,'R')
    c.rect(7,40,13,6,'N');c.rect(60,40,13,6,'N')
    poly(c,[(17,34),(63,34),(60,54),(53,60),(27,60),(20,54)],'N')
    c.rect(20,35,40,10,'O');c.rect(25,49,30,7,'n')
    for i,col in enumerate(('G','R','Y','G')):
        x=round(27+i*8+3*sin(t*4*pi+i));y=round(38+2*sin(t*4*pi+i))
        c.rect(x,y,5,4,col)
    x=round(39+11*sin(t*4*pi))
    line(c,[(62,5),(x,42)],'T',5)
    c.rect(x-4,38,8,7,'E')
    for i in range(2):
        xx=20+i*15;y=round(9+3*sin(t*4*pi+i))
        line(c,[(xx,y+17),(xx-2,y+11),(xx+2,y+5),(xx,y)],'N',2)
    c.outline();return c


def frame_lock(f,n):
    t=f/n;c=Canvas()
    p=progress(t,.12,.72)
    # The left shackle leg stays anchored; the raised free end descends into the body.
    y=round(5+11*p);end=round(20+19*p)
    pts=[(25,39),(25,y+9),(31,y),(47,y),(54,y+9),(54,end)]
    line(c,pts,'n',8)
    line(c,pts,'N',4)
    c.rect(17,34,46,36,'O');c.rect(20,37,40,30,'Y');c.rect(20,60,40,7,'O')
    c.rect(36,45,9,9,'K');c.rect(39,51,3,10,'K')
    if t>.65:line(c,[(58,12),(64,17),(75,6)],'G',3)
    c.outline();return c


def frame_grow(f,n):
    t=f/n;c=Canvas()
    p=progress(t,.1,.86)
    c.rect(8,59,64,15,'T');c.rect(8,59,64,4,'t')
    h=round(8+39*p);y=59-h
    c.rect(38,y,5,h,'G')
    for i in range(3):
        if p>.15+i*.23:
            yy=round(54-i*11);w=round(6+9*p)
            poly(c,[(40,yy),(40-w,yy-9),(40-w,yy-2),(40,yy+4)],'g')
            poly(c,[(41,yy-3),(41+w,yy-12),(41+w,yy-5),(41,yy+1)],'G')
    c.rect(9,8,10,10,'Y');c.rect(12,5,4,16,'Y');c.rect(6,11,16,4,'Y')
    poly(c,[(66,48),(66,28),(61,28),(70,17),(77,28),(73,28),(73,48)],'O')
    c.outline();return c


ACTION_EVERYDAY={
 'cook':(frame_cook,'A spoon stirs vegetables in a steaming pot over a hot burner.'),
 'lock':(frame_lock,'An open padlock shackle closes and a confirmation mark appears.'),
 'grow':(frame_grow,'A small seedling develops into a taller plant with more leaves.'),
}
