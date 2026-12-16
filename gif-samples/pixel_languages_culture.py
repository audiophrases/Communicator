"""Individually authored culture and tradition illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_culture(f,n):
    c=Canvas();t=f/n
    # Music, literature, architecture and art represent different forms of cultural expression.
    c.rect(6,7,31,29,'L');c.rect(43,7,31,29,'C');c.rect(6,43,31,30,'N');c.rect(43,43,31,30,'L');c.rect(12,19,19,12,'T');c.rect(12,16,19,5,'W');d=round(4*sin(t*4*pi));line(c,[(11,9),(20,18-d)],'H',2);line(c,[(32,10),(24,18+d)],'H',2);poly(c,[(48,16),(58,12),(69,16),(69,30),(58,26),(48,30)],'W');line(c,[(58,13),(58,27)],'D',1);c.rect(11,54,21,15,'W');poly(c,[(9,54),(22,45),(34,54)],'T');c.rect(14,56,4,11,'D');c.rect(25,56,4,11,'D');c.rect(48,47,21,22,'H');c.rect(51,50,15,16,'W');poly(c,[(52,63),(57,55),(61,59),(65,53),(65,63)],'P');c.outline();return c


def frame_cultural(f,n):
    c=Canvas();t=f/n
    # A cultural festival brings together a live performance and an art exhibition.
    c.rect(5,6,70,68,'L');c.rect(8,10,37,44,'D');c.rect(8,10,6,39,'R');c.rect(39,10,6,39,'R');c.rect(9,49,35,5,'H');c.rect(23,18,8,10,'E');c.rect(23,18,8,3,'h');c.rect(21,28,12,11,'B');poly(c,[(21,38),(33,38),(38,45),(16,45)],'Y');d=round(3*sin(t*2*pi));line(c,[(22,30),(17,25+d)],'E',3);line(c,[(32,30),(36,24-d)],'E',3);c.rect(49,12,22,32,'T');c.rect(52,15,16,26,'W');poly(c,[(53,37),(59,23),(66,37)],'G');c.rect(58,18,5,5,'O')
    for x,col in ((16,'P'),(39,'B'),(62,'G')):c.rect(x-4,59,9,8,'S');c.rect(x-4,59,9,3,'H');c.rect(x-6,67,13,7,col)
    c.outline();return c


def frame_custom(f,n):
    c=Canvas();t=f/n
    # Two people remove their outdoor shoes at a home entrance as a customary practice.
    c.rect(5,6,70,67,'L');c.rect(5,59,70,14,'T');c.rect(48,9,23,50,'H');c.rect(52,13,15,46,'N');c.rect(38,59,36,13,'G');c.rect(11,13,14,15,'E');c.rect(11,13,14,5,'h');c.rect(8,28,20,20,'B');c.rect(11,48,7,15,'D');c.rect(22,48,7,15,'D');c.rect(12,62,11,5,'S');c.rect(23,62,11,5,'S');u=min(1,t*1.35);x=22+round(17*u);y=54+round(8*u);poly(c,[(x,y),(x+6,y),(x+8,y+5),(x+14,y+5),(x+14,y+10),(x,y+10)],'H');poly(c,[(48,62),(54,62),(56,67),(62,67),(62,72),(48,72)],'H');line(c,[(26,32),(30,43),(x+3,y+1)],'E',4);c.outline();return c


def frame_tradition(f,n):
    c=Canvas();t=f/n
    # Three generations pass down a handmade craft technique.
    c.rect(5,6,70,68,'L');c.rect(5,57,70,17,'T')
    for x,y,skin,hair,col in ((14,12,'S','N','P'),(40,8,'E','h','B'),(65,19,'S','H','G')):
        c.rect(x-6,y,13,15,skin);c.rect(x-6,y,13,5,hair);c.rect(x-9,y+15,19,23,col)
    c.rect(27,45,26,23,'H');c.rect(30,48,20,17,'L');
    for x in range(32,50,4):line(c,[(x,49),(x,64)],'T',1)
    y=49+round(14*t);line(c,[(30,y),(49,y)],'R',2);line(c,[(23,38),(29,44),(31,y)],'S',3);line(c,[(48,34),(51,42),(49,y)],'E',3);line(c,[(57,43),(53,49),(50,56)],'S',3);c.outline();return c


def frame_traditional(f,n):
    c=Canvas();t=f/n
    # A hand-operated wooden loom produces a patterned textile using a traditional craft method.
    c.rect(9,7,7,66,'H');c.rect(64,7,7,66,'H');c.rect(9,7,62,6,'T');c.rect(9,61,62,6,'T');c.rect(16,18,48,5,'H')
    for x in range(20,64,5):line(c,[(x,23),(x,61)],'L',2)
    c.rect(18,42,44,19,'R');
    for x in range(21,61,10):poly(c,[(x,46),(x+4,42),(x+8,46),(x+4,50)],'Y');poly(c,[(x,56),(x+4,52),(x+8,56),(x+4,60)],'Y')
    d=round(17*sin(t*2*pi));poly(c,[(30+d,32),(50+d,32),(55+d,36),(50+d,40),(30+d,40),(25+d,36)],'B');c.rect(35+d,35,10,3,'W');c.outline();return c


def frame_native(f,n):
    c=Canvas();t=f/n
    # A child acquires their first language through conversation with a caregiver.
    c.rect(5,7,70,66,'L');c.rect(13,13,21,21,'E');c.rect(13,13,21,6,'h');c.rect(9,34,29,30,'B');c.rect(53,34,15,16,'S');c.rect(53,34,15,5,'H');c.rect(50,50,21,23,'P');c.rect(39,9,33,19,'W');c.rect(44,14,23,3,'N');c.rect(44,20,15,2,'N');poly(c,[(39,18),(39,25),(33,23)],'W');line(c,[(37,40),(43,49),(51,53)],'E',4)
    if int(t*4)%2==1:c.rect(39,29,13,9,'W');c.rect(42,32,7,2,'B');poly(c,[(47,38),(52,38),(54,43)],'W')
    c.outline();return c

LANGUAGES_CULTURE={
 'culture':(frame_culture,'Music, literature, architecture and art represent several forms of cultural expression.'),
 'cultural':(frame_cultural,'A cultural festival combines live performance and visual art.'),
 'custom':(frame_custom,'Removing outdoor shoes at a home entrance illustrates one customary practice.'),
 'tradition':(frame_tradition,'Three generations transmit a craft technique.'),
 'traditional':(frame_traditional,'A hand-operated wooden loom illustrates a traditional craft method.'),
 'native':(frame_native,'A child acquires a first language through interaction with a caregiver.'),
}
