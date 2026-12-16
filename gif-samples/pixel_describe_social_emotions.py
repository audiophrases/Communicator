"""Individually drawn social and emotional states. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_embarrassed(f,n):
    c=Canvas();t=f/n
    poly(c,[(20,17),(30,8),(50,8),(60,17),(63,37),(58,53),(48,62),(32,62),(22,53),(17,37)],'S');poly(c,[(20,17),(30,8),(50,8),(60,17),(62,28),(48,20),(35,24),(18,28)],'A')
    line(c,[(25,32),(35,30)],'H',2);line(c,[(45,30),(55,32)],'H',2);c.rect(29,38,5,4,'K');c.rect(49,38,5,4,'K');line(c,[(35,53),(40,51),(45,53)],'K',2)
    w=6+round(4*sin(t*pi));c.rect(23,43,w,5,'M');c.rect(57-w,43,w,5,'M');poly(c,[(32,62),(48,62),(65,70),(69,76),(11,76),(15,70)],'P');line(c,[(22,70),(27,58),(33,49)],'S',7);c.outline();return c


def frame_confused(f,n):
    c=Canvas();t=f/n
    poly(c,[(24,24),(33,16),(49,16),(59,24),(61,42),(54,55),(45,62),(34,62),(24,53),(20,41)],'E');poly(c,[(24,24),(33,16),(49,16),(59,24),(60,31),(47,26),(35,28),(21,33)],'h');line(c,[(28,34),(37,31)],'K',2);line(c,[(46,33),(54,36)],'K',2);d=round(2*sin(t*2*pi));c.rect(30+d,40,4,4,'K');c.rect(48+d,40,4,4,'K');line(c,[(35,53),(40,49),(47,53)],'K',2)
    poly(c,[(34,62),(45,62),(60,70),(65,76),(15,76),(20,70)],'G');line(c,[(58,70),(66,52),(60,31)],'E',6)
    for x,y in ((10,8),(64,3)):
        line(c,[(x-4,y+3),(x,y),(x+5,y+2),(x+6,y+7),(x+1,y+11),(x+1,y+14)],'O',2);c.rect(x,y+17,3,3,'O')
    c.outline();return c


def frame_frustrated(f,n):
    c=Canvas();t=f/n
    # A person struggles with a puzzle piece that repeatedly fails to fit.
    c.rect(6,54,68,20,'T');c.rect(10,58,27,12,'G');c.rect(39,58,26,12,'B');c.rect(29,60,8,7,'T');c.rect(39,60,8,7,'T')
    c.rect(25,7,30,29,'E');c.rect(25,7,30,7,'h');line(c,[(29,18),(38,23)],'K',3);line(c,[(42,23),(51,18)],'K',3);c.rect(30,25,5,4,'K');c.rect(45,25,5,4,'K');line(c,[(35,33),(45,33)],'K',2);c.rect(23,36,34,17,'R')
    d=round(5*sin(t*2*pi));line(c,[(23,40),(14,48),(28+d,53)],'E',6);line(c,[(57,40),(64,48),(48+d,53)],'E',6);c.rect(30+d,46,16,10,'Y');c.rect(35+d,42,6,6,'Y');line(c,[(9,12),(15,16),(10,22)],'O',3);line(c,[(66,12),(60,16),(65,22)],'O',3);c.outline();return c


def frame_lonely(f,n):
    c=Canvas();t=f/n
    # One isolated person is separated from a group of companions.
    c.rect(5,67,70,7,'N');c.rect(10,34,18,18,'S');c.rect(10,34,18,5,'H');c.rect(14,43,3,3,'K');c.rect(22,43,3,3,'K');line(c,[(15,49),(19,47),(23,49)],'K',1);c.rect(9,52,20,15,'B')
    for x,y,col in ((48,15,'G'),(65,20,'R'),(55,39,'P')):
        c.rect(x-7,y,14,14,'E');c.rect(x-7,y,14,4,'h');c.rect(x-4,y+7,2,2,'K');c.rect(x+2,y+7,2,2,'K');line(c,[(x-3,y+10),(x,y+12),(x+3,y+10)],'K',1);c.rect(x-8,y+14,16,13,col)
    d=round(2*sin(t*2*pi));line(c,[(32,36+d),(39,36+d)],'N',2);line(c,[(32,46+d),(39,46+d)],'N',2);c.outline();return c


def frame_worried(f,n):
    c=Canvas();t=f/n
    # A concerned person thinks about a loved one in a hospital bed.
    poly(c,[(8,29),(19,22),(35,22),(46,30),(47,46),(39,56),(26,60),(15,53),(7,44)],'S');c.rect(10,23,34,6,'H');line(c,[(14,37),(22,33)],'H',2);line(c,[(31,33),(40,37)],'H',2);c.rect(17,40,5,4,'K');c.rect(33,40,5,4,'K');line(c,[(21,51),(27,48),(33,51)],'K',2);c.rect(12,60,31,15,'B');line(c,[(42,69),(48,56),(37,52)],'S',6)
    poly(c,[(42,8),(48,3),(68,3),(76,10),(76,29),(69,36),(49,36),(42,28)],'N');c.rect(45,6,28,26,'W');c.rect(48,22,22,6,'B');c.rect(49,17,7,6,'E');c.rect(56,19,12,5,'C');c.rect(48,27,3,4,'D');c.rect(67,27,3,4,'D');c.rect(60,8,4,9,'R');c.rect(58,10,8,4,'R')
    d=round(2*sin(t*2*pi));c.rect(43,38+d,5,4,'N');c.rect(38,43+d,3,3,'N');c.outline();return c


def frame_proud(f,n):
    c=Canvas();t=f/n
    # A person stands upright, smiling with a hand on their chest and a medal.
    poly(c,[(23,17),(34,8),(49,8),(59,17),(61,36),(54,48),(45,54),(34,54),(23,46),(20,35)],'E');poly(c,[(23,17),(34,8),(49,8),(59,17),(60,25),(46,19),(35,21),(21,27)],'h');c.rect(29,31,5,5,'K');c.rect(47,31,5,5,'K');line(c,[(31,43),(40,47),(50,43)],'K',2)
    poly(c,[(34,54),(45,54),(62,62),(65,76),(15,76),(18,62)],'G');line(c,[(27,57),(40,66),(53,57)],'B',3);c.rect(35,65,10,10,'Y');c.rect(38,67,4,5,'L');line(c,[(20,70),(28,62),(36,59)],'E',5)
    d=round(2*sin(t*2*pi));poly(c,[(68,13-d),(71,19-d),(77,22-d),(71,25-d),(68,31-d),(65,25-d),(59,22-d),(65,19-d)],'Y');c.outline();return c


def frame_interested(f,n):
    c=Canvas();t=f/n
    # A curious learner leans toward a small scientific demonstration.
    c.rect(5,65,70,9,'T');poly(c,[(10,24),(20,15),(35,15),(45,24),(47,40),(39,51),(26,56),(15,49),(8,39)],'S');poly(c,[(10,24),(20,15),(35,15),(45,24),(46,30),(32,25),(20,29),(9,33)],'H');c.rect(17,35,9,8,'W');c.rect(32,35,9,8,'W');c.rect(22,37,3,5,'K');c.rect(37,37,3,5,'K');line(c,[(25,48),(31,51),(37,48)],'K',2);c.rect(12,56,30,9,'P')
    c.rect(58,24,9,19,'N');c.rect(60,25,5,16,'C');poly(c,[(58,41),(67,41),(75,57),(71,65),(54,65),(50,57)],'N');poly(c,[(55,53),(70,53),(73,58),(69,62),(56,62),(53,58)],'G')
    for i in range(3):y=53-round((t*15+i*5)%14);c.rect(59+i*3,y,3,3,'Y')
    c.outline();return c


def frame_friendly(f,n):
    c=Canvas();t=f/n
    # Two smiling people greet each other with an open, welcoming gesture.
    for x,skin,hair,col in ((21,'S','A','B'),(59,'E','h','G')):
        c.rect(x-10,15,20,22,skin);c.rect(x-10,15,20,6,hair);c.rect(x-6,26,4,4,'K');c.rect(x+3,26,4,4,'K');line(c,[(x-5,32),(x,35),(x+5,32)],'K',2);c.rect(x-12,37,24,23,col);c.rect(x-8,60,6,13,'D');c.rect(x+2,60,6,13,'D')
    d=round(4*sin(t*4*pi));line(c,[(31,42),(38,31),(35+d,19)],'S',5);line(c,[(49,43),(42,49),(36,46)],'E',5);line(c,[(10,42),(6,55)],'S',4);line(c,[(70,42),(74,55)],'E',4);c.outline();return c

SOCIAL_EMOTIONS={
 'embarrassed':(frame_embarrassed,'A person lowers their gaze, blushes and covers part of their face.'),
 'confused':(frame_confused,'A person scratches their head beneath two question marks.'),
 'frustrated':(frame_frustrated,'A person repeatedly fails to fit a puzzle piece and shows visible frustration.'),
 'lonely':(frame_lonely,'One unhappy person stands apart from a group of smiling companions.'),
 'worried':(frame_worried,'A concerned person thinks about a loved one in a hospital bed.'),
 'proud':(frame_proud,'A smiling person stands upright with a medal and a hand on their chest.'),
 'interested':(frame_interested,'A curious learner closely watches a scientific demonstration.'),
 'friendly':(frame_friendly,'Two smiling people greet one another with welcoming gestures.'),
}
