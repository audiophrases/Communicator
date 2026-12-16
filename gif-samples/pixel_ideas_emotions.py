"""Individually authored emotional and mental-state concepts. Pending visual verification."""
from generate_pixel_direct import Canvas
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_emotion(f,n):
    c=Canvas();t=f/n
    # Three recognisable expressions demonstrate the range of human emotions.
    for i,(x,col) in enumerate(((15,'G'),(40,'B'),(65,'R'))):
        c.rect(x-10,23,21,24,'S');c.rect(x-10,23,21,6,'H');c.rect(x-11,47,23,18,col);c.rect(x-5,34,3,3,'D');c.rect(x+3,34,3,3,'D')
        if i==0:line(c,[(x-5,40),(x,44),(x+5,40)],'H',2)
        elif i==1:line(c,[(x-5,44),(x,40),(x+5,44)],'H',2);c.rect(x+5,38,2,5,'C')
        else:line(c,[(x-5,31),(x-1,33)],'H',2);line(c,[(x+2,33),(x+6,31)],'H',2);c.rect(x-4,41,9,2,'H')
    x=(15,40,65)[min(2,int(t*3))];poly(c,[(x-6,9),(x+6,9),(x,18)],'O');c.outline();return c


def frame_feeling(f,n):
    c=Canvas();t=f/n
    # A person places a hand over their chest, with a heart symbol representing inner feeling.
    c.rect(27,8,26,25,'E');c.rect(27,8,26,7,'h');c.rect(33,19,3,3,'D');c.rect(44,19,3,3,'D');line(c,[(35,27),(40,28),(45,27)],'H',1);poly(c,[(27,33),(53,33),(65,73),(15,73)],'B');d=round(2*sin(t*4*pi));poly(c,[(40,59+d),(29,48),(29,42),(34,39),(40,44),(46,39),(51,42),(51,48)],'M');line(c,[(58,42),(55,56),(44,53)],'E',5);c.rect(38,51,9,6,'E');c.outline();return c


def frame_happiness(f,n):
    c=Canvas();t=f/n
    # A joyful person raises their arms and smiles broadly.
    d=round(3*sin(t*2*pi));c.rect(27,12,26,25,'S');c.rect(27,12,26,7,'A');line(c,[(32,24),(35,21),(38,24)],'D',2);line(c,[(42,24),(45,21),(48,24)],'D',2);poly(c,[(33,28),(47,28),(44,33),(40,35),(36,33)],'H');c.rect(36,28,8,2,'W');c.rect(24,37,32,25,'G');c.rect(27,62,11,11,'D');c.rect(43,62,11,11,'D');line(c,[(25,41),(15,31),(10,15+d)],'S',5);line(c,[(55,41),(65,31),(70,15-d)],'S',5)
    for x,y in ((11,49),(66,49),(17,8),(63,8)):
        r=2+int(t*4+x)%3;line(c,[(x-r,y),(x+r,y)],'Y',2);line(c,[(x,y-r),(x,y+r)],'Y',2)
    c.outline();return c


def frame_excitement(f,n):
    c=Canvas();t=f/n
    # A person anticipates opening a wrapped surprise.
    c.rect(26,11,28,24,'E');c.rect(26,11,28,7,'h');c.rect(32,21,4,4,'D');c.rect(44,21,4,4,'D');c.rect(36,28,8,5,'H');c.rect(22,35,36,24,'P');c.rect(18,55,44,18,'B');c.rect(37,55,6,18,'Y');d=round(4*sin(t*4*pi));c.rect(15,48-d,50,8,'B');c.rect(37,48-d,6,8,'Y');line(c,[(37,48-d),(28,43-d),(34,40-d),(40,48-d),(46,40-d),(52,43-d),(43,48-d)],'Y',2);line(c,[(23,38),(15,44),(19,49-d)],'E',4);line(c,[(57,38),(65,44),(61,49-d)],'E',4);c.outline();return c


