"""Individually drawn meat, fish and prepared foods. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_beef(f,n):
    c=Canvas();t=f/n
    # A cooked beef steak with a fat edge and diagonal grill marks.
    poly(c,[(6,29),(15,17),(33,12),(50,15),(66,27),(74,41),(70,56),(59,68),(41,72),(25,66),(18,54),(7,45)],'T')
    poly(c,[(10,30),(19,21),(34,17),(49,20),(62,30),(69,42),(65,53),(56,62),(42,66),(29,60),(22,49),(11,43)],'r')
    poly(c,[(15,29),(23,23),(34,21),(48,24),(59,33),(64,44),(58,54),(44,60),(32,54),(25,45),(14,39)],'R')
    for x,y in ((18,32),(30,24),(35,38),(46,31),(49,47)):line(c,[(x,y),(x+10,y+13)],'H',3)
    line(c,[(28,56),(36,48),(43,49)],'L',2);line(c,[(52,29),(49,36),(58,43)],'T',2)
    for i,x in enumerate((25,44,58)):
        d=round(3*sin(t*2*pi+i));line(c,[(x,13+d),(x-3,8+d),(x+1,3+d)],'N',2)
    c.outline();return c


def frame_chicken(f,n):
    c=Canvas();t=f/n
    # A roasted chicken drumstick, with browned skin and an exposed bone.
    poly(c,[(8,20),(17,11),(34,9),(47,15),(55,27),(53,40),(44,52),(31,58),(18,52),(8,40)],'O')
    poly(c,[(13,37),(25,47),(39,44),(51,28),(55,27),(53,40),(44,52),(31,58),(18,52),(8,40)],'o')
    line(c,[(17,20),(25,15),(35,15)],'L',4);line(c,[(23,33),(31,27),(38,29)],'H',2);c.rect(36,38,5,4,'T')
    poly(c,[(41,47),(49,42),(64,57),(70,54),(76,59),(75,64),(70,67),(70,73),(64,76),(59,73),(59,67)],'L');line(c,[(49,49),(64,64)],'T',3)
    for i,x in enumerate((19,34,47)):
        d=round(3*sin(t*2*pi+i));line(c,[(x,8+d),(x-3,4+d)],'N',2)
    c.outline();return c


def frame_fish(f,n):
    c=Canvas();t=f/n
    # A whole fish is displayed on a plate, with clear fins, scales and gills.
    poly(c,[(5,40),(12,23),(28,14),(51,14),(67,24),(75,40),(67,56),(51,66),(28,66),(12,57)],'N');poly(c,[(9,40),(16,27),(30,18),(50,18),(64,27),(71,40),(64,53),(50,62),(30,62),(16,53)],'W')
    d=round(3*sin(t*2*pi));poly(c,[(54,37),(69,25+d),(67,40),(69,55-d),(54,45)],'B')
    poly(c,[(12,40),(23,28),(39,25),(53,31),(59,40),(53,49),(39,55),(23,52)],'C');poly(c,[(12,40),(23,44),(39,46),(53,43),(59,40),(53,49),(39,55),(23,52)],'B')
    poly(c,[(29,28),(37,19),(45,27)],'B');poly(c,[(35,51),(42,60),(47,52)],'b');c.rect(20,35,5,5,'K');c.rect(20,35,2,2,'W');line(c,[(29,30),(32,40),(29,48)],'D',2)
    for x,y in ((37,33),(45,37),(38,44)):line(c,[(x,y),(x+3,y+3),(x,y+6)],'W',1)
    c.outline();return c


def frame_meat(f,n):
    c=Canvas();t=f/n
    # A butcher's tray displays distinct cuts of meat rather than one particular animal.
    c.rect(5,8,70,64,'N');c.rect(9,12,62,56,'W')
    poly(c,[(12,24),(21,16),(35,19),(41,28),(36,39),(23,40),(13,35)],'r');line(c,[(15,24),(23,20),(33,24)],'L',3);line(c,[(23,26),(28,34)],'T',2)
    poly(c,[(48,17),(58,14),(67,21),(67,33),(60,42),(50,39),(45,29)],'O');line(c,[(62,37),(69,46)],'L',5)
    for i in range(3):
        x=15+i*15;y=49+round(sin(t*2*pi+i));poly(c,[(x,y),(x+9,y-4),(x+17,y+2),(x+17,y+8),(x+7,y+12),(x,y+7)],'R');line(c,[(x+3,y+2),(x+12,y+5)],'L',2)
    c.outline();return c


def frame_pizza(f,n):
    c=Canvas();t=f/n
    # A round pizza with melted cheese, toppings and a separated triangular slice.
    x,y=36,41
    for r,col in ((31,'T'),(26,'R'),(23,'Y')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    for xx,yy in ((20,26),(37,20),(16,43),(30,51),(45,58),(48,31)):
        poly(c,[(xx+round(5*cos(i*pi/8)),yy+round(5*sin(i*pi/8))) for i in range(16)],'r');c.rect(xx-2,yy-2,3,2,'R')
    for xx,yy in ((29,30),(22,55),(39,38)):c.rect(xx,yy,5,3,'G')
    poly(c,[(36,41),(63,25),(68,47)],'W')
    d=round(7*min(1,t*1.7));poly(c,[(39+d,41),(65+d,25),(70+d,47)],'T');poly(c,[(43+d,41),(63+d,30),(66+d,44)],'Y');c.rect(58+d,35,6,6,'r')
    c.outline();return c


def frame_sandwich(f,n):
    c=Canvas();t=f/n
    # Two triangular bread slices enclose lettuce, tomato and cheese.
    poly(c,[(7,44),(36,14),(71,44),(68,68),(15,68)],'T');poly(c,[(9,44),(36,17),(69,44),(36,52)],'L')
    poly(c,[(10,47),(16,44),(24,49),(32,46),(40,51),(48,46),(56,50),(66,45),(72,50),(66,56),(14,56)],'G');c.rect(16,54,51,6,'R');poly(c,[(15,59),(67,59),(60,66),(42,62),(31,68)],'Y');c.rect(15,66,52,5,'H')
    d=round(4*sin(t*2*pi));poly(c,[(7,36-d),(36,7-d),(72,36-d),(67,47-d),(14,47-d)],'H');poly(c,[(12,36-d),(36,12-d),(67,36-d),(63,42-d),(17,42-d)],'L')
    for x,y in ((24,32),(37,23),(48,34)):c.rect(x,y-d,3,3,'T')
    c.outline();return c


def frame_salad(f,n):
    c=Canvas();t=f/n
    # A bowl of mixed salad contains distinct lettuce, tomato and cucumber pieces.
    poly(c,[(6,41),(17,30),(63,30),(74,41),(68,61),(55,72),(25,72),(12,61)],'N')
    poly(c,[(9,40),(12,29),(20,26),(18,16),(29,12),(39,21),(47,13),(57,18),(57,28),(68,26),(72,41),(61,51),(20,51)],'G')
    for x,y in ((24,30),(43,29),(57,38),(34,44)):
        poly(c,[(x-7,y-5),(x+4,y-8),(x+8,y),(x+4,y+7),(x-6,y+5)],'R');line(c,[(x-3,y),(x+4,y-3)],'L',2)
    for x,y in ((29,19),(51,23),(17,40)):
        poly(c,[(x+round(7*cos(i*pi/8)),y+round(6*sin(i*pi/8))) for i in range(16)],'g');c.rect(x-4,y-3,8,6,'L');c.rect(x-1,y-1,2,2,'Y')
    poly(c,[(6,43),(21,51),(59,51),(74,43),(68,61),(55,72),(25,72),(12,61)],'B');c.rect(15,53,5,8,'C')
    d=round(3*sin(t*2*pi));line(c,[(53+d,32),(71,5)],'T',6);line(c,[(53+d,32),(71,5)],'H',2);c.outline();return c


def frame_soup(f,n):
    c=Canvas();t=f/n
    # A steaming bowl contains liquid broth and small vegetable pieces.
    poly(c,[(5,39),(16,29),(64,29),(75,39),(70,57),(57,70),(23,70),(10,57)],'N');poly(c,[(9,39),(20,32),(60,32),(71,39),(62,48),(18,48)],'O')
    for i,(x,y) in enumerate(((24,37),(36,40),(50,36),(58,42))):
        d=round(sin(t*2*pi+i));c.rect(x,y+d,5,4,('G','Y','G','R')[i])
    poly(c,[(5,41),(19,49),(61,49),(75,41),(70,57),(57,70),(23,70),(10,57)],'R');c.rect(13,51,5,8,'M');c.rect(25,65,30,4,'r')
    for i,x in enumerate((27,40,53)):
        d=round(4*sin(t*2*pi+i));line(c,[(x,27),(x-4,20+d),(x+3,13+d),(x,6)],'N',3)
    c.outline();return c

FOOD_MEALS={
 'beef':(frame_beef,'A grilled beef steak with a fat edge and diagonal grill marks.'),
 'chicken':(frame_chicken,'A roasted chicken drumstick with browned skin and exposed bone; food sense.'),
 'fish':(frame_fish,'A whole fish with recognizable fins, scales and gills is served on a plate.'),
 'meat':(frame_meat,'A butcher tray contains several distinct cuts of meat.'),
 'pizza':(frame_pizza,'A round topped pizza has a triangular slice separated from it.'),
 'sandwich':(frame_sandwich,'Bread slices enclose lettuce, tomato and cheese.'),
 'salad':(frame_salad,'A bowl contains mixed lettuce, tomato and cucumber pieces.'),
 'soup':(frame_soup,'A steaming bowl contains liquid broth with small vegetable pieces.'),
}
