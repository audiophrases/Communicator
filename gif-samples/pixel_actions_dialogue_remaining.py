"""Individual dialogue, interpersonal response and communication actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_agree(f,n):
    c=Canvas();t=f/n
    # Both participants independently approve the same proposal.
    for i,(x,skin,hair,shirt) in enumerate(((8,'S','H','B'),(48,'E','h','G'))):
        d=round(2*sin(t*4*pi));c.rect(x,38+d,24,24,skin);c.rect(x,38+d,24,6,hair);c.rect(x+5,48+d,4,3,'K');c.rect(x+15,48+d,4,3,'K');line(c,[(x+6,55+d),(x+12,58+d),(x+18,55+d)],'K',1);c.rect(x-2,63,28,12,shirt)
    poly(c,[(7,8),(33,8),(37,13),(37,26),(30,31),(23,31),(19,38),(15,31),(7,31)],'W');poly(c,[(43,8),(69,8),(73,13),(73,26),(66,31),(59,31),(55,38),(51,31),(43,31)],'W')
    for x in (11,47):line(c,[(x,19),(x+6,25),(x+19,13)],'G',4)
    c.outline();return c


def frame_disagree(f,n):
    c=Canvas();t=f/n
    # Two people express different judgments about the same proposition.
    for x,skin,hair,shirt in ((8,'E','h','P'),(48,'S','A','O')):
        c.rect(x,39,24,24,skin);c.rect(x,39,24,6,hair);c.rect(x+5,49,4,3,'K');c.rect(x+15,49,4,3,'K');c.rect(x+9,57,7,2,'K');c.rect(x-2,63,28,12,shirt)
    poly(c,[(5,8),(34,8),(38,13),(38,27),(25,31),(21,38),(16,31),(5,31)],'W');poly(c,[(43,8),(73,8),(76,13),(76,27),(63,31),(58,38),(53,31),(43,31)],'W');line(c,[(11,19),(17,25),(29,13)],'G',3)
    d=round(2*sin(t*4*pi));line(c,[(50+d,13),(68+d,27)],'R',3);line(c,[(68+d,13),(50+d,27)],'R',3);c.outline();return c


def frame_argue(f,n):
    c=Canvas();t=f/n
    # Two people exchange visibly conflicting, emphatic speech.
    for i,(x,skin,hair,shirt) in enumerate(((7,'S','A','R'),(49,'E','h','B'))):
        c.rect(x,37,24,26,skin);c.rect(x,37,24,6,hair);line(c,[(x+4,45),(x+10,48)],'H',2);line(c,[(x+14,48),(x+20,45)],'H',2);c.rect(x+6,50,4,3,'K');c.rect(x+15,50,4,3,'K');h=2+round(5*abs(sin(t*4*pi))) if int(t*2)==i else 2;c.rect(x+9,56,8,h,'K');c.rect(x-2,63,28,12,shirt)
    d=round(2*sin(t*2*pi));poly(c,[(5,17),(12,13),(10,6),(23,10),(30,5),(33,13),(40,18),(33,25),(29,33),(19,29),(15,36),(12,29),(5,28)],'L');poly(c,[(42,18+d),(49,13+d),(49,6+d),(60,10+d),(67,5+d),(70,13+d),(76,18+d),(69,25+d),(65,33+d),(56,29+d),(52,36+d),(49,29+d),(42,28+d)],'L');c.rect(20,14,4,10,'R');c.rect(20,27,4,4,'R');c.rect(59,14+d,4,10,'O');c.rect(59,27+d,4,4,'O');c.outline();return c


def frame_apologise(f,n):
    c=Canvas();t=f/n
    # After an accidental spill, one person offers a conciliatory gesture.
    c.rect(8,10,24,25,'S');c.rect(8,10,24,6,'H');c.rect(13,20,4,3,'K');c.rect(23,20,4,3,'K');line(c,[(14,30),(20,27),(26,30)],'K',1);c.rect(5,35,30,30,'B');c.rect(49,10,24,25,'E');c.rect(49,10,24,6,'h');c.rect(54,20,4,3,'K');c.rect(64,20,4,3,'K');line(c,[(55,29),(61,30),(67,29)],'K',1);c.rect(46,35,29,30,'G');d=round(4*sin(t*pi));line(c,[(32,40),(38+d,49),(45+d,43)],'S',5);line(c,[(8,45),(16,49),(22,38)],'S',5)
    c.rect(5,65,70,9,'T');poly(c,[(24,60),(36,54),(49,64),(35,70)],'C');poly(c,[(24,48),(30,43),(42,54),(36,59)],'W');line(c,[(28,45),(24,49),(27,53)],'N',2);c.outline();return c


def frame_thank(f,n):
    c=Canvas();t=f/n
    # The recipient of a small gift shows gratitude with a hand-to-heart gesture.
    c.rect(8,15,24,25,'E');c.rect(8,15,24,6,'h');c.rect(13,25,4,3,'K');c.rect(23,25,4,3,'K');line(c,[(14,34),(20,37),(26,34)],'K',1);c.rect(5,40,30,34,'P');c.rect(49,15,24,25,'S');c.rect(49,15,24,6,'A');c.rect(54,25,4,3,'K');c.rect(64,25,4,3,'K');line(c,[(55,34),(61,37),(67,34)],'K',1);c.rect(46,40,29,34,'G');c.rect(29,48,20,18,'Y');c.rect(36,48,5,18,'R');c.rect(27,45,24,6,'O');line(c,[(29,53),(36,58)],'E',5);d=round(3*sin(t*pi));line(c,[(71,58),(64,59),(58,46+d)],'S',6)
    poly(c,[(60,4),(55,1),(50,5),(50,10),(60,19),(70,10),(70,5),(65,1)],'M');c.outline();return c


def frame_reply(f,n):
    c=Canvas();t=f/n
    # A received chat message is followed by a new outgoing response.
    c.rect(16,5,48,70,'D');c.rect(20,10,40,57,'W');c.rect(34,70,12,2,'N');c.rect(20,10,40,7,'B');poly(c,[(24,22),(49,22),(49,34),(31,34),(24,39)],'N');c.rect(28,26,17,2,'D');c.rect(28,30,12,2,'D')
    if t>.2:
        w=12+round(18*min(1,(t-.2)*2));x=56-w;poly(c,[(x,43),(56,43),(56,59),(49,54),(x,54)],'G');c.rect(x+3,47,max(1,w-6),2,'W');c.rect(x+3,51,max(1,w-10),1,'W')
    c.outline();return c


def frame_respond(f,n):
    c=Canvas();t=f/n
    # Someone hears a doorbell and responds by approaching and opening the door.
    c.rect(42,8,31,66,'H');c.rect(46,12,23,58,'D');w=23-round(15*min(1,max(0,t-.3)*2));c.rect(46,12,w,58,'T');c.rect(46+w-4,38,3,5,'Y');c.rect(36,31,4,8,'N');c.rect(36,33,4,3,'R' if t<.3 else 'G');x=14+round(17*min(1,t*1.5));c.rect(x-6,29,14,15,'S');c.rect(x-6,29,14,4,'H');c.rect(x+3,35,3,3,'K');c.rect(x-7,44,16,19,'B');line(c,[(x-3,62),(x-5,72)],'D',5);line(c,[(x+5,62),(x+10,72)],'D',5);line(c,[(x+7,49),(x+15,42),(x+20,40)],'S',4)
    if t<.3:line(c,[(30,18),(35,23),(34,28)],'O',2)
    c.outline();return c


def frame_communicate(f,n):
    c=Canvas();t=f/n
    # Spoken and visual information is exchanged between two people.
    for x,skin,hair,shirt in ((15,'E','h','B'),(65,'S','H','P')):
        c.rect(x-10,42,20,21,skin);c.rect(x-10,42,20,5,hair);c.rect(x-6,51,3,3,'K');c.rect(x+3,51,3,3,'K');c.rect(x-12,63,24,12,shirt)
    c.rect(8,7,25,22,'W');c.rect(47,7,25,22,'W');c.rect(12,11,17,3,'B');c.rect(12,17,13,2,'N');poly(c,[(50,24),(59,13),(69,24)],'G');c.rect(64,10,4,4,'Y');d=round(5*sin(t*2*pi));line(c,[(31+d,34),(48+d,34)],'O',3);poly(c,[(45+d,29),(53+d,34),(45+d,39)],'O');line(c,[(49-d,43),(32-d,43)],'G',3);poly(c,[(35-d,38),(27-d,43),(35-d,48)],'G');c.outline();return c

ACTIONS_DIALOGUE_REMAINING={
 'agree':(frame_agree,'Two participants independently approve the same proposal.'),
 'disagree':(frame_disagree,'Two people express conflicting judgments about the same proposition.'),
 'argue':(frame_argue,'Two people exchange emphatic and conflicting speech.'),
 'apologise':(frame_apologise,'A person makes a conciliatory gesture after accidentally spilling a drink.'),
 'thank':(frame_thank,'A smiling recipient expresses gratitude for a gift.'),
 'reply':(frame_reply,'An incoming chat message receives a new outgoing reply.'),
 'respond':(frame_respond,'A person responds to a doorbell by approaching and opening the door.'),
 'communicate':(frame_communicate,'Two people exchange spoken and visual information in both directions.'),
}
