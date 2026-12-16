"""Individually authored knowledge and intellectual ability scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_knowledge(f,n):
    c=Canvas();t=f/n
    # A head contains interconnected acquired knowledge from several subject areas.
    poly(c,[(20,10),(43,5),(62,15),(68,31),(63,46),(54,53),(54,72),(27,72),(27,53),(17,45),(12,30)],'S');c.rect(53,34,5,4,'K');poly(c,[(63,30),(74,42),(63,46)],'S')
    c.rect(23,18,31,26,'L')
    for i,(x,y,col) in enumerate(((29,25,'B'),(46,25,'G'),(37,38,'P'))):
        c.rect(x-4,y-4,9,9,col)
        if t>.15+i*.13:line(c,[(x,y),(37,31)],'D',2)
    c.rect(34,28,7,7,'Y');c.rect(23,67,34,7,'B')
    d=round(2*sin(t*2*pi));line(c,[(8,8),(8,18+d)],'O',2);line(c,[(3,13),(13,13)],'O',2)
    c.outline();return c


def frame_intelligence(f,n):
    c=Canvas();t=f/n
    # A brain recognizes a pattern and connects its elements to solve a problem.
    poly(c,[(11,25),(11,17),(19,10),(29,10),(35,5),(46,5),(52,10),(62,10),(69,17),(69,25),(75,33),(72,45),(63,51),(52,51),(46,56),(34,56),(28,51),(17,51),(8,43),(5,33)],'M')
    line(c,[(40,9),(40,53)],'m',2);line(c,[(20,15),(20,23),(30,28),(24,38),(29,48)],'m',3);line(c,[(60,15),(60,23),(50,28),(56,38),(51,48)],'m',3)
    for i,(x,y) in enumerate(((22,22),(40,18),(57,30),(40,43),(21,39))):
        if i<=int(t*5):c.rect(x-2,y-2,5,5,'Y');line(c,[(x,y),(40,31)],'Y',1)
    for i,x in enumerate((16,33,50)):c.rect(x,64,14,9,('B','G','B')[i])
    if t>.6:line(c,[(56,60),(62,64),(73,54)],'G',3)
    c.outline();return c


def frame_intelligent(f,n):
    c=Canvas();t=f/n
    # A person reasons through a shape sequence to find the missing element.
    c.rect(7,8,24,24,'E');c.rect(7,8,24,6,'h');c.rect(12,21,4,4,'K');c.rect(24,21,4,4,'K');c.rect(5,32,28,39,'G')
    c.rect(39,7,36,55,'W');c.rect(44,13,10,10,'B');poly(c,[(60,23),(65,12),(71,23)],'R');c.rect(44,29,10,10,'B');c.rect(59,29,13,13,'N');c.rect(61,31,9,9,'W')
    if t>.48:poly(c,[(61,39),(66,30),(71,39)],'R')
    d=round(4*sin(t*2*pi));line(c,[(28,40),(38,45),(48,38+d)],'E',5)
    if t>.7:line(c,[(46,50),(51,55),(64,45)],'G',3)
    c.outline();return c


def frame_clever(f,n):
    c=Canvas();t=f/n
    # A clever person uses a simple tool to retrieve an otherwise unreachable object.
    c.rect(6,7,20,20,'S');c.rect(6,7,20,6,'A');c.rect(18,18,4,4,'K');c.rect(4,27,24,28,'P');line(c,[(11,55),(11,72)],'D',5);line(c,[(22,55),(22,72)],'D',5)
    c.rect(33,38,10,36,'T');c.rect(44,64,31,10,'T')
    d=round(12*min(1,t*1.7));x=66-d;c.rect(x-5,52,10,11,'Y')
    line(c,[(24,36),(31,31),(39,25)],'S',5);line(c,[(38,25),(x+6,25),(x+6,58),(x,58)],'H',3)
    if t>.6:line(c,[(11,22),(16,25),(21,22)],'K',1)
    c.outline();return c


def frame_idea(f,n):
    c=Canvas();t=f/n
    # A person's thought becomes a recognizable lightbulb idea.
    poly(c,[(20,39),(43,39),(53,48),(53,62),(44,72),(19,72),(10,62),(10,48)],'E');c.rect(15,39,33,7,'h');c.rect(23,53,4,4,'K');c.rect(39,53,4,4,'K');line(c,[(25,65),(32,68),(39,65)],'K',2)
    c.rect(40,34,5,5,'N');c.rect(47,28,6,6,'N')
    col='Y' if t>.23 else 'N';poly(c,[(50,7),(64,7),(72,15),(72,25),(65,32),(65,37),(50,37),(50,32),(43,25),(43,15)],col);c.rect(50,35,15,7,'D');c.rect(54,42,7,3,'N')
    line(c,[(53,33),(53,23),(62,23),(62,33)],'y',2)
    if t>.23:
        d=round(2*sin(t*2*pi));line(c,[(57,1),(57,5)],'O',2);line(c,[(35-d,14),(40,17)],'O',2);line(c,[(74,12),(78,8-d)],'O',2)
    c.outline();return c


def frame_invent(f,n):
    c=Canvas();t=f/n
    # An inventor combines separately designed parts into a new mechanical device.
    c.rect(5,6,32,28,'B');c.rect(8,9,26,22,'W');line(c,[(12,25),(12,15),(29,15),(29,25),(12,25)],'B',2);c.rect(16,12,10,3,'B')
    c.rect(7,41,20,20,'E');c.rect(7,41,20,6,'h');c.rect(19,52,4,4,'K');c.rect(5,61,24,14,'G')
    c.rect(39,52,35,21,'N');c.rect(43,56,27,13,'B');c.rect(47,60,6,6,'R');c.rect(60,60,6,6,'G')
    d=round(18*(1-min(1,t*1.7)));c.rect(46,42-d,21,10,'C');c.rect(51,37-d,11,5,'D');line(c,[(27,64),(35,53),(47,47-d)],'E',5)
    if t>.65:c.rect(54,43,5,5,'Y')
    c.outline();return c


def frame_invention(f,n):
    c=Canvas();t=f/n
    # A newly assembled mechanical device has a blueprint and visible functioning gears.
    c.rect(5,7,26,33,'B');c.rect(8,10,20,27,'b');line(c,[(11,29),(11,18),(24,18),(24,29),(11,29)],'W',1);c.rect(15,14,6,4,'W');c.rect(14,32,11,2,'W')
    c.rect(35,12,39,60,'N');c.rect(39,16,31,44,'C')
    for x,y,r,sgn in ((49,30,9,1),(60,45,8,-1)):
        pts=[]
        for i in range(32):a=i*pi/16+sgn*t*2*pi;rr=r if i%4 in (0,1) else r-3;pts.append((x+round(rr*cos(a)),y+round(rr*sin(a))))
        poly(c,pts,'T');c.rect(x-2,y-2,5,5,'D')
    c.rect(43,64,7,4,'G');c.rect(58,64,7,4,'R');c.rect(10,48,14,19,'Y');line(c,[(12,67),(22,67)],'D',2)
    c.outline();return c


def frame_educated(f,n):
    c=Canvas();t=f/n
    # An adult with completed studies has a certificate and readily uses books.
    c.rect(9,8,29,27,'S');c.rect(9,8,29,7,'H');c.rect(14,20,9,7,'D');c.rect(27,20,9,7,'D');c.rect(23,22,4,2,'D');c.rect(16,22,5,3,'L');c.rect(29,22,5,3,'L');c.rect(7,35,33,38,'P')
    c.rect(47,5,28,28,'T');c.rect(50,8,22,22,'W');c.rect(54,12,14,3,'B');c.rect(54,18,12,2,'N');c.rect(62,23,6,5,'Y')
    poly(c,[(24,46),(48,50),(72,46),(72,68),(48,74),(24,68)],'W');line(c,[(48,50),(48,74)],'N',2)
    for y in (55,61,65):c.rect(29,y,14,2,'N');c.rect(53,y,14,2,'D')
    d=round(3*sin(t*2*pi));poly(c,[(48,50),(48+d,47),(65+d,42),(65+d,62),(48,74)],'W');line(c,[(52+d,52),(61+d,49)],'N',1)
    c.outline();return c

SCHOOL_KNOWLEDGE={
 'knowledge':(frame_knowledge,'Acquired knowledge from several areas forms an interconnected network inside a head.'),
 'intelligence':(frame_intelligence,'A brain connects information to recognize and solve a pattern.'),
 'intelligent':(frame_intelligent,'A person reasons through a shape sequence to find the missing element.'),
 'clever':(frame_clever,'A person cleverly uses a tool to retrieve an otherwise unreachable object.'),
 'idea':(frame_idea,'A person has a new thought represented by a lit lightbulb.'),
 'invent':(frame_invent,'An inventor combines designed components into a new device.'),
 'invention':(frame_invention,'A newly constructed mechanical device functions beside its blueprint.'),
 'educated':(frame_educated,'An adult with completed studies uses books and displays a qualification.'),
}
