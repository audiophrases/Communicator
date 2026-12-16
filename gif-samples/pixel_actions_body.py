"""Body actions: explicit physical cues for breathing, blowing and biting."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from pixel_core_movement import progress
from math import sin,cos,pi


def frame_breathe(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,40,4,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    # Chest diagram: the paired lungs expand and contract together.
    expansion=round(4*(.5-.5*cos(t*2*pi)))
    c.rect(18,43,44,32,'W')
    c.rect(38,45,4,15,'C')
    line(c,[(40,54),(29,60)],'C',3);line(c,[(40,54),(51,60)],'C',3)
    poly(c,[(34,50),(26-expansion,54),(21-expansion,64),(23-expansion,70),(34,71),(36,62)],'P')
    poly(c,[(46,50),(54+expansion,54),(59+expansion,64),(57+expansion,70),(46,71),(44,62)],'P')
    if t<.5:
        poly(c,[(4,48),(10,48),(10,43),(17,51),(10,59),(10,54),(4,54)],'O')
        poly(c,[(76,48),(70,48),(70,43),(63,51),(70,59),(70,54),(76,54)],'O')
    else:
        poly(c,[(17,48),(11,48),(11,43),(4,51),(11,59),(11,54),(17,54)],'O')
        poly(c,[(63,48),(69,48),(69,43),(76,51),(69,59),(69,54),(63,54)],'O')
    c.outline();return c


def frame_blow(f,n):
    t=f/n;c=Canvas()
    # A profile face with pursed lips and a candle whose flame bends and goes out.
    poly(c,[(8,12),(30,12),(40,22),(40,34),(46,38),(46,43),(39,45),(39,53),(30,59),(14,56),(7,44)],'S')
    poly(c,[(7,12),(27,7),(39,14),(39,23),(24,21),(18,33),(7,30)],'H')
    c.rect(31,27,4,4,'K');c.rect(40,40,5,3,'R')
    c.rect(63,47,10,26,'W');c.rect(65,49,6,23,'C');c.rect(67,43,2,5,'K')
    if t<.7:
        lean=round(6*progress(t,.2,.6))
        poly(c,[(68,43),(63,38),(68+lean,28),(73+lean//2,36),(72,42)],'O')
        c.rect(67,37,3,5,'Y')
    else:
        line(c,[(68,40),(65,36),(68,32)],'n',2)
    if .18<t<.7:
        for yy in (35,40,45):
            c.rect(49,yy,7,2,'C');c.rect(57,yy,4,2,'C')
    c.outline();return c


def frame_bite(f,n):
    t=f/n;c=Canvas()
    # Enlarged face and apple; the missing piece appears only after mouth contact.
    poly(c,[(6,10),(30,10),(39,19),(39,29),(45,33),(39,37),(39,47),(29,55),(13,54),(6,44)],'E')
    poly(c,[(6,9),(28,5),(39,12),(39,20),(20,18),(16,28),(6,27)],'A')
    c.rect(30,24,4,4,'K')
    c.rect(32,39,9,5,'K');c.rect(32,39,7,2,'W')
    p=progress(t,.1,.4)-progress(t,.52,.78);x=round(63-17*p);y=43
    if t<.47:
        poly(c,[(x-12,y-8),(x-5,y-13),(x,y-10),(x+6,y-13),(x+12,y-7),(x+12,y+6),(x+6,y+14),(x,y+12),(x-7,y+14),(x-12,y+6)],'R')
    else:
        poly(c,[(x-12,y-8),(x-5,y-13),(x,y-10),(x+6,y-13),(x+12,y-7),(x+12,y+6),(x+6,y+14),(x,y+12),(x-7,y+14),(x-10,y+8),(x-4,y+5),(x-3,y-1),(x-9,y-4)],'R')
        line(c,[(x-10,y+8),(x-4,y+5),(x-3,y-1),(x-9,y-4)],'W',3)
    c.rect(x,y-17,3,6,'T');poly(c,[(x+2,y-14),(x+9,y-19),(x+12,y-14)],'G')
    c.outline();return c


def frame_brush(f,n):
    t=f/n;c=Canvas()
    draw_portrait(c,40,5,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    c.rect(24,28,32,14,'S');c.rect(28,32,24,8,'K');c.rect(29,32,22,4,'W')
    shift=round(5*sin(t*6*pi));x=29+shift
    c.rect(x,37,19,4,'B');c.rect(x,33,12,4,'W')
    c.rect(x+17,37,17,4,'b')
    poly(c,[(x+25,34),(x+34,34),(x+37,40),(x+34,46),(x+27,45),(x+23,40)],'S')
    c.rect(x+27,36,7,2,'E')
    for i in range(3):
        xx=x+2+i*4;c.rect(xx,29+(i%2)*2,3,3,'C')
    c.outline();return c


ACTION_BODY={
 'breathe':(frame_breathe,'A chest diagram shows paired lungs expanding and contracting with airflow cues.'),
 'blow':(frame_blow,'A person blows air from pursed lips toward a candle until the flame goes out.'),
 'bite':(frame_bite,'An apple reaches an open mouth and moves away with a visible bite missing.'),
 'brush':(frame_brush,'A toothbrush moves back and forth across visible teeth with toothpaste foam.'),
}
