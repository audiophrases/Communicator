"""Word-specific comparative, directional and evaluative scenes; visual review deferred."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_direct(f,n):
    c=Canvas();t=f/n
    # A straight route connects two towns, contrasted with a winding alternative.
    for x in (9,57):
        c.rect(x,28,15,20,'T');poly(c,[(x-3,28),(x+7,17),(x+18,28)],'R');c.rect(x+5,37,5,11,'D')
    line(c,[(24,49),(28,66),(49,66),(55,49)],'N',3)
    line(c,[(24,37),(56,37)],'G',5)
    x=26+round(21*t);poly(c,[(x,32),(x+8,37),(x,42)],'Y')
    c.outline();return c


def frame_directly(f,n):
    c=Canvas();t=f/n
    # A letter travels from the sender's hand to the recipient without intermediaries.
    poly(c,[(4,20),(13,20),(23,29),(26,39),(19,44),(12,37),(4,37)],'S')
    poly(c,[(76,42),(67,42),(57,49),(54,59),(61,64),(68,57),(76,57)],'E')
    line(c,[(23,28),(58,51)],'G',3)
    x=19+round(29*t);y=23+round(21*t)
    c.rect(x,y,21,15,'W');line(c,[(x+1,y+1),(x+10,y+8),(x+19,y+1)],'N',2)
    c.outline();return c


def frame_differently(f,n):
    c=Canvas();t=f/n
    # Two distinct folding methods turn the same sheet into two different objects.
    c.rect(6,7,26,17,'W');c.rect(48,7,26,17,'W')
    line(c,[(19,25),(19,39)],'O',3);line(c,[(61,25),(61,39)],'O',3)
    poly(c,[(15,34),(23,34),(19,40)],'O');poly(c,[(57,34),(65,34),(61,40)],'O')
    d=round(4*sin(t*2*pi))
    poly(c,[(4,47),(19,41-d),(35,47),(25,57),(8,62)],'C')
    line(c,[(19,41-d),(18,54),(8,62)],'c',2)
    poly(c,[(44,53),(51,45),(60,50),(69,45),(76,53),(68,66),(52,66)],'W')
    poly(c,[(60,50),(60,63),(52,66)],'N')
    c.outline();return c


def frame_fair(f,n):
    c=Canvas();t=f/n
    # Equal portions are distributed to two people.
    for x,col in ((19,'B'),(61,'P')):
        poly(c,[(x-8,8),(x+8,8),(x+12,15),(x+12,25),(x+5,32),(x-5,32),(x-12,25),(x-12,15)],'S')
        c.rect(x-9,8,18,6,'H');c.rect(x-5,20,3,3,'K');c.rect(x+3,20,3,3,'K');c.rect(x-11,32,22,12,col)
        poly(c,[(x-15,59),(x+15,59),(x+11,68),(x-11,68)],'W')
    d=round(10*min(1,t*2))
    for x in (13,24,55,66):
        poly(c,[(x-4,44+d),(x+4,44+d),(x+5,49+d),(x,55+d),(x-5,49+d)],'R')
        c.rect(x,42+d,2,4,'G')
    c.outline();return c


def frame_brilliant(f,n):
    c=Canvas();t=f/n
    # A faceted gemstone throws bright reflections in several directions.
    poly(c,[(9,31),(23,16),(57,16),(71,31),(40,71)],'C')
    poly(c,[(23,16),(30,31),(9,31)],'W');poly(c,[(23,16),(40,16),(30,31)],'B')
    poly(c,[(40,16),(57,16),(50,31)],'W');poly(c,[(57,16),(71,31),(50,31)],'C')
    poly(c,[(30,31),(50,31),(40,71)],'W');poly(c,[(9,31),(30,31),(40,71)],'c');poly(c,[(50,31),(71,31),(40,71)],'B')
    for x,y,p in ((9,11,0),(69,10,2),(66,59,4)):
        r=4+round(3*sin(t*2*pi+p));line(c,[(x-r,y),(x+r,y)],'Y',2);line(c,[(x,y-r),(x,y+r)],'Y',2)
    c.outline();return c


def frame_excellent(f,n):
    c=Canvas();t=f/n
    # A piece of work receives the highest possible assessment.
    c.rect(12,6,56,68,'W');c.rect(18,13,44,4,'B')
    for y in (23,32,41):
        c.rect(18,y,27,3,'N');line(c,[(49,y),(53,y+4),(61,y-3)],'G',2)
    d=round(2*sin(t*2*pi))
    pts=[]
    for i in range(10):
        a=-pi/2+i*pi/5;r=16+d if i%2==0 else 7
        pts.append((40+round(r*cos(a)),56+round(r*sin(a))))
    poly(c,pts,'Y');c.rect(35,51,5,5,'L');c.outline();return c


def frame_classical(f,n):
    c=Canvas();t=f/n
    # An orchestral violin and a moving bow represent classical music.
    poly(c,[(12,45),(20,38),(28,40),(31,31),(39,27),(47,30),(50,38),(45,46),(48,55),(42,66),(30,70),(20,67),(15,59),(19,52)],'T')
    line(c,[(37,38),(53,16),(58,9)],'H',8);c.rect(53,5,10,8,'t')
    line(c,[(29,58),(57,11)],'W',1);line(c,[(33,60),(59,12)],'N',1)
    line(c,[(24,50),(27,43)],'K',2);line(c,[(38,58),(41,51)],'K',2)
    d=round(7*sin(t*2*pi));line(c,[(10+d,15),(67+d,54)],'D',3);line(c,[(12+d,19),(66+d,57)],'W',1)
    c.outline();return c


CONTRAST={
 'direct':(frame_direct,'A straight route between two buildings is contrasted with a longer winding alternative.'),
 'directly':(frame_directly,'A letter moves straight from the sender to the recipient without an intermediary.'),
 'differently':(frame_differently,'Identical sheets of paper are folded in two distinct ways to form different objects.'),
 'fair':(frame_fair,'Two people receive equal portions, illustrating equitable distribution.'),
 'brilliant':(frame_brilliant,'A faceted gemstone reflects brilliant flashes of light.'),
 'excellent':(frame_excellent,'A completed assignment earns positive marks and a large gold star.'),
 'classical':(frame_classical,'A bow moves across an orchestral violin, representing the classical-music sense.'),
}
