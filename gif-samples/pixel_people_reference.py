"""Individual scenes for indefinite human reference and personal concepts. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_anyone(f,n):
    c=Canvas();t=f/n
    # Any one of three different people may be selected, with no preferred individual.
    for i,x in enumerate((15,40,65)):
        skin=('S','E','S')[i];c.rect(x-8,25,17,17,skin);c.rect(x-8,25,17,5,('H','h','A')[i]);c.rect(x-4,34,3,3,'K');c.rect(x+3,34,3,3,'K');c.rect(x-10,42,21,24,('B','G','P')[i])
    x=(15,40,65)[min(2,int(t*3))]
    poly(c,[(x-5,8),(x+5,8),(x+5,14),(x+10,14),(x,24),(x-10,14),(x-5,14)],'O')
    line(c,[(5,70),(75,70)],'N',2);c.outline();return c


def frame_someone(f,n):
    c=Canvas();t=f/n
    # An unidentified visitor appears behind a translucent-looking doorway.
    c.rect(10,5,60,70,'T');c.rect(15,10,50,60,'C')
    d=round(8*min(1,t*1.7));y=18+d
    poly(c,[(28,y),(49,y),(55,y+8),(55,y+20),(48,y+26),(29,y+26),(22,y+20),(22,y+8)],'N')
    poly(c,[(29,y+26),(48,y+26),(59,y+37),(59,70),(18,70),(18,y+37)],'D')
    line(c,[(32,y+7),(32,y+3),(43,y+3),(46,y+7),(46,y+12),(39,y+17),(39,y+20)],'W',3);c.rect(37,y+23,5,5,'W')
    c.rect(58,39,4,8,'Y');c.outline();return c


def frame_nobody(f,n):
    c=Canvas();t=f/n
    # A search scans an entirely empty room with no person present.
    poly(c,[(6,8),(74,8),(74,56),(65,73),(15,73),(6,56)],'L');c.rect(9,11,62,43,'W')
    line(c,[(6,56),(74,56)],'T',3);line(c,[(15,73),(32,56)],'T',2);line(c,[(65,73),(48,56)],'T',2)
    c.rect(14,18,19,24,'T');c.rect(17,21,13,18,'C');c.rect(22,21,3,18,'W');c.rect(17,28,13,3,'W')
    c.rect(49,20,16,36,'H');c.rect(60,37,3,3,'Y')
    x=20+round(40*t);line(c,[(x+round(11*cos(i*pi/12)),48+round(11*sin(i*pi/12))) for i in range(25)],'B',3);line(c,[(x+7,56),(x+14,63)],'B',4)
    c.outline();return c


def frame_personal(f,n):
    c=Canvas();t=f/n
    # A personal diary carries the owner's portrait and a private lock.
    c.rect(13,6,47,68,'P');c.rect(17,9,39,62,'p');c.rect(20,12,33,38,'W');c.rect(26,16,21,18,'E');c.rect(26,16,21,6,'h');c.rect(30,26,4,4,'K');c.rect(40,26,4,4,'K');c.rect(23,34,27,13,'G')
    c.rect(20,56,22,3,'M');c.rect(20,62,17,3,'M');c.rect(53,38,12,10,'T');c.rect(53,48,12,8,'Y')
    d=round(2*sin(t*2*pi));line(c,[(54,48),(54,42-d),(64,42-d),(64,48)],'y',3);c.rect(58,51,3,4,'D')
    c.outline();return c


def frame_personality(f,n):
    c=Canvas();t=f/n
    # Several stable qualities form one person's personality: kindness, curiosity and creativity.
    c.rect(29,25,22,22,'S');c.rect(29,25,22,6,'A');c.rect(33,36,4,4,'K');c.rect(44,36,4,4,'K');line(c,[(34,43),(40,45),(46,43)],'K',1);c.rect(26,47,28,26,'B')
    poly(c,[(16,12),(10,7),(4,10),(4,17),(16,28),(28,17),(28,10),(22,7)],'R')
    c.rect(57,5,15,16,'Y');c.rect(61,21,7,5,'y');line(c,[(59,29),(70,29)],'D',2)
    poly(c,[(4,45),(13,39),(23,43),(24,53),(17,61),(7,58)],'T');c.rect(8,45,5,5,'R');c.rect(15,44,5,5,'G');c.rect(14,52,5,5,'P')
    for i,(x,y) in enumerate(((24,22),(55,23),(24,52))):
        if int(t*6)%3==i:line(c,[(x,y),(40,34+i*7)],'O',2)
    c.outline();return c


def frame_relation(f,n):
    c=Canvas();t=f/n
    # Two distinct people are connected by a relationship line rather than merged into one.
    for x,col,skin,hair in ((18,'B','E','h'),(62,'G','S','H')):
        c.rect(x-10,12,21,21,skin);c.rect(x-10,12,21,6,hair);c.rect(x-6,23,4,4,'K');c.rect(x+3,23,4,4,'K');c.rect(x-12,33,25,30,col)
    line(c,[(31,41),(49,41)],'N',3);d=round(18*t);c.rect(30+d,38,5,7,'O')
    c.rect(15,67,7,7,'B');c.rect(59,67,7,7,'G');line(c,[(22,70),(59,70)],'D',2)
    c.outline();return c


def frame_relationship(f,n):
    c=Canvas();t=f/n
    # An interpersonal bond develops through repeated shared communication.
    for x,col,skin,hair in ((19,'P','S','A'),(61,'B','E','h')):
        c.rect(x-9,28,19,19,skin);c.rect(x-9,28,19,6,hair);c.rect(x-5,38,3,3,'K');c.rect(x+3,38,3,3,'K');c.rect(x-12,47,25,25,col)
    poly(c,[(6,5),(31,5),(31,19),(23,19),(19,25),(19,19),(6,19)],'W');poly(c,[(49,5),(74,5),(74,19),(61,19),(61,25),(56,19),(49,19)],'W')
    if t<.5:c.rect(11,10,15,4,'B')
    else:c.rect(54,10,15,4,'G')
    d=round(2*sin(t*2*pi));line(c,[(31,61),(40,52+d),(49,61)],'R',4);line(c,[(31,61),(40,68+d),(49,61)],'R',4)
    c.outline();return c


def frame_me(f,n):
    c=Canvas();t=f/n
    # Another person gives an object to the foreground narrator, emphasizing the object pronoun.
    c.rect(29,6,22,21,'E');c.rect(29,6,22,6,'h');c.rect(33,17,4,4,'K');c.rect(44,17,4,4,'K');c.rect(25,27,30,18,'G')
    y=34+round(13*min(1,t*1.7));line(c,[(34,35),(36,y)],'E',5);c.rect(32,y,16,14,'R');c.rect(38,y,4,14,'Y')
    poly(c,[(4,74),(4,62),(19,51),(31,54),(35,61),(30,67),(20,65),(16,74)],'S');poly(c,[(76,74),(76,62),(61,51),(49,54),(45,61),(50,67),(60,65),(64,74)],'S')
    c.rect(4,70,12,7,'B');c.rect(64,70,12,7,'B');c.outline();return c

PEOPLE_REFERENCE={
 'anyone':(frame_anyone,'Any of three people may be selected without a preferred individual.'),
 'someone':(frame_someone,'An unidentified visitor appears in a doorway.'),
 'nobody':(frame_nobody,'A search of an empty room finds no one.'),
 'personal':(frame_personal,'A private diary displays its owner’s portrait and a lock.'),
 'personality':(frame_personality,'Kindness, curiosity and creativity illustrate qualities of a personality.'),
 'relation':(frame_relation,'Two distinct people are linked by a connection; interpersonal relation sense.'),
 'relationship':(frame_relationship,'Two people maintain an interpersonal bond through reciprocal communication.'),
 'me':(frame_me,'From the narrator’s perspective, another person gives an object to me.'),
}
