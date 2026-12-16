"""Individual relationships, representation and expression scenes. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_consist(f,n):
    c=Canvas();t=f/n
    # An assembled bicycle is shown alongside the components it consists of.
    for x in (18,61):
        line(c,[(x+round(12*cos(a*pi/16)),48+round(12*sin(a*pi/16))) for a in range(33)],'D',3)
        line(c,[(x-10,48),(x+10,48)],'N',1);line(c,[(x,38),(x,58)],'N',1)
    d=round(9*(1-min(1,t*1.5)));line(c,[(18,48-d),(31,25-d),(44,48-d),(18,48-d),(40,32-d),(61,48-d)],'R',3);line(c,[(44,48-d),(52,21-d),(61,48-d)],'R',3);line(c,[(26,24-d),(37,24-d)],'D',4);line(c,[(52,21-d),(59,16-d),(64,17-d)],'D',3)
    c.rect(6,66,23,7,'N');c.rect(34,66,12,7,'R');c.rect(51,66,23,7,'D');c.outline();return c


def frame_relate(f,n):
    c=Canvas();t=f/n
    # Two distinct objects are connected through their meaningful association.
    c.rect(7,11,26,48,'W');c.rect(47,11,26,48,'W');poly(c,[(11,32),(20,21),(29,32),(27,47),(13,47)],'Y');c.rect(15,35,10,9,'O');c.rect(19,17,3,7,'H');poly(c,[(51,25),(54,20),(66,20),(69,25),(65,47),(55,47)],'G');c.rect(57,27,6,15,'g')
    d=round(4*sin(t*2*pi));line(c,[(20,60),(20,66),(40,66-d),(60,66),(60,60)],'O',3);c.rect(37,63-d,6,6,'O');c.outline();return c


def frame_represent(f,n):
    c=Canvas();t=f/n
    # A miniature model represents a larger real-world building.
    c.rect(7,34,32,31,'T');poly(c,[(4,34),(23,12),(42,34)],'R');c.rect(13,40,8,10,'C');c.rect(25,40,8,10,'C');c.rect(20,54,8,11,'H');c.rect(5,65,37,5,'G');c.rect(50,60,24,7,'N');c.rect(55,43,14,17,'T');poly(c,[(52,43),(62,32),(72,43)],'R');c.rect(58,46,3,5,'C');c.rect(64,46,3,5,'C');c.rect(60,54,5,6,'H');d=round(3*sin(t*pi));line(c,[(36,23),(44+d,23),(54+d,34)],'O',2);poly(c,[(49+d,34),(57+d,37),(56+d,29)],'O');c.outline();return c


def frame_reflect(f,n):
    c=Canvas();t=f/n
    # A mirror shows the reflection of a moving hand.
    c.rect(40,5,33,69,'H');c.rect(44,9,25,61,'C');line(c,[(48,22),(57,13)],'W',2);line(c,[(48,28),(63,13)],'W',2);d=round(5*sin(t*2*pi))
    poly(c,[(5,55),(14,43),(19,30+d),(24,30+d),(24,43),(31,36+d),(35,40+d),(30,53),(22,64),(5,65)],'S');poly(c,[(69,55),(60,43),(55,30+d),(50,30+d),(50,43),(46,36+d),(44,40+d),(48,53),(54,64),(69,65)],'L');c.outline();return c


def frame_express(f,n):
    c=Canvas();t=f/n
    # Feelings are expressed outwardly through a face and a speech bubble.
    c.rect(9,33,31,32,'E');c.rect(9,33,31,7,'h');c.rect(15,46,5,4,'K');c.rect(28,46,5,4,'K');line(c,[(16,58),(24,61),(33,58)],'K',2);c.rect(5,65,39,10,'P');poly(c,[(33,5),(70,5),(75,11),(75,30),(68,36),(45,36),(36,43),(38,36),(33,30)],'W');d=round(2*sin(t*2*pi));poly(c,[(54,16),(47,11-d),(41,15),(41,21),(54,31+d),(67,21),(67,15),(61,11-d)],'R');line(c,[(39,60),(48,48),(54,51)],'E',5);c.outline();return c


def frame_indicate(f,n):
    c=Canvas();t=f/n
    # A pointing finger indicates a particular location on a diagram.
    c.rect(7,7,66,55,'L');c.rect(12,12,22,18,'B');c.rect(43,12,24,18,'G');c.rect(12,36,22,19,'Y');c.rect(43,36,24,19,'P');d=round(5*(1-min(1,t*1.5)));poly(c,[(22,73),(22,60),(30,51),(46,39+d),(50,39+d),(53,44+d),(42,54),(53,54),(57,60),(49,70),(37,75)],'S');line(c,[(50,34),(62,34),(69,41),(69,53),(62,59)],'O',2);c.outline();return c


def frame_highlight(f,n):
    c=Canvas();t=f/n
    # A marker highlights one important passage in a document.
    c.rect(8,5,64,70,'W');c.rect(15,13,39,5,'B');
    for y in (24,32,40,48,56,64):c.rect(15,y,46 if y!=64 else 30,3,'N')
    w=round(46*min(1,t*1.5));c.rect(15,38,max(1,w),7,'Y');c.rect(15,40,max(1,w),3,'H');x=15+w;poly(c,[(x-4,38),(x+2,43),(x+11,34),(x+5,28)],'O');line(c,[(x+5,28),(x+10,23)],'D',5);c.outline();return c


def frame_involve(f,n):
    c=Canvas();t=f/n
    # An additional person is brought into a collaborative activity.
    c.rect(10,31,39,42,'T');c.rect(14,35,31,34,'L');c.rect(19,40,8,10,'B');c.rect(32,53,8,10,'G');
    for x,y,skin,shirt in ((18,8,'S','B'),(42,8,'E','G')):
        c.rect(x-7,y,14,13,skin);c.rect(x-7,y,14,4,'H');c.rect(x-9,y+13,18,11,shirt)
    x=66-round(10*min(1,t*1.5));c.rect(x-7,35,14,14,'S');c.rect(x-7,35,14,4,'A');c.rect(x-9,49,18,24,'P');line(c,[(47,25),(54,30),(x-5,40)],'E',4);c.rect(32,40,8,10,'P') if t>.5 else None;c.outline();return c

ACTIONS_RELATIONS_REMAINING={
 'consist':(frame_consist,'A bicycle is assembled from visibly distinct components.'),
 'relate':(frame_relate,'Two associated objects are explicitly connected.'),
 'represent':(frame_represent,'A small scale model represents a larger building.'),
 'reflect':(frame_reflect,'A mirror reproduces the movement of a hand, using the optical sense.'),
 'express':(frame_express,'A person expresses affection through speech and gesture.'),
 'indicate':(frame_indicate,'A pointing finger indicates one particular location on a diagram.'),
 'highlight':(frame_highlight,'A marker highlights a selected passage on a document.'),
 'involve':(frame_involve,'An additional person is brought into a shared project.'),
}
