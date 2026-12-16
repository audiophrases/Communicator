"""Individually authored food safety and health concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_allergic(f,n):
    c=Canvas();t=f/n
    # A person has a visible skin reaction after exposure to an allergen.
    poly(c,[(13,13),(25,6),(40,8),(49,20),(49,38),(40,49),(25,49),(13,39)],'S');poly(c,[(13,13),(25,6),(40,8),(49,20),(37,16),(25,17),(13,23)],'H');c.rect(21,27,4,4,'K');c.rect(37,27,4,4,'K');line(c,[(25,41),(31,37),(38,41)],'K',2)
    poly(c,[(25,49),(40,49),(53,57),(57,74),(7,74),(10,57)],'B')
    for i,(x,y) in enumerate(((17,32),(20,38),(42,33),(40,42),(14,43))):
        if t>.08+i*.1:c.rect(x,y,4,3,'R')
    poly(c,[(57,17),(63,11),(71,13),(75,21),(72,29),(66,31),(58,27)],'T');line(c,[(61,17),(69,25)],'H',2)
    line(c,[(55,39),(75,59)],'R',4);line(c,[(75,39),(55,59)],'R',4);c.outline();return c


def frame_allergy(f,n):
    c=Canvas();t=f/n
    # Different potential allergens are associated with a medical warning card.
    c.rect(8,7,64,66,'N');c.rect(12,11,56,58,'W');c.rect(12,11,56,10,'R');c.rect(36,12,8,8,'W');c.rect(38,10,4,12,'W')
    poly(c,[(18,29),(23,24),(31,25),(35,31),(32,39),(25,41),(18,36)],'T');line(c,[(22,28),(30,36)],'H',2)
    c.rect(44,24,16,19,'C');c.rect(47,30,10,10,'W');c.rect(46,22,12,4,'B')
    poly(c,[(17,56),(23,47),(29,56),(23,65)],'Y');c.rect(21,54,4,5,'T')
    d=round(2*sin(t*2*pi));poly(c,[(49,47-d),(61,65-d),(37,65-d)],'O');c.rect(48,53-d,3,7,'K');c.rect(48,62-d,3,2,'K');c.outline();return c


def frame_healthy(f,n):
    c=Canvas();t=f/n
    # A cheerful person is associated with varied food, physical activity and rest.
    poly(c,[(27,20),(34,14),(46,14),(53,20),(53,34),(46,41),(34,41),(27,34)],'E');c.rect(28,15,24,5,'h');c.rect(33,26,3,3,'K');c.rect(44,26,3,3,'K');line(c,[(34,34),(40,37),(46,34)],'K',2)
    poly(c,[(34,41),(46,41),(57,50),(56,73),(24,73),(23,50)],'G');line(c,[(24,51),(14,39),(11,27)],'E',5);line(c,[(56,51),(66,39),(69,27)],'E',5)
    poly(c,[(3,12),(8,8),(14,10),(19,8),(24,13),(22,22),(14,29),(6,23)],'R');c.rect(13,4,3,7,'H');c.rect(16,5,6,3,'G')
    c.rect(62,9,13,13,'B');line(c,[(59,16),(78,16)],'D',3)
    d=round(2*sin(t*2*pi));line(c,[(35,56+d),(40,61+d),(49,50+d)],'Y',4);c.outline();return c


def frame_health(f,n):
    c=Canvas();t=f/n
    # A medical heart and a regular pulse trace represent general health.
    poly(c,[(40,17),(28,7),(15,7),(6,17),(6,32),(16,44),(40,69),(64,44),(74,32),(74,17),(65,7),(52,7)],'R');poly(c,[(10,19),(17,11),(27,11),(34,17),(28,20),(19,19),(15,27),(10,27)],'M')
    line(c,[(9,36),(25,36),(31,25),(39,50),(47,29),(53,36),(71,36)],'W',3)
    x=9+round(62*t);c.rect(x-1,33,3,6,'Y');c.outline();return c


def frame_safe(f,n):
    c=Canvas();t=f/n
    # A protective shield encloses a person and deflects a falling object.
    poly(c,[(12,15),(40,5),(68,15),(65,43),(57,59),(40,73),(23,59),(15,43)],'B');poly(c,[(18,19),(40,12),(62,19),(59,42),(52,56),(40,66),(28,56),(21,42)],'C')
    c.rect(32,23,16,17,'S');c.rect(32,23,16,5,'H');c.rect(36,31,3,3,'K');c.rect(43,31,3,3,'K');c.rect(29,40,22,19,'G');line(c,[(36,50),(40,54),(47,45)],'W',2)
    x=73;y=8+round(12*sin(t*pi));c.rect(x-4,y,8,8,'D');line(c,[(71,31),(75,27),(77,20)],'O',2);c.outline();return c


def frame_dangerous(f,n):
    c=Canvas();t=f/n
    # A damaged electrical cable has exposed wires and visible sparks beside a warning triangle.
    line(c,[(5,51),(19,51),(29,40)],'D',10);line(c,[(75,51),(61,51),(51,40)],'D',10)
    line(c,[(28,40),(34,34)],'R',3);line(c,[(28,43),(35,45)],'B',3);line(c,[(52,40),(46,34)],'R',3);line(c,[(52,43),(45,45)],'B',3)
    d=round(3*sin(t*4*pi));poly(c,[(40,26-d),(34,37),(41,37),(36,52+d),(49,36),(42,36),(47,26-d)],'Y')
    poly(c,[(40,3),(57,27),(23,27)],'O');c.rect(38,11,4,8,'K');c.rect(38,21,4,3,'K');c.outline();return c


def frame_empty(f,n):
    c=Canvas();t=f/n
    # An open container is tipped to show that nothing remains inside it.
    poly(c,[(7,23),(23,15),(57,15),(73,23),(67,38),(61,69),(19,69),(13,38)],'T');poly(c,[(7,23),(23,15),(57,15),(73,23),(57,34),(23,34)],'H');poly(c,[(13,23),(25,19),(55,19),(67,23),(55,29),(25,29)],'D')
    poly(c,[(13,37),(23,40),(57,40),(67,37),(61,69),(19,69)],'T');c.rect(22,44,5,20,'L');c.rect(55,43,5,21,'H')
    d=round(2*sin(t*2*pi));line(c,[(28-d,8),(52+d,8)],'O',2);line(c,[(28-d,8),(28-d,12)],'O',2);line(c,[(52+d,8),(52+d,12)],'O',2);c.outline();return c


def frame_full(f,n):
    c=Canvas();t=f/n
    # A clear container fills completely to its top mark.
    c.rect(17,7,46,66,'N');c.rect(21,11,38,58,'W');h=21+round(37*min(1,t*1.6));c.rect(23,69-h,34,h,'B');c.rect(23,69-h,34,3,'C')
    for y in range(13,69,11):c.rect(51,y,8,2,'D')
    c.rect(26,15,3,48,'L');c.rect(14,7,52,5,'N');c.rect(13,70,54,5,'D')
    if t>.65:line(c,[(65,17),(69,21),(77,10)],'G',3)
    c.outline();return c

FOOD_SAFETY={
 'allergic':(frame_allergic,'A person develops visible skin symptoms after exposure to an allergen.'),
 'allergy':(frame_allergy,'A medical warning card identifies potential allergens such as nuts and milk.'),
 'healthy':(frame_healthy,'A cheerful person is associated with nutritious food and physical activity.'),
 'health':(frame_health,'A medical heart with a regular pulse trace represents general health.'),
 'safe':(frame_safe,'A protective shield encloses a person and deflects an incoming object.'),
 'dangerous':(frame_dangerous,'Exposed electrical wires spark beneath a warning triangle.'),
 'empty':(frame_empty,'An open container visibly contains nothing.'),
 'full':(frame_full,'A transparent container fills completely to its upper mark.'),
}
