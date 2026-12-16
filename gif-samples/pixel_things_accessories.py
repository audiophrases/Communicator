"""Individually drawn clothing accessories and dressing concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_scarf(f,n):
    c=Canvas();t=f/n;d=round(4*sin(t*2*pi))
    # A knitted scarf loops around itself, with two hanging fringed ends.
    poly(c,[(18,13),(27,7),(53,7),(62,14),(65,25),(59,34),(46,38),(27,35),(16,28)],'R');poly(c,[(27,17),(33,13),(49,13),(54,18),(53,24),(45,27),(34,27),(27,23)],'W');poly(c,[(19,26),(31,29),(28+d,69),(12+d,69)],'R');poly(c,[(44,29),(58,25),(67-d,57),(51-d,63)],'R')
    for y in (37,48,59):line(c,[(18+d,y),(30+d,y+1)],'Y',4)
    for y in (38,49):line(c,[(47-d,y),(60-d,y-3)],'Y',4)
    for x in range(14,29,4):line(c,[(x+d,69),(x+d,75)],'r',2)
    for x in range(52,67,4):line(c,[(x-d,61),(x-d,67)],'r',2)
    line(c,[(20,24),(28,31),(47,32),(58,26)],'r',3);c.outline();return c


def frame_belt(f,n):
    c=Canvas();t=f/n
    # A leather belt has a rectangular metal buckle, loop and punched holes.
    poly(c,[(7,23),(61,15),(72,22),(73,36),(62,45),(21,54),(13,62),(68,62),(72,68),(65,74),(14,74),(5,65),(7,49),(19,41),(62,32),(62,26),(7,35)],'H')
    line(c,[(11,25),(61,18),(69,23)],'T',3);line(c,[(18,54),(61,43)],'T',2)
    for i in range(5):c.rect(23+i*8,65,3,3,'K')
    c.rect(5,20,20,21,'Y');c.rect(9,24,12,13,'D');c.rect(12,26,9,10,'H');d=round(2*sin(t*2*pi));line(c,[(9,31),(20+d,31)],'L',3);c.rect(26,21,6,14,'T');c.outline();return c


def frame_pocket(f,n):
    c=Canvas();t=f/n
    # A stitched shirt pocket is highlighted while a small card slides inside.
    poly(c,[(13,8),(67,8),(73,18),(73,72),(7,72),(7,18)],'B');c.rect(11,12,58,56,'C');c.rect(26,29,32,31,'b');poly(c,[(26,29),(58,29),(58,51),(42,63),(26,51)],'B');line(c,[(29,33),(29,49),(42,59),(55,49),(55,33)],'Y',1)
    d=round(13*(1-min(1,t*1.6)));c.rect(34,24-d,16,16,'W');c.rect(37,27-d,10,3,'P');c.rect(37,32-d,7,2,'N');c.rect(26,37,32,5,'B');line(c,[(26,29),(58,29)],'D',2);c.outline();return c


def frame_zip(f,n):
    c=Canvas();t=f/n
    # Zipper teeth interlock below the moving slider, separating above it.
    c.rect(8,5,64,70,'P');c.rect(9,7,13,66,'p');c.rect(58,7,13,66,'p');y=18+round(36*t)
    poly(c,[(32,5),(48,5),(44,y),(43,75),(37,75),(36,y)],'D')
    for yy in range(8,73,4):
        gap=round(11*max(0,(y-yy)/max(1,y))) if yy<y else 0
        c.rect(33-gap,yy,7,3,'N');c.rect(40+gap,yy+1,7,3,'W')
    poly(c,[(32,y-4),(48,y-4),(46,y+6),(34,y+6)],'D');c.rect(36,y+5,8,12,'N');c.rect(38,y+8,4,6,'D');c.outline();return c


def frame_clothes(f,n):
    c=Canvas();t=f/n
    # Three distinct garments hang together on a clothes rail.
    c.rect(5,9,70,4,'D');c.rect(7,9,4,65,'N');c.rect(69,9,4,65,'N')
    for x in (23,42,61):line(c,[(x,13),(x,19),(x-10,27),(x+10,27),(x,19)],'H',2)
    d=round(2*sin(t*2*pi));poly(c,[(17,23),(29,23),(37,31),(31,39),(28,36),(29+d,59),(16+d,59),(17,36),(13,39),(9,31)],'R');poly(c,[(34,27),(48,27),(49,41),(48+d,70),(42+d,70),(41,47),(39-d,70),(33-d,70),(32,41)],'B');c.rect(34,27,14,4,'b')
    poly(c,[(55,23),(59,23),(61,27),(63,23),(67,23),(67,38),(64,44),(73-d,65),(48-d,65),(57,44),(55,38)],'G');c.rect(57,42,7,3,'Y');c.outline();return c


def frame_wear(f,n):
    c=Canvas();t=f/n
    # A person puts on a hat, ending with the garment visibly worn on their head.
    c.rect(24,22,32,30,'E');c.rect(24,22,32,7,'h');c.rect(30,34,5,4,'K');c.rect(45,34,5,4,'K');line(c,[(33,45),(40,48),(47,45)],'K',2);poly(c,[(31,52),(49,52),(61,61),(65,75),(15,75),(19,61)],'B')
    d=round(12*(1-min(1,t*1.6)));line(c,[(59,62),(69,42),(58,24-d)],'E',6);poly(c,[(20,20-d),(26,9-d),(54,9-d),(60,20-d),(58,24-d),(22,24-d)],'R');c.rect(15,21-d,50,5,'r');c.rect(31,13-d,18,3,'M');c.outline();return c


def frame_blonde(f,n):
    c=Canvas();t=f/n
    # A portrait emphasizes light golden hair, independently of other facial features.
    d=round(2*sin(t*2*pi));poly(c,[(17,20),(25,8),(51,6),(62,16),(67,39),(66+d,65),(54+d,72),(18-d,70),(13,42)],'Y');poly(c,[(23,23),(34,16),(51,18),(58,28),(58,45),(49,56),(31,56),(22,45)],'S');poly(c,[(17,20),(25,8),(51,6),(62,16),(58,29),(46,19),(34,19),(24,30),(19,48)],'Y');line(c,[(27,13),(39,10),(50,12)],'L',3);line(c,[(19,42),(20-d,64)],'y',3);line(c,[(61,30),(61+d,63)],'L',3);c.rect(29,34,5,4,'K');c.rect(46,34,5,4,'K');line(c,[(33,47),(40,50),(47,47)],'K',2);poly(c,[(31,56),(49,56),(61,64),(66,75),(14,75),(19,64)],'P');c.outline();return c


def frame_warm(f,n):
    c=Canvas();t=f/n
    # A comfortably warm person wraps both hands around a steaming mug.
    c.rect(25,11,30,27,'S');c.rect(25,11,30,6,'H');line(c,[(30,23),(35,21),(39,23)],'K',2);line(c,[(43,23),(48,21),(51,23)],'K',2);line(c,[(34,31),(40,34),(46,31)],'K',2);poly(c,[(25,38),(55,38),(67,49),(68,74),(12,74),(13,49)],'O');c.rect(25,38,30,7,'R');c.rect(29,44,8,22,'R');c.rect(27,48,25,22,'Y');c.rect(29,50,21,4,'T');line(c,[(52,54),(59,54),(59,63),(52,63)],'Y',3);line(c,[(16,54),(23,63),(29,61)],'S',6);line(c,[(64,54),(57,63),(51,61)],'S',6)
    for i,x in enumerate((34,45)):
        d=round(3*sin(t*2*pi+i));line(c,[(x,47),(x-3,42),(x+2,37+d)],'N',2)
    c.outline();return c

THINGS_ACCESSORIES={
 'scarf':(frame_scarf,'A knitted scarf has a looped middle and two long fringed ends.'),
 'belt':(frame_belt,'A curved leather belt has a metal buckle, keeper loop and punched adjustment holes.'),
 'pocket':(frame_pocket,'A stitched shirt pocket receives a small card.'),
 'zip':(frame_zip,'A moving zipper slider separates teeth above it and joins them below.'),
 'clothes':(frame_clothes,'Three distinct garments hang together on a clothes rail.'),
 'wear':(frame_wear,'A person places a hat on their head and ends with the hat visibly worn.'),
 'blonde':(frame_blonde,'A portrait emphasizes light golden hair.'),
 'warm':(frame_warm,'A comfortably warm person in a sweater holds a steaming mug.'),
}
