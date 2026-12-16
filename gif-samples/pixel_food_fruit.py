"""Individually authored fruit illustrations with natural, concept-specific motion. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_apple(f,n):
    c=Canvas();t=f/n
    poly(c,[(39,25),(29,19),(18,20),(9,29),(6,43),(11,58),(22,70),(33,73),(40,69),(48,73),(60,69),(70,56),(74,41),(70,28),(61,20),(50,19)],'R')
    poly(c,[(51,23),(62,25),(69,36),(69,48),(61,62),(49,68),(40,65),(32,69),(21,64),(15,56),(26,60),(39,59),(52,50),(57,37)],'r')
    poly(c,[(13,31),(20,25),(28,26),(30,31),(22,33),(19,43),(13,43)],'M');c.rect(18,30,7,5,'L')
    line(c,[(40,26),(38,14),(42,5)],'H',5)
    d=round(3*sin(t*2*pi));poly(c,[(40,16),(49,6+d),(65,7+d),(59,16+d),(49,20)],'G');line(c,[(42,16),(59,10+d)],'g',2)
    c.outline();return c


def frame_banana(f,n):
    c=Canvas();t=f/n
    # A curved yellow banana has a stem, a dark tip and characteristic longitudinal ridges.
    poly(c,[(11,9),(22,12),(21,20),(19,30),(22,43),(31,53),(43,57),(55,54),(65,44),(72,32),(77,34),(75,49),(67,62),(55,71),(39,74),(24,68),(13,58),(6,44),(5,30)],'Y')
    poly(c,[(9,35),(15,47),(26,58),(40,64),(53,61),(65,53),(73,42),(70,57),(61,65),(53,70),(39,74),(24,68),(13,58),(6,44)],'y')
    line(c,[(14,21),(11,32),(15,43),(25,54),(39,59),(53,56),(65,46)],'L',3)
    c.rect(10,6,12,8,'g');c.rect(12,5,8,4,'H');c.rect(73,31,5,6,'H')
    d=round(10*t);c.rect(17+d,49+d//2,4,3,'L');c.outline();return c


def frame_lemon(f,n):
    c=Canvas();t=f/n
    # A whole lemon and its cut cross-section establish the fruit's distinctive shape and flesh.
    poly(c,[(4,34),(10,28),(13,18),(24,10),(39,9),(50,15),(56,25),(61,29),(56,34),(53,45),(42,53),(26,55),(15,49),(10,40)],'Y')
    poly(c,[(12,38),(25,46),(39,46),(51,37),(53,45),(42,53),(26,55),(15,49)],'y');c.rect(18,18,11,4,'L');c.rect(14,24,5,6,'L')
    x,y=54,53;r=20
    for rr,col in ((r,'y'),(17,'Y'),(14,'L')):poly(c,[(x+round(rr*cos(i*pi/16)),y+round(rr*sin(i*pi/16))) for i in range(32)],col)
    for i in range(8):
        a=i*pi/4;line(c,[(x,y),(x+round(13*cos(a)),y+round(13*sin(a)))],'W',2)
    c.rect(x-2,y-2,5,5,'W');d=round(2*sin(t*2*pi));c.rect(43,39+d,4,2,'W');c.outline();return c


def frame_grapes(f,n):
    c=Canvas();t=f/n
    d=round(2*sin(t*2*pi));line(c,[(40,17),(39,7),(48,3)],'H',4)
    poly(c,[(39,14),(27,6+d),(14,9+d),(19,18+d),(32,21+d)],'G');line(c,[(20,12+d),(38,16)],'g',2)
    for i,(x,y) in enumerate(((26,25),(42,25),(56,25),(19,39),(35,40),(51,40),(61,39),(28,53),(44,54),(36,67))):
        r=9;poly(c,[(x+round(r*cos(j*pi/8)),y+round(r*sin(j*pi/8))) for j in range(16)],'P');poly(c,[(x-5,y+5),(x+5,y+5),(x+8,y),(x+7,y+6),(x,y+9),(x-7,y+5)],'p');c.rect(x-4,y-5,5,3,'M')
    c.outline();return c


def frame_strawberry(f,n):
    c=Canvas();t=f/n
    poly(c,[(15,18),(26,14),(40,19),(54,14),(65,18),(72,29),(70,43),(60,57),(47,71),(40,75),(33,71),(20,57),(10,43),(8,29)],'R')
    poly(c,[(63,25),(68,36),(62,49),(51,64),(40,75),(33,71),(25,63),(43,63),(56,47)],'r');c.rect(16,26,8,8,'M')
    for x,y in ((27,30),(44,28),(60,31),(18,41),(36,41),(52,43),(28,53),(45,55),(39,65)):c.rect(x,y,3,5,'y');c.rect(x,y,2,2,'L')
    d=round(2*sin(t*2*pi));poly(c,[(12,18),(25,10),(32,14),(39,5+d),(47,14),(57,9),(69,18),(53,24),(41,19),(28,25)],'G');line(c,[(40,17),(42,5+d)],'g',3);c.outline();return c


def frame_tomato(f,n):
    c=Canvas();t=f/n
    # A tomato has a lobed red shape and a star-shaped green calyx.
    poly(c,[(40,18),(25,15),(13,21),(6,33),(6,48),(14,61),(27,69),(40,71),(54,69),(67,60),(74,46),(73,33),(66,22),(55,16)],'R')
    poly(c,[(11,47),(23,58),(40,62),(57,56),(69,43),(72,49),(66,61),(54,69),(40,71),(27,69),(14,61)],'r');poly(c,[(13,30),(21,24),(30,24),(33,29),(24,30),(21,39),(14,39)],'M')
    d=round(2*sin(t*2*pi));poly(c,[(38,19),(24,8),(29,21),(13,23),(31,28),(36,39),(42,29),(56,35),(51,24),(67,17),(49,18),(46,6+d)],'G');line(c,[(41,22),(43,7+d)],'g',4)
    c.outline();return c


def frame_fruit(f,n):
    c=Canvas();t=f/n
    # A bowl of mixed fruit emphasizes the category rather than an individual fruit.
    poly(c,[(6,39),(11,27),(22,23),(34,30),(37,44),(29,55),(14,55)],'R');c.rect(20,18,4,9,'H');c.rect(24,18,9,5,'G')
    poly(c,[(35,24),(42,17),(46,23),(44,32),(50,38),(60,36),(68,27),(73,31),(69,43),(59,50),(46,48),(38,39)],'Y')
    for x,y in ((48,30),(60,34),(44,42),(56,46),(67,45)):
        poly(c,[(x+round(8*cos(i*pi/8)),y+round(8*sin(i*pi/8))) for i in range(16)],'P');c.rect(x-3,y-4,4,3,'M')
    poly(c,[(8,48),(21,42),(60,42),(73,48),(65,64),(54,73),(26,73),(15,64)],'B');c.rect(8,47,65,6,'C');poly(c,[(15,56),(30,63),(53,63),(65,57),(59,69),(53,73),(26,73)],'b')
    d=round(2*sin(t*2*pi));line(c,[(35,7),(35,16+d)],'Y',2);line(c,[(30,11),(40,11)],'Y',2);c.outline();return c


def frame_nuts(f,n):
    c=Canvas();t=f/n
    # Several recognizable edible nuts: walnut halves, almonds and hazelnuts.
    for x,y in ((20,20),(54,44)):
        poly(c,[(x-12,y-4),(x-8,y-12),(x+4,y-13),(x+12,y-5),(x+12,y+5),(x+4,y+12),(x-7,y+10),(x-12,y+3)],'T');line(c,[(x-6,y-8),(x+2,y-5),(x-5,y),(x+6,y+4),(x,y+9)],'H',3);line(c,[(x+7,y-8),(x+4,y-2),(x+9,y+3)],'H',2)
    for x,y in ((53,17),(19,58)):
        poly(c,[(x,y-14),(x+8,y-7),(x+10,y+3),(x+6,y+10),(x,y+15),(x-7,y+8),(x-10,y),(x-7,y-8)],'O');line(c,[(x,y-10),(x-3,y),(x,y+10)],'o',2);line(c,[(x+4,y-6),(x+6,y+2),(x+3,y+8)],'T',2)
    x=39+round(2*sin(t*2*pi));poly(c,[(x-9,38),(x-6,32),(x+5,32),(x+10,38),(x+8,48),(x,53),(x-8,48)],'H');c.rect(x-6,34,13,5,'T');c.rect(x-4,40,4,6,'T');c.outline();return c

FOOD_FRUIT={
 'apple':(frame_apple,'A red apple with a natural lobed silhouette, stem and moving green leaf.'),
 'banana':(frame_banana,'A curved yellow banana with a dark tip and longitudinal ridges.'),
 'lemon':(frame_lemon,'A whole yellow lemon beside a radial citrus cross-section.'),
 'grapes':(frame_grapes,'A cluster of purple grapes attached to a stem and green leaf.'),
 'strawberry':(frame_strawberry,'A red strawberry with visible surface seeds and a leafy calyx.'),
 'tomato':(frame_tomato,'A rounded lobed tomato with a distinctive star-shaped calyx.'),
 'fruit':(frame_fruit,'A bowl containing several different fruits represents the category.'),
 'nuts':(frame_nuts,'Walnut halves, almonds and a hazelnut represent edible nuts.'),
}
