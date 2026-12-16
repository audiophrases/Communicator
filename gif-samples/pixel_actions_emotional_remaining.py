"""Individually drawn emotional and interpersonal actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_love(f,n):
    c=Canvas();t=f/n
    # Two people share an affectionate embrace beneath a heart.
    for x,skin,hair,shirt in ((27,'S','A','B'),(53,'E','h','G')):
        c.rect(x-12,32,24,24,skin);c.rect(x-12,32,24,6,hair);c.rect(x-7,42,4,3,'K');c.rect(x+4,42,4,3,'K');line(c,[(x-5,49),(x,52),(x+5,49)],'K',1);poly(c,[(x-12,56),(x+12,56),(x+17,65),(x+17,74),(x-17,74),(x-17,65)],shirt)
    line(c,[(15,63),(35,68),(57,59)],'S',6);line(c,[(65,63),(45,70),(24,59)],'E',6);d=round(2*sin(t*2*pi));poly(c,[(40,13),(30-d,5-d),(20-d,11),(20-d,20),(40,32+d),(60+d,20),(60+d,11),(50+d,5-d)],'R');c.outline();return c


def frame_hate(f,n):
    c=Canvas();t=f/n
    # A person reacts with intense aversion toward an unpleasant smell.
    c.rect(8,19,33,35,'S');c.rect(8,19,33,8,'H');line(c,[(13,30),(22,35)],'H',3);line(c,[(28,35),(36,30)],'H',3);c.rect(16,37,5,4,'K');c.rect(29,37,5,4,'K');line(c,[(16,48),(24,43),(33,48)],'K',3);poly(c,[(12,54),(37,54),(46,63),(46,74),(5,74),(5,63)],'R')
    c.rect(55,51,17,22,'N');c.rect(52,47,23,6,'D');c.rect(59,42,9,5,'D');d=round(4*sin(t*2*pi));line(c,[(59,40),(54+d,32),(62+d,25),(57+d,15)],'G',3);line(c,[(70,40),(65-d,31),(73-d,24),(68-d,15)],'g',3);line(c,[(39,60),(47,50),(45,40)],'S',6);c.outline();return c


def frame_dislike(f,n):
    c=Canvas();t=f/n
    # A mild negative reaction to a particular food, contrasted with strong hatred.
    c.rect(26,9,28,26,'E');c.rect(26,9,28,6,'h');c.rect(32,20,4,3,'K');c.rect(44,20,4,3,'K');line(c,[(35,30),(45,28)],'K',2);poly(c,[(28,35),(52,35),(64,45),(66,73),(14,73),(16,45)],'P')
    c.rect(5,63,70,11,'T');d=round(11*sin(t*pi));poly(c,[(16+d,53),(41+d,53),(47+d,60),(40+d,68),(17+d,68),(10+d,60)],'W');poly(c,[(22+d,59),(26+d,49),(35+d,50),(39+d,60)],'G');c.rect(29+d,59,3,7,'H');line(c,[(48,42),(43+d,53)],'E',6);line(c,[(61,14),(72,25)],'R',3);line(c,[(72,14),(61,25)],'R',3);c.outline();return c


def frame_enjoy(f,n):
    c=Canvas();t=f/n
    # A reader relaxes happily in an armchair with an open book.
    c.rect(9,28,62,43,'P');c.rect(14,32,52,35,'p');c.rect(5,48,13,22,'P');c.rect(62,48,13,22,'P');c.rect(12,70,6,6,'H');c.rect(62,70,6,6,'H');c.rect(26,10,28,29,'S');c.rect(26,10,28,7,'A');line(c,[(31,24),(35,21),(39,24)],'K',2);line(c,[(42,24),(46,21),(50,24)],'K',2);line(c,[(34,31),(40,34),(46,31)],'K',2);c.rect(22,39,36,23,'G');d=round(2*sin(t*2*pi));poly(c,[(18,43+d),(40,48+d),(62,43+d),(60,62+d),(40,67+d),(20,62+d)],'W');line(c,[(40,48+d),(40,67+d)],'N',2);line(c,[(24,50+d),(35,53+d)],'N',1);line(c,[(45,53+d),(56,50+d)],'N',1);c.outline();return c


def frame_admire(f,n):
    c=Canvas();t=f/n
    # A visitor looks up at a striking artwork with appreciative attention.
    c.rect(37,6,36,43,'H');c.rect(40,9,30,37,'Y');c.rect(43,12,24,31,'C');poly(c,[(43,39),(52,21),(61,33),(67,26),(67,43),(43,43)],'G');c.rect(57,15,7,7,'O');c.rect(9,38,23,23,'E');c.rect(9,38,23,6,'h');c.rect(24,46,4,4,'K');line(c,[(20,55),(25,57),(29,54)],'K',1);poly(c,[(11,61),(30,61),(40,74),(4,74)],'B');line(c,[(28,43),(39,29)],'N',1);d=round(2*sin(t*2*pi));line(c,[(12,16-d),(12,26+d)],'Y',2);line(c,[(7-d,21),(17+d,21)],'Y',2);c.outline();return c


def frame_appreciate(f,n):
    c=Canvas();t=f/n
    # A person acknowledges another person's thoughtful effort with gratitude.
    for x,skin,hair,shirt in ((8,'S','H','G'),(49,'E','h','P')):
        c.rect(x,15,23,24,skin);c.rect(x,15,23,6,hair);c.rect(x+5,25,4,3,'K');c.rect(x+15,25,4,3,'K');line(c,[(x+6,33),(x+12,36),(x+18,33)],'K',1);c.rect(x-2,39,27,34,shirt)
    c.rect(28,45,24,22,'W');c.rect(32,49,16,3,'B');c.rect(32,55,12,2,'N');line(c,[(32,61),(36,64),(45,58)],'G',2);line(c,[(28,55),(34,58)],'S',5);line(c,[(51,56),(46,59)],'E',5);d=round(3*sin(t*pi));poly(c,[(61,7-d),(54,3-d),(49,8-d),(51,14-d),(61,21-d),(71,14-d),(73,8-d),(68,3-d)],'M');c.outline();return c


def frame_annoy(f,n):
    c=Canvas();t=f/n
    # Repeated tapping interrupts a person who is trying to read.
    c.rect(8,17,30,32,'S');c.rect(8,17,30,7,'A');line(c,[(13,29),(21,33)],'H',2);line(c,[(26,33),(34,29)],'H',2);c.rect(16,35,4,4,'K');c.rect(28,35,4,4,'K');line(c,[(17,44),(29,44)],'K',2);c.rect(5,49,36,25,'B');poly(c,[(8,54),(23,58),(38,54),(38,72),(23,75),(8,72)],'W');line(c,[(23,58),(23,75)],'N',2)
    c.rect(47,54,28,7,'T');d=round(6*abs(sin(t*6*pi)));line(c,[(75,15),(60,27),(57,48-d)],'E',8);c.rect(53,42-d,8,11,'E');
    if d<3:line(c,[(48,44),(44,40)],'O',2);line(c,[(65,44),(69,40)],'O',2)
    c.outline();return c


def frame_frighten(f,n):
    c=Canvas();t=f/n
    # A harmless sudden pop startles a person into a frightened reaction.
    d=round(3*sin(t*pi)) if t>.35 else 0;c.rect(8-d,26,28,28,'E');c.rect(8-d,26,28,6,'h');c.rect(13-d,37,6,5,'W');c.rect(25-d,37,6,5,'W');c.rect(16-d,38,3,4,'K');c.rect(28-d,38,3,4,'K');c.rect(19-d,47,8,6 if t>.35 else 2,'K');poly(c,[(10-d,54),(34-d,54),(43-d,65),(43-d,74),(4-d,74),(4-d,65)],'P')
    if t<.35:
        poly(c,[(47,15),(57,9),(68,12),(74,23),(71,35),(61,45),(51,39),(45,28)],'R');line(c,[(61,45),(57,57),(64,73)],'D',1)
    else:
        poly(c,[(44,25),(52,22),(49,10),(60,17),(68,5),(70,19),(76,24),(68,31),(72,43),(61,37),(50,45),(52,32)],'Y');c.rect(59,24,5,8,'O');line(c,[(39,61),(32,47),(37,36)],'E',5);line(c,[(6,62),(4,49),(11,38)],'E',5)
    c.outline();return c

ACTIONS_EMOTIONAL_REMAINING={
 'love':(frame_love,'Two people share an affectionate embrace beneath a heart.'),
 'hate':(frame_hate,'A person shows intense aversion to an unpleasant smell.'),
 'dislike':(frame_dislike,'A person mildly rejects a particular food by pushing its plate aside.'),
 'enjoy':(frame_enjoy,'A happy reader relaxes in a comfortable armchair with a book.'),
 'admire':(frame_admire,'A visitor looks appreciatively at a striking framed artwork.'),
 'appreciate':(frame_appreciate,'A person acknowledges another person for their thoughtful completed work.'),
 'annoy':(frame_annoy,'Repeated tapping interrupts and irritates a person who is reading.'),
 'frighten':(frame_frighten,'A sudden balloon pop causes a person to react with fear.'),
}
