"""Individually drawn family relationships. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi


def frame_family(f,n):
    c=Canvas();t=f/n
    # A family portrait contains two adults and two children standing together.
    poly(c,[(9,12),(23,12),(29,19),(29,31),(23,37),(9,37),(4,30),(4,19)],'E');c.rect(7,12,19,6,'h')
    c.rect(10,24,3,3,'K');c.rect(21,24,3,3,'K');line(c,[(12,31),(17,33),(22,31)],'K',1)
    c.rect(5,37,25,30,'B');line(c,[(25,41),(37,50)],'E',5)
    poly(c,[(57,9),(70,9),(76,17),(76,34),(68,41),(56,36),(51,25),(51,17)],'S');poly(c,[(51,17),(55,9),(71,9),(76,17),(76,38),(70,30),(70,16),(55,23),(55,38),(51,38)],'A')
    c.rect(58,24,3,3,'K');c.rect(68,24,3,3,'K');line(c,[(59,32),(64,34),(69,32)],'K',1);c.rect(51,41,25,26,'P')
    for x,y,col in ((29,38,'G'),(46,45,'O')):
        c.rect(x-7,y,15,14,'S');c.rect(x-7,y,15,4,'H');c.rect(x-4,y+7,3,3,'K');c.rect(x+3,y+7,3,3,'K');c.rect(x-8,y+14,17,22,col)
    d=round(2*sin(t*2*pi));poly(c,[(40,16+d),(34,10+d),(28,13+d),(28,19+d),(40,30+d),(52,19+d),(52,13+d),(46,10+d)],'R')
    c.outline();return c


def frame_parents(f,n):
    c=Canvas();t=f/n
    # Two parents stand protectively behind their child.
    for x,col,hair,skin in ((22,'B','H','E'),(58,'G','A','S')):
        poly(c,[(x-10,7),(x+10,7),(x+15,14),(x+15,28),(x+8,35),(x-8,35),(x-15,28),(x-15,14)],skin)
        c.rect(x-11,7,23,7,hair);c.rect(x-7,20,4,4,'K');c.rect(x+4,20,4,4,'K');line(c,[(x-6,29),(x,32),(x+6,29)],'K',2)
        c.rect(x-15,35,30,31,col)
    c.rect(30,40,20,17,'S');c.rect(30,40,20,5,'H');c.rect(34,49,3,3,'K');c.rect(43,49,3,3,'K');c.rect(28,57,24,18,'Y')
    line(c,[(15,40),(19,53),(29,56)],'E',5);line(c,[(65,40),(61,53),(51,56)],'S',5)
    d=round(2*sin(t*2*pi));line(c,[(10,5+d),(10,2+d),(70,2+d),(70,5+d)],'O',2)
    c.outline();return c


def frame_father(f,n):
    c=Canvas();t=f/n
    # Father and child assemble a toy together, with the father identified.
    poly(c,[(14,9),(36,9),(44,17),(44,34),(36,43),(14,43),(6,34),(6,17)],'E');c.rect(10,9,30,7,'h');c.rect(16,25,4,4,'K');c.rect(31,25,4,4,'K')
    poly(c,[(14,34),(25,38),(36,34),(35,40),(25,45),(15,40)],'H');c.rect(8,43,35,29,'B')
    c.rect(54,34,17,17,'S');c.rect(54,34,17,5,'A');c.rect(51,51,23,21,'G');c.rect(57,42,3,3,'K');c.rect(65,42,3,3,'K')
    d=round(3*sin(t*2*pi));line(c,[(35,49),(42,59),(51,58+d)],'E',6);c.rect(43,59+d,13,9,'Y');c.rect(46,55+d,7,5,'R')
    poly(c,[(52,9),(46,9),(46,5),(37,13),(46,21),(46,17),(52,17)],'O')
    c.outline();return c


def frame_mother(f,n):
    c=Canvas();t=f/n
    # Mother comforts her child; a gentle hand rests on the child's shoulder.
    poly(c,[(12,8),(33,8),(42,17),(42,38),(34,47),(12,47),(4,38),(4,17)],'H')
    poly(c,[(12,17),(34,17),(38,26),(35,36),(27,43),(17,43),(9,36),(8,25)],'S')
    c.rect(15,27,4,4,'K');c.rect(28,27,4,4,'K');line(c,[(16,36),(23,39),(30,36)],'K',2);c.rect(6,43,36,29,'P')
    c.rect(51,35,18,18,'E');c.rect(51,35,18,5,'h');c.rect(48,53,24,19,'C');c.rect(55,43,3,3,'K');c.rect(64,43,3,3,'K')
    d=round(2*sin(t*2*pi));line(c,[(36,50),(44,56),(54,53+d)],'S',7)
    poly(c,[(51,10),(45,10),(45,6),(36,14),(45,22),(45,18),(51,18)],'O')
    c.outline();return c


def frame_brother(f,n):
    c=Canvas();t=f/n
    # Two siblings share a game; the boy is identified as the brother.
    for x,y,col,hair in ((21,17,'G','H'),(59,25,'P','A')):
        c.rect(x-10,y,21,21,'S');c.rect(x-10,y,21,7,hair);c.rect(x-6,y+11,4,4,'K');c.rect(x+3,y+11,4,4,'K');line(c,[(x-5,y+17),(x,y+19),(x+5,y+17)],'K',1)
        c.rect(x-13,y+21,27,29,col)
    c.rect(29,62,23,10,'D');c.rect(32,64,7,3,'W');c.rect(44,63,4,4,'R')
    line(c,[(31,45),(38,61)],'S',5);line(c,[(49,50),(43,61)],'S',5)
    d=round(2*sin(t*2*pi));poly(c,[(16,3+d),(26,3+d),(26,8+d),(31,8+d),(21,17+d),(11,8+d),(16,8+d)],'O')
    c.outline();return c


def frame_sister(f,n):
    c=Canvas();t=f/n
    # Two siblings read a book together; the girl is identified as the sister.
    c.rect(7,14,28,28,'A');c.rect(12,18,18,20,'S');c.rect(15,26,4,4,'K');c.rect(25,26,4,4,'K');c.rect(9,42,24,30,'C')
    c.rect(48,25,21,20,'E');c.rect(48,25,21,6,'h');c.rect(52,36,4,4,'K');c.rect(62,36,4,4,'K');c.rect(45,45,27,27,'Y')
    poly(c,[(21,52),(39,56),(58,52),(58,69),(39,73),(21,69)],'W');line(c,[(39,56),(39,73)],'N',2)
    line(c,[(15,47),(22,58)],'S',5);line(c,[(65,49),(58,58)],'E',5)
    d=round(2*sin(t*2*pi));poly(c,[(16,2+d),(26,2+d),(26,6+d),(31,6+d),(21,14+d),(11,6+d),(16,6+d)],'O')
    c.outline();return c


def frame_twin(f,n):
    c=Canvas();t=f/n
    # Two similarly aged siblings stand side by side and wave together.
    for x,col in ((21,'B'),(59,'G')):
        poly(c,[(x-9,13),(x+9,13),(x+14,20),(x+14,33),(x+7,40),(x-7,40),(x-14,33),(x-14,20)],'E')
        c.rect(x-11,13,22,6,'h');c.rect(x-7,25,4,4,'K');c.rect(x+3,25,4,4,'K');line(c,[(x-6,34),(x,37),(x+6,34)],'K',2)
        c.rect(x-12,40,25,23,col);line(c,[(x-6,63),(x-6,74)],'D',5);line(c,[(x+6,63),(x+6,74)],'D',5)
    d=round(3*sin(t*2*pi));line(c,[(10,44),(5,30+d)],'E',5);line(c,[(70,44),(75,30+d)],'E',5)
    c.rect(35,7,10,3,'O');c.rect(35,13,10,3,'O');c.outline();return c


def frame_grandparent(f,n):
    c=Canvas();t=f/n
    # An older adult reads a story to a grandchild.
    poly(c,[(14,9),(36,9),(44,17),(44,34),(36,43),(14,43),(6,34),(6,17)],'S');c.rect(10,9,30,8,'N')
    for x in (12,29):c.rect(x,23,12,9,'D');c.rect(x+2,25,8,5,'L');c.rect(x+5,26,3,3,'K')
    c.rect(24,26,5,2,'D');line(c,[(17,36),(25,39),(33,36)],'K',2);c.rect(8,43,36,30,'G')
    c.rect(54,31,17,18,'E');c.rect(54,31,17,5,'h');c.rect(51,49,23,24,'Y');c.rect(57,40,3,3,'K');c.rect(65,40,3,3,'K')
    poly(c,[(25,52),(43,56),(63,52),(63,69),(43,73),(25,69)],'W');line(c,[(43,56),(43,73)],'N',2)
    d=round(3*sin(t*2*pi));line(c,[(15,49),(23,58),(29+d,59)],'S',5)
    c.outline();return c

FAMILY_PEOPLE={
 'family':(frame_family,'Two adults and two children stand together in a family portrait.'),
 'parents':(frame_parents,'Two parents stand protectively behind their child.'),
 'father':(frame_father,'A father helps his child assemble a toy; the father is highlighted.'),
 'mother':(frame_mother,'A mother comforts her child with a hand on the shoulder.'),
 'brother':(frame_brother,'Two siblings play a game; the brother is highlighted.'),
 'sister':(frame_sister,'Two siblings share a book; the sister is highlighted.'),
 'twin':(frame_twin,'Two same-aged siblings stand side by side and wave together.'),
 'grandparent':(frame_grandparent,'An older adult reads a story to a grandchild.'),
}
