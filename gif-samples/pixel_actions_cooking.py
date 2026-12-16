"""Cooking actions, each with a distinct physical transformation."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def frame_bake(f,n):
    t=f/n;c=Canvas()
    c.rect(8,5,64,69,'N');c.rect(11,8,58,14,'n')
    for x in (18,37,56):
        c.rect(x,12,7,7,'W');c.rect(x+3,12,2,4,'K')
    c.rect(13,27,54,38,'K');c.rect(17,31,46,30,'b')
    c.rect(18,56,44,3,'N')
    p=progress(t,.2,.77);h=round(8+9*p)
    poly(c,[(23,55),(23,55-h+4),(30,55-h),(49,55-h),(56,55-h+4),(56,55)],'E' if p<.45 else 'T')
    c.rect(27,55-h+3,25,3,'Y')
    for x in (25,39,53):
        y=round(32+2*sin(t*4*pi+x))
        line(c,[(x,y+6),(x+2,y+3),(x,y)],'O',2)
    c.rect(15,69,50,3,'n')
    c.outline();return c


def frame_boil(f,n):
    t=f/n;c=Canvas()
    c.rect(8,67,64,7,'n');c.rect(21,62,38,5,'R')
    c.rect(7,29,12,6,'N');c.rect(61,29,12,6,'N')
    poly(c,[(17,24),(63,24),(61,56),(54,62),(26,62),(19,56)],'N')
    c.rect(20,26,40,9,'C');c.rect(24,38,32,17,'n')
    for i,x in enumerate((25,35,45,55)):
        y=27+round(4*sin(t*6*pi+i))
        c.rect(x,y,4,4,'W');c.set(x+1,y+1,'C')
    for i,x in enumerate((26,39,52)):
        y=round(5+3*sin(t*4*pi+i))
        line(c,[(x,y+14),(x-2,y+10),(x+2,y+5),(x,y)],'N',3)
    c.outline();return c


def frame_burn(f,n):
    t=f/n;c=Canvas()
    c.rect(9,65,62,5,'n')
    poly(c,[(16,58),(23,50),(61,57),(65,65),(19,65)],'T')
    c.rect(24,58,30,4,'t')
    p=progress(t,.24,.8);h=round(20+19*p)
    if t<.24 or t>.82:
        c.rect(16,43,48,20,'T' if t<.24 else 'K')
        c.rect(19,46,42,3,'E' if t<.24 else 'n')
        for xx in (23,38,53):
            c.rect(xx,52,9,2,'t' if t<.24 else 'n')
        if t>.82:
            for xx in (29,48):line(c,[(xx,40),(xx-2,34),(xx+2,29)],'n',2)
        c.outline();return c
    flicker=round(4*sin(t*6*pi))
    poly(c,[(21,60),(17,48),(26,37),(31,48),(39,59-h+flicker),(47,35),(50,45),(58,39),(64,52),(58,63),(35,65)],'R')
    poly(c,[(29,60),(27,50),(34,43),(40,49),(45,39+flicker),(53,49),(55,59),(46,63)],'O')
    poly(c,[(36,60),(39,50),(44,46),(49,57),(46,62)],'Y')
    if t>.5:
        c.rect(25,62,29,4,'K')
    c.outline();return c


def frame_break(f,n):
    t=f/n;c=Canvas()
    p=progress(t,.30,.68);d=round(9*p)
    c.rect(3,30,12,22,'P');c.rect(65,30,12,22,'G')
    poly(c,[(13,31),(22-d//2,31),(30-d,37),(30-d,49),(19,53),(13,49)],'S')
    poly(c,[(67,31),(58+d//2,31),(50+d,37),(50+d,49),(61,53),(67,49)],'E')
    if p==0:
        c.rect(21,38,38,10,'B');c.rect(23,39,34,2,'C')
    else:
        poly(c,[(21-d,38),(39-d,38),(36-d,43),(40-d,48),(21-d,48)],'B')
        poly(c,[(41+d,38),(59+d,38),(59+d,48),(39+d,48),(43+d,44)],'B')
        if t<.7:
            line(c,[(40,31),(40,24)],'O',2);line(c,[(34,33),(28,27)],'O',2);line(c,[(46,33),(52,27)],'O',2)
    c.outline();return c


ACTION_COOKING={
 'bake':(frame_bake,'Bread rises and browns inside a heated oven.'),
 'boil':(frame_boil,'A pot on a hot burner contains bubbling water and rising steam.'),
 'burn':(frame_burn,'A piece of wood catches fire and develops a blackened surface.'),
 'break':(frame_break,'Two hands snap a blue rigid stick, revealing two distinctly separated jagged pieces.'),
}
