"""Individually drawn communication and speech actions. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ask(f,n):
    c=Canvas();t=f/n
    c.rect(8,32,25,25,'S');c.rect(8,32,25,6,'A');c.rect(24,43,4,4,'K');c.rect(25,51,5,3,'K');c.rect(6,57,29,17,'B');c.rect(51,32,23,25,'E');c.rect(51,32,23,6,'h');c.rect(55,43,4,4,'K');c.rect(52,57,23,17,'G')
    poly(c,[(13,7),(48,7),(54,13),(54,26),(47,30),(32,30),(22,38),(23,30),(13,26)],'W');d=round(2*sin(t*2*pi));line(c,[(25,15+d),(30,11+d),(38,11+d),(42,15+d),(42,19+d),(34,24+d)],'P',3);c.rect(32,26+d,4,3,'P');line(c,[(30,62),(40,49),(48,50)],'S',5);c.outline();return c


def frame_tell(f,n):
    c=Canvas();t=f/n
    # One speaker conveys a specific piece of information to a listener.
    c.rect(7,38,26,23,'E');c.rect(7,38,26,6,'h');c.rect(24,47,4,4,'K');c.rect(25,54,5,3,'K');c.rect(5,61,30,13,'P');c.rect(48,38,25,23,'S');c.rect(48,38,25,6,'H');c.rect(52,47,4,4,'K');c.rect(46,61,29,13,'B')
    poly(c,[(8,6),(71,6),(76,12),(76,28),(69,34),(34,34),(22,42),(23,34),(8,34)],'W');c.rect(15,14,17,13,'T');poly(c,[(12,14),(23,7),(35,14)],'R');c.rect(22,19,5,8,'H');x=39+round(10*sin(t*pi));c.rect(x,15,20,3,'B');c.rect(x,22,15,3,'N');c.outline();return c


def frame_talk(f,n):
    c=Canvas();t=f/n
    for i,(x,skin,hair,shirt) in enumerate(((8,'S','A','R'),(47,'E','h','G'))):
        c.rect(x,34,25,26,skin);c.rect(x,34,25,7,hair);c.rect(x+6,45,4,4,'K');c.rect(x+16,45,4,4,'K');h=2+round(3*abs(sin(t*4*pi))) if int(t*2)==i else 2;c.rect(x+10,53,7,h,'K');c.rect(x-2,60,29,14,shirt)
    i=min(1,int(t*2));x=6+i*31;poly(c,[(x,7),(x+34,7),(x+39,12),(x+39,26),(x+33,30),(x+20,30),(x+12,37),(x+12,30),(x,26)],'W');c.rect(x+6,14,26,3,'B');c.rect(x+6,21,19,3,'N');c.outline();return c


def frame_chat(f,n):
    c=Canvas();t=f/n
    # Casual face-to-face conversation over coffee, with alternating speech bubbles.
    c.rect(8,29,21,21,'E');c.rect(8,29,21,5,'h');c.rect(22,38,3,3,'K');c.rect(51,29,21,21,'S');c.rect(51,29,21,5,'H');c.rect(55,38,3,3,'K');c.rect(5,50,27,22,'P');c.rect(48,50,27,22,'G');c.rect(25,59,30,7,'T');c.rect(36,66,8,9,'H');c.rect(30,50,8,9,'W');c.rect(43,50,8,9,'W');line(c,[(38,52),(41,52),(41,56),(38,56)],'W',1);line(c,[(51,52),(54,52),(54,56),(51,56)],'W',1)
    for i,x in enumerate((5,45)):
        y=5+round(2*sin(t*2*pi+i));poly(c,[(x,y),(x+29,y),(x+29,y+17),(x+15,y+17),(x+9,y+24),(x+9,y+17),(x,y+17)],'W');
        for k in range(3):c.rect(x+6+k*7,y+7,4,4,'B' if int(t*2)==i else 'N')
    c.outline();return c


def frame_shout(f,n):
    c=Canvas();t=f/n
    c.rect(7,21,34,36,'S');poly(c,[(7,21),(11,11),(31,11),(41,21),(41,27),(7,27)],'H');c.rect(31,32,5,5,'K');d=round(4*abs(sin(t*4*pi)));c.rect(31,43,13,9+d,'K');c.rect(32,43,10,3,'W');poly(c,[(13,57),(36,57),(49,72),(3,72)],'R');
    for i,r in enumerate((13,23,31)):
        if int(t*6)%3>=i:line(c,[(43+r//2,25-i*4),(48+r//2,33),(48+r//2,48),(43+r//2,57+i*4)],'O',3)
    c.outline();return c


def frame_hear(f,n):
    c=Canvas();t=f/n
    # Sound waves from a small speaker arrive at a person's ear.
    c.rect(5,26,15,31,'D');poly(c,[(19,33),(30,24),(30,59),(19,50)],'N');c.rect(9,37,8,9,'B');poly(c,[(62,13),(72,20),(75,31),(70,44),(63,49),(61,62),(48,62),(45,51),(47,33),(47,22),(53,15)],'E');line(c,[(55,25),(64,22),(68,30),(63,39),(56,39),(54,49)],'e',4)
    for i,x in enumerate((34,39,44)):
        if int(t*6)%3>=i:line(c,[(x,31-i*3),(x+3,39),(x+3,45),(x,53+i*3)],'C',2)
    c.outline();return c


def frame_call(f,n):
    c=Canvas();t=f/n
    # A caller holds a phone to their ear while the other endpoint is contacted.
    c.rect(10,18,31,34,'S');c.rect(10,18,31,7,'A');c.rect(16,32,5,4,'K');c.rect(30,32,5,4,'K');c.rect(23,44,7,3+round(2*abs(sin(t*4*pi))),'K');poly(c,[(13,52),(39,52),(49,63),(49,75),(5,75),(5,63)],'B');c.rect(37,23,10,25,'D');c.rect(39,26,6,18,'C');line(c,[(42,63),(51,48),(43,38)],'S',6)
    c.rect(58,12,16,30,'D');c.rect(60,15,12,23,'G');c.rect(64,39,4,2,'W');d=round(3*sin(t*2*pi));line(c,[(51,18+d),(48,23+d),(51,28+d)],'O',2);line(c,[(55,15+d),(52,23+d),(55,31+d)],'O',2);c.outline();return c


def frame_greet(f,n):
    c=Canvas();t=f/n
    for x,skin,hair,shirt in ((18,'S','H','G'),(59,'E','h','P')):
        c.rect(x-10,23,20,22,skin);c.rect(x-10,23,20,5,hair);c.rect(x-6,32,3,3,'K');c.rect(x+3,32,3,3,'K');line(c,[(x-4,39),(x,42),(x+4,39)],'K',1);c.rect(x-12,45,24,29,shirt)
    d=round(4*sin(t*4*pi));line(c,[(29,52),(38,38),(35+d,18)],'S',6);c.rect(31+d,12,9,10,'S');line(c,[(47,52),(42,44),(43,35)],'E',5);line(c,[(24+d,11),(24+d,21)],'N',2);line(c,[(45+d,11),(45+d,21)],'N',2);c.outline();return c

ACTIONS_SPEECH_REMAINING={
 'ask':(frame_ask,'A person asks another person a question with a corresponding gesture.'),
 'tell':(frame_tell,'A speaker conveys specific information about a house to a listener.'),
 'talk':(frame_talk,'Two speakers take turns talking and listening.'),
 'chat':(frame_chat,'Two people casually converse over coffee.'),
 'shout':(frame_shout,'A speaker opens their mouth widely and produces large sound waves.'),
 'hear':(frame_hear,'Sound waves from a speaker reach a visible human ear.'),
 'call':(frame_call,'A person holds a phone to their ear while contacting another phone.'),
 'greet':(frame_greet,'Two people acknowledge each other with smiles and a waving hand.'),
}
