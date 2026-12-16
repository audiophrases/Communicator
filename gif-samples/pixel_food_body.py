"""Individually drawn anatomical and injury concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_body(f,n):
    c=Canvas();t=f/n
    # Full human anatomy with head, torso, arms and legs clearly visible.
    poly(c,[(31,7),(48,7),(54,14),(54,26),(47,33),(33,33),(26,26),(26,14)],'S');c.rect(27,8,26,6,'H');c.rect(32,20,3,3,'K');c.rect(45,20,3,3,'K');line(c,[(35,27),(40,29),(45,27)],'K',1);c.rect(35,32,10,7,'S')
    poly(c,[(26,38),(54,38),(58,45),(55,57),(25,57),(22,45)],'S');line(c,[(26,40),(17,49),(9,52)],'S',8);line(c,[(54,40),(63,49),(71,52)],'S',8)
    c.rect(25,55,30,8,'B');line(c,[(32,63),(30,73)],'S',9);line(c,[(48,63),(50,73)],'S',9);c.rect(24,73,11,4,'D');c.rect(46,73,11,4,'D')
    d=round(2*sin(t*2*pi));line(c,[(5-d,9),(5-d,75)],'O',2);line(c,[(5-d,9),(13,9)],'O',2);line(c,[(5-d,75),(13,75)],'O',2);c.outline();return c


def frame_back(f,n):
    c=Canvas();t=f/n
    # Rear view of a human torso, with shoulder blades and the spine highlighted.
    poly(c,[(27,6),(52,6),(59,15),(59,29),(50,39),(30,39),(21,29),(21,15)],'H');poly(c,[(24,13),(33,8),(47,8),(56,13),(52,27),(47,34),(33,34),(28,27)],'h');c.rect(32,35,16,10,'E')
    poly(c,[(32,42),(20,42),(10,49),(5,69),(17,74),(24,58),(25,76),(55,76),(56,58),(63,74),(75,69),(70,49),(60,42),(48,42)],'E')
    line(c,[(24,47),(30,48),(35,57)],'e',3);line(c,[(56,47),(50,48),(45,57)],'e',3);line(c,[(40,45),(40,71)],'H',2)
    for i in range(6):c.rect(38,45+i*4,5,3,'Y')
    d=round(2*sin(t*2*pi));line(c,[(18-d,43),(18-d,73)],'O',2);line(c,[(62+d,43),(62+d,73)],'O',2);c.outline();return c


def frame_blood(f,n):
    c=Canvas();t=f/n
    # A red drop of blood and enlarged red blood cells, not a graphic wound.
    poly(c,[(29,5),(21,20),(11,34),(8,46),(12,57),(23,64),(35,64),(46,57),(50,46),(47,34),(38,20)],'R');poly(c,[(36,23),(44,35),(47,46),(42,56),(33,61),(23,61),(17,56),(32,53),(39,44)],'r');c.rect(17,34,6,13,'M')
    for i,(x,y) in enumerate(((59,20),(62,46),(48,66))):
        d=round(2*sin(t*2*pi+i));poly(c,[(x-10,y+d),(x-7,y-6+d),(x+6,y-6+d),(x+10,y+d),(x+6,y+6+d),(x-7,y+6+d)],'r');c.rect(x-6,y-3+d,12,6,'R');c.rect(x-3,y-1+d,6,3,'M')
    c.outline();return c


def frame_heart(f,n):
    c=Canvas();t=f/n
    # Anatomical heart with major vessels and rhythmic contraction.
    d=round(2*sin(t*4*pi));poly(c,[(25,27),(17,20),(18,9),(28,5),(38,7),(41,24)],'B');poly(c,[(42,28),(42,10),(50,5),(61,9),(63,17),(54,19),(52,31)],'R');c.rect(24,10,5,12,'C');c.rect(47,9,5,13,'M')
    poly(c,[(22-d,25),(35,21),(43,27),(55,23),(66+d,34),(68+d,46),(60,59),(47,73),(34,64),(22,52),(15-d,40)],'R');poly(c,[(45,28),(55,24),(66+d,34),(68+d,46),(60,59),(47,73),(40,63),(49,47)],'r')
    line(c,[(37,27),(36,39),(43,49),(40,60)],'T',3);line(c,[(36,39),(27,43)],'Y',2);line(c,[(43,49),(55,45)],'Y',2);c.rect(23,31,5,9,'M');c.outline();return c


def frame_stomach(f,n):
    c=Canvas();t=f/n
    # The digestive stomach is isolated inside a recognizable upper-body outline.
    poly(c,[(30,5),(50,5),(50,14),(63,18),(73,27),(66,48),(59,45),(59,74),(21,74),(21,45),(14,48),(7,27),(17,18),(30,14)],'L')
    c.rect(34,13,9,24,'T');d=round(2*sin(t*2*pi));poly(c,[(34,31),(43,31),(44,43),(52,39),(63,43+d),(65,53),(57,64+d),(44,68),(31,64),(26,55),(28,44)],'M');poly(c,[(33,49),(40,43),(43,49),(56,45),(60,51),(54,59),(43,64),(32,59)],'m')
    line(c,[(28,56),(21,63),(21,70)],'T',5);line(c,[(47,46),(52,49+d),(49,55)],'L',2);c.outline();return c


def frame_throat(f,n):
    c=Canvas();t=f/n
    # Side profile locates the throat behind the mouth, continuing into the neck.
    poly(c,[(25,7),(44,6),(56,13),(60,24),(67,32),(60,36),(60,44),(51,50),(49,66),(64,74),(14,74),(29,60),(29,46),(18,34),(16,20)],'S');poly(c,[(25,7),(44,6),(56,13),(57,20),(45,16),(31,22),(19,29),(16,20)],'H');c.rect(52,26,4,4,'K');line(c,[(60,39),(54,39)],'r',2)
    line(c,[(56,39),(45,39),(40,47),(40,68)],'M',8);line(c,[(56,39),(45,39),(40,47),(40,68)],'r',3)
    y=44+round(13*t);c.rect(39,y,3,5,'C');d=round(2*sin(t*2*pi));line(c,[(8,52),(27+d,52)],'O',3);poly(c,[(23+d,46),(34+d,52),(23+d,58)],'O');c.outline();return c


def frame_injury(f,n):
    c=Canvas();t=f/n
    # An injured knee is shown with a small bruise and a protective dressing.
    poly(c,[(12,5),(32,5),(43,27),(49,40),(66,55),(72,73),(53,76),(40,58),(27,47),(20,27)],'E');poly(c,[(29,6),(36,15),(43,27),(49,40),(66,55),(72,73),(64,74),(57,59),(41,46),(32,32)],'e')
    poly(c,[(27,32),(36,29),(44,34),(46,43),(38,48),(29,44)],'P');c.rect(33,34,6,4,'M')
    d=round(7*min(1,t*1.6));poly(c,[(20+d,37),(31+d,26),(51+d,46),(40+d,57)],'T');poly(c,[(29+d,37),(35+d,31),(44+d,40),(38+d,46)],'W');c.rect(24+d,36,2,2,'H');c.rect(44+d,47,2,2,'H')
    c.outline();return c


def frame_plaster(f,n):
    c=Canvas();t=f/n
    # An adhesive plaster has rounded ends, ventilation holes and a central absorbent pad.
    poly(c,[(8,32),(13,22),(23,17),(32,21),(69,49),(73,57),(68,67),(58,71),(49,67),(12,39)],'T');poly(c,[(11,32),(17,24),(24,21),(30,24),(66,51),(69,57),(64,64),(58,67),(51,64),(15,37)],'L')
    poly(c,[(27,38),(37,25),(54,39),(44,52)],'T');poly(c,[(30,38),(37,29),(50,39),(43,48)],'W')
    for x,y in ((17,29),(22,26),(20,35),(25,32),(52,56),(58,51),(58,61),(64,56)):c.rect(x,y,2,2,'H')
    d=round(2*sin(t*2*pi));line(c,[(38,7+d),(38,17+d)],'O',2);line(c,[(33,12+d),(43,12+d)],'O',2);c.outline();return c

FOOD_BODY={
 'body':(frame_body,'A full human figure shows head, torso, arms and legs together.'),
 'back':(frame_back,'A rear view highlights the spine and shoulder blades.'),
 'blood':(frame_blood,'A red blood drop is accompanied by enlarged red blood cells.'),
 'heart':(frame_heart,'An anatomical heart with major vessels contracts rhythmically.'),
 'stomach':(frame_stomach,'The digestive stomach is highlighted within the upper-body outline.'),
 'throat':(frame_throat,'A side profile highlights the throat behind the mouth and within the neck.'),
 'injury':(frame_injury,'An injured knee has a visible bruise and a protective dressing.'),
 'plaster':(frame_plaster,'An adhesive plaster has rounded ends, ventilation holes and an absorbent pad.'),
}
