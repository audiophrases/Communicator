"""Individually drawn woodland and forest animals. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_bear(f,n):
    c=Canvas();t=f/n
    # A stocky brown bear with rounded ears, broad paws and a short tail.
    poly(c,[(9,35),(18,23),(34,21),(49,29),(55,44),(49,59),(16,60),(7,49)],'H');poly(c,[(11,39),(19,30),(38,29),(48,41),(43,53),(17,54)],'T');c.rect(12,31,7,9,'H')
    for x,col in ((13,'H'),(24,'T'),(40,'H'),(49,'T')):c.rect(x,54,10,17,col);c.rect(x-1,68,12,6,'H')
    d=round(2*sin(t*2*pi));poly(c,[(44,24+d),(52,15+d),(66,16+d),(74,27+d),(72,43+d),(60,50+d),(46,42+d)],'H');poly(c,[(45,23+d),(42,14+d),(48,9+d),(55,13+d),(55,22+d)],'H');poly(c,[(64,18+d),(68,9+d),(75,12+d),(76,20+d),(71,25+d)],'H');c.rect(47,14+d,5,5,'T');c.rect(70,13+d,4,5,'T');c.rect(61,26+d,5,4,'K');poly(c,[(58,34+d),(69,32+d),(76,38+d),(73,45+d),(62,46+d),(55,41+d)],'T');c.rect(70,34+d,6,5,'K');line(c,[(65,43+d),(71,43+d)],'K',1);c.outline();return c


def frame_fox(f,n):
    c=Canvas();t=f/n
    # Red fox with a narrow muzzle, large pointed ears and a bushy white-tipped tail.
    d=round(4*sin(t*2*pi));poly(c,[(27,40),(18,28+d),(8,25+d),(4,33+d),(9,45+d),(18,53+d),(31,54)],'O');poly(c,[(8,25+d),(4,33+d),(9,45+d),(14,48+d),(17,39+d),(14,29+d)],'W');poly(c,[(24,32),(39,29),(52,37),(50,51),(28,55),(20,44)],'O');poly(c,[(29,43),(48,43),(46,52),(29,54)],'L')
    for x,col in ((26,'O'),(35,'o'),(46,'O'),(51,'o')):c.rect(x,50,5,20,col);c.rect(x-1,66,7,7,'H')
    poly(c,[(46,23),(46,9),(57,18),(65,16),(72,7),(73,26),(70,35),(76,42),(70,46),(57,43),(47,35)],'O');poly(c,[(49,15),(55,22),(49,25)],'H');poly(c,[(69,15),(69,25),(64,22)],'H');poly(c,[(54,32),(62,35),(75,41),(70,46),(57,43)],'W');c.rect(63,27,5,4,'K');c.rect(72,40,5,4,'K');c.outline();return c


def frame_wolf(f,n):
    c=Canvas();t=f/n
    # Long-legged grey wolf raises its pointed muzzle in a howl.
    poly(c,[(16,34),(8,36),(5,47),(8,58),(14,53),(22,42)],'D');poly(c,[(15,29),(39,27),(52,35),(49,52),(19,54),(11,43)],'N');poly(c,[(17,29),(37,27),(47,34),(34,39),(16,37)],'D');
    for x,col in ((18,'N'),(26,'n'),(41,'N'),(49,'n')):c.rect(x,50,6,21,col);c.rect(x-1,69,8,5,'D')
    d=round(4*sin(t*pi));poly(c,[(43,35),(43,21-d),(50,14-d),(59,19-d),(65,14-d),(71,17-d),(67,27-d),(73,32-d),(68,39-d),(56,44),(49,49)],'N');poly(c,[(45,24-d),(43,8-d),(54,17-d),(56,25-d)],'D');poly(c,[(56,19-d),(60,7-d),(65,17-d)],'D');poly(c,[(58,28-d),(67,23-d),(74,30-d),(68,35-d),(58,38-d)],'W');c.rect(61,23-d,5,3,'Y');c.rect(64,23-d,2,3,'K');c.rect(70,28-d,5,5,'K');line(c,[(62,35-d),(70,33-d)],'K',1);c.outline();return c


def frame_panda(f,n):
    c=Canvas();t=f/n
    # A giant panda sits and chews a bamboo stem.
    poly(c,[(20,39),(58,39),(68,56),(61,72),(20,72),(11,57)],'W');poly(c,[(15,49),(28,49),(35,61),(27,73),(15,71),(9,62)],'D');poly(c,[(52,49),(64,49),(71,61),(64,73),(52,72),(45,63)],'D');poly(c,[(15,17),(12,9),(18,4),(27,5),(33,14),(27,23)],'D');poly(c,[(47,14),(53,5),(62,4),(69,10),(65,22)],'D');poly(c,[(18,19),(30,12),(50,12),(63,21),(67,35),(59,46),(40,51),(21,45),(13,33)],'W');poly(c,[(22,25),(29,21),(36,25),(36,35),(28,39),(20,32)],'D');poly(c,[(45,25),(52,21),(60,26),(61,33),(54,39),(45,35)],'D');c.rect(28,27,4,4,'W');c.rect(51,27,4,4,'W');c.rect(29,28,2,3,'K');c.rect(52,28,2,3,'K');c.rect(35,36,10,5,'K');d=round(2*sin(t*6*pi));c.rect(36,43,8,2+d//2+1,'D');line(c,[(55,68),(70,20)],'G',4);poly(c,[(64,35),(56,23),(61,22),(69,29)],'g');poly(c,[(68,26),(72,12),(76,11),(75,22)],'G');line(c,[(50,58),(57,47),(63,44+d)],'D',9);c.outline();return c


def frame_monkey(f,n):
    c=Canvas();t=f/n
    # A monkey grips an overhead branch with its long arms; its tail curls below.
    line(c,[(5,8),(75,8)],'H',7);d=round(4*sin(t*2*pi));line(c,[(40,54),(54,62),(68,59),(71,49),(64+d//2,44),(58+d//2,49)],'H',5);poly(c,[(28,33),(46,33),(53,46),(48,59),(34,59),(25,47)],'H');poly(c,[(32,40),(43,40),(47,52),(38,56),(29,50)],'T');line(c,[(30,38),(19,26),(20,12)],'H',8);line(c,[(47,38),(58,26),(58,12)],'H',8);c.rect(15,5,10,9,'T');c.rect(53,5,10,9,'T');line(c,[(32,55),(24,63),(26,73)],'H',7);line(c,[(46,55),(48,64),(44,73)],'H',7);poly(c,[(25,18),(33,12),(45,12),(54,20),(54,32),(45,39),(33,39),(24,31)],'H');c.rect(19,22,10,11,'T');c.rect(50,22,10,11,'T');poly(c,[(29,23),(35,18),(41,22),(47,18),(51,25),(49,33),(40,37),(31,33)],'T');c.rect(33,25,4,4,'K');c.rect(44,25,4,4,'K');line(c,[(35,32),(40,34),(45,32)],'K',1);c.outline();return c


def frame_owl(f,n):
    c=Canvas();t=f/n
    # A front-facing owl has large round eyes, a hooked beak and layered feathers.
    line(c,[(5,67),(75,67)],'H',7);poly(c,[(18,27),(16,13),(29,21),(51,21),(64,13),(62,29),(68,45),(57,63),(40,68),(23,63),(12,45)],'T');poly(c,[(13,33),(25,36),(28,58),(20,64),(11,48)],'H');poly(c,[(67,33),(55,36),(52,58),(60,64),(69,48)],'H');poly(c,[(28,41),(52,41),(56,56),(46,64),(34,64),(24,56)],'L');
    for x in (28,51):
        poly(c,[(x+round(12*cos(a*pi/12)),32+round(12*sin(a*pi/12))) for a in range(24)],'L');poly(c,[(x+round(8*cos(a*pi/12)),32+round(8*sin(a*pi/12))) for a in range(24)],'Y');c.rect(x-3,28,7,8 if t<.8 else 1,'K')
    poly(c,[(35,37),(45,37),(40,46)],'O');
    for x,y in ((31,48),(43,48),(37,56)):line(c,[(x,y),(x+3,y+3),(x+6,y)],'T',2)
    c.rect(27,65,11,6,'O');c.rect(43,65,11,6,'O');c.outline();return c


def frame_eagle(f,n):
    c=Canvas();t=f/n
    # A broad-winged eagle glides, flexing the tips of its primary feathers.
    d=round(7*sin(t*2*pi));poly(c,[(35,29),(25,16+d),(7,8+d),(4,17+d),(10,22+d),(7,28+d),(18,31+d),(15,36+d),(28,39),(36,45)],'H');poly(c,[(45,29),(55,16+d),(73,8+d),(76,17+d),(70,22+d),(73,28+d),(62,31+d),(65,36+d),(52,39),(44,45)],'H');line(c,[(12,17+d),(25,24+d),(35,37)],'T',3);line(c,[(68,17+d),(55,24+d),(45,37)],'T',3);poly(c,[(31,28),(45,28),(51,41),(46,55),(40,60),(33,54),(29,42)],'H');poly(c,[(33,27),(33,16),(40,11),(49,14),(53,22),(46,32),(37,33)],'W');c.rect(45,18,4,3,'K');poly(c,[(51,22),(60,25),(54,31),(49,27)],'Y');poly(c,[(35,52),(45,52),(51,67),(43,65),(40,71),(37,65),(29,67)],'W');c.rect(32,49,5,7,'Y');c.rect(43,49,5,7,'Y');c.outline();return c


def frame_bird(f,n):
    c=Canvas();t=f/n
    # A small songbird perches on a branch and flicks its wings.
    line(c,[(5,66),(75,60)],'H',7);poly(c,[(21,63),(14,48),(7,39),(12,37),(30,49),(34,59)],'B');poly(c,[(23,33),(33,24),(49,25),(60,38),(56,53),(42,61),(28,56),(19,45)],'B');poly(c,[(37,40),(53,35),(57,43),(49,55),(38,58),(28,50)],'L');poly(c,[(43,23),(51,16),(62,17),(70,25),(68,36),(58,42),(46,37)],'B');c.rect(59,25,5,5,'K');c.rect(60,25,2,2,'W');poly(c,[(68,28),(76,32),(68,36)],'Y');d=round(5*sin(t*2*pi));poly(c,[(26,34),(39,32-d),(48,42-d),(39,49),(27,52),(22,45)],'b');line(c,[(27,38),(38,37-d),(42,43-d)],'C',2);line(c,[(34,57),(33,64),(39,64)],'O',2);line(c,[(44,58),(44,63),(50,63)],'O',2);c.outline();return c

ANIMALS_WOODLAND={
 'bear':(frame_bear,'A stocky brown bear with rounded ears, broad paws and a gently moving head.'),
 'fox':(frame_fox,'A red fox with pointed ears, a narrow muzzle and a bushy white-tipped tail.'),
 'wolf':(frame_wolf,'A grey wolf with long legs and a pointed muzzle raised in a howl.'),
 'panda':(frame_panda,'A seated giant panda with black eye patches holds and chews bamboo.'),
 'monkey':(frame_monkey,'A long-armed monkey hangs from a branch with a curling tail.'),
 'owl':(frame_owl,'A perched owl with oversized forward-facing eyes, layered feathers and a blink.'),
 'eagle':(frame_eagle,'A bald eagle glides with broad feathered wings, a white head and a hooked beak.'),
 'bird':(frame_bird,'A small blue songbird perches on a branch and flicks its wing.'),
}
