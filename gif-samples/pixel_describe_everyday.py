"""Individually drawn everyday physical properties. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_wet(f,n):
    c=Canvas();t=f/n
    # A saturated shirt drips water from its lower hem.
    poly(c,[(26,9),(34,15),(46,15),(54,9),(73,24),(62,40),(54,34),(54,58),(26,58),(26,34),(18,40),(7,24)],'B');poly(c,[(26,40),(35,35),(43,42),(54,36),(54,58),(26,58)],'b');line(c,[(35,16),(40,20),(45,16)],'C',2)
    for i,x in enumerate((29,40,51)):
        y=60+round((t*15+i*5)%11);poly(c,[(x,y),(x-3,y+5),(x-2,y+7),(x+2,y+7),(x+3,y+5)],'C')
    c.rect(23,75,35,2,'B');c.outline();return c


def frame_dry(f,n):
    c=Canvas();t=f/n
    # Dry laundry hangs in sunshine; the fabric is free from moisture.
    line(c,[(5,20),(75,20)],'H',2);d=round(2*sin(t*2*pi));poly(c,[(20,23),(59,23),(59+d,63),(20+d,63)],'L');c.rect(23,17,5,11,'T');c.rect(51,17,5,11,'T');line(c,[(25,57),(54+d,57)],'T',2)
    x,y=64,9;c.rect(x-4,y-4,9,9,'Y')
    for i in range(8):a=i*pi/4;line(c,[(x+round(7*cos(a)),y+round(7*sin(a))),(x+round(10*cos(a)),y+round(10*sin(a)))],'O',1)
    c.outline();return c


def frame_dirty(f,n):
    c=Canvas();t=f/n
    # A muddy boot leaves a succession of dirty footprints.
    poly(c,[(13,8),(39,8),(39,35),(55,44),(68,47),(72,57),(67,65),(12,65),(7,59),(13,42)],'Y');c.rect(12,9,28,8,'D');c.rect(9,59,61,7,'H');poly(c,[(11,43),(23,37),(31,48),(42,41),(53,49),(67,49),(71,59),(10,59)],'H')
    for x,y in ((17,27),(31,20),(20,46),(46,51),(58,57)):c.rect(x,y,5,4,'T')
    for i in range(3):
        if t>=i*.22:poly(c,[(15+i*22,69),(21+i*22,68),(27+i*22,72),(25+i*22,76),(15+i*22,76)],'H')
    c.outline();return c


def frame_broken(f,n):
    c=Canvas();t=f/n
    # A snapped pencil is separated into two visibly unusable pieces.
    d=round(4*sin(t*pi));poly(c,[(6,29),(32-d,29),(38-d,35),(29-d,40),(34-d,47),(6,47)],'Y');c.rect(6,29,8,18,'M');c.rect(14,29,4,18,'N');line(c,[(20,33),(29-d,33)],'L',3)
    poly(c,[(42+d,29),(62,29),(75,38),(62,47),(42+d,47),(37+d,41),(45+d,35)],'Y');poly(c,[(62,29),(75,38),(62,47)],'T');poly(c,[(70,35),(75,38),(70,41)],'D');line(c,[(46+d,33),(61,33)],'L',3)
    for x,y in ((37,19),(45,54),(35,58)):c.rect(x,y,3,3,'T')
    c.outline();return c


def frame_heavy(f,n):
    c=Canvas();t=f/n
    # A strained person tries to raise a large weight that barely moves.
    c.rect(5,72,70,3,'N');c.rect(28,9,19,19,'E');c.rect(28,9,19,5,'h');line(c,[(31,18),(36,20)],'K',2);line(c,[(40,20),(45,18)],'K',2);line(c,[(33,25),(41,25)],'K',2);c.rect(25,28,25,22,'G');line(c,[(31,50),(23,61),(19,71)],'D',6);line(c,[(43,50),(49,61),(54,71)],'D',6)
    d=round(2*sin(t*4*pi));line(c,[(26,33),(17,48),(23,56-d)],'E',6);line(c,[(49,33),(59,48),(53,56-d)],'E',6)
    c.rect(15,54-d,46,16,'D');c.rect(19,57-d,38,10,'N');c.rect(10,51-d,10,22,'D');c.rect(58,51-d,10,22,'D');c.rect(10,53-d,3,14,'N');c.rect(58,53-d,3,14,'N');c.outline();return c


def frame_strong(f,n):
    c=Canvas();t=f/n
    # A flexed arm with a clearly defined biceps and closed fist.
    d=round(2*sin(t*2*pi));poly(c,[(7,59),(15,39),(28,33-d),(40,36-d),(48,44),(52,31),(49,17),(54,8),(66,8),(73,15),(72,24),(64,29),(66,44),(62,61),(51,71),(27,72)],'S');poly(c,[(8,59),(20,50),(30,54),(43,48),(49,52),(57,47),(62,61),(51,71),(27,72)],'s');line(c,[(18,43),(29,38-d),(39,40-d)],'L',3);line(c,[(48,44),(44,55),(36,58)],'s',3);line(c,[(56,12),(56,21)],'H',1);line(c,[(61,12),(61,21)],'H',1);line(c,[(66,13),(66,21)],'H',1);c.outline();return c


def frame_comfortable(f,n):
    c=Canvas();t=f/n
    # A relaxed person settles into a cushioned armchair.
    poly(c,[(11,32),(20,19),(60,19),(69,32),(69,66),(11,66)],'B');c.rect(17,26,46,26,'C');c.rect(9,44,12,22,'b');c.rect(59,44,12,22,'b');c.rect(17,56,46,10,'B');c.rect(15,66,8,7,'H');c.rect(57,66,8,7,'H')
    d=round(2*sin(t*2*pi));c.rect(29,15+d,22,22,'S');c.rect(29,15+d,22,6,'H');line(c,[(33,26+d),(37,26+d)],'K',2);line(c,[(43,26+d),(47,26+d)],'K',2);line(c,[(35,31+d),(40,34+d),(45,31+d)],'K',2);poly(c,[(28,37+d),(51,37+d),(54,54),(26,54)],'G');line(c,[(29,43),(18,48),(22,55)],'S',5);line(c,[(51,43),(62,48),(58,55)],'S',5);c.rect(26,54,28,9,'D');c.outline();return c


def frame_uncomfortable(f,n):
    c=Canvas();t=f/n
    # A person shifts awkwardly on a narrow, rigid stool.
    c.rect(26,51,28,6,'H');line(c,[(30,57),(26,73)],'H',4);line(c,[(50,57),(54,73)],'H',4);line(c,[(28,66),(52,66)],'T',3)
    d=round(3*sin(t*2*pi));c.rect(30+d,8,20,20,'E');c.rect(30+d,8,20,5,'h');line(c,[(33+d,18),(37+d,20)],'K',2);line(c,[(43+d,20),(47+d,18)],'K',2);line(c,[(35+d,25),(40+d,22),(45+d,25)],'K',2);poly(c,[(30+d,28),(50+d,28),(54,49),(27,49)],'P');line(c,[(29,34),(20,45),(28,52)],'E',5);line(c,[(51,34),(60,45),(52,52)],'E',5);line(c,[(34,49),(18,59),(21,71)],'D',6);line(c,[(46,49),(64,58),(62,71)],'D',6)
    line(c,[(9,40),(15,44),(10,48)],'R',2);line(c,[(71,40),(65,44),(70,48)],'R',2);c.outline();return c

EVERYDAY_PROPERTIES={
 'wet':(frame_wet,'A saturated shirt visibly drips water from its hem.'),
 'dry':(frame_dry,'Dry laundry hangs in sunshine with no remaining moisture.'),
 'dirty':(frame_dirty,'A mud-covered boot leaves dirty footprints.'),
 'broken':(frame_broken,'A snapped pencil is separated into unusable pieces.'),
 'heavy':(frame_heavy,'A strained person can barely lift a large weight.'),
 'strong':(frame_strong,'A flexed arm shows a prominent muscular biceps.'),
 'comfortable':(frame_comfortable,'A relaxed person settles into a soft cushioned armchair.'),
 'uncomfortable':(frame_uncomfortable,'A person shifts awkwardly on a narrow hard stool.'),
}
