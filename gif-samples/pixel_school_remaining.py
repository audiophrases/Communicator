"""Individually authored remaining school vocabulary. Abstract concepts remain pending comprehension review."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_fly(f,n):
    c=Canvas();t=f/n
    # A housefly: paired compound eyes, six legs, two wings and a segmented abdomen.
    for side in (-1,1):
        for i in range(3):
            y=34+i*9;line(c,[(40+side*7,y),(40+side*19,y-5+i*4),(40+side*28,y+4+i*4)],'D',3)
        d=round(8*sin(t*8*pi));poly(c,[(40+side*5,31),(40+side*19,12+d),(40+side*32,15+d),(40+side*34,29+d),(40+side*23,42),(40+side*8,43)],'C')
        line(c,[(40+side*7,34),(40+side*25,22+d)],'N',2)
    poly(c,[(31,31),(49,31),(53,44),(50,58),(43,68),(37,68),(30,58),(27,44)],'D');c.rect(30,44,21,4,'n');c.rect(32,54,17,3,'N')
    c.rect(28,18,24,17,'D');poly(c,[(29,18),(38,18),(38,30),(29,30),(25,25)],'r');poly(c,[(42,18),(51,18),(55,25),(51,30),(42,30)],'r');c.rect(29,20,4,4,'R');c.rect(46,20,4,4,'R');line(c,[(35,18),(30,9)],'D',2);line(c,[(45,18),(50,9)],'D',2);c.outline();return c


def frame_relax(f,n):
    c=Canvas();t=f/n
    # A resting person reclines in a comfortable armchair, eyes closed and shoulders relaxed.
    c.rect(5,37,11,30,'B');c.rect(10,31,20,35,'b');c.rect(15,54,50,17,'B');c.rect(60,47,14,24,'B');c.rect(11,70,7,5,'H');c.rect(62,70,7,5,'H')
    poly(c,[(18,13),(36,9),(45,18),(45,32),(36,39),(19,35),(13,26)],'S');poly(c,[(18,13),(36,9),(43,16),(23,19),(16,25),(13,19)],'H');line(c,[(24,25),(30,27)],'K',2);line(c,[(35,23),(40,25)],'K',2);line(c,[(29,32),(35,34),(39,30)],'K',1)
    d=round(2*sin(t*2*pi));poly(c,[(23,38),(43,35),(57,52+d),(47,61),(27,56)],'G');line(c,[(40,42),(43,49+d),(54,50+d)],'S',5);line(c,[(47,59),(58,58),(68,64)],'D',7);c.rect(64,62,10,7,'N')
    for i in range(3):c.rect(53+i*6,15+round(2*sin(t*2*pi+i)),3,3,'C')
    c.outline();return c


def frame_sport(f,n):
    c=Canvas();t=f/n
    # Multiple physical sports share one visual scene: football, tennis and running.
    for x,col in ((5,'G'),(29,'B'),(53,'O')):c.rect(x,7,22,65,col);c.rect(x+2,9,18,61,'W')
    x,y=16,40;r=8;poly(c,[(x+round(r*cos(i*pi/8)),y+round(r*sin(i*pi/8))) for i in range(16)],'N');c.rect(13,37,6,6,'D');c.rect(10,50,12,3,'G')
    line(c,[(37,54),(46,34)],'T',4);line(c,[(40+round(7*cos(i*pi/12)),29+round(11*sin(i*pi/12))) for i in range(25)],'B',3);c.rect(36,27,9,2,'N');c.rect(40,21,2,16,'N');c.rect(32,42,6,6,'Y')
    d=round(4*sin(t*4*pi));c.rect(60,22,8,8,'E');c.rect(60,22,8,3,'h');c.rect(59,30,10,15,'R');line(c,[(61,45),(56,51),(58+d,58)],'D',3);line(c,[(66,45),(71,50),(69-d,58)],'D',3);line(c,[(60,33),(55,39-d)],'E',3);line(c,[(68,33),(73,39+d)],'E',3)
    c.outline();return c


def frame_without(f,n):
    c=Canvas();t=f/n
    # Two backpacks are contrasted: one contains a book, the other is empty.
    for x in (8,44):c.rect(x+7,15,14,7,'T');c.rect(x,22,28,44,'B');c.rect(x+3,26,22,31,'D');c.rect(x+4,58,20,8,'b')
    c.rect(15,29,14,24,'R');c.rect(17,31,3,20,'W');c.rect(22,34,5,4,'L')
    d=round(2*sin(t*2*pi));line(c,[(46-d,24),(70+d,24),(70+d,55),(46-d,55),(46-d,24)],'O',2)
    line(c,[(50,69),(65,69)],'R',3);c.outline();return c


def frame_then(f,n):
    c=Canvas();t=f/n
    # First a seed is planted; then the plant grows. The two events occur in sequence.
    for x in (5,43):c.rect(x,9,32,55,'W');c.rect(x,53,32,11,'T')
    c.rect(17,45,8,6,'H');line(c,[(21,38),(21,44)],'O',2);poly(c,[(17,41),(25,41),(21,47)],'O')
    h=6+round(21*min(1,max(0,(t-.25)*2)));line(c,[(59,53),(59,53-h)],'G',3)
    if h>15:poly(c,[(59,45),(49,37),(50,45)],'G');poly(c,[(59,35),(68,27),(68,35)],'g')
    x=20+round(38*min(1,t*1.7));line(c,[(20,72),(x,72)],'O',3);poly(c,[(x-5,67),(x+5,72),(x-5,77)],'O');c.outline();return c


def frame_since(f,n):
    c=Canvas();t=f/n
    # A continuous timeline extends from an identified past starting point to the present.
    for i,x in enumerate((7,29,51)):
        c.rect(x,8,22,25,'N');c.rect(x+2,10,18,21,'W');c.rect(x+2,10,18,5,'B');c.rect(x+5,5,3,8,'D');c.rect(x+14,5,3,8,'D')
        for j in range(3):c.rect(x+5+j*5,20,3,3,'N');c.rect(x+5+j*5,25,3,3,'N')
    c.rect(12,20,3,3,'R');c.rect(55,20,13,9,'G');line(c,[(10,53),(70,53)],'N',4);c.rect(10,48,5,11,'R');d=round(55*min(1,t*1.7));line(c,[(15,53),(15+d,53)],'G',4);poly(c,[(64,47),(75,53),(64,59)],'G')
    c.rect(10,62,5,6,'R');c.rect(65,62,5,6,'G');c.outline();return c


def frame_than(f,n):
    c=Canvas();t=f/n
    # A comparison connects two clearly unequal heights using a relational sign.
    c.rect(7,15,66,55,'W');c.rect(13,23,17,40,'B');c.rect(50,42,17,21,'G');c.rect(10,63,60,3,'D')
    d=round(2*sin(t*2*pi));line(c,[(34,29+d),(46,39+d),(34,49+d)],'O',3)
    for x,y in ((21,23),(58,42)):line(c,[(x-8,y-5),(x+8,y-5)],'N',1)
    c.outline();return c

SCHOOL_REMAINING={
 'fly':(frame_fly,'A housefly has two compound eyes, two wings, six legs and a segmented abdomen.'),
 'relax':(frame_relax,'A person reclines comfortably in an armchair, with closed eyes and relaxed shoulders.'),
 'sport':(frame_sport,'Football, tennis and running represent different physical sports.'),
 'without':(frame_without,'An empty backpack is contrasted with one containing a book.'),
 'then':(frame_then,'One event takes place first, followed by another event.'),
 'since':(frame_since,'A continuous timeline extends from an identified starting point in the past.'),
 'than':(frame_than,'A comparison connects two unequal heights using a greater-than sign.'),
}
