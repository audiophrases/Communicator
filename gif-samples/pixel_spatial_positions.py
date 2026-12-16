"""Individually drawn spatial relations with explicit reference objects. Visual review pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ahead(f,n):
    c=Canvas();t=f/n
    # Two cars travel in the same direction; the blue one is visibly ahead.
    c.rect(4,27,72,41,'D')
    for x in range(7,74,16):c.rect(x,47,9,2,'W')
    for x,y,col in ((8,29,'R'),(43,29,'B')):
        d=round(4*t);x+=d
        poly(c,[(x,y+8),(x+6,y),(x+16,y),(x+22,y+8),(x+26,y+8),(x+26,y+16),(x,y+16)],col)
        c.rect(x+7,y+2,9,6,'C');c.rect(x+3,y+14,6,6,'K');c.rect(x+18,y+14,6,6,'K')
    x=49+round(4*t);line(c,[(x,17),(x+15,17)],'G',3);poly(c,[(x+14,12),(x+23,17),(x+14,22)],'G')
    c.outline();return c


def frame_along(f,n):
    c=Canvas();t=f/n
    # A walker follows the length of a winding riverbank rather than crossing it.
    poly(c,[(7,4),(24,4),(23,19),(38,29),(47,43),(42,58),(55,76),(36,76),(24,60),(30,43),(19,34),(8,23)],'B')
    line(c,[(30,5),(29,17),(44,27),(54,42),(49,58),(63,74)],'T',5)
    pts=[(30,8),(33,20),(46,31),(53,44),(51,56),(60,68)]
    p=t*(len(pts)-1);i=int(p);q=p-i;x=round(pts[i][0]*(1-q)+pts[i+1][0]*q);y=round(pts[i][1]*(1-q)+pts[i+1][1]*q)
    c.rect(x-4,y-8,8,7,'S');c.rect(x-4,y-8,8,3,'H');c.rect(x-5,y-1,10,9,'R')
    d=round(2*sin(t*8*pi));line(c,[(x-2,y+7),(x-3+d,y+13)],'D',3);line(c,[(x+3,y+7),(x+4-d,y+13)],'D',3)
    c.outline();return c


def frame_among(f,n):
    c=Canvas();t=f/n
    # A yellow flower is surrounded on all sides by many purple flowers.
    for x,y in ((17,13),(40,13),(63,13),(17,39),(63,39),(17,65),(40,65),(63,65)):
        for dx,dy in ((-5,0),(5,0),(0,-5),(0,5)):c.rect(x+dx-3,y+dy-3,7,7,'P')
        c.rect(x-3,y-3,7,7,'Y')
    d=round(2*sin(t*2*pi))
    for dx,dy in ((-6,0),(6,0),(0,-6),(0,6)):c.rect(36+dx,35+dy,9,9,'Y')
    c.rect(36,35,9,9,'O');line(c,[(30-d,28-d),(50+d,28-d)],'G',2);line(c,[(30-d,51+d),(50+d,51+d)],'G',2)
    c.outline();return c


def frame_bottom(f,n):
    c=Canvas();t=f/n
    # A stack of shelves has its lowest shelf explicitly marked.
    c.rect(13,6,6,68,'T');c.rect(61,6,6,68,'T')
    for y in (22,43,65):c.rect(13,y,54,6,'T')
    c.rect(25,9,15,13,'B');c.rect(43,13,12,9,'G');c.rect(27,30,20,13,'P')
    c.rect(20,65,40,6,'Y');d=round(2*sin(t*2*pi))
    poly(c,[(32,48+d),(48,48+d),(48,53+d),(54,53+d),(40,64+d),(26,53+d),(32,53+d)],'O')
    c.outline();return c


def frame_top(f,n):
    c=Canvas();t=f/n
    # The uppermost block of a tower is highlighted at its summit.
    c.rect(17,56,46,16,'B');c.rect(23,39,34,17,'G');c.rect(29,22,22,17,'Y')
    d=round(3*sin(t*2*pi));poly(c,[(34,18+d),(34,11+d),(27,11+d),(40,2+d),(53,11+d),(46,11+d),(46,18+d)],'O')
    c.rect(32,25,16,4,'L');c.outline();return c


def frame_middle(f,n):
    c=Canvas();t=f/n
    # The middle drawer of a three-drawer cabinet is identified.
    c.rect(13,7,54,67,'T');c.rect(18,12,44,57,'H')
    for y,col in ((14,'B'),(32,'Y'),(50,'B')):
        c.rect(21,y,38,16,col);c.rect(34,y+6,12,4,'D')
    d=round(2*sin(t*2*pi));poly(c,[(4+d,34),(11+d,34),(11+d,30),(20+d,40),(11+d,50),(11+d,46),(4+d,46)],'O')
    c.outline();return c


def frame_edge(f,n):
    c=Canvas();t=f/n
    # A small ball approaches the outer edge of a tabletop and stops there.
    poly(c,[(6,29),(56,29),(72,44),(22,44)],'T');poly(c,[(22,44),(72,44),(72,52),(22,52)],'t')
    c.rect(25,52,6,20,'H');c.rect(63,52,6,20,'H')
    x=22+round(36*min(1,t*1.7));y=34
    poly(c,[(x-7,y),(x-4,y-7),(x+4,y-7),(x+7,y),(x+4,y+7),(x-4,y+7)],'R');c.rect(x-4,y-4,4,3,'M')
    line(c,[(57,29),(72,44)],'Y',4)
    c.outline();return c


def frame_side(f,n):
    c=Canvas();t=f/n
    # A box viewed in perspective has one lateral face specifically highlighted.
    poly(c,[(9,23),(44,10),(70,25),(35,40)],'L')
    poly(c,[(9,23),(35,40),(35,71),(9,53)],'T')
    poly(c,[(35,40),(70,25),(70,57),(35,71)],'Y')
    line(c,[(42,44),(63,35),(63,53),(42,63)],'y',2)
    d=round(2*sin(t*2*pi));poly(c,[(73-d,8),(77-d,13),(64-d,24),(68-d,28),(55-d,31),(56-d,18),(60-d,21)],'O')
    c.outline();return c

SPATIAL_POSITIONS={
 'ahead':(frame_ahead,'Two cars face the same direction; the highlighted car is ahead of the other.'),
 'along':(frame_along,'A walker follows the winding length of a riverbank.'),
 'among':(frame_among,'A yellow flower is surrounded by many purple flowers.'),
 'bottom':(frame_bottom,'The lowest shelf in a cabinet is highlighted.'),
 'top':(frame_top,'The uppermost block of a tower is highlighted.'),
 'middle':(frame_middle,'The central drawer of three vertically arranged drawers is singled out.'),
 'edge':(frame_edge,'A rolling ball stops at the outer edge of a tabletop.'),
 'side':(frame_side,'The lateral face of a three-dimensional box is highlighted.'),
}
