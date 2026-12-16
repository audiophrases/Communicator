"""Individually drawn bakery products and cereal foods. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bread(f,n):
    c=Canvas();t=f/n
    # A crusty loaf with diagonal scoring and a freshly cut slice.
    poly(c,[(5,32),(12,20),(25,13),(47,11),(65,17),(73,28),(73,44),(62,55),(16,55),(5,47)],'T')
    poly(c,[(5,38),(19,45),(55,44),(73,34),(73,44),(62,55),(16,55),(5,47)],'H')
    for x,y in ((20,20),(36,17),(52,18)):line(c,[(x,y),(x-5,y+7),(x-4,y+12)],'L',4)
    d=round(4*min(1,t*1.7));x=30+d
    poly(c,[(x,44),(x-5,37),(x-2,29),(x+8,25),(x+27,25),(x+37,30),(x+40,38),(x+34,44),(x+34,71),(x,71)],'H')
    poly(c,[(x+4,42),(x-1,36),(x+4,30),(x+29,30),(x+35,36),(x+30,42),(x+30,66),(x+4,66)],'L')
    for xx,yy in ((8,46),(21,39),(25,55),(11,60),(19,48)):c.rect(x+xx,yy,3,3,'T')
    c.outline();return c


def frame_toast(f,n):
    c=Canvas();t=f/n
    # A slice of browned toast emerges from a toaster.
    y=28-round(20*min(1,t*1.8))
    poly(c,[(23,y+13),(17,y+7),(20,y),(30,y-3),(48,y-3),(58,y+1),(61,y+9),(55,y+14),(55,y+39),(23,y+39)],'H')
    poly(c,[(27,y+12),(22,y+6),(28,y+1),(50,y+1),(56,y+6),(51,y+12),(51,y+35),(27,y+35)],'T')
    for x,dy in ((29,8),(41,5),(47,18),(33,23)):c.rect(x,y+dy,5,4,'o')
    poly(c,[(10,38),(19,30),(61,30),(71,38),(71,67),(63,73),(17,73),(10,67)],'N');c.rect(14,39,53,25,'C');c.rect(20,33,40,4,'D');c.rect(21,35,38,3,'H')
    c.rect(66,47,10,5,'D');c.rect(19,48,5,11,'W');c.rect(52,56,8,7,'D');c.rect(54,58,4,3,'G')
    c.outline();return c


def frame_biscuit(f,n):
    c=Canvas();t=f/n
    for x,y,r in ((28,28,21),(51,53,22)):
        poly(c,[(x+round((r-(i%2))*cos(i*pi/16)),y+round((r-(i%2))*sin(i*pi/16))) for i in range(32)],'T')
        poly(c,[(x+round((r-4)*cos(i*pi/16)),y+round((r-4)*sin(i*pi/16))) for i in range(32)],'Y')
        for dx,dy in ((-8,-7),(4,-10),(10,1),(-10,6),(0,9),(1,-1)):c.rect(x+dx,y+dy,5,4,'H');c.rect(x+dx+1,y+dy,2,1,'T')
    for i,(x,y) in enumerate(((15,59),(21,65),(12,70))):
        d=round(2*sin(t*2*pi+i));c.rect(x,y+d,3+i%2,3,'T')
    c.outline();return c


def frame_cake(f,n):
    c=Canvas();t=f/n
    # A decorated layer cake with one wedge removed and served separately.
    poly(c,[(5,32),(12,22),(29,17),(47,18),(60,25),(63,35),(63,57),(51,65),(23,67),(7,59)],'T')
    poly(c,[(5,32),(12,22),(29,17),(47,18),(60,25),(63,35),(47,43),(23,43)],'M')
    c.rect(8,44,43,5,'W');c.rect(9,53,42,5,'M');poly(c,[(38,34),(62,26),(62,57),(38,63)],'L');poly(c,[(38,34),(62,26),(62,33),(38,42)],'M');poly(c,[(38,49),(62,41),(62,47),(38,55)],'R')
    d=round(5*min(1,t*1.7));x=48+d;poly(c,[(x,50),(x+20,43),(x+22,65),(x+3,73)],'L');poly(c,[(x,50),(x+20,43),(x+21,49),(x+1,56)],'M');line(c,[(x+2,61),(x+21,54)],'R',4)
    for x,y in ((18,26),(32,23),(46,27)):c.rect(x,y,7,5,'R');c.rect(x+2,y-2,4,2,'G')
    c.outline();return c


def frame_flour(f,n):
    c=Canvas();t=f/n
    # A paper bag of flour beside a mound of fine white powder.
    poly(c,[(13,7),(48,7),(44,18),(48,35),(52,66),(45,73),(10,73),(5,65),(8,35),(15,18)],'T');c.rect(14,7,33,6,'H');c.rect(12,27,34,32,'W')
    line(c,[(28,52),(28,33)],'y',2)
    for i in range(4):y=34+i*4;poly(c,[(28,y+4),(22,y),(22,y-3),(28,y)],'Y');poly(c,[(28,y+4),(34,y),(34,y-3),(28,y)],'Y')
    poly(c,[(34,68),(41,60),(47,50),(54,45),(60,52),(65,61),(75,69),(65,74),(43,74)],'N');poly(c,[(38,68),(48,55),(54,48),(61,59),(70,69),(58,72),(44,71)],'W')
    for i in range(4):x=49+i*6;y=31+int((t*15+i*4)%15);c.rect(x,y,2,2,'W');c.rect(x+2,y+2,1,1,'N')
    c.outline();return c


def frame_cereal(f,n):
    c=Canvas();t=f/n
    # Breakfast cereal flakes float in milk inside a bowl.
    poly(c,[(6,37),(18,28),(40,25),(62,28),(74,37),(70,56),(59,69),(21,69),(10,56)],'B')
    poly(c,[(9,37),(20,30),(40,28),(60,30),(71,37),(61,45),(19,45)],'W')
    for i,(x,y) in enumerate(((18,36),(29,32),(40,38),(52,33),(62,37),(31,41),(53,41))):
        d=round(sin(t*2*pi+i));poly(c,[(x-4,y+d),(x-2,y-3+d),(x+4,y-2+d),(x+5,y+2+d),(x,y+4+d)],'T');c.rect(x-1,y-1+d,3,2,'Y')
    poly(c,[(6,40),(20,48),(60,48),(74,40),(70,56),(59,69),(21,69),(10,56)],'B');c.rect(12,48,5,8,'C');c.rect(25,65,30,4,'b')
    line(c,[(48,37),(69,8)],'N',6);line(c,[(50,34),(70,7)],'W',2);c.outline();return c


def frame_rice(f,n):
    c=Canvas();t=f/n
    # Distinct elongated white rice grains fill a small serving bowl.
    poly(c,[(7,44),(15,36),(28,35),(32,25),(44,19),(55,29),(65,35),(73,44),(66,62),(54,72),(26,72),(14,62)],'N')
    poly(c,[(12,42),(27,37),(32,27),(44,22),(53,31),(67,38),(68,45),(40,52),(18,47)],'W')
    for i,(x,y) in enumerate(((27,38),(35,30),(43,25),(50,34),(57,39),(20,43),(31,44),(43,38),(49,45),(60,44))):
        line(c,[(x-3,y+1),(x+3,y-2)],'T',1);c.rect(x,y-2,4,2,'L')
    poly(c,[(7,45),(27,53),(53,53),(73,45),(66,62),(54,72),(26,72),(14,62)],'G');c.rect(15,54,5,8,'C');c.rect(26,68,28,4,'g')
    for i,x in enumerate((33,43,53)):
        d=round(4*sin(t*2*pi+i));line(c,[(x,18+d),(x-3,13+d),(x+1,7+d)],'N',2)
    c.outline();return c


def frame_pasta(f,n):
    c=Canvas();t=f/n
    # A serving of spaghetti is recognizable through long strands and a twirling fork.
    poly(c,[(6,38),(17,30),(63,30),(74,38),(72,57),(59,69),(21,69),(8,57)],'N');poly(c,[(10,39),(21,33),(59,33),(70,39),(62,54),(18,54)],'W')
    for i in range(9):
        x=15+i*6;pts=[(x+round(5*sin(j*.8+i)),38+j*2) for j in range(9)];line(c,pts,'Y',3);line(c,[(x,40),(x+3,45)],'T',1)
    poly(c,[(25,42),(34,35),(48,35),(58,43),(49,50),(34,49)],'R');c.rect(38,39,5,4,'G');c.rect(48,44,4,3,'G')
    d=round(3*sin(t*2*pi));line(c,[(49+d,30),(67,5)],'D',5);line(c,[(50+d,28),(67,5)],'N',2)
    for i in range(3):line(c,[(45+d+i*3,27),(40+d+i*3,36)],'N',2)
    for i in range(3):line(c,[(39+d,30+i*3),(51+d,30+i*3)],'Y',2)
    c.outline();return c

FOOD_BAKERY={
 'bread':(frame_bread,'A crusty scored loaf beside a slice with visible bread crumb.'),
 'toast':(frame_toast,'A browned slice of toast rises from a toaster.'),
 'biscuit':(frame_biscuit,'Two baked biscuits have crisp golden edges and chocolate chips.'),
 'cake':(frame_cake,'A decorated layer cake has a wedge cut and served separately.'),
 'flour':(frame_flour,'A paper bag marked with a wheat motif stands beside fine white flour.'),
 'cereal':(frame_cereal,'Breakfast cereal flakes float in a bowl of milk.'),
 'rice':(frame_rice,'A serving bowl contains elongated cooked rice grains.'),
 'pasta':(frame_pasta,'Long spaghetti strands are served on a plate with sauce and a twirling fork.'),
}
