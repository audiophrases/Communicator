"""Individual semantic scenes for objects, parts and indefinite references. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_item(f,n):
    c=Canvas();t=f/n
    # One individual product is selected from a shopping inventory.
    c.rect(6,7,68,66,'N');c.rect(9,10,62,60,'W');c.rect(9,10,62,8,'B')
    for i,y in enumerate((23,38,53)):
        c.rect(14,y,14,12,'L')
        if i==0:c.rect(18,y+2,6,9,'G')
        elif i==1:c.rect(17,y+2,8,8,'R');c.rect(19,y,3,3,'H')
        else:poly(c,[(17,y+3),(25,y+3),(27,y+10),(15,y+10)],'P')
        c.rect(33,y+2,24,3,'D');c.rect(33,y+8,17,2,'N');c.rect(61,y+3,6,6,'N')
    d=round(sin(t*2*pi));line(c,[(11,36-d),(69,36-d),(69,52+d),(11,52+d),(11,36-d)],'O',2);line(c,[(61,43),(63,46),(67,40)],'G',2);c.outline();return c


def frame_thing(f,n):
    c=Canvas();t=f/n
    # A hand holds an unfamiliar but tangible small thing.
    poly(c,[(9,55),(24,49),(39,50),(45,42),(51,42),(56,48),(67,46),(74,51),(72,62),(61,69),(33,73),(9,64)],'S');poly(c,[(9,61),(33,68),(61,64),(72,57),(72,62),(61,69),(33,73),(9,64)],'s')
    d=round(2*sin(t*2*pi));poly(c,[(29,14+d),(45,9+d),(56,20+d),(52,38+d),(39,47+d),(24,38+d),(21,25+d)],'P');poly(c,[(29,14+d),(45,9+d),(56,20+d),(39,27+d),(21,25+d)],'M');c.rect(34,31+d,9,7,'Y');c.rect(37,34+d,3,3,'D');c.outline();return c


def frame_part(f,n):
    c=Canvas();t=f/n
    # One component separates slightly from a recognizable assembled bicycle.
    for x in (19,60):
        pts=[(x+round(13*cos(i*pi/16)),53+round(13*sin(i*pi/16))) for i in range(33)];line(c,pts,'D',4);line(c,[(x-10,53),(x+10,53)],'N',1);line(c,[(x,43),(x,63)],'N',1)
    line(c,[(19,53),(32,30),(44,53),(19,53),(38,34),(55,34),(44,53),(60,53),(55,34),(52,23)],'B',3);line(c,[(52,23),(59,23)],'D',3);line(c,[(32,30),(32,24)],'D',2)
    d=round(8*sin(t*pi));c.rect(24,18-d,16,5,'R');line(c,[(32,23-d),(32,25)],'O',1);poly(c,[(8,14),(21,14),(21,9),(30,17),(21,25),(21,20),(8,20)],'O');c.outline();return c


def frame_piece(f,n):
    c=Canvas();t=f/n
    # A single broken piece of chocolate separates from a larger bar.
    c.rect(7,18,44,55,'H')
    for row in range(4):
        for col in range(3):
            if row==0 and col==2:continue
            x=9+col*14;y=20+row*13;c.rect(x,y,12,11,'T');c.rect(x+2,y+2,8,2,'L')
    c.rect(37,20,12,11,'D');d=round(5*sin(t*pi));c.rect(54+d,12-d,17,17,'H');c.rect(56+d,14-d,13,13,'T');c.rect(58+d,16-d,9,3,'L');line(c,[(50,30),(57,30)],'O',2);poly(c,[(55,25),(62,30),(55,35)],'O');c.outline();return c


def frame_something(f,n):
    c=Canvas();t=f/n
    # An unidentified object is present inside an opaque bag.
    poly(c,[(20,18),(60,18),(55,27),(68,53),(62,70),(18,70),(12,53),(25,27)],'T');c.rect(24,16,32,8,'H');line(c,[(20,26),(60,26)],'Y',3);poly(c,[(18,55),(24,43),(34,46),(44,38),(57,44),(62,60),(54,66),(23,66)],'H')
    d=round(2*sin(t*2*pi));line(c,[(30,40+d),(35,35+d),(45,35+d),(50,40+d),(50,47+d),(40,53+d),(40,57+d)],'L',3);c.rect(38,61+d,5,4,'L');c.outline();return c


def frame_anything(f,n):
    c=Canvas();t=f/n
    # A selection can be made from any of several unrelated alternatives.
    c.rect(5,12,70,43,'L');c.rect(7,14,20,39,'W');c.rect(30,14,20,39,'W');c.rect(53,14,20,39,'W')
    c.rect(12,26,10,17,'B');line(c,[(22,30),(25,30),(25,38),(22,38)],'B',2)
    poly(c,[(40,24),(34,20),(31,28),(33,39),(40,45),(47,39),(49,28),(46,20)],'R');c.rect(39,17,3,7,'H')
    c.rect(57,25,12,18,'P');c.rect(59,28,8,3,'W');c.rect(59,34,8,3,'W')
    x=17+23*min(2,int(t*3));line(c,[(x,57),(x,66)],'G',3);poly(c,[(x,55),(x-6,64),(x+6,64)],'G');c.outline();return c


def frame_everything(f,n):
    c=Canvas();t=f/n
    # All available possessions, not merely a subset, go into one large basket.
    for i,(x,col) in enumerate(((15,'R'),(31,'B'),(47,'G'),(63,'P'))):
        d=round(15*min(1,max(0,t*2-i*.12)));y=13+d;c.rect(x-6,y,12,13,col);c.rect(x-4,y+2,8,3,'L')
    poly(c,[(7,38),(73,38),(65,70),(15,70)],'T');poly(c,[(10,41),(70,41),(64,53),(16,53)],'H');c.rect(9,37,62,5,'Y');c.rect(15,57,50,3,'L');c.rect(16,65,48,3,'L')
    for x in range(22,62,10):line(c,[(x,53),(x,70)],'H',1)
    if t>.7:line(c,[(28,30),(36,37),(50,22)],'G',4)
    c.outline();return c


def frame_nothing(f,n):
    c=Canvas();t=f/n
    # An empty open box visibly contains no object.
    poly(c,[(12,29),(40,17),(68,29),(68,62),(40,75),(12,62)],'T');poly(c,[(12,29),(40,42),(40,75),(12,62)],'L');poly(c,[(40,42),(68,29),(68,62),(40,75)],'H');poly(c,[(12,29),(40,17),(68,29),(40,42)],'D');poly(c,[(15,29),(40,20),(65,29),(40,36)],'N')
    d=round(2*sin(t*2*pi));x,y=40,12+d;line(c,[(x+round(8*cos(i*pi/12)),y+round(8*sin(i*pi/12))) for i in range(25)],'R',2);line(c,[(35,7+d),(45,17+d)],'R',2);c.outline();return c

THINGS_SELECTION={
 'item':(frame_item,'One individual product is selected from a three-item shopping inventory.'),
 'thing':(frame_thing,'A hand holds an unfamiliar tangible small thing.'),
 'part':(frame_part,'A bicycle saddle is highlighted as one component of an assembled bicycle.'),
 'piece':(frame_piece,'One square of chocolate is separated from the larger bar.'),
 'something':(frame_something,'An opaque bag visibly contains an unidentified object.'),
 'anything':(frame_anything,'Any of three unrelated objects can be selected in turn.'),
 'everything':(frame_everything,'All four available possessions are gathered into a single basket.'),
 'nothing':(frame_nothing,'An open empty box contains no objects.'),
}
