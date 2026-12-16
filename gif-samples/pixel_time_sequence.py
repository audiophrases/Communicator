"""Individually drawn temporal relationships and sequence concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_time_relative_days import digit
from math import sin,pi,cos


def frame_before(f,n):
    c=Canvas();t=f/n
    # An unlit candle precedes the same candle being lit; the earlier state is selected.
    for x in (6,45):
        c.rect(x,14,29,53,'L');c.rect(x+10,35,10,26,'W');c.rect(x+13,30,3,6,'D');c.rect(x+7,61,16,3,'T')
    d=round(2*sin(t*4*pi));poly(c,[(58,29),(54,22),(59,12+d),(64,22),(62,29)],'O');poly(c,[(58,28),(57,23),(59,19+d),(61,25)],'Y');line(c,[(35,40),(44,40)],'N',2);poly(c,[(40,36),(45,40),(40,44)],'N');c.rect(6,70,29,4,'Y');d=round(2*sin(t*2*pi));poly(c,[(16,4+d),(26,4+d),(26,8+d),(30,8+d),(21,16+d),(12,8+d),(16,8+d)],'B');c.outline();return c


def frame_after(f,n):
    c=Canvas();t=f/n
    # A whole apple precedes its eaten core; the resulting state is selected.
    c.rect(6,14,29,53,'L');c.rect(45,14,29,53,'L');poly(c,[(11,36),(15,30),(21,32),(27,30),(32,37),(29,48),(21,53),(13,48)],'R');line(c,[(21,32),(22,25)],'H',2);poly(c,[(22,28),(28,24),(31,27)],'G');poly(c,[(50,31),(68,31),(63,37),(62,45),(68,52),(50,52),(55,45),(56,38)],'W');c.rect(50,30,18,4,'R');c.rect(50,49,18,4,'R');c.rect(58,40,2,4,'H');c.rect(59,25,2,6,'H');line(c,[(35,40),(44,40)],'N',2);poly(c,[(40,36),(45,40),(40,44)],'N');c.rect(45,70,29,4,'Y');d=round(2*sin(t*2*pi));poly(c,[(55,4+d),(65,4+d),(65,8+d),(69,8+d),(60,16+d),(51,8+d),(55,8+d)],'B');c.outline();return c


def frame_beginning(f,n):
    c=Canvas();t=f/n
    # A runner starts at the first marked line of a race track.
    c.rect(5,9,70,60,'T');c.rect(5,25,70,2,'W');c.rect(5,52,70,2,'W');c.rect(17,9,3,60,'W');c.rect(65,9,3,60,'W');
    for i in range(4):c.rect(65,12+i*13,3,6,'D')
    x=13+round(10*min(1,t*1.35));c.rect(x,29,9,9,'S');c.rect(x,29,9,3,'H');line(c,[(x+4,38),(x+8,47)],'B',6);d=round(3*sin(t*4*pi));line(c,[(x+8,47),(x+13+d,55),(x+8+d,61)],'D',3);line(c,[(x+8,47),(x-d,56)],'D',3);line(c,[(x+5,40),(x+14,38+d)],'S',3);poly(c,[(7,4),(22,4),(22,8),(26,8),(15,16),(4,8),(7,8)],'Y');c.outline();return c


def frame_end(f,n):
    c=Canvas();t=f/n
    # A moving counter reaches the closed endpoint of a finite path.
    c.rect(6,26,68,31,'N');c.rect(9,39,62,4,'D');
    for x in (13,24,35,46,57):c.rect(x,40,5,2,'W')
    c.rect(68,22,6,39,'R');c.rect(65,20,12,5,'r');x=11+round(49*min(1,t*1.35));c.rect(x,31,9,20,'B');c.rect(x+2,33,5,5,'C');c.rect(x+1,47,7,3,'D');line(c,[(68,64),(68,71),(12,71)],'O',2);c.outline();return c


def frame_ending(f,n):
    c=Canvas();t=f/n
    # The final page of a story turns, revealing the closed back cover.
    c.rect(8,15,64,53,'H');c.rect(10,12,58,51,'L');c.rect(12,9,54,51,'W');c.rect(17,14,44,19,'C');poly(c,[(17,29),(29,19),(38,28),(49,20),(61,29),(61,33),(17,33)],'G');c.rect(20,39,37,2,'N');c.rect(20,44,30,2,'N');c.rect(20,49,20,2,'N');w=round(54*min(1,t*1.3));poly(c,[(12,9),(12+w,15),(12+w,62),(12,60)],'T');
    if w>40:c.rect(19,18,w-13,6,'Y')
    c.outline();return c


def frame_final(f,n):
    c=Canvas();t=f/n
    # The last item in an ordered series is singled out with a completion tick.
    for i in range(4):
        x=6+i*18;c.rect(x,25,14,31,'B' if i==3 else 'N');digit(c,x+3,34,i+1,'W',2)
    d=round(2*sin(t*2*pi));line(c,[(59,62+d),(63,67+d),(74,57+d)],'G',4);c.rect(60,20,14,3,'Y');c.outline();return c


def frame_next(f,n):
    c=Canvas();t=f/n
    # The second object in a waiting queue is selected immediately after the current object.
    for i,col in enumerate(('B','G','N')):
        x=7+i*25;c.rect(x,30,17,29,col);digit(c,x+5,39,i+1,'W',2)
    c.rect(7,63,17,3,'B');c.rect(32,63,17,3,'Y');d=round(3*sin(t*2*pi));poly(c,[(15+d,13),(36+d,13),(36+d,8),(47+d,19),(36+d,30),(36+d,25),(15+d,25)],'O');c.outline();return c


def frame_previous(f,n):
    c=Canvas();t=f/n
    # A filmstrip selects the image immediately preceding the current frame.
    c.rect(5,20,70,44,'D');
    for i in range(3):
        x=8+i*22;c.rect(x,27,19,30,'C');c.rect(x,47,19,10,'G');c.rect(x+5,36,9,11,'T');poly(c,[(x+3,36),(x+9,30),(x+16,36)],'R');c.rect(x+8,42,3,5,'H')
        c.rect(x+2,22,5,3,'W');c.rect(x+12,22,5,3,'W');c.rect(x+2,59,5,3,'W');c.rect(x+12,59,5,3,'W')
    c.rect(30,65,19,4,'B');c.rect(8,65,19,4,'Y');d=round(3*sin(t*2*pi));poly(c,[(42+d,8),(22+d,8),(22+d,4),(10+d,15),(22+d,26),(22+d,21),(42+d,21)],'O');c.outline();return c

TIME_SEQUENCE={
 'before':(frame_before,'Two consecutive candle states are displayed, with the earlier unlit state selected.'),
 'after':(frame_after,'A whole apple and its eaten core illustrate a later result, with the latter state selected.'),
 'beginning':(frame_beginning,'A runner leaves the first marked line of a finite race track.'),
 'end':(frame_end,'A moving counter reaches the closed endpoint of a finite path.'),
 'ending':(frame_ending,'The final page of a story turns to reveal its back cover.'),
 'final':(frame_final,'The fourth and last item of an ordered series is selected with a completion tick.'),
 'next':(frame_next,'The following item in an ordered queue is selected.'),
 'previous':(frame_previous,'The image immediately preceding the current filmstrip frame is selected.'),
}
