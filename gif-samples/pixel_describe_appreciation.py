"""Individually drawn expressions of appreciation and aesthetic judgment. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_beautiful(f,n):
    c=Canvas();t=f/n
    # A scenic mountain lake with a sunset and reflected peaks.
    c.rect(5,5,70,69,'M');c.rect(5,23,70,14,'O');c.rect(5,37,70,37,'B')
    poly(c,[(45,10),(53,8),(61,10),(67,18),(67,27),(61,33),(45,33),(39,27),(39,18)],'Y')
    poly(c,[(5,40),(23,11),(42,40)],'P');poly(c,[(15,24),(23,11),(32,25),(25,22),(20,26)],'W');poly(c,[(29,40),(48,20),(70,40)],'p');poly(c,[(40,29),(48,20),(57,29),(49,27)],'L')
    for i in range(5):
        y=44+i*5;d=round(3*sin(t*2*pi+i));c.rect(42-i*3+d,y,20+i*3,2,'Y' if i%2==0 else 'C')
    for x in (11,69):c.rect(x,54,3,16,'H');poly(c,[(x-7,59),(x+1,42),(x+9,59)],'g')
    c.outline();return c


def frame_pretty(f,n):
    c=Canvas();t=f/n
    # A decorative flower arrangement with delicate petals and a ribbon.
    poly(c,[(24,47),(56,47),(51,72),(29,72)],'P');c.rect(28,52,24,5,'M');c.rect(28,68,24,4,'p')
    for i,(x,y,col) in enumerate(((20,26,'M'),(40,15,'Y'),(60,26,'R'),(40,35,'P'))):
        d=round(2*sin(t*2*pi+i));line(c,[(40,48),(x+d,y)],'G',3)
        for a in range(6):
            angle=a*pi/3;xx=x+d+round(8*cos(angle));yy=y+round(8*sin(angle));poly(c,[(xx-4,yy-3),(xx,yy-6),(xx+4,yy-3),(xx+4,yy+3),(xx,yy+6),(xx-4,yy+3)],col)
        c.rect(x+d-4,y-4,8,8,'L')
    poly(c,[(31,55),(40,60),(49,55),(49,65),(40,60),(31,65)],'Y');c.outline();return c


def frame_nice(f,n):
    c=Canvas();t=f/n
    # A kind, pleasant interaction: one person offers another a warm drink.
    for x,skin,hair,col in ((19,'S','A','B'),(60,'E','h','G')):
        c.rect(x-10,15,20,22,skin);c.rect(x-10,15,20,6,hair);c.rect(x-6,26,4,4,'K');c.rect(x+3,26,4,4,'K');line(c,[(x-5,32),(x,35),(x+5,32)],'K',2);c.rect(x-12,37,24,26,col);c.rect(x-8,63,6,11,'D');c.rect(x+2,63,6,11,'D')
    d=round(5*sin(t*pi));line(c,[(29,43),(35,50),(40+d,46)],'S',5);line(c,[(50,43),(46,50),(43+d,46)],'E',5);c.rect(34+d,35,13,13,'W');c.rect(36+d,35,9,3,'T');line(c,[(47+d,38),(51+d,38),(51+d,44),(47+d,44)],'N',2)
    y=28-round(5*t);line(c,[(39+d,y+5),(37+d,y+2),(40+d,y)],'N',1);c.outline();return c


def frame_cool(f,n):
    c=Canvas();t=f/n
    # Cool as stylish/guai, not low temperature.
    poly(c,[(18,19),(29,8),(51,8),(62,19),(65,40),(59,55),(49,63),(31,63),(21,55),(15,40)],'S');poly(c,[(18,19),(29,8),(51,8),(62,19),(64,26),(47,20),(35,25),(16,28)],'H')
    c.rect(18,30,44,5,'D');poly(c,[(20,32),(37,32),(36,43),(29,47),(21,43)],'D');poly(c,[(43,32),(60,32),(59,43),(51,47),(44,43)],'D');line(c,[(23,36),(29,33)],'C',2);line(c,[(46,36),(52,33)],'C',2);line(c,[(33,53),(41,56),(49,51)],'K',2);poly(c,[(31,63),(49,63),(67,71),(69,76),(11,76),(13,71)],'P')
    d=round(2*sin(t*2*pi));poly(c,[(70,10-d),(72,16-d),(78,18-d),(72,20-d),(70,26-d),(68,20-d),(62,18-d),(68,16-d)],'Y');c.outline();return c


def frame_fantastic(f,n):
    c=Canvas();t=f/n
    # An outstanding performance culminates in a joyful audience reaction.
    c.rect(5,5,70,69,'D');poly(c,[(35,7),(45,7),(66,57),(14,57)],'T');c.rect(8,57,64,5,'H')
    d=round(4*sin(t*pi));c.rect(32,21-d,16,16,'E');c.rect(32,21-d,16,5,'h');line(c,[(36,32-d),(40,34-d),(44,32-d)],'K',1);c.rect(30,37-d,20,14,'P');line(c,[(30,40-d),(19,30-d)],'E',5);line(c,[(50,40-d),(61,30-d)],'E',5);c.rect(32,51-d,6,6,'W');c.rect(42,51-d,6,6,'W')
    for i,(x,y) in enumerate(((10,15),(67,15),(17,48),(63,48))):r=3+round(2*sin(t*4*pi+i));line(c,[(x-r,y),(x+r,y)],'Y',2);line(c,[(x,y-r),(x,y+r)],'Y',2)
    for x in (15,33,51,67):c.rect(x-5,65,10,9,'N');line(c,[(x-5,70),(x-8,63)],'L',3);line(c,[(x+5,70),(x+8,63)],'L',3)
    c.outline();return c


def frame_wonderful(f,n):
    c=Canvas();t=f/n
    # A joyful shared celebration beneath a rainbow.
    for i,col in enumerate(('R','O','Y','G','B','P')):
        r=35-i*4;line(c,[(40+round(r*cos(a*pi/32)),39-round(r*sin(a*pi/32))) for a in range(33)],col,3)
    c.rect(5,70,70,5,'G')
    for x,skin,hair,col in ((24,'S','H','P'),(56,'E','h','B')):
        c.rect(x-9,36,18,18,skin);c.rect(x-9,36,18,5,hair);line(c,[(x-6,44),(x-3,42),(x,44)],'K',1);line(c,[(x+2,44),(x+5,42),(x+7,44)],'K',1);line(c,[(x-5,49),(x,52),(x+5,49)],'K',2);c.rect(x-10,54,20,12,col);c.rect(x-7,66,5,8,'D');c.rect(x+2,66,5,8,'D')
    d=round(3*sin(t*2*pi));line(c,[(14,57),(7,45+d)],'S',4);line(c,[(34,57),(40,48)],'S',4);line(c,[(46,57),(40,48)],'E',4);line(c,[(66,57),(73,45-d)],'E',4);c.outline();return c


def frame_great(f,n):
    c=Canvas();t=f/n
    # A positive evaluation is conveyed by a large thumbs-up gesture.
    d=round(2*sin(t*2*pi));poly(c,[(18,35),(29,35),(33,29),(34,15+d),(39,7+d),(47,9+d),(49,17+d),(46,31),(66,31),(73,38),(70,46),(72,51),(67,58),(67,64),(59,70),(32,70),(18,63)],'S');poly(c,[(32,63),(56,63),(66,58),(67,64),(59,70),(32,70),(18,63)],'s');c.rect(6,35,16,31,'B');c.rect(8,39,11,23,'C');c.rect(12,56,4,4,'Y');line(c,[(52,43),(68,43)],'s',2);line(c,[(52,51),(67,51)],'s',2);line(c,[(50,59),(64,59)],'s',2);c.outline();return c


def frame_terrible(f,n):
    c=Canvas();t=f/n
    # A disastrous meal provokes a strongly negative response.
    c.rect(5,56,70,18,'T');poly(c,[(13,57),(25,49),(55,49),(67,57),(55,65),(25,65)],'W');poly(c,[(24,55),(29,48),(47,48),(54,53),(49,59),(28,59)],'D');c.rect(31,50,5,3,'H');c.rect(41,54,7,3,'H')
    c.rect(22,9,36,32,'S');c.rect(22,9,36,7,'H');line(c,[(27,22),(35,25)],'K',2);line(c,[(45,25),(53,22)],'K',2);line(c,[(33,35),(40,30),(47,35)],'K',3);c.rect(20,41,40,9,'R')
    for i,x in enumerate((31,40,49)):y=39-round(5*t);line(c,[(x,y+8),(x-3,y+4),(x,y)],'N',2)
    line(c,[(63,8),(75,20)],'R',4);line(c,[(75,8),(63,20)],'R',4);c.outline();return c

APPRECIATION={
 'beautiful':(frame_beautiful,'A scenic mountain lake reflects sunset colors beneath snow-capped peaks.'),
 'pretty':(frame_pretty,'A decorative arrangement of delicate flowers has colorful petals and a ribbon.'),
 'nice':(frame_nice,'A pleasant interaction shows one smiling person offering another a warm drink.'),
 'cool':(frame_cool,'Stylish sunglasses and a confident smile represent cool in the sense of guai.'),
 'fantastic':(frame_fantastic,'An outstanding stage performance receives an enthusiastic audience reaction.'),
 'wonderful':(frame_wonderful,'Two joyful people celebrate together beneath a colorful rainbow.'),
 'great':(frame_great,'A large thumbs-up gesture conveys positive evaluation.'),
 'terrible':(frame_terrible,'A disastrous burnt meal provokes a strongly negative reaction.'),
}
