"""Individually drawn domestic animals with species-specific movement. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cat(f,n):
    c=Canvas();t=f/n
    # Seated cat with pointed ears, whiskers and a gently curling tail.
    d=round(6*sin(t*2*pi));line(c,[(49,65),(65,66),(71,56),(69+d//2,43),(61+d,37)],'T',8);poly(c,[(27,41),(46,39),(55,48),(58,63),(52,72),(23,72),(18,63),(19,51)],'T');poly(c,[(18,19),(30,24),(42,23),(53,15),(55,37),(50,47),(37,52),(23,48),(15,39)],'T');poly(c,[(20,23),(27,28),(20,32)],'M');poly(c,[(45,26),(51,21),(51,32)],'M');poly(c,[(24,47),(35,50),(43,46),(45,64),(35,70),(25,65)],'L');c.rect(23,34,8,4 if t<.8 else 1,'G');c.rect(42,34,8,4 if t<.8 else 1,'G');c.rect(27,34,2,4 if t<.8 else 1,'K');c.rect(45,34,2,4 if t<.8 else 1,'K');poly(c,[(32,40),(40,40),(36,44)],'m');line(c,[(36,44),(33,46),(29,44)],'H',1);line(c,[(36,44),(39,46),(43,44)],'H',1)
    for y in (40,44):line(c,[(22,y),(6,y-3)],'H',1);line(c,[(49,y),(65,y-3)],'H',1)
    c.rect(23,65,11,8,'L');c.rect(39,65,11,8,'L');c.outline();return c


def frame_dog(f,n):
    c=Canvas();t=f/n
    # A standing floppy-eared dog wags its raised tail.
    d=round(9*sin(t*6*pi));line(c,[(17,38),(9,29),(11+d//2,17)],'H',7);poly(c,[(17,33),(42,31),(53,40),(53,55),(17,55),(11,44)],'T');c.rect(18,51,9,20,'T');c.rect(36,51,9,20,'H');c.rect(45,48,9,23,'T');c.rect(15,68,14,6,'L');c.rect(42,68,14,6,'L');poly(c,[(42,19),(57,13),(68,23),(69,38),(76,40),(75,49),(59,52),(45,45)],'T');poly(c,[(43,19),(51,20),(53,39),(46,44),(39,37),(39,25)],'H');poly(c,[(59,35),(70,35),(76,40),(75,47),(63,48),(57,43)],'L');c.rect(60,26,5,5,'K');c.rect(71,38,5,5,'K');c.rect(58,46,7,3,'m');c.rect(53,50,5,7,'R');c.rect(56,54,4,4,'Y');c.outline();return c


def frame_rabbit(f,n):
    c=Canvas();t=f/n
    # Crouching rabbit with tall ears, compact forepaws and a twitching nose.
    d=round(2*sin(t*2*pi));poly(c,[(18,51),(24,38),(39,34),(52,43),(58,58),(51,71),(22,71),(13,62)],'N');poly(c,[(11,50),(18,47),(23,53),(22,62),(15,65),(8,60)],'W');poly(c,[(40,31),(38,13),(42,5),(48,7),(51,28),(55,10+d),(61,7+d),(65,14+d),(59,36)],'N');poly(c,[(43,12),(46,10),(47,29),(44,29)],'M');poly(c,[(58,14+d),(62,14+d),(57,31),(54,31)],'M');poly(c,[(40,33),(51,29),(63,35),(69,47),(63,56),(49,58),(39,47)],'W');c.rect(55,39,5,5,'K');c.rect(65,46+round(sin(t*8*pi)),5,4,'M');line(c,[(65,49),(61,52)],'D',1);line(c,[(64,47),(75,44)],'N',1);line(c,[(64,51),(75,53)],'N',1);poly(c,[(23,51),(34,48),(43,55),(42,64),(34,68),(17,68)],'W');c.rect(46,57,9,14,'N');c.rect(45,68,15,5,'W');c.outline();return c


def frame_hamster(f,n):
    c=Canvas();t=f/n
    # Round hamster holds a seed in its tiny forepaws and nibbles.
    poly(c,[(15,33),(22,18),(36,14),(52,17),(64,28),(68,45),(62,63),(51,72),(29,72),(14,62),(10,46)],'T');poly(c,[(17,22),(14,12),(22,7),(31,12),(32,23)],'T');poly(c,[(49,22),(49,12),(58,7),(65,13),(63,25)],'T');c.rect(19,13,7,7,'M');c.rect(54,13,7,7,'M');poly(c,[(20,45),(29,35),(51,35),(61,45),(58,61),(49,69),(31,69),(21,60)],'L');c.rect(23,30,6,6,'K');c.rect(51,30,6,6,'K');c.rect(25,31,2,2,'W');c.rect(53,31,2,2,'W');c.rect(36,39,8,5,'H');c.rect(36,45,8,3+round(2*abs(sin(t*8*pi))),'K');c.rect(39,45,3,3,'W');poly(c,[(36,53),(40,49),(45,53),(42,64),(38,64)],'H');d=round(2*sin(t*4*pi));line(c,[(24,53),(31,59),(37,55+d)],'T',6);line(c,[(56,53),(49,59),(44,55+d)],'T',6);c.rect(22,69,13,5,'S');c.rect(46,69,13,5,'S');c.outline();return c


def frame_mouse(f,n):
    c=Canvas();t=f/n
    # Small grey mouse with rounded ears, pointed snout and long thin tail.
    d=round(4*sin(t*2*pi));line(c,[(21,57),(8,60),(5,49),(10,39+d),(19,39+d)],'M',3);poly(c,[(18,39),(29,28),(45,29),(56,39),(56,55),(43,64),(23,63),(14,53)],'N');poly(c,[(39,32),(51,25),(61,33),(73,44),(69,50),(53,55),(43,46)],'n');poly(c,[(39,30),(34,19),(40,12),(50,13),(55,23),(51,32)],'N');poly(c,[(41,18),(47,17),(50,23),(46,28),(40,25)],'M');poly(c,[(53,28),(54,20),(61,18),(67,25),(63,33)],'N');c.rect(58,35,5,5,'K');c.rect(70,43,5,4,'m');c.rect(28,60,11,5,'M');c.rect(49,54,10,5,'M');line(c,[(66,43),(76,38)],'D',1);line(c,[(66,47),(76,50)],'D',1);c.outline();return c


def frame_pet(f,n):
    c=Canvas();t=f/n
    # A small companion dog sits next to its owner and a food bowl.
    c.rect(8,9,25,26,'E');c.rect(8,9,25,6,'h');c.rect(14,20,4,3,'K');c.rect(25,20,4,3,'K');line(c,[(15,29),(21,32),(27,29)],'K',1);c.rect(5,35,31,34,'G');c.rect(12,69,18,5,'D');poly(c,[(43,47),(56,43),(63,49),(65,68),(39,68),(39,56)],'T');poly(c,[(42,28),(56,25),(65,31),(67,43),(58,51),(44,48),(38,40)],'T');poly(c,[(40,28),(35,34),(35,43),(43,45),(47,33)],'H');poly(c,[(59,28),(67,30),(72,39),(68,46),(63,44)],'H');c.rect(47,35,4,4,'K');c.rect(58,35,4,4,'K');c.rect(51,41,7,4,'K');c.rect(46,49,15,4,'R');c.rect(51,52,5,4,'Y');d=round(3*sin(t*2*pi));line(c,[(32,42),(39,34+d),(49,26+d)],'E',5);poly(c,[(57,69),(75,69),(72,75),(60,75)],'B');c.outline();return c


def frame_bark(f,n):
    c=Canvas();t=f/n
    # A close-up of a dog opening its mouth and producing bursts of sound.
    poly(c,[(8,20),(19,12),(36,13),(48,23),(53,36),(64,39),(64,47),(48,54),(23,54),(10,45)],'T');poly(c,[(12,17),(25,18),(28,35),(20,50),(11,47),(5,33)],'H');c.rect(37,27,6,6,'K');c.rect(57,36,7,6,'K');d=round(7*abs(sin(t*6*pi)));poly(c,[(46,44),(65,44),(61,51+d),(46,54+d)],'K');c.rect(49,45,10,3,'W');c.rect(49,50+d,8,3,'M');poly(c,[(21,54),(44,54),(50,72),(14,72)],'T');c.rect(19,55,26,5,'R');c.rect(35,59,5,5,'Y');
    if d>2:line(c,[(67,27),(72,34),(72,43),(67,50)],'O',2);line(c,[(72,20),(77,28),(77,49),(72,57)],'O',2)
    c.outline();return c


def frame_walk_dog(f,n):
    c=Canvas();t=f/n
    # A person and their leashed dog walk side by side along a path.
    c.rect(5,70,70,5,'T');d=round(4*sin(t*6*pi));c.rect(17,8,18,19,'S');c.rect(17,8,18,5,'A');c.rect(29,17,3,3,'K');c.rect(15,27,21,24,'B');line(c,[(20,50),(16+d,60),(14+d,69)],'D',5);line(c,[(30,50),(34-d,60),(37-d,69)],'D',5);line(c,[(34,31),(42,39),(45,35)],'S',5);line(c,[(45,35),(51,47),(56,48)],'H',2);poly(c,[(43,50),(60,49),(67,55),(64,62),(43,62)],'T');poly(c,[(59,43),(67,40),(73,45),(74,52),(65,55),(59,51)],'T');c.rect(69,45,3,3,'K');c.rect(73,49,3,3,'K');c.rect(58,47,5,8,'R');line(c,[(46,61),(44+d//2,68)],'H',4);line(c,[(62,61),(65-d//2,68)],'H',4);line(c,[(44,53),(38,47+d//2)],'H',4);c.outline();return c

ANIMALS_PETS={
 'cat':(frame_cat,'A seated cat with pointed ears, whiskers, blinking eyes and a curling tail.'),
 'dog':(frame_dog,'A standing floppy-eared dog wags its tail.'),
 'rabbit':(frame_rabbit,'A crouching rabbit with tall ears, rounded hindquarters and a twitching nose.'),
 'hamster':(frame_hamster,'A round hamster holds a seed between its forepaws and nibbles.'),
 'mouse':(frame_mouse,'A small grey mouse with rounded ears, a pointed snout and a moving thin tail.'),
 'pet':(frame_pet,'A companion dog sits beside its owner, receives affection and has its own bowl.'),
 'bark':(frame_bark,'A dog opens its mouth and produces repeated bursts of sound.'),
 'walk the dog':(frame_walk_dog,'A person walks beside a dog attached to a leash.'),
}
