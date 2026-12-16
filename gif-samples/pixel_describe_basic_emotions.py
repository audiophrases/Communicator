"""Individually drawn basic emotional states. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_sad(f,n):
    c=Canvas();t=f/n
    poly(c,[(20,18),(30,8),(50,8),(60,18),(64,37),(59,53),(48,62),(32,62),(21,53),(16,37)],'S');poly(c,[(20,18),(30,8),(50,8),(60,18),(63,29),(48,21),(37,25),(18,29)],'H')
    line(c,[(25,35),(34,30)],'H',3);line(c,[(46,30),(55,35)],'H',3);c.rect(27,39,6,5,'K');c.rect(47,39,6,5,'K');line(c,[(31,53),(35,49),(45,49),(49,53)],'K',2)
    y=44+round(15*t);poly(c,[(53,y),(49,y+6),(50,y+9),(56,y+9),(57,y+6)],'C');poly(c,[(32,62),(48,62),(65,70),(69,76),(11,76),(15,70)],'B');c.outline();return c


def frame_angry(f,n):
    c=Canvas();t=f/n
    poly(c,[(19,19),(28,10),(50,10),(61,19),(64,38),(58,54),(48,62),(32,62),(21,54),(16,38)],'E');poly(c,[(19,19),(28,10),(50,10),(61,19),(63,26),(48,21),(35,23),(17,28)],'h')
    line(c,[(23,30),(35,37)],'K',4);line(c,[(45,37),(57,30)],'K',4);c.rect(27,40,7,5,'K');c.rect(46,40,7,5,'K');c.rect(26,46,8,4,'R');c.rect(46,46,8,4,'R');poly(c,[(30,54),(35,50),(45,50),(50,54),(46,58),(34,58)],'K');c.rect(35,52,10,3,'W')
    poly(c,[(32,62),(48,62),(67,70),(70,76),(10,76),(13,70)],'R');d=round(2*sin(t*4*pi));line(c,[(63,8+d),(69,16),(76,16)],'R',3);line(c,[(69,5+d),(69,16),(64,22)],'R',3);c.outline();return c


def frame_afraid(f,n):
    c=Canvas();t=f/n
    # A person recoils from an unexpected threatening shadow.
    d=round(2*sin(t*6*pi));poly(c,[(12+d,20),(22+d,11),(36+d,11),(46+d,20),(49+d,37),(44+d,48),(35+d,55),(22+d,55),(12+d,47),(8+d,35)],'S');c.rect(13+d,12,30,7,'A');line(c,[(17+d,26),(24+d,22)],'H',2);line(c,[(33+d,22),(40+d,26)],'H',2);c.rect(17+d,29,9,10,'W');c.rect(32+d,29,9,10,'W');c.rect(23+d,31,3,6,'K');c.rect(38+d,31,3,6,'K');c.rect(25+d,43,9,8,'K')
    poly(c,[(22+d,55),(35+d,55),(49+d,63),(52+d,74),(6+d,74),(9+d,63)],'P');line(c,[(42+d,63),(49+d,51),(46+d,43)],'S',6)
    poly(c,[(55,65),(55,35),(60,19),(66,27),(72,16),(77,35),(77,65),(70,58),(64,65),(60,58)],'D');c.rect(60,35,4,5,'W');c.rect(70,35,4,5,'W');c.outline();return c


def frame_bored(f,n):
    c=Canvas();t=f/n
    # A disengaged person rests their cheek on one hand while waiting.
    c.rect(6,66,68,8,'T');poly(c,[(23,19),(33,9),(53,12),(62,25),(60,44),(51,55),(34,55),(22,45)],'S');poly(c,[(23,19),(33,9),(53,12),(62,25),(50,22),(37,24),(24,30)],'H')
    c.rect(29,33,8,2,'K');c.rect(47,33,8,2,'K');c.rect(33,34,3,3,'K');c.rect(51,34,3,3,'K');line(c,[(36,46),(47,46)],'K',2);poly(c,[(34,55),(51,55),(65,66),(19,66)],'G');line(c,[(23,66),(14,54),(25,41)],'S',7)
    c.rect(5,9,15,15,'N');c.rect(7,11,11,11,'W');line(c,[(12,16),(12,12)],'D',1);a=t*2*pi;line(c,[(12,16),(12+round(4*cos(a)),16+round(4*sin(a)))],'D',1);c.outline();return c


def frame_nervous(f,n):
    c=Canvas();t=f/n
    poly(c,[(22,17),(31,8),(49,8),(58,17),(61,35),(56,48),(48,55),(32,55),(24,48),(19,35)],'E');poly(c,[(22,17),(31,8),(49,8),(58,17),(60,25),(46,19),(34,22),(21,26)],'h')
    line(c,[(28,30),(34,26)],'K',2);line(c,[(46,26),(52,30)],'K',2);c.rect(29,34,5,5,'K');c.rect(46,34,5,5,'K');line(c,[(33,47),(37,43),(41,47),(45,43),(49,47)],'K',2)
    poly(c,[(32,55),(48,55),(64,64),(66,76),(14,76),(16,64)],'B');d=round(2*sin(t*6*pi));line(c,[(23,65),(34,69+d),(43,63+d)],'E',6);line(c,[(57,65),(46,69-d),(37,63-d)],'E',6)
    y=19+round(12*t);poly(c,[(66,y),(62,y+6),(63,y+9),(69,y+9),(70,y+6)],'C');c.outline();return c


def frame_calm(f,n):
    c=Canvas();t=f/n
    # A seated person breathes steadily, with a serene expression and relaxed posture.
    c.rect(8,71,64,3,'N');d=round(2*sin(t*2*pi));poly(c,[(29,12),(40,7),(51,12),(56,22),(54,35),(47,42),(33,42),(26,35),(24,22)],'S');poly(c,[(29,12),(40,7),(51,12),(56,22),(45,17),(35,19),(25,23)],'A');line(c,[(30,28),(34,30),(38,28)],'K',1);line(c,[(42,28),(46,30),(50,28)],'K',1);line(c,[(35,35),(40,37),(45,35)],'K',1)
    poly(c,[(33,42),(47,42),(54+d,61),(26-d,61)],'G');poly(c,[(26,59),(13,63),(10,69),(21,73),(40,67),(59,73),(70,69),(67,63),(54,59)],'P');line(c,[(30,46),(20,58),(14,63)],'S',5);line(c,[(50,46),(60,58),(66,63)],'S',5)
    for i in range(2):x=6+i*59;y=22+d;line(c,[(x,y),(x+3,y-3),(x+8,y-3),(x+11,y)],'C',2)
    c.outline();return c


def frame_surprised(f,n):
    c=Canvas();t=f/n
    poly(c,[(18,20),(29,10),(51,10),(62,20),(65,40),(59,55),(49,64),(31,64),(21,55),(15,40)],'S');poly(c,[(18,20),(29,10),(51,10),(62,20),(64,30),(49,23),(37,25),(17,30)],'H');line(c,[(24,30),(29,25),(35,26)],'H',2);line(c,[(45,26),(51,25),(56,30)],'H',2);c.rect(24,34,13,12,'W');c.rect(43,34,13,12,'W');c.rect(29,36,5,8,'K');c.rect(46,36,5,8,'K')
    d=round(2*sin(t*2*pi));poly(c,[(34,51),(40,48-d),(46,51),(47,57+d),(43,61+d),(37,61+d),(33,57+d)],'K');c.rect(37,57,6,3,'M');poly(c,[(31,64),(49,64),(67,72),(68,76),(12,76),(13,72)],'P')
    for pts in ([(8,20),(3,12)],[(40,6),(40,1)],[(71,20),(77,12)]):line(c,pts,'O',3)
    c.outline();return c


def frame_excited(f,n):
    c=Canvas();t=f/n
    # An enthusiastic person jumps with raised arms and a broad joyful smile.
    d=round(5*sin(t*pi));poly(c,[(29,20-d),(40,14-d),(51,20-d),(56,31-d),(52,43-d),(40,49-d),(28,43-d),(24,31-d)],'E');poly(c,[(29,20-d),(40,14-d),(51,20-d),(56,28-d),(43,24-d),(26,29-d)],'h');line(c,[(30,31-d),(34,27-d),(38,31-d)],'K',2);line(c,[(42,31-d),(46,27-d),(50,31-d)],'K',2);poly(c,[(32,37-d),(48,37-d),(45,43-d),(35,43-d)],'K');c.rect(34,37-d,12,3,'W')
    poly(c,[(32,49-d),(48,49-d),(52,62-d),(28,62-d)],'G');line(c,[(30,51-d),(17,40-d),(10,25-d)],'E',6);line(c,[(50,51-d),(63,40-d),(70,25-d)],'E',6);line(c,[(34,62-d),(25,68-d),(19,64-d)],'D',6);line(c,[(46,62-d),(55,68-d),(61,64-d)],'D',6)
    for i,(x,y) in enumerate(((12,10),(67,12),(7,49),(72,52))):s=round(2*sin(t*2*pi+i));poly(c,[(x,y-4-s),(x+2,y-2),(x+5+s,y),(x+2,y+2),(x,y+4+s),(x-2,y+2),(x-5-s,y),(x-2,y-2)],'Y')
    c.outline();return c

BASIC_EMOTIONS={
 'sad':(frame_sad,'A downturned expression and descending tear communicate sadness.'),
 'angry':(frame_angry,'Furrowed brows, clenched teeth and a flashing tension mark communicate anger.'),
 'afraid':(frame_afraid,'A wide-eyed person recoils from a threatening shadow.'),
 'bored':(frame_bored,'A disengaged person rests their cheek on one hand while a clock advances.'),
 'nervous':(frame_nervous,'A worried person fidgets with their hands and has a visible sweat drop.'),
 'calm':(frame_calm,'A peacefully seated person breathes steadily with relaxed eyes and posture.'),
 'surprised':(frame_surprised,'Raised eyebrows, wide eyes and an open round mouth communicate surprise.'),
 'excited':(frame_excited,'An enthusiastic smiling person jumps with both arms raised.'),
}
