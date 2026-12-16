"""Individually drawn farm animals with characteristic anatomy and movement. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_cow(f,n):
    c=Canvas();t=f/n
    c.rect(5,73,70,3,'G');d=round(4*sin(t*2*pi));line(c,[(13,33),(7,40),(8+d,55)],'K',3);c.rect(6+d,53,5,7,'H');poly(c,[(13,27),(44,25),(53,33),(53,53),(18,56),(10,46)],'W');poly(c,[(14,28),(29,27),(35,38),(27,48),(12,44)],'D');poly(c,[(41,26),(51,33),(52,46),(42,49),(36,39)],'D');
    for x,col in ((16,'W'),(25,'N'),(41,'W'),(49,'N')):c.rect(x,51,6,20,col);c.rect(x,68,6,4,'D')
    c.rect(30,53,11,7,'M');c.rect(32,59,3,5,'M');c.rect(38,59,3,5,'M');poly(c,[(48,25),(53,18),(67,18),(73,28),(72,45),(62,51),(50,45)],'W');poly(c,[(52,20),(46,13),(43,7),(50,10),(56,18)],'T');poly(c,[(64,18),(71,9),(75,8),(72,17),(68,22)],'T');poly(c,[(49,24),(41,21),(40,28),(49,31)],'D');poly(c,[(68,23),(76,20),(76,27),(70,31)],'D');c.rect(55,30,4,4,'K');c.rect(66,30,4,4,'K');c.rect(51,39,20,11,'M');c.rect(55,43,4,3,'H');c.rect(64,43,4,3,'H');c.outline();return c


def frame_horse(f,n):
    c=Canvas();t=f/n
    # Long legs, elongated muzzle, arched neck and flowing mane distinguish a horse.
    d=round(5*sin(t*2*pi));line(c,[(13,33),(6,41),(8+d,56),(5+d,62)],'H',7);poly(c,[(14,29),(43,28),(51,35),(50,47),(37,53),(15,50),(10,40)],'T');poly(c,[(38,31),(44,20),(53,10),(63,12),(62,25),(54,42),(48,49)],'T');poly(c,[(38,30),(43,16),(49,10),(56,9),(51,23),(47,36)],'H');poly(c,[(53,12),(51,5),(56,6),(60,14),(65,5),(68,7),(66,16)],'T');poly(c,[(57,13),(67,15),(73,27),(70,34),(59,31),(53,24)],'T');c.rect(63,20,4,4,'K');c.rect(69,28,4,3,'H');
    for x,shift,col in ((16,d,'T'),(24,-d,'H'),(41,-d,'T'),(48,d,'H')):line(c,[(x,47),(x+shift//2,59),(x+shift,70)],col,5);c.rect(x+shift-2,70,6,4,'D')
    c.outline();return c


def frame_sheep(f,n):
    c=Canvas();t=f/n
    # Overlapping tufts of fleece, dark face and cloven hooves.
    for x in (19,29,45,54):c.rect(x,51,6,20,'D');c.rect(x-1,70,8,4,'K')
    for x,y,r in ((19,34,11),(31,25,13),(46,25,13),(55,37,12),(46,47,12),(29,47,13),(17,45,11),(35,36,16)):
        poly(c,[(x+round(r*cos(a*pi/12)),y+round(r*sin(a*pi/12))) for a in range(24)],'W');line(c,[(x-r//2,y+r//2),(x,y+r-2),(x+r//2,y+r//2)],'N',1)
    d=round(2*sin(t*2*pi));poly(c,[(54,25+d),(65,23+d),(72,31+d),(69,49+d),(61,55+d),(53,47+d)],'D');poly(c,[(53,30+d),(44,25+d),(43,32+d),(54,37+d)],'D');poly(c,[(68,28+d),(77,24+d),(76,32+d),(70,36+d)],'D');c.rect(59,32+d,4,4,'W');c.rect(61,33+d,2,3,'K');c.rect(61,47+d,7,3,'K');poly(c,[(53,25+d),(55,17+d),(65,16+d),(71,24+d),(65,29+d)],'W');c.outline();return c


def frame_goat(f,n):
    c=Canvas();t=f/n
    d=round(4*sin(t*2*pi));line(c,[(16,34),(9,27+d),(8,20+d)],'W',5);poly(c,[(15,29),(43,29),(52,38),(48,51),(17,53),(11,43)],'W');poly(c,[(24,30),(38,30),(43,40),(31,47),(22,41)],'T');
    for x,col in ((18,'N'),(27,'W'),(41,'N'),(48,'W')):c.rect(x,49,5,21,col);c.rect(x-1,69,7,5,'D')
    poly(c,[(45,30),(50,16),(64,17),(70,27),(68,41),(57,49),(48,42)],'W');poly(c,[(51,18),(45,11),(46,5),(51,8),(57,17)],'T');poly(c,[(61,18),(63,8),(70,5),(69,12),(66,20)],'T');poly(c,[(50,22),(40,19),(38,25),(48,30)],'T');poly(c,[(65,23),(75,20),(75,28),(68,31)],'T');c.rect(60,27,6,3,'Y');c.rect(61,28,4,1,'K');c.rect(63,39,6,4,'D');poly(c,[(57,45),(66,44),(62+d//2,58),(57,54)],'N');c.outline();return c


def frame_pig(f,n):
    c=Canvas();t=f/n
    # Rounded body, broad snout and curled tail.
    d=round(2*sin(t*4*pi));line(c,[(13,39),(7,35),(5,28+d),(11,25+d),(15,29+d),(12,33+d),(9,30+d)],'m',3);poly(c,[(15,29),(29,23),(45,25),(56,36),(56,52),(46,62),(21,62),(12,52),(10,40)],'M');poly(c,[(17,45),(28,49),(49,48),(47,60),(23,60)],'S');
    for x in (20,31,44,52):c.rect(x,56,6,15,'M');c.rect(x,68,6,5,'m')
    poly(c,[(47,25),(59,20),(69,27),(72,44),(63,54),(49,49),(44,37)],'M');poly(c,[(48,27),(44,13),(57,20),(59,28)],'m');poly(c,[(61,22),(68,12),(72,19),(70,29)],'M');c.rect(58,31,5,4,'K');poly(c,[(63,39),(73,37),(77,42),(75,50),(64,51),(60,45)],'S');c.rect(65,42,3,5,'m');c.rect(72,41,3,5,'m');c.outline();return c


def frame_donkey(f,n):
    c=Canvas();t=f/n
    # Large upright ears, grey coat, short mane and dark tail tuft.
    d=round(3*sin(t*2*pi));line(c,[(14,32),(8,41),(9+d,56)],'D',3);c.rect(6+d,53,6,8,'D');poly(c,[(14,29),(42,29),(50,37),(48,51),(17,53),(10,42)],'N');poly(c,[(18,42),(42,42),(45,50),(18,52)],'W');
    for x,col in ((17,'N'),(25,'n'),(41,'N'),(48,'n')):c.rect(x,49,5,21,col);c.rect(x-1,69,7,5,'D')
    poly(c,[(39,32),(45,16),(59,14),(66,24),(58,44),(48,48)],'N');poly(c,[(42,28),(42,15),(49,11),(53,14),(48,29)],'D');poly(c,[(50,17),(46,5),(51,3),(57,15),(62,16),(63,4+d),(69,5+d),(69,21)],'N');line(c,[(51,6),(54,14)],'M',2);line(c,[(66,7+d),(66,17)],'M',2);poly(c,[(57,18),(68,20),(75,33),(72,42),(61,43),(55,35)],'N');poly(c,[(61,32),(73,31),(75,37),(70,43),(60,40)],'W');c.rect(62,24,4,4,'K');c.rect(70,35,3,3,'K');c.outline();return c


def frame_duck(f,n):
    c=Canvas();t=f/n
    # A mallard swims with a slight head movement, leaving ripples behind.
    c.rect(5,49,70,25,'C');d=round(2*sin(t*2*pi));poly(c,[(11,44),(22,35),(39,37),(52,45),(58,53),(49,64),(24,63),(14,56)],'T');poly(c,[(15,44),(6,37),(9,52),(22,58)],'H');poly(c,[(24,42),(35,39),(48,46),(43,54),(30,55)],'H');poly(c,[(29,45),(39,45),(44,50),(32,51)],'B');poly(c,[(47,43),(49,28+d),(63,27+d),(65,45),(56,53)],'W');poly(c,[(47,19+d),(54,12+d),(65,15+d),(70,23+d),(66,34+d),(54,35+d),(46,28+d)],'G');c.rect(60,21+d,4,4,'K');poly(c,[(68,24+d),(76,27+d),(76,31+d),(65,32+d)],'Y');
    for i in range(3):x=6+int((t*15+i*19)%54);c.rect(x,66+i%2*4,11,2,'W')
    c.outline();return c


def frame_feed(f,n):
    c=Canvas();t=f/n
    # A hand pours feed into a trough in front of a farm animal.
    poly(c,[(6,49),(73,49),(64,72),(15,72)],'H');c.rect(6,47,67,6,'T');c.rect(13,54,54,6,'Y');poly(c,[(48,6),(60,7),(71,17),(70,31),(62,40),(51,34),(44,22)],'W');c.rect(51,18,4,4,'K');c.rect(60,27,12,10,'M');poly(c,[(46,13),(41,6),(39,12),(43,20)],'T');poly(c,[(63,9),(70,4),(73,7),(68,15)],'T');poly(c,[(6,11),(16,7),(33,17),(33,25),(20,31),(7,21)],'S');poly(c,[(20,23),(36,18),(45,30),(31,39),(24,33)],'N');
    for i in range(7):y=34+int((t*26+i*7)%21);x=33+i%3*3;c.rect(x,y,3,3,'O')
    c.outline();return c

ANIMALS_FARM={
 'cow':(frame_cow,'A black-and-white cow with horns, an udder, broad muzzle and a swishing tail.'),
 'horse':(frame_horse,'A long-legged horse with an arched neck, flowing mane and animated stride.'),
 'sheep':(frame_sheep,'A sheep has a rounded woolly body, dark face and gently moving head.'),
 'goat':(frame_goat,'A goat has horns, a narrow beard, short raised tail and slender legs.'),
 'pig':(frame_pig,'A rounded pink pig with a broad snout and twitching curled tail.'),
 'donkey':(frame_donkey,'A grey donkey with long upright ears, short mane and dark tail tuft.'),
 'duck':(frame_duck,'A green-headed mallard swims through water, leaving ripples.'),
 'feed':(frame_feed,'A hand pours food into a trough for a waiting farm animal.'),
}
