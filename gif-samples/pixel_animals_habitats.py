"""Individual animal habitats, care and classification scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_nest(f,n):
    c=Canvas();t=f/n
    # A woven nest holds three eggs, one of which rocks gently.
    line(c,[(5,69),(75,64)],'H',8);poly(c,[(12,36),(25,29),(53,29),(68,36),(65,53),(53,64),(25,64),(15,53)],'T');poly(c,[(16,36),(31,31),(49,31),(64,36),(57,45),(23,45)],'H')
    for i,x in enumerate((25,40,55)):
        d=round(2*sin(t*4*pi)) if i==1 else 0;poly(c,[(x-7,37),(x-7+d,27),(x-3+d,18),(x+3+d,18),(x+7+d,27),(x+7,37),(x+3,42),(x-3,42)],'L');c.rect(x-4+d,26,3,7,'W')
    poly(c,[(12,40),(26,47),(54,47),(68,40),(65,53),(53,64),(25,64),(15,53)],'T')
    for i in range(4):
        y=46+i*4;line(c,[(17+i*2,y),(31,y+4),(48,y+2),(63-i*2,y-2)],'H',2)
    line(c,[(20,44),(38,59)],'L',2);line(c,[(45,49),(58,58)],'L',2);c.outline();return c


def frame_cage(f,n):
    c=Canvas();t=f/n
    # An empty cage has a visibly hinged wire door that swings open.
    c.rect(10,65,58,8,'B');line(c,[(12,65),(12,23),(24,9),(54,9),(66,23),(66,65)],'N',3);c.rect(34,5,10,5,'D');line(c,[(12,23),(66,23)],'N',3)
    for x in (20,28,36,44,52,60):line(c,[(x,17 if x in (20,60) else 10),(x,65)],'N',2)
    c.rect(22,33,27,26,'W');c.rect(22,33,27,3,'D');c.rect(22,56,27,3,'D');c.rect(22,33,3,26,'D');c.rect(46,33,3,26,'D');w=round(24*cos(min(1,t*1.5)*pi/2));line(c,[(24,34),(24+w,36),(24+w,55),(24,57)],'D',2)
    for i in range(1,4):x=24+round(w*i/4);line(c,[(x,35),(x,56)],'D',1)
    c.outline();return c


def frame_vet(f,n):
    c=Canvas();t=f/n
    # A veterinary professional examines a dog on an examination table.
    c.rect(8,9,26,27,'E');c.rect(8,9,26,6,'h');c.rect(14,20,4,3,'K');c.rect(25,20,4,3,'K');c.rect(5,36,32,33,'W');c.rect(10,40,5,12,'C');c.rect(23,40,5,12,'C');line(c,[(13,48),(13,55),(21,59),(26,54),(26,48)],'D',2);c.rect(28,38,7,8,'G');c.rect(30,39,3,6,'W');c.rect(29,41,5,2,'W');c.rect(37,61,38,7,'N');c.rect(41,68,4,6,'D');c.rect(67,68,4,6,'D');poly(c,[(40,48),(50,43),(65,43),(71,51),(67,59),(41,59)],'T');poly(c,[(57,43),(59,33),(67,30),(74,36),(75,43),(68,48),(59,47)],'T');poly(c,[(59,33),(54,32),(53,43),(60,44)],'H');c.rect(68,36,4,3,'K');c.rect(73,40,3,3,'K');d=round(3*sin(t*2*pi));line(c,[(34,43),(42,49),(50,49+d)],'E',5);line(c,[(26,54),(38,55),(47,50+d)],'D',2);c.rect(46,47+d,7,6,'N');c.outline();return c


def frame_zoo(f,n):
    c=Canvas();t=f/n
    # A visitor looks into a landscaped zoo enclosure containing a giraffe.
    c.rect(5,6,70,10,'G');c.rect(5,16,5,58,'T');c.rect(70,16,5,58,'T');c.rect(10,61,60,13,'G');poly(c,[(10,35),(23,22),(35,35)],'g');c.rect(19,35,5,26,'H');poly(c,[(33,42),(48,42),(55,49),(49,57),(34,57)],'Y');poly(c,[(46,44),(50,22),(58,22),(56,48)],'Y');poly(c,[(50,22),(60,18),(66,22),(65,29),(54,29)],'Y');c.rect(60,22,3,3,'K');c.rect(53,15,3,7,'H');c.rect(60,14,3,7,'H');
    for x,y in ((38,45),(48,43),(51,33),(54,24)):c.rect(x,y,5,4,'H')
    for x in (36,43,50):c.rect(x,54,4,13,'Y');c.rect(x,65,4,3,'H')
    for x in range(11,70,9):c.rect(x,44,2,24,'N')
    c.rect(10,44,60,3,'N');c.rect(10,55,60,3,'N');d=round(2*sin(t*4*pi));c.rect(14,48,13,12,'S');c.rect(14,48,13,4,'A');c.rect(12,60,17,14,'B');line(c,[(26,63),(33,56+d),(36,48+d)],'S',4);c.outline();return c


def frame_wild(f,n):
    c=Canvas();t=f/n
    # A free-roaming deer stands in a natural forest without fences or people.
    for x,y in ((12,11),(64,6)):
        c.rect(x-3,y+22,6,45,'H');poly(c,[(x,y),(x-12,y+29),(x+12,y+29)],'g');poly(c,[(x,y+12),(x-14,y+42),(x+14,y+42)],'G')
    c.rect(5,69,70,5,'G');poly(c,[(19,36),(40,34),(50,43),(46,53),(22,55),(15,46)],'T');poly(c,[(42,37),(48,23),(57,24),(59,35),(50,48)],'T');poly(c,[(49,22),(57,17),(67,24),(65,31),(53,32)],'T');c.rect(59,22,4,3,'K');c.rect(64,27,4,3,'H');line(c,[(51,23),(45,12),(45,6)],'H',2);line(c,[(46,15),(39,10)],'H',2);line(c,[(56,19),(60,9),(60,5)],'H',2);line(c,[(59,12),(66,8)],'H',2);d=round(3*sin(t*2*pi));poly(c,[(19,38),(12,30+d),(9,35+d),(16,44)],'L');
    for x in (23,30,42,49):line(c,[(x,51),(x-1,61),(x+1,69)],'T',4)
    c.outline();return c


def frame_hunt(f,n):
    c=Canvas();t=f/n
    # A fox stalks a small mouse, illustrating natural predatory behaviour without injury.
    c.rect(5,70,70,5,'G');x=18+round(10*min(1,t*1.4));poly(c,[(x-7,46),(x-14,39),(x-13,32),(x-5,35),(x+2,46)],'O');poly(c,[(x-14,39),(x-13,32),(x-8,34),(x-9,43)],'W');poly(c,[(x-8,45),(x+11,43),(x+19,52),(x+13,60),(x-7,60)],'O');poly(c,[(x+12,44),(x+12,35),(x+19,40),(x+24,36),(x+24,47),(x+29,52),(x+21,56),(x+12,52)],'O');c.rect(x+20,45,3,3,'K');c.rect(x+26,51,3,3,'K');line(c,[(x-4,58),(x-8,68)],'H',4);line(c,[(x+13,58),(x+17,68)],'H',4);d=round(2*sin(t*4*pi));poly(c,[(60,61),(63,54),(69,55),(75,62),(69,67),(60,67)],'N');c.rect(64,51+d,6,7,'N');c.rect(71,58,2,2,'K');line(c,[(60,65),(55,62),(54,56)],'M',2);c.outline();return c


def frame_animal(f,n):
    c=Canvas();t=f/n
    # Three diverse animals illustrate the broad animal category rather than one species.
    c.rect(5,6,70,30,'L');c.rect(5,40,33,34,'C');c.rect(42,40,33,34,'G');d=round(2*sin(t*2*pi));poly(c,[(13,19),(22,13),(37,13),(45,20),(41,26),(16,26)],'T');c.rect(17,25,5,8,'H');c.rect(35,25,5,8,'H');poly(c,[(38,13),(43,7),(52,8),(56,17),(65,20),(62,26),(43,25)],'T');c.rect(50,13,3,3,'K');line(c,[(15,19),(9,12+d)],'H',3);poly(c,[(10,56),(19,48),(29,52),(34,58),(28,65),(17,66)],'B');poly(c,[(12,55),(6,48+d),(6,65+d),(13,61)],'B');c.rect(27,54,3,3,'K');poly(c,[(46,58),(52,49),(60,48),(66,55),(64,64),(52,67)],'Y');poly(c,[(59,50),(65,43),(71,45),(73,52),(67,57)],'Y');c.rect(69,47,2,2,'K');poly(c,[(72,49),(76,51),(72,54)],'O');line(c,[(56,65),(56,70)],'O',2);c.outline();return c


def frame_insect(f,n):
    c=Canvas();t=f/n
    # Two distinct six-legged insects, a beetle and an ant, illustrate the category.
    c.rect(5,5,70,34,'L');c.rect(5,42,70,32,'W');d=round(2*sin(t*4*pi))
    for x in (25,34,43):line(c,[(x,19),(x-7,10+d)],'D',2);line(c,[(x,25),(x-7,35-d)],'D',2)
    poly(c,[(17,16),(24,9),(37,9),(45,16),(45,28),(37,34),(24,34),(17,27)],'R');line(c,[(18,22),(44,22)],'D',2);c.rect(24,14,5,5,'K');c.rect(33,25,5,5,'K');c.rect(45,16,9,12,'D');line(c,[(51,17),(57,10)],'D',2);line(c,[(51,26),(57,33)],'D',2)
    for x in (30,39,47):line(c,[(x,55),(x-5,46+d)],'H',2);line(c,[(x,60),(x-5,69-d)],'H',2)
    poly(c,[(12,52),(23,47),(33,52),(33,63),(23,69),(12,63)],'H');c.rect(32,53,13,10,'T');poly(c,[(44,51),(54,48),(61,54),(61,62),(53,68),(44,62)],'H');line(c,[(56,51),(65,45)],'H',2);line(c,[(58,63),(68,69)],'H',2);c.outline();return c

ANIMALS_HABITATS={
 'nest':(frame_nest,'A woven nest holds three eggs, one of which rocks gently.'),
 'cage':(frame_cage,'A wire animal cage has a hinged door that swings open.'),
 'vet':(frame_vet,'A veterinary professional examines a dog using a stethoscope.'),
 'zoo':(frame_zoo,'A visitor observes a giraffe in a landscaped zoo enclosure.'),
 'wild':(frame_wild,'A free-roaming deer stands in a forest without fences or people.'),
 'hunt':(frame_hunt,'A fox stalks a mouse, illustrating natural predation without injury.'),
 'animal':(frame_animal,'A mammal, fish and bird together illustrate the broad animal category.'),
 'insect':(frame_insect,'A beetle and an ant illustrate the insect category with six visible legs each.'),
}
