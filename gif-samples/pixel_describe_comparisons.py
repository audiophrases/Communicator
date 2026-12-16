"""Individually drawn comparisons and evaluation concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_best(f,n):
    c=Canvas();t=f/n
    # The winning entry occupies the highest position on a three-place podium.
    c.rect(8,50,21,24,'N');c.rect(29,34,22,40,'Y');c.rect(51,58,21,16,'T');c.rect(32,38,16,5,'L');c.rect(38,47,5,17,'H');c.rect(35,47,4,4,'H');c.rect(35,64,11,3,'H')
    poly(c,[(30,9),(50,9),(48,23),(44,27),(36,27),(32,23)],'Y');line(c,[(30,12),(24,12),(24,19),(33,23)],'y',3);line(c,[(50,12),(56,12),(56,19),(47,23)],'y',3);c.rect(37,27,6,6,'Y');c.rect(32,32,16,3,'H')
    for i,(x,y) in enumerate(((15,14),(65,16),(40,3))):r=2+round(2*(.5+.5*sin(t*2*pi+i)));line(c,[(x-r,y),(x+r,y)],'O',2);line(c,[(x,y-r),(x,y+r)],'O',2)
    c.outline();return c


def frame_better(f,n):
    c=Canvas();t=f/n
    # An improved drawing is compared with its earlier rough version.
    c.rect(5,18,29,44,'N');c.rect(8,21,23,38,'W');line(c,[(12,45),(12,34),(19,28),(27,35),(27,45),(12,45)],'D',1);c.rect(18,39,4,6,'N')
    c.rect(46,12,29,56,'T');c.rect(49,15,23,50,'L');c.rect(49,49,23,16,'G');c.rect(53,34,15,19,'T');poly(c,[(50,34),(60,24),(71,34)],'R');c.rect(59,42,5,11,'H');c.rect(55,37,5,5,'C');c.rect(65,20,5,5,'Y')
    d=round(3*sin(t*pi));line(c,[(35,39),(40+d,39)],'G',3);poly(c,[(39+d,34),(46+d,39),(39+d,44)],'G');line(c,[(53,7),(58,11),(66,3)],'G',2);c.outline();return c


def frame_worse(f,n):
    c=Canvas();t=f/n
    # A plant deteriorates from upright and healthy to wilted and drooping.
    for x in (20,60):poly(c,[(x-12,54),(x+12,54),(x+8,72),(x-8,72)],'T');c.rect(x-13,52,26,4,'H')
    line(c,[(20,53),(20,17)],'G',3);poly(c,[(20,35),(9,25),(8,20),(18,23),(20,35)],'G');poly(c,[(20,28),(30,17),(33,20),(30,29)],'g');poly(c,[(20,47),(8,38),(11,34),(20,39)],'G')
    d=round(3*sin(t*pi));line(c,[(60,53),(59,32),(67,38+d)],'H',3);poly(c,[(59,35),(49,39),(48,47+d),(57,43+d)],'T');poly(c,[(66,37),(72,41+d),(71,50+d),(66,47+d)],'y')
    line(c,[(34,26),(43,38)],'R',3);poly(c,[(36,39),(46,42),(46,32)],'R');c.outline();return c


def frame_perfect(f,n):
    c=Canvas();t=f/n
    # A finished geometric mosaic contains every piece with no gaps or defects.
    c.rect(10,10,60,60,'H');c.rect(13,13,54,54,'L')
    for row in range(3):
        for col in range(3):
            x=15+col*17;y=15+row*17;c.rect(x,y,16,16,('B','G','P')[(row+col)%3]);poly(c,[(x,y),(x+8,y),(x,y+8)],'C' if (row+col)%3==0 else 'Y')
    d=round(2*sin(t*2*pi));line(c,[(28,40+d),(37,49+d),(54,29+d)],'W',6);line(c,[(28,40+d),(37,49+d),(54,29+d)],'G',3);c.outline();return c


def frame_same(f,n):
    c=Canvas();t=f/n
    # Two exactly matching patterned socks are shown side by side.
    for x in (10,47):
        poly(c,[(x,10),(x+18,10),(x+18,38),(x+27,43),(x+29,52),(x+25,59),(x+7,59),(x,51)],'B');c.rect(x,10,18,7,'Y');c.rect(x,23,18,5,'W');c.rect(x,34,18,5,'W');poly(c,[(x+18,38),(x+27,43),(x+29,52),(x+25,59),(x+16,59),(x+18,49)],'C')
    d=round(2*sin(t*2*pi));c.rect(32,65+d,16,3,'G');c.rect(32,71+d,16,3,'G');c.outline();return c


def frame_different(f,n):
    c=Canvas();t=f/n
    # One object differs visibly from its otherwise identical companions.
    for x,y in ((19,20),(60,20),(19,60)):
        poly(c,[(x-12,y),(x-8,y-9),(x-3,y-12),(x+5,y-12),(x+11,y-6),(x+12,y+4),(x+6,y+11),(x-5,y+11)],'B');c.rect(x-6,y-6,5,4,'C')
    poly(c,[(60,46),(74,72),(46,72)],'Y');poly(c,[(60,50),(67,65),(53,65)],'L')
    d=round(2*sin(t*2*pi));line(c,[(42-d,44-d),(76+d,44-d),(76+d,75+d),(42-d,75+d),(42-d,44-d)],'O',2);c.outline();return c


def frame_true(f,n):
    c=Canvas();t=f/n
    # A count of two apples agrees with the written numeral 2.
    for x in (22,58):
        poly(c,[(x,18),(x-8,14),(x-15,19),(x-15,29),(x-10,38),(x,43),(x+10,38),(x+15,29),(x+15,19),(x+8,14)],'R');c.rect(x-2,8,4,10,'H');c.rect(x+2,9,7,5,'G');c.rect(x-9,21,4,6,'M')
    line(c,[(14,55),(20,50),(27,50),(31,55),(31,59),(15,70),(31,70)],'D',4)
    d=round(2*sin(t*2*pi));line(c,[(44,60+d),(52,68+d),(68,50+d)],'G',5);c.outline();return c


def frame_false(f,n):
    c=Canvas();t=f/n
    # A count of three objects contradicts the displayed numeral 1.
    for x in (15,40,65):
        c.rect(x-9,17,18,23,'B');c.rect(x-6,20,12,17,'C');c.rect(x-4,17,8,3,'D')
    line(c,[(16,55),(23,49),(23,72)],'D',4);line(c,[(14,72),(32,72)],'D',3)
    d=round(2*sin(t*2*pi));line(c,[(48,51+d),(69,72+d)],'R',5);line(c,[(69,51+d),(48,72+d)],'R',5);c.outline();return c

COMPARISONS={
 'best':(frame_best,'The winning entry stands on the highest podium position with a gold trophy.'),
 'better':(frame_better,'An improved detailed drawing is contrasted with its rough earlier version.'),
 'worse':(frame_worse,'A healthy upright plant deteriorates into a wilted plant.'),
 'perfect':(frame_perfect,'A completed geometric mosaic has every piece fitting without gaps.'),
 'same':(frame_same,'Two exactly matching patterned socks are paired with an equality sign.'),
 'different':(frame_different,'One yellow triangle differs from three otherwise matching blue shapes.'),
 'true':(frame_true,'The numeral two correctly agrees with the count of two apples.'),
 'false':(frame_false,'The numeral one contradicts the visible count of three objects.'),
}
