"""Individually authored communication illustrations. Visual verification pending."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from pixel_languages_romance import lettering,GLYPHS
from math import sin,pi


def frame_communication(f,n):
    c=Canvas();t=f/n
    # Two people exchange messages, with alternating outgoing speech bubbles.
    for x,skin,hair,col in ((19,'E','h','G'),(61,'S','A','P')):
        c.rect(x-9,38,19,19,skin);c.rect(x-9,38,19,6,hair);c.rect(x-12,57,25,17,col);c.rect(x-4,47,3,2,'D');c.rect(x+3,47,3,2,'D')
    k=int(t*4)%2
    for i,x in enumerate((6,43)):
        col='W' if i==k else 'N';c.rect(x,7+i*9,31,20,col);poly(c,[(x+8,27+i*9),(x+18,27+i*9),(x+13,36+i*9)],col);c.rect(x+5,13+i*9,21,2,'B');c.rect(x+5,19+i*9,15,2,'D')
    c.rect(15 if k==0 else 57,52,8,3,'H');c.outline();return c


def frame_speech(f,n):
    c=Canvas();t=f/n
    # A speaker addresses an audience from a lectern.
    c.rect(5,5,70,69,'L');c.rect(29,12,22,22,'E');c.rect(29,12,22,7,'h');c.rect(34,22,3,3,'D');c.rect(43,22,3,3,'D');c.rect(36,28,8,2+round(2*(.5+.5*sin(t*6*pi))),'H');c.rect(26,34,28,24,'B');c.rect(20,46,40,13,'T');c.rect(24,59,32,14,'H');line(c,[(48,46),(48,37),(43,32)],'D',2);c.rect(40,30,7,5,'N');d=round(4*sin(t*2*pi));line(c,[(27,36),(17,31),(12,23+d)],'E',4);c.rect(55,7,17,14,'W');c.rect(58,11,11,2,'N');c.rect(58,15,8,2,'N');c.outline();return c


def frame_voice(f,n):
    c=Canvas();t=f/n
    # Vocal sound originates at a person's mouth and travels outward as sound waves.
    poly(c,[(8,20),(14,10),(29,10),(38,20),(38,31),(45,38),(38,42),(38,54),(27,60),(11,52),(8,40)],'S');poly(c,[(8,24),(7,15),(13,6),(28,6),(38,14),(39,22),(26,16),(15,19)],'H');c.rect(29,26,4,4,'D');c.rect(34,43,9,5,'r');poly(c,[(12,57),(29,57),(42,73),(5,73)],'B')
    for i in range(3):
        x=47+i*9;a=round(4*sin(t*2*pi-i));line(c,[(x,37-i*3+a),(x+4,45),(x,53+i*3-a)],'C' if i%2 else 'B',3)
    c.outline();return c


def frame_expression(f,n):
    c=Canvas();t=f/n
    # A meaningful phrase is highlighted within a longer utterance.
    c.rect(6,7,68,31,'W');c.rect(11,12,58,3,'N');c.rect(11,18,58,14,'Y');lettering(c,14,20,'THANKS',s=2);poly(c,[(17,38),(30,38),(23,44)],'W');c.rect(13,44,19,18,'S');c.rect(13,44,19,5,'A');c.rect(10,62,25,12,'G');c.rect(52,46,17,17,'E');c.rect(52,46,17,5,'h');c.rect(49,63,23,11,'B');d=round(3*sin(t*2*pi));line(c,[(33,65),(40,57),(38,48+d)],'S',4);c.outline();return c


def frame_translation(f,n):
    c=Canvas();t=f/n
    # The same greeting moves between a Spanish and an English speech bubble.
    c.rect(5,7,31,22,'W');lettering(c,9,14,'HOLA',s=1);poly(c,[(12,29),(24,29),(18,37)],'W');c.rect(42,7,33,22,'W');lettering(c,47,14,'HELLO',s=1);poly(c,[(53,29),(65,29),(60,37)],'W');c.rect(10,40,17,18,'E');c.rect(10,40,17,5,'h');c.rect(7,58,23,16,'B');c.rect(53,40,17,18,'S');c.rect(53,40,17,5,'H');c.rect(50,58,23,16,'P');d=round(9*t);poly(c,[(31+d,42),(39+d,42),(39+d,38),(45+d,45),(39+d,52),(39+d,48),(31+d,48)],'O');c.outline();return c


def frame_sign_language(f,n):
    c=Canvas();t=f/n
    # Two visible hands move in front of a person's upper body during signed communication.
    c.rect(28,7,24,24,'E');c.rect(28,7,24,7,'h');c.rect(34,18,3,3,'D');c.rect(43,18,3,3,'D');c.rect(36,26,8,2,'H');poly(c,[(29,31),(51,31),(66,73),(14,73)],'B');d=round(5*sin(t*2*pi))
    for x,y,s in ((23+d,41,1),(57-d,49,-1)):
        line(c,[(x-s*12,68),(x,58),(x,y+9)],'E',6);c.rect(x-5,y,11,12,'E')
        for i in range(4):c.rect(x-5+i*3,y-9+(i%2),2,11,'E')
        line(c,[(x+s*4,y+7),(x+s*10,y+2)],'E',3)
    c.outline();return c


def frame_catalan_sign_language(f,n):
    c=Canvas();t=f/n
    # LSC is the explicit language identifier; the hands indicate signed communication.
    c.rect(7,7,28,19,'W');lettering(c,11,11,'LSC',s=2);c.rect(43,11,20,20,'S');c.rect(43,11,20,6,'A');c.rect(48,20,3,3,'D');c.rect(56,20,3,3,'D');c.rect(50,26,6,2,'H');poly(c,[(44,31),(62,31),(73,73),(30,73)],'P');d=round(4*sin(t*2*pi));line(c,[(35,60),(29,48),(24+d,36)],'S',5);c.rect(19+d,30,11,14,'S');
    for i in range(4):c.rect(19+d+i*3,22+i%2,2,10,'S')
    line(c,[(28+d,38),(34+d,33)],'S',3);line(c,[(67,62),(61,50),(49,47+d)],'S',5);c.rect(39,42+d,15,9,'S');line(c,[(42,44+d),(34,44+d)],'S',3);c.outline();return c

LANGUAGES_COMMUNICATION={
 'communication':(frame_communication,'Two people exchange messages with alternating speech bubbles.'),
 'speech':(frame_speech,'A speaker delivers a speech from a lectern.'),
 'voice':(frame_voice,'Sound waves originate from the mouth of a speaking person.'),
 'expression':(frame_expression,'An example expression is highlighted within an utterance.'),
 'translation':(frame_translation,'The greeting Hola is translated into Hello.'),
 'sign language':(frame_sign_language,'A person communicates using moving hands; the illustration is not a verified lexical sign.'),
 'catalan sign language':(frame_catalan_sign_language,'The LSC abbreviation identifies Catalan Sign Language in a signed-communication context; the depicted movement is not a verified LSC sign.'),
}
