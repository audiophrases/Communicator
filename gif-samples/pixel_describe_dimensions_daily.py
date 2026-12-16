"""Individually drawn dimensions, speed and everyday comparisons. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_tall(f,n):
    c=Canvas();t=f/n
    # Two people stand on the same baseline; the taller person's height is marked.
    c.rect(5,73,70,3,'N');c.rect(19,7,18,19,'E');c.rect(19,7,18,5,'h');c.rect(23,16,3,3,'K');c.rect(31,16,3,3,'K');c.rect(17,26,22,25,'B');c.rect(20,51,7,22,'D');c.rect(30,51,7,22,'D');line(c,[(18,28),(13,46)],'E',5);line(c,[(38,28),(43,46)],'E',5)
    c.rect(53,34,16,16,'S');c.rect(53,34,16,5,'A');c.rect(57,42,3,3,'K');c.rect(64,42,3,3,'K');c.rect(52,50,18,13,'G');c.rect(54,63,6,10,'D');c.rect(63,63,6,10,'D')
    d=round(2*sin(t*2*pi));line(c,[(8,70),(8,9+d)],'O',2);poly(c,[(3,14+d),(8,5+d),(13,14+d)],'O');line(c,[(8,73),(17,73)],'O',2);line(c,[(8,7+d),(17,7+d)],'O',2);c.outline();return c


def frame_short(f,n):
    c=Canvas();t=f/n
    # A short length of rope is contrasted with a much longer one.
    line(c,[(9,23),(24,17),(39,25),(54,17),(71,23)],'T',7);line(c,[(9,23),(24,17),(39,25),(54,17),(71,23)],'L',2)
    line(c,[(9,54),(21,48),(34,54)],'B',8);line(c,[(9,54),(21,48),(34,54)],'C',2)
    d=round(2*sin(t*2*pi));line(c,[(9,65+d),(34,65+d)],'O',2);line(c,[(9,59+d),(9,71+d)],'O',2);line(c,[(34,59+d),(34,71+d)],'O',2);c.outline();return c


def frame_large(f,n):
    c=Canvas();t=f/n
    # A large shipping carton dominates two smaller cartons, all on the same baseline.
    poly(c,[(6,25),(33,11),(60,25),(33,39)],'L');poly(c,[(6,25),(33,39),(33,73),(6,59)],'T');poly(c,[(33,39),(60,25),(60,59),(33,73)],'H');line(c,[(19,18),(46,32),(46,66)],'Y',4)
    poly(c,[(53,54),(64,49),(75,54),(64,60)],'L');poly(c,[(53,54),(64,60),(64,74),(53,68)],'T');poly(c,[(64,60),(75,54),(75,68),(64,74)],'H')
    d=round(2*sin(t*2*pi));line(c,[(5,19-d),(5,5-d),(20,5-d)],'O',2);line(c,[(47,5-d),(62,5-d),(62,19-d)],'O',2);c.outline();return c


def frame_fast(f,n):
    c=Canvas();t=f/n
    # A running cheetah has characteristic spots, a long tail and extended strides.
    c.rect(5,71,70,4,'G');d=round(7*sin(t*4*pi));poly(c,[(17,31),(28,25),(47,27),(57,33),(62,46),(47,51),(25,48),(15,40)],'Y');poly(c,[(54,30),(64,21),(71,25),(75,34),(68,41),(57,39)],'Y');c.rect(61,20,5,7,'T');c.rect(69,29,3,3,'K');line(c,[(16,34),(7,28),(4,16)],'Y',4)
    for x,y in ((24,32),(36,37),(43,30),(51,42),(29,44),(64,26)):c.rect(x,y,3,3,'H')
    line(c,[(23,46),(13+d,55),(9+d,65)],'Y',5);line(c,[(32,47),(37-d,58),(43-d,65)],'T',5);line(c,[(48,47),(58+d,56),(64+d,65)],'Y',5);line(c,[(55,44),(48-d,57),(43-d,63)],'T',5)
    for i,y in enumerate((15,24,52)):x=5+round((t*22+i*6)%15);line(c,[(x,y),(x+9,y)],'N',2)
    c.outline();return c


def frame_slow(f,n):
    c=Canvas();t=f/n
    # A snail advances gradually with a visible spiral shell and a trail.
    x=17+round(10*t);c.rect(5,69,70,4,'G');poly(c,[(x-9,59),(x+14,58),(x+31,47),(x+38,50),(x+39,61),(x+31,66),(x-9,66)],'G')
    for r,col in ((22,'H'),(19,'T')):poly(c,[(x+12+round(r*cos(i*pi/20)),39+round(r*sin(i*pi/20))) for i in range(40)],col)
    pts=[]
    for i in range(50):a=i*pi/12;r=16*(1-i/50);pts.append((x+12+round(r*cos(a)),39+round(r*sin(a))))
    line(c,pts,'H',3);line(c,[(x+32,50),(x+29,39)],'G',2);line(c,[(x+37,50),(x+40,39)],'G',2);c.rect(x+27,37,4,4,'D');c.rect(x+38,37,4,4,'D');c.rect(6,66,x-11,2,'C');c.outline();return c


def frame_easy(f,n):
    c=Canvas();t=f/n
    # A simple three-piece puzzle is completed without difficulty.
    c.rect(8,12,64,55,'N');c.rect(12,16,56,47,'L');c.rect(15,20,23,19,'B');c.rect(34,26,9,7,'B');c.rect(15,42,23,17,'G');c.rect(24,38,7,8,'G');c.rect(42,43,23,16,'P');c.rect(38,48,8,7,'P')
    d=round(12*(1-min(1,t*1.6)));c.rect(44,20-d,21,19,'Y');c.rect(41,26-d,8,7,'Y');c.rect(50,36-d,7,7,'Y')
    if t>.7:line(c,[(51,30),(55,34),(62,25)],'D',2)
    c.outline();return c


def frame_difficult(f,n):
    c=Canvas();t=f/n
    # A complex maze contains multiple dead ends and a hesitant route marker.
    c.rect(5,5,70,70,'L')
    for pts in ([(8,8),(8,72),(72,72),(72,8),(20,8)],[(20,8),(20,24),(36,24),(36,42),(52,42),(52,25),(64,25)],[(8,35),(25,35),(25,60),(43,60),(43,50)],[(36,8),(36,15),(60,15),(60,36),(72,36)],[(8,51),(16,51),(16,65)],[(52,72),(52,55),(64,55),(64,45)]):line(c,pts,'D',3)
    pts=[(13,13),(13,19),(13,28),(30,28),(30,42),(30,51),(30,42),(30,28),(13,28)];i=min(8,int(t*9));x,y=pts[i];c.rect(x-3,y-3,6,6,'R');c.rect(67,63,3,5,'G');c.outline();return c


def frame_hard(f,n):
    c=Canvas();t=f/n
    # Physical hardness: a mallet strikes a solid stone without deforming it.
    poly(c,[(12,45),(20,33),(43,30),(56,39),(61,56),(49,68),(16,68),(7,57)],'N');poly(c,[(20,33),(43,30),(56,39),(42,49),(18,48)],'W');poly(c,[(42,49),(56,39),(61,56),(49,68),(39,63)],'D');line(c,[(16,57),(34,59)],'D',2)
    d=round(12*(.5+.5*cos(t*2*pi)));line(c,[(52,21-d),(72,45-d)],'H',7);poly(c,[(38,14-d//2),(48,6-d//2),(64,23-d//2),(54,33-d//2)],'D');line(c,[(42,14-d//2),(48,9-d//2)],'N',3)
    if .4<t<.7:line(c,[(51,35),(54,28)],'O',2);line(c,[(60,38),(67,32)],'O',2)
    c.outline();return c

DAILY_DIMENSIONS={
 'tall':(frame_tall,'Two people stand on the same baseline, with the taller figure highlighted.'),
 'short':(frame_short,'A short rope is contrasted with a substantially longer rope.'),
 'large':(frame_large,'A large carton dominates a smaller carton beside it.'),
 'fast':(frame_fast,'A spotted cheetah runs rapidly with extended strides.'),
 'slow':(frame_slow,'A snail gradually moves forward, leaving a visible trail.'),
 'easy':(frame_easy,'A simple puzzle is completed without difficulty.'),
 'difficult':(frame_difficult,'A complex maze presents multiple dead ends and a hesitant route.'),
 'hard':(frame_hard,'A solid stone resists deformation when struck, representing physical hardness.'),
}
