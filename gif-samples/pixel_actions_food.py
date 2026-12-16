"""Food preparation: clearly differentiated utensils and transformations."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,pi


def bowl(c,x=9,y=40,w=62):
    poly(c,[(x,y),(x+w,y),(x+w-6,y+17),(x+w-17,y+27),(x+17,y+27),(x+6,y+17)],'B')
    c.rect(x+2,y, w-4,5,'C')
    line(c,[(x+14,y+16),(x+20,y+23),(x+32,y+23)],'b',3)


def frame_cut(f,n):
    t=f/n;c=Canvas()
    c.rect(5,45,70,25,'T');c.rect(8,66,64,3,'t')
    p=progress(t,.48,.78);gap=round(8*p)
    poly(c,[(12,49),(39-gap,49),(39-gap,60),(12,57),(7,54)],'O')
    poly(c,[(40+gap,49),(62+gap,46),(62+gap,63),(40+gap,60)],'O')
    for i in range(3):c.rect(17+i*6,52,3,1,'T')
    line(c,[(64+gap,48),(70+gap//2,43)],'G',4)
    line(c,[(64+gap,51),(72,54)],'g',4)
    # The edge crosses the carrot's width and reaches it before the pieces separate.
    k=round(18*max(0,1-abs(t-.48)*3.5))
    poly(c,[(35,7+k),(45,7+k),(45,37+k),(40,43+k),(35,40+k)],'N')
    c.rect(35,3+k,10,15,'h');c.rect(38,7+k,3,3,'W')
    c.rect(35,19+k,2,17,'W')
    c.outline();return c


def frame_mix(f,n):
    t=f/n;c=Canvas();bowl(c)
    c.rect(14,39,52,6,'Y')
    # Separate red and yellow ingredients become one orange mixture.
    p=progress(t,.15,.8)
    if p<.45:
        c.rect(19,38,12,5,'R');c.rect(43,38,11,5,'R')
    elif p<.85:
        c.rect(20,38,20,5,'O');c.rect(49,38,12,5,'O')
    else:c.rect(15,38,50,5,'O')
    x=round(40+19*sin(t*4*pi));y=round(39+2*sin(t*4*pi+1))
    line(c,[(x+9,7),(x,y)],'T',5)
    poly(c,[(x-5,y-3),(x+5,y-3),(x+8,y+1),(x+4,y+5),(x-4,y+5),(x-8,y+1)],'t')
    poly(c,[(x+4,4),(x+13,4),(x+18,10),(x+12,18),(x+4,15)],'S')
    c.outline();return c


def frame_pour(f,n):
    t=f/n;c=Canvas()
    # Tilted pitcher above a transparent receiving cup.
    p=progress(t,.12,.7)
    poly(c,[(8,9),(31,5),(47,20),(37,27),(36,40),(16,35)],'W')
    poly(c,[(13,21),(32,15),(41,21),(33,33),(18,29)],'C')
    line(c,[(12,14),(6,12),(3,21),(10,28)],'b',4)
    poly(c,[(47,43),(72,43),(69,73),(50,73)],'W')
    h=round(2+23*p);c.rect(52,70-h,15,h,'C')
    line(c,[(49,43),(51,72),(68,72),(71,43)],'N',2)
    if .13<t<.78:
        line(c,[(45,21),(51,26),(55,37),(59,48)],'C',4)
        for i in range(3):
            yy=28+(i*6+int(t*35))%15;c.rect(53,yy,2,3,'W')
    c.outline();return c


def frame_fry(f,n):
    t=f/n;c=Canvas()
    c.rect(8,66,64,6,'n');c.rect(17,61,44,5,'R')
    poly(c,[(6,40),(64,40),(61,54),(53,60),(20,60),(10,53)],'K')
    c.rect(64,42,13,6,'n');c.rect(10,40,49,6,'T')
    poly(c,[(19,36),(24,30),(32,34),(37,29),(47,33),(54,39),(48,44),(23,44)],'W')
    c.rect(31,35,12,8,'Y');c.rect(34,35,6,2,'O')
    for i,x in enumerate((16,26,46,54)):
        y=round(26+3*sin(t*6*pi+i));c.rect(x,y,3,3,'Y')
    for x in (23,43):
        line(c,[(x,24),(x-2,18),(x+1,12)],'N',2)
    c.outline();return c


ACTION_FOOD={
 'cut':(frame_cut,'A knife descends through a carrot and separates a piece.'),
 'mix':(frame_mix,'A spoon stirs differently coloured ingredients together in a bowl.'),
 'pour':(frame_pour,'Liquid flows from a tilted pitcher into a cup as its level rises.'),
 'fry':(frame_fry,'An egg cooks in a hot frying pan with sizzling oil and steam.'),
}
