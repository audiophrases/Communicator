"""Individual practical and learning actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_order(f,n):
    c=Canvas();t=f/n
    # A diner chooses an item from a menu and communicates it to a waiter.
    c.rect(6,12,23,24,'S');c.rect(6,12,23,6,'H');c.rect(22,22,4,3,'K');c.rect(5,36,26,31,'B');c.rect(51,9,23,25,'E');c.rect(51,9,23,6,'h');c.rect(55,20,4,3,'K');c.rect(49,34,26,32,'W');poly(c,[(58,34),(67,34),(63,43)],'D');c.rect(5,67,70,7,'T');poly(c,[(17,43),(32,47),(47,43),(47,63),(32,67),(17,63)],'L');line(c,[(32,47),(32,67)],'H',2);c.rect(21,48,7,5,'R');c.rect(36,49,7,5,'G');d=round(3*sin(t*2*pi));line(c,[(27,40),(34,48),(39,52+d)],'S',5);c.rect(54,44,12,17,'N');c.rect(56,46,8,12,'W');line(c,[(68,40+d),(61,51+d)],'D',2);c.outline();return c


def frame_provide(f,n):
    c=Canvas();t=f/n
    # A supply station hands a necessary bottle of water to a recipient.
    c.rect(5,11,30,46,'B');c.rect(9,15,22,24,'C');c.rect(9,43,22,11,'D');c.rect(45,12,24,26,'E');c.rect(45,12,24,6,'h');c.rect(49,23,4,3,'K');c.rect(60,23,4,3,'K');c.rect(42,38,31,34,'G');x=22+round(21*min(1,t*1.5));c.rect(x,40,11,24,'C');c.rect(x+2,35,7,5,'B');c.rect(x,46,11,7,'W');line(c,[(45,49),(39,57),(x+8,58)],'E',5);c.rect(5,63,29,9,'N');c.outline();return c


def frame_learn(f,n):
    c=Canvas();t=f/n
    # A pupil progresses from an unsuccessful attempt to writing a correct answer.
    c.rect(5,5,70,39,'G');c.rect(8,8,64,33,'g');line(c,[(13,16),(19,12),(25,16),(25,21),(13,32),(25,32)],'W',3);c.rect(32,20,12,3,'W');c.rect(36,16,3,11,'W');line(c,[(50,16),(56,12),(62,16),(62,21),(50,32),(62,32)],'W',3);c.rect(24,46,23,17,'S');c.rect(24,46,23,5,'H');c.rect(21,63,29,11,'B');c.rect(51,48,23,26,'W')
    if t<.4:line(c,[(55,54),(62,60),(56,65)],'R',2)
    else:line(c,[(65,53),(56,64),(69,64)],'B',2);line(c,[(65,53),(65,70)],'B',2)
    d=round(2*sin(t*4*pi));line(c,[(48,65),(55,68),(62,60+d)],'S',4);c.outline();return c


def frame_pass(f,n):
    c=Canvas();t=f/n
    # An examination paper receives a passing result.
    c.rect(10,6,60,68,'W');c.rect(16,12,38,5,'B');c.rect(16,24,8,8,'N');c.rect(16,39,8,8,'N');c.rect(16,54,8,8,'N')
    for y in (28,43,58):c.rect(30,y,29,3,'N');line(c,[(17,y),(20,y+3),(26,y-5)],'G',2)
    r=9+round(5*sin(t*pi));x=57;y=58;poly(c,[(x+round(r*cos(a*pi/16)),y+round(r*sin(a*pi/16))) for a in range(32)],'G');line(c,[(50,58),(55,63),(64,52)],'W',3);c.outline();return c


def frame_miss(f,n):
    c=Canvas();t=f/n
    # A traveller arrives at the bus stop as the bus drives away.
    c.rect(5,65,70,10,'N');c.rect(5,59,70,5,'T');c.rect(13,15,4,46,'D');c.rect(7,8,17,14,'B');c.rect(10,11,11,7,'W');x=34+round(13*min(1,t*1.4));c.rect(x,29,24,28,'Y');c.rect(x+2,32,20,10,'C');c.rect(x+4,56,6,7,'D');c.rect(x+17,56,6,7,'D');d=round(3*sin(t*4*pi));c.rect(23,29,11,13,'E');c.rect(23,29,11,4,'h');c.rect(21,42,15,15,'P');line(c,[(24,56),(21-d,64)],'D',4);line(c,[(32,56),(35+d,64)],'D',4);line(c,[(35,45),(40,37),(43,31+d)],'E',4);c.outline();return c


def frame_pretend(f,n):
    c=Canvas();t=f/n
    # A child puts on a handmade crown and pretends to be a ruler.
    c.rect(25,27,30,31,'S');c.rect(25,27,30,7,'A');c.rect(31,40,5,4,'K');c.rect(44,40,5,4,'K');line(c,[(32,50),(40,54),(48,50)],'K',2);poly(c,[(25,58),(55,58),(66,73),(14,73)],'P');poly(c,[(25,58),(18,73),(31,73),(33,58)],'R');d=round(10*(1-min(1,t*1.5)));poly(c,[(22,16-d),(30,24-d),(40,10-d),(50,24-d),(58,16-d),(55,34-d),(25,34-d)],'Y');c.rect(37,25-d,6,5,'R');line(c,[(58,62),(68,41)],'H',4);c.rect(64,34,9,9,'Y');c.outline();return c


def frame_react(f,n):
    c=Canvas();t=f/n
    # A person reacts immediately to the taste of a sour lemon.
    c.rect(9,14,34,37,'E');c.rect(9,14,34,8,'h');c.rect(15,29,5,4,'K');c.rect(30,29,5,4,'K');c.rect(5,51,43,24,'G');d=round(12*min(1,t*2));poly(c,[(50-d,37),(59-d,32),(70-d,37),(73-d,45),(66-d,53),(55-d,53),(47-d,45)],'Y');line(c,[(54-d,39),(66-d,46)],'W',2);line(c,[(44,64),(55-d,55),(58-d,48)],'E',5)
    if t<.4:line(c,[(21,44),(33,44)],'K',2)
    else:line(c,[(14,28),(22,32),(14,35)],'K',2);line(c,[(36,28),(28,32),(36,35)],'K',2);poly(c,[(21,42),(27,39),(34,43),(27,47)],'K');line(c,[(8,7),(4,12)],'O',2);line(c,[(44,7),(49,12)],'O',2)
    c.outline();return c


def frame_deal(f,n):
    c=Canvas();t=f/n
    # Two parties handle a practical agreement by exchanging a signed contract.
    c.rect(5,11,23,23,'S');c.rect(5,11,23,6,'A');c.rect(19,21,4,3,'K');c.rect(5,34,27,39,'B');c.rect(52,11,23,23,'E');c.rect(52,11,23,6,'h');c.rect(56,21,4,3,'K');c.rect(48,34,27,39,'G');c.rect(5,64,70,10,'T');c.rect(26,35,28,30,'W');c.rect(30,40,20,4,'N');c.rect(30,47,18,2,'N');c.rect(30,52,15,2,'N');d=round(3*sin(t*2*pi));line(c,[(29,60),(36,56),(43,60),(49,56)],'B',2);line(c,[(27,50),(34,55),(39,60)],'S',5);line(c,[(53,50),(47,45),(44+d,56)],'E',5);line(c,[(48+d,47),(44+d,57)],'D',2);c.outline();return c

ACTIONS_PRACTICAL_REMAINING={
 'order':(frame_order,'A diner selects a menu item and a waiter writes down the order.'),
 'provide':(frame_provide,'A supply station provides drinking water to a recipient.'),
 'learn':(frame_learn,'A pupil progresses from an incorrect attempt to a correct arithmetic answer.'),
 'pass':(frame_pass,'An examination paper receives a passing result.'),
 'miss':(frame_miss,'A traveller reaches the bus stop too late and misses the bus.'),
 'pretend':(frame_pretend,'A child wears a handmade crown and pretends to be a ruler.'),
 'react':(frame_react,'A person reacts immediately to tasting a sour lemon.'),
 'deal':(frame_deal,'Two parties handle a practical agreement through a signed contract.'),
}