def frame_fear(f,n):
    c=Canvas();t=f/n
    # A person recoils from an unfamiliar shadow without depicting danger or injury.
    c.rect(5,7,70,66,'L');poly(c,[(55,10),(68,20),(70,42),(62,62),(48,62),(50,41),(43,27)],'D');d=round(3*sin(t*2*pi));x=24-d;c.rect(x-9,24,19,21,'S');c.rect(x-9,24,19,6,'H');c.rect(x-5,34,4,4,'W');c.rect(x+3,34,4,4,'W');c.rect(x-3,35,2,2,'D');c.rect(x+5,35,2,2,'D');c.rect(x-3,41,6,3,'H');c.rect(x-11,45,23,17,'B');c.rect(x-9,62,7,10,'D');c.rect(x+3,62,7,10,'D');line(c,[(x+10,47),(x+15,39),(x+14,31)],'S',4);line(c,[(x-10,47),(x-15,39),(x-13,30)],'S',4);c.outline();return c


def frame_pleasure(f,n):
    c=Canvas();t=f/n
    # A person savours a pleasant cup of warm tea.
    c.rect(22,9,31,29,'E');c.rect(22,9,31,8,'h');line(c,[(28,24),(32,26),(36,24)],'D',2);line(c,[(40,24),(44,26),(48,24)],'D',2);line(c,[(32,31),(38,34),(44,31)],'H',2);c.rect(18,38,39,34,'G');c.rect(28,48,25,18,'W');c.rect(31,51,19,4,'T');line(c,[(53,50),(59,50),(59,60),(53,60)],'W',3);line(c,[(20,44),(17,57),(29,61)],'E',5);line(c,[(55,43),(63,54),(57,59)],'E',5);d=round(3*sin(t*2*pi));line(c,[(34,45),(31+d,39),(34,34)],'N',2);line(c,[(44,45),(41-d,39),(44,34)],'N',2);c.outline();return c


def frame_mood(f,n):
    c=Canvas();t=f/n
    # The same person's expression changes across three moments.
    c.rect(7,7,66,66,'L');k=min(2,int(t*3));c.rect(25,18,30,30,'S');c.rect(25,18,30,8,'A');c.rect(32,31,4,3,'D');c.rect(44,31,4,3,'D');c.rect(20,48,40,25,'P')
    if k==0:line(c,[(33,38),(40,43),(47,38)],'H',2)
    elif k==1:c.rect(33,40,14,2,'H')
    else:line(c,[(33,43),(40,38),(47,43)],'H',2)
    for i,col in enumerate(('G','Y','B')):c.rect(15+i*19,10,12,4,col if i==k else 'N')
    c.outline();return c


def frame_passion(f,n):
    c=Canvas();t=f/n
    # A person is deeply engaged in playing a musical instrument they love.
    c.rect(12,9,23,24,'S');c.rect(12,9,23,7,'H');c.rect(17,21,3,3,'D');c.rect(27,21,3,3,'D');line(c,[(19,28),(24,30),(29,28)],'H',1);c.rect(9,33,30,29,'B');c.rect(12,62,9,11,'D');c.rect(27,62,9,11,'D');poly(c,[(37,44),(46,40),(54,46),(55,56),(48,65),(37,68),(28,60),(28,50)],'T');c.rect(39,51,7,7,'H');line(c,[(46,51),(68,29)],'H',6);line(c,[(40,59),(68,31)],'Y',1);line(c,[(35,36),(49,39),(58,38)],'S',4);d=round(3*sin(t*4*pi));line(c,[(12,39),(22,49),(39,53+d)],'S',4);poly(c,[(58,20),(49,12),(49,7),(54,4),(58,8),(63,4),(68,7),(68,12)],'M');c.outline();return c

IDEAS_EMOTIONS={
 'emotion':(frame_emotion,'Three facial expressions demonstrate a range of emotions.'),
 'feeling':(frame_feeling,'A hand over the chest and a heart symbol represent inner feeling.'),
 'happiness':(frame_happiness,'A joyful person smiles and raises both arms.'),
 'excitement':(frame_excitement,'A person eagerly anticipates opening a surprise gift.'),
 'fear':(frame_fear,'A person recoils from an unfamiliar shadow.'),
 'pleasure':(frame_pleasure,'A person savours a pleasant cup of tea.'),
 'mood':(frame_mood,'The same person changes between several emotional expressions.'),
 'passion':(frame_passion,'A musician enthusiastically engages in a loved activity.'),
}
