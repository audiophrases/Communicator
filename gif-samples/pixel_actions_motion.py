"""Object motion: shaking, moving and removing."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def frame_shake(f,n):
    t=f/n;c=Canvas()
    x=round(31+9*sin(t*8*pi))
    # Closed bottle oscillates repeatedly; liquid sloshes inside.
    c.rect(x+5,9,12,8,'n');c.rect(x+4,17,14,9,'C')
    poly(c,[(x+4,24),(x+18,24),(x+23,31),(x+23,61),(x-1,61),(x-1,31)],'C')
    s=round(5*sin(t*8*pi))
    poly(c,[(x+2,43+s),(x+20,43-s),(x+20,58),(x+2,58)],'B')
    c.rect(x+2,29,3,11,'W')
    line(c,[(40,76),(x+15,63),(x+12,49)],'S',9)
    for xx in (7,65):
        line(c,[(xx,30),(xx-3,35),(xx,40)],'O',2)
        line(c,[(xx+6,30),(xx+3,35),(xx+6,40)],'O',2)
    c.outline();return c


def frame_move(f,n):
    t=f/n;c=Canvas()
    # An object changes location between two marked positions.
    for x in (7,47):
        c.rect(x,57,27,17,'N');c.rect(x+2,59,23,13,'W')
    p=progress(t,.1,.76);x=round(10+40*p)
    c.rect(x,40,22,22,'P');c.rect(x+3,43,16,4,'W');c.rect(x+16,49,3,10,'p')
    poly(c,[(14,15),(49,15),(49,8),(66,23),(49,38),(49,31),(14,31)],'O')
    if t>.76:line(c,[(53,7),(58,12),(69,2)],'G',3)
    c.outline();return c


def frame_remove(f,n):
    t=f/n;c=Canvas()
    # A red block is extracted from an otherwise unchanged group.
    for x in (12,50):
        c.rect(x,53,18,19,'B');c.rect(x+2,55,14,4,'C')
    p=progress(t,.08,.72);x=round(31+10*p);y=round(53-34*p)
    c.rect(x,y,18,19,'R');c.rect(x+2,y+2,14,4,'O')
    if t<.72:line(c,[(74,5),(x+15,max(5,y-8)),(x+10,y+2)],'S',6)
    c.rect(31,72,18,3,'N')
    c.rect(7,19,21,6,'R')
    poly(c,[(34,44),(39,44),(39,28),(45,28),(36,17),(27,28),(34,28)],'O')
    c.outline();return c


ACTION_MOTION={
 'shake':(frame_shake,'A hand repeatedly shakes a bottle, causing its liquid to slosh.'),
 'move':(frame_move,'A purple block changes location between two marked positions.'),
 'remove':(frame_remove,'A red block is lifted out of a group, leaving the other blocks in place.'),
}
