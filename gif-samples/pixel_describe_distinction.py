"""Individual illustrations for distinctions, similarity and unusual events."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_similar(f,n):
    c=Canvas();t=f/n
    # Two cups share the same shape but have visibly different decorations.
    for x,col in ((7,'B'),(44,'C')):
        poly(c,[(x,24),(x+24,24),(x+22,58),(x+4,58)],col)
        line(c,[(x+24,31),(x+31,31),(x+34,39),(x+31,47),(x+23,47)],col,4)
        c.rect(x+3,26,18,4,'W');c.rect(x+4,55,18,3,'b')
    c.rect(12,39,14,4,'Y');c.rect(49,39,14,4,'M')
    d=round(2*sin(t*2*pi));c.rect(32,9+d,16,3,'G');c.rect(32,16+d,16,3,'G')
    c.outline();return c


def frame_odd(f,n):
    c=Canvas();t=f/n
    # The single differently shaped object in a row is identified.
    for x in (8,29,60):
        poly(c,[(x,31),(x+6,25),(x+12,31),(x+12,47),(x,47)],'B')
        c.rect(x+4,39,4,8,'W')
    d=round(2*sin(t*2*pi));poly(c,[(47,23),(55,38),(39,38)],'R');c.rect(43,38,8,9,'R')
    line(c,[(39,55+d),(39,61+d),(55,61+d),(55,55+d)],'O',3)
    c.outline();return c


def frame_rare(f,n):
    c=Canvas();t=f/n
    # A rare four-leaf clover stands out among ordinary three-leaf clovers.
    for x,y in ((17,19),(45,17),(17,49),(45,48),(66,49)):
        for dx,dy in ((-5,-3),(5,-3),(0,-9)):
            poly(c,[(x+dx-5,y+dy),(x+dx,y+dy-5),(x+dx+5,y+dy),(x+dx,y+dy+5)],'G')
        line(c,[(x,y),(x-2,y+12)],'g',2)
    x,y=63,18
    for dx,dy in ((-6,-6),(6,-6),(-6,6),(6,6)):
        poly(c,[(x+dx-6,y+dy),(x+dx,y+dy-6),(x+dx+6,y+dy),(x+dx,y+dy+6)],'Y')
    line(c,[(x,y),(x-3,y+17)],'g',2)
    d=round(2*sin(t*2*pi));line(c,[(50,3+d),(75,3+d)],'O',2);line(c,[(50,34-d),(75,34-d)],'O',2)
    c.outline();return c


def frame_unusual(f,n):
    c=Canvas();t=f/n
    # A striped zebra among several plain brown horses.
    for x,col in ((14,'T'),(40,'W'),(66,'T')):
        c.rect(x-10,32,20,13,col);poly(c,[(x+3,32),(x+5,20),(x+12,17),(x+14,22),(x+11,31)],col)
        c.rect(x+9,23,3,3,'K');c.rect(x+5,16,3,5,'H')
        for k in (-7,5):c.rect(x+k,45,4,13,col)
        d=round(2*sin(t*2*pi));line(c,[(x-10,33),(x-13,41+d)],'H',2)
    for x in (32,38,44):c.rect(x,33,3,10,'K')
    c.rect(48,22,3,7,'K');line(c,[(33,64),(40,69),(47,64)],'O',3)
    c.outline();return c


def frame_typical(f,n):
    c=Canvas();t=f/n
    # Several ordinary houses show the characteristic roof-door-window pattern.
    for x,y in ((5,34),(29,19),(53,34)):
        c.rect(x,y+15,22,27,'T');poly(c,[(x-2,y+15),(x+11,y),(x+24,y+15)],'R')
        c.rect(x+3,y+21,6,7,'C');c.rect(x+12,y+28,7,14,'D')
    d=round(2*sin(t*2*pi));line(c,[(24,8+d),(55,8+d)],'O',2);line(c,[(24,8+d),(24,15+d)],'O',2);line(c,[(55,8+d),(55,15+d)],'O',2)
    c.outline();return c


def frame_various(f,n):
    c=Canvas();t=f/n
    # A collection of visibly different fruits: apple, banana, grapes and pear.
    poly(c,[(5,25),(10,16),(19,18),(27,16),(33,25),(30,37),(20,42),(10,38)],'R');line(c,[(19,18),(21,9)],'H',2)
    poly(c,[(43,14),(49,13),(53,27),(65,32),(75,27),(73,37),(64,43),(52,40),(45,29)],'Y');line(c,[(49,22),(55,33),(65,37)],'y',2)
    for x,y in ((13,50),(24,50),(8,60),(19,60),(30,60),(14,70),(25,70)):
        c.rect(x-4,y-4,9,9,'P')
    line(c,[(19,46),(23,40)],'G',2)
    poly(c,[(58,45),(64,45),(66,55),(73,64),(70,73),(53,73),(48,65),(55,55)],'G');c.rect(60,40,4,6,'H')
    x,y=((19,14),(58,17),(19,47),(62,49))[int(t*4)];c.rect(x,y,4,3,'L')
    c.outline();return c


def frame_specific(f,n):
    c=Canvas();t=f/n
    # One particular book is selected from a shelf of different books.
    c.rect(5,11,70,62,'T');c.rect(9,15,62,54,'L')
    for x,w,h,col in ((11,10,39,'B'),(22,10,45,'G'),(33,12,43,'R'),(46,8,35,'P'),(55,13,40,'Y')):
        d=round(6*min(1,t*2)) if x==33 else 0
        c.rect(x,67-h-d,w,h,col);c.rect(x+2,71-h-d,w-4,5,'W')
    c.rect(5,67,70,6,'t')
    d=round(2*sin(t*2*pi));poly(c,[(34,4+d),(43,4+d),(43,9+d),(49,9+d),(39,19+d),(28,9+d),(34,9+d)],'O')
    c.outline();return c


def frame_particular(f,n):
    c=Canvas();t=f/n
    # A matching luggage tag singles out one suitcase among several.
    for x,col in ((6,'B'),(29,'P'),(52,'G')):
        c.rect(x,35,22,33,col);c.rect(x+6,28,10,7,'D');c.rect(x+3,39,3,25,'N');c.rect(x+16,39,3,25,'N')
    c.rect(35,47,10,9,'Y');c.rect(37,49,6,5,'R')
    d=round(4*sin(t*2*pi));poly(c,[(27+d,7),(47+d,7),(54+d,14),(47+d,22),(27+d,22)],'Y');c.rect(32+d,11,10,7,'R')
    line(c,[(40+d,23),(40,45)],'O',2)
    c.outline();return c

DISTINCTION={
 'similar':(frame_similar,'Two cups have the same characteristic shape but different coloured decorations.'),
 'odd':(frame_odd,'One differently shaped object stands out in a row of otherwise matching objects.'),
 'rare':(frame_rare,'A rare four-leaf clover is singled out among ordinary three-leaf clovers.'),
 'unusual':(frame_unusual,'A striped zebra stands out among plain brown horses.'),
 'typical':(frame_typical,'Several houses share the characteristic roof, door and window arrangement.'),
 'various':(frame_various,'Four clearly distinct kinds of fruit form a varied collection.'),
 'specific':(frame_specific,'One particular book is selected from several differently coloured books.'),
 'particular':(frame_particular,'A matching luggage tag identifies one particular suitcase.'),
}
