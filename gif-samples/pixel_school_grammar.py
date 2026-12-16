"""Individually authored grammatical concepts. These inherently abstract scenes require later comprehension review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_a(f,n):
    c=Canvas();t=f/n
    # Indefinite article before a consonant: one book from several interchangeable books.
    for i,x in enumerate((8,32,56)):
        c.rect(x,9,16,24,'B');c.rect(x+3,12,3,18,'W');c.rect(x+8,15,5,4,'L')
    c.rect(6,43,68,31,'W');c.rect(11,49,16,19,'Y')
    line(c,[(15,63),(19,53),(23,63)],'D',2);line(c,[(17,59),(21,59)],'D',2)
    x=39+round(3*sin(t*2*pi));c.rect(x,47,19,23,'B');c.rect(x+3,50,3,17,'W');c.rect(x+8,53,8,5,'L')
    c.outline();return c


def frame_an(f,n):
    c=Canvas();t=f/n
    # Indefinite article before a vowel sound: an apple selected from interchangeable apples.
    for x in (16,40,64):
        poly(c,[(x-7,17),(x-3,13),(x,15),(x+3,13),(x+7,17),(x+7,25),(x+3,30),(x-3,30),(x-7,25)],'R');c.rect(x,8,2,7,'H');c.rect(x+2,9,5,3,'G')
    c.rect(6,43,68,31,'W');c.rect(10,49,27,19,'Y')
    line(c,[(14,64),(18,53),(22,64)],'D',2);line(c,[(16,59),(20,59)],'D',1);line(c,[(25,64),(25,53),(33,64),(33,53)],'D',2)
    y=53+round(2*sin(t*2*pi));poly(c,[(47,y),(52,y-4),(57,y-2),(62,y-4),(68,y),(68,y+9),(63,y+15),(52,y+15),(47,y+9)],'R');c.rect(57,y-9,3,8,'H');c.rect(60,y-8,6,3,'G')
    c.outline();return c


def frame_the(f,n):
    c=Canvas();t=f/n
    # Definite article identifies a specific previously indicated object.
    for x,col in ((8,'B'),(32,'R'),(56,'G')):c.rect(x,13,16,24,col);c.rect(x+3,16,3,18,'W');c.rect(x+8,20,5,4,'L')
    d=round(2*sin(t*2*pi));line(c,[(29-d,9),(51+d,9),(51+d,40),(29-d,40),(29-d,9)],'O',2)
    c.rect(5,48,70,25,'W');c.rect(9,53,37,15,'Y')
    line(c,[(12,56),(20,56)],'D',2);line(c,[(16,56),(16,65)],'D',2);line(c,[(23,56),(23,65),(23,60),(30,60),(30,56),(30,65)],'D',2);line(c,[(42,56),(34,56),(34,65),(42,65)],'D',2);line(c,[(34,60),(40,60)],'D',2)
    c.rect(54,50,16,22,'R');c.rect(57,53,3,16,'W');c.rect(62,56,5,4,'L');c.outline();return c


def frame_about(f,n):
    c=Canvas();t=f/n
    # A conversation has a specific topic: two people talk about a cat.
    for x,skin,hair,col in ((17,'S','H','B'),(63,'E','h','G')):
        c.rect(x-8,42,17,17,skin);c.rect(x-8,42,17,5,hair);c.rect(x-4,51,3,3,'K');c.rect(x+3,51,3,3,'K');c.rect(x-10,59,21,15,col)
    poly(c,[(15,5),(65,5),(65,30),(49,30),(43,38),(35,30),(15,30)],'W')
    poly(c,[(27,25),(27,10),(34,16),(46,16),(53,10),(53,25),(47,29),(33,29)],'T');c.rect(32,21,4,3,'K');c.rect(45,21,4,3,'K');c.rect(39,26,3,2,'K')
    d=round(2*sin(t*4*pi));line(c,[(25,62),(33,51+d)],'S',4);line(c,[(55,62),(47,51-d)],'E',4);c.outline();return c


def frame_as(f,n):
    c=Canvas();t=f/n
    # A person acting in the role of a doctor; as in a capacity or role.
    c.rect(7,8,24,24,'E');c.rect(7,8,24,6,'h');c.rect(12,21,4,4,'K');c.rect(24,21,4,4,'K');c.rect(5,32,28,40,'B')
    c.rect(49,8,24,24,'E');c.rect(49,8,24,6,'h');c.rect(54,21,4,4,'K');c.rect(66,21,4,4,'K');c.rect(47,32,28,40,'W');c.rect(58,33,6,25,'C')
    line(c,[(53,33),(53,45),(57,49),(65,49),(69,45),(69,33)],'D',2);line(c,[(61,49),(61,56),(67,59)],'D',2);c.rect(65,57,5,5,'N')
    x=33+round(3*sin(t*2*pi));poly(c,[(x,17),(x+7,17),(x+7,13),(x+15,22),(x+7,31),(x+7,27),(x,27)],'O');c.outline();return c


def frame_of(f,n):
    c=Canvas();t=f/n
    # Part-whole relationship: one slice of a complete orange.
    c.rect(6,10,68,60,'W');x,y=25,39
    for r,col in ((18,'O'),(15,'Y')):poly(c,[(x+round(r*cos(i*pi/16)),y+round(r*sin(i*pi/16))) for i in range(32)],col)
    for i in range(8):a=i*pi/4;line(c,[(x,y),(x+round(14*cos(a)),y+round(14*sin(a)))],'W',1)
    d=round(8*min(1,t*1.7));poly(c,[(x,y),(x+12,y-12),(x+17,y),(x,y)],'W');poly(c,[(43+d,39),(55+d,27),(60+d,39)],'O');poly(c,[(46+d,38),(55+d,30),(57+d,38)],'Y')
    line(c,[(42,55),(55+d,55)],'O',2);poly(c,[(52+d,50),(62+d,55),(52+d,60)],'O');c.outline();return c


def frame_mean(f,n):
    c=Canvas();t=f/n
    # A speaker asks what a word means and receives a concrete visual referent.
    c.rect(5,7,70,24,'W');c.rect(5,7,70,4,'B')
    line(c,[(15,16),(15,26),(24,26)],'D',2);line(c,[(29,26),(33,16),(37,26)],'D',2);line(c,[(31,22),(35,22)],'D',1);line(c,[(42,26),(42,16),(47,22),(52,16),(52,26)],'D',2);line(c,[(57,26),(57,16),(65,16),(67,19),(65,22),(57,22)],'D',2)
    line(c,[(40,33),(40,43)],'O',3);poly(c,[(34,39),(46,39),(40,47)],'O')
    c.rect(37,60,6,11,'H');c.rect(28,71,24,4,'T');poly(c,[(31,47),(49,47),(57,61),(23,61)],'Y' if t>.35 else 'N');c.rect(27,59,26,3,'T')
    c.outline();return c

SCHOOL_GRAMMAR={
 'a':(frame_a,'One nonspecific book is paired with the indefinite article a.'),
 'an':(frame_an,'One nonspecific apple is paired with the indefinite article an.'),
 'the':(frame_the,'A specifically identified red book is paired with the definite article the.'),
 'about':(frame_about,'Two people talk about a specific topic, represented by a cat.'),
 'as':(frame_as,'A person acts in the capacity of a doctor; role sense.'),
 'of':(frame_of,'An orange slice belongs to a whole orange; part-whole relationship.'),
 'mean':(frame_mean,'The written word LAMP is connected to its actual referent.'),
}
