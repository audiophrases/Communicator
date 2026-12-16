"""Individually authored scenes for conduct, seriousness and interest. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi


def frame_keen(f,n):
    c=Canvas();t=f/n
    # An enthusiastic pupil raises their hand to volunteer.
    draw_portrait(c,29,19,shirt='G',shirt_sh='g',hair='A',expr='neutral')
    line(c,[(14,37),(20,34),(26,37)],'K',2);line(c,[(32,37),(38,34),(44,37)],'K',2)
    line(c,[(20,49),(29,54),(38,49)],'K',3)
    d=round(2*sin(t*2*pi));line(c,[(45,66),(57,48),(57,23+d)],'S',8)
    poly(c,[(52,24+d),(52,9+d),(55,6+d),(58,17+d),(60,4+d),(64,5+d),(64,17+d),(68,11+d),(71,14+d),(67,27+d)],'S')
    c.rect(8,70,42,5,'T');c.outline();return c


def frame_secret(f,n):
    c=Canvas();t=f/n
    # Two people exchange a private whisper behind a cupped hand.
    draw_portrait(c,21,15,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    draw_portrait(c,59,15,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    poly(c,[(22,61),(27,48),(33,40),(38,40),(41,47),(35,52),(31,65)],'S')
    c.rect(28,38,5,4,'K');c.rect(48,38,5,4,'K')
    for i in range(3):
        x=38+i*5;y=30+round(2*sin(t*2*pi+i));c.rect(x,y,2,2,'N')
    c.rect(34,5,13,9,'Y');line(c,[(36,5),(36,2),(45,2),(45,5)],'D',2);c.rect(39,8,3,4,'K')
    c.outline();return c


def frame_serious(f,n):
    c=Canvas();t=f/n
    # A person listens attentively during an important discussion, without smiling.
    draw_portrait(c,40,9,shirt='D',shirt_sh='n',hair='h',expr='neutral')
    line(c,[(20,26),(33,28)],'K',3);line(c,[(47,28),(60,26)],'K',3)
    c.rect(26,32,5,4,'K');c.rect(49,32,5,4,'K');c.rect(31,45,18,3,'K')
    c.rect(9,65,62,7,'T');c.rect(24,56,32,10,'W')
    if f%20 in (9,10):
        c.rect(25,32,7,4,'S');c.rect(48,32,7,4,'S');line(c,[(25,34),(32,34)],'K',2);line(c,[(48,34),(55,34)],'K',2)
    c.outline();return c


def frame_seriously(f,n):
    c=Canvas();t=f/n
    # A person stops their leisure activity and concentrates on an important task.
    c.rect(4,58,72,8,'T');c.rect(9,66,5,10,'t');c.rect(66,66,5,10,'t')
    draw_portrait(c,37,5,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    c.rect(11,51,14,8,'P');c.rect(15,53,6,3,'N')
    poly(c,[(28,49),(64,49),(68,60),(30,60)],'W')
    d=round(10*min(1,t*2));line(c,[(40,53),(40+d,53)],'D',2)
    line(c,[(48,42),(57,48),(49+d,53)],'S',5);line(c,[(49+d,53),(54+d,45)],'Y',2)
    c.outline();return c


def frame_silly(f,n):
    c=Canvas();t=f/n
    # A playful person deliberately wears a saucepan as a hat.
    draw_portrait(c,40,20,shirt='C',shirt_sh='c',hair='A',expr='neutral')
    poly(c,[(16,9),(64,9),(60,27),(20,27)],'N');c.rect(14,7,52,5,'D');c.rect(64,12,12,5,'H')
    c.rect(23,38,9,8,'W');c.rect(48,38,9,8,'W')
    d=round(2*sin(t*2*pi));c.rect(26+d,40,4,4,'K');c.rect(51-d,40,4,4,'K')
    line(c,[(29,52),(40,58),(51,52)],'K',3);c.rect(39,54,8,7,'M')
    c.outline();return c


def frame_strange(f,n):
    c=Canvas();t=f/n
    # An upside-down house defies the usual arrangement of familiar objects.
    c.rect(15,9,50,37,'T');c.rect(20,14,12,12,'C');c.rect(48,14,12,12,'C');c.rect(35,9,11,20,'D')
    poly(c,[(8,46),(72,46),(40,73)],'R');line(c,[(17,48),(63,48)],'r',3)
    d=round(2*sin(t*2*pi));c.rect(67,9+d,7,3,'O');c.rect(72,12+d,3,5,'O');c.rect(69,17+d,6,3,'O');c.rect(69,23+d,3,3,'O')
    c.outline();return c


def frame_stupid(f,n):
    c=Canvas();t=f/n
    # An obviously poor decision: attempting to fill a sieve with water.
    poly(c,[(10,43),(58,43),(53,55),(45,62),(23,62),(15,55)],'N')
    for x in range(20,51,7):c.rect(x,48,3,3,'D');c.rect(x,54,3,3,'D')
    c.rect(58,45,17,5,'D');c.rect(21,8,25,22,'B');line(c,[(21,17),(12,23),(17,31)],'B',5);c.rect(27,4,13,5,'C')
    for i in range(3):
        y=31+int((t*18+i*6)%12);c.rect(17+i*3,y,3,5,'C')
    for i in range(4):
        y=63+int((t*12+i*4)%10);c.rect(23+i*8,y,3,4,'B')
    c.outline();return c

CONDUCT={
 'keen':(frame_keen,'An enthusiastic pupil eagerly raises a hand to volunteer.'),
 'secret':(frame_secret,'Two people share a private whisper behind a cupped hand.'),
 'serious':(frame_serious,'A person maintains a focused, unsmiling expression during an important discussion.'),
 'seriously':(frame_seriously,'A person sets aside leisure and concentrates on completing an important task.'),
 'silly':(frame_silly,'A playful person wears a saucepan as a hat and makes a funny face.'),
 'strange':(frame_strange,'An upside-down house presents a familiar object in a highly unexpected arrangement.'),
 'stupid':(frame_stupid,'An ill-considered attempt to fill a sieve with water illustrates a foolish decision, without labelling a person.'),
}
