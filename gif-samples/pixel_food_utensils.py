"""Individually drawn kitchen and dining utensils. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_fork(f,n):
    c=Canvas();t=f/n
    # Four clearly separated tines lead into a long metal handle.
    for x in (23,31,39,47):
        poly(c,[(x,7),(x+5,7),(x+5,30),(x,30)],'N');c.rect(x+1,9,2,17,'W')
    poly(c,[(23,27),(52,27),(50,37),(43,44),(43,72),(32,72),(32,44),(25,37)],'N');c.rect(34,45,3,24,'W');c.rect(41,47,3,22,'D')
    y=12+round(14*t);c.rect(48,y,2,5,'W');c.outline();return c


def frame_knife(f,n):
    c=Canvas();t=f/n
    # A rounded table-knife blade and dark handle, clearly distinct from a fork.
    poly(c,[(30,6),(41,5),(48,11),(49,29),(46,41),(32,45),(27,40),(27,15)],'N');poly(c,[(30,9),(40,8),(44,13),(44,35),(40,40),(30,41)],'W');line(c,[(47,15),(47,35),(43,40)],'D',2)
    poly(c,[(31,43),(44,43),(47,49),(47,69),(43,75),(32,75),(28,69),(28,49)],'H');c.rect(32,48,4,22,'T');c.rect(39,51,4,4,'N');c.rect(39,65,4,4,'N')
    y=12+round(20*t);c.rect(33,y,5,3,'C');c.outline();return c


def frame_spoon(f,n):
    c=Canvas();t=f/n
    # An oval concave spoon bowl tapers naturally into the handle.
    poly(c,[(31,5),(47,5),(55,12),(59,23),(56,35),(48,43),(45,47),(45,71),(41,76),(35,76),(31,71),(31,47),(28,43),(20,35),(17,23),(21,12)],'N')
    poly(c,[(32,10),(46,10),(52,16),(54,24),(49,34),(39,40),(29,34),(23,24),(26,16)],'D');poly(c,[(32,12),(45,12),(49,17),(48,24),(40,30),(29,27),(27,20)],'C');c.rect(33,48,4,23,'W')
    d=round(4*sin(t*2*pi));line(c,[(29,16+d),(27,22+d),(31,28+d)],'W',3);c.outline();return c


def frame_plate(f,n):
    c=Canvas();t=f/n
    # A shallow ceramic plate viewed from above; broad rim and almost flat centre.
    x,y=40,40
    for r,col in ((35,'N'),(32,'W'),(26,'B'),(23,'W'),(20,'L')):
        poly(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(48)],col)
    for r in (29,30):line(c,[(x+round(r*cos(i*pi/24)),y+round(r*sin(i*pi/24))) for i in range(15,26)],'C',1)
    d=round(3*sin(t*2*pi));line(c,[(23+d,28),(27+d,24),(33+d,22)],'W',3);c.outline();return c


def frame_pan(f,n):
    c=Canvas();t=f/n
    # A shallow frying pan with a long handle and a small amount of oil shimmering inside.
    line(c,[(49,30),(69,8)],'D',11);line(c,[(52,29),(72,9)],'N',4);c.rect(66,6,6,5,'K')
    poly(c,[(5,40),(12,27),(28,19),(45,19),(60,27),(67,40),(64,56),(53,65),(36,69),(19,65),(8,56)],'D')
    poly(c,[(9,39),(16,28),(29,23),(44,23),(56,29),(63,40),(56,51),(44,56),(29,56),(16,50)],'N');poly(c,[(13,40),(20,32),(32,29),(43,29),(54,33),(59,40),(51,48),(42,52),(30,52),(20,48)],'K')
    d=round(3*sin(t*2*pi));poly(c,[(23,43),(31,38+d),(46,40+d),(50,45),(40,48),(29,48)],'y');line(c,[(28,43),(37,42+d),(44,43)],'Y',2);c.outline();return c


def frame_pot(f,n):
    c=Canvas();t=f/n
    # A deep cooking pot with two side handles and a lid releasing steam.
    line(c,[(13,36),(5,36),(5,48),(13,48)],'D',5);line(c,[(67,36),(75,36),(75,48),(67,48)],'D',5)
    poly(c,[(13,28),(67,28),(67,62),(61,70),(19,70),(13,62)],'N');c.rect(18,34,8,27,'W');c.rect(57,32,7,30,'D');c.rect(20,66,40,4,'D')
    d=round(2*sin(t*2*pi));poly(c,[(9,27-d),(18,19-d),(62,19-d),(71,27-d),(62,32-d),(18,32-d)],'N');c.rect(14,26-d,52,4,'D');c.rect(35,12-d,10,7,'H');c.rect(32,10-d,16,5,'D')
    for i,x in enumerate((16,60)):
        q=round(3*sin(t*2*pi+i));line(c,[(x,20),(x-3,14+q),(x+2,8+q)],'C',2)
    c.outline();return c


def frame_slice(f,n):
    c=Canvas();t=f/n
    # One thin slice is separated from a larger loaf so its part-whole relationship is explicit.
    poly(c,[(5,27),(12,16),(25,12),(42,12),(50,19),(53,29),(49,35),(49,61),(12,61),(12,35)],'T');poly(c,[(9,25),(16,18),(26,16),(42,16),(47,22),(49,28),(45,33),(45,57),(16,57),(16,33)],'L')
    c.rect(23,26,4,3,'T');c.rect(32,39,4,3,'T');c.rect(24,49,3,4,'T')
    d=round(13*min(1,t*1.7));x=30+d
    poly(c,[(x,30),(x+6,21),(x+23,21),(x+30,30),(x+26,37),(x+26,67),(x+4,67),(x+4,37)],'H');poly(c,[(x+4,30),(x+8,25),(x+21,25),(x+26,30),(x+22,37),(x+22,63),(x+8,63),(x+8,37)],'L');c.rect(x+12,39,3,3,'T');c.rect(x+17,53,3,3,'T')
    c.outline();return c


def frame_dish(f,n):
    c=Canvas();t=f/n
    # A prepared main course is served on a plate; dish means a prepared food here.
    poly(c,[(5,43),(15,26),(31,18),(49,18),(65,26),(75,43),(65,60),(49,70),(31,70),(15,60)],'N');poly(c,[(9,43),(18,30),(32,22),(48,22),(62,30),(71,43),(62,57),(48,66),(32,66),(18,57)],'W')
    poly(c,[(22,35),(34,30),(48,33),(55,43),(47,52),(30,54),(20,46)],'T');poly(c,[(25,35),(34,33),(46,36),(51,43),(44,48),(30,50),(24,45)],'r');line(c,[(30,35),(37,47)],'H',2);line(c,[(39,34),(46,46)],'H',2)
    for x,y in ((17,49),(23,56),(31,59)):c.rect(x,y,7,5,'G');c.rect(x+2,y,3,2,'C')
    for x,y in ((54,35),(58,44),(52,52)):poly(c,[(x,y),(x+6,y-3),(x+10,y+2),(x+6,y+7),(x,y+5)],'Y')
    for i,x in enumerate((30,46)):
        d=round(3*sin(t*2*pi+i));line(c,[(x,29),(x-3,21+d),(x+2,13+d),(x,7)],'N',2)
    c.outline();return c

FOOD_UTENSILS={
 'fork':(frame_fork,'A metal dining fork has four separated tines and a long handle.'),
 'knife':(frame_knife,'A rounded table knife has a metal blade and contrasting wooden handle.'),
 'spoon':(frame_spoon,'A spoon has a concave oval bowl that tapers into a long handle.'),
 'plate':(frame_plate,'A shallow ceramic plate has a broad circular rim and flat centre.'),
 'pan':(frame_pan,'A shallow frying pan has a long handle and shimmering cooking oil.'),
 'pot':(frame_pot,'A deep cooking pot has two handles and a lid that releases steam.'),
 'slice':(frame_slice,'A thin bread slice moves away from the loaf it was cut from.'),
 'dish':(frame_dish,'A plated main course combines cooked meat and vegetable accompaniments; prepared-food sense.'),
}
