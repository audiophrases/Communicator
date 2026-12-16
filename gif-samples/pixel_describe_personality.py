"""Individually authored personality and emotional descriptions; review deferred."""
from generate_pixel_direct import Canvas,draw_portrait,draw_person
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_alone(f,n):
    c=Canvas();t=f/n
    # One seated person in the middle of a park bench, with empty space on both sides.
    c.rect(5,48,70,7,'T');c.rect(5,37,70,7,'T');c.rect(9,43,5,26,'t');c.rect(66,43,5,26,'t')
    poly(c,[(30,10),(43,10),(50,17),(50,29),(43,35),(31,35),(24,28),(24,17)],'S')
    c.rect(25,11,24,7,'H');c.rect(30,23,4,3,'K');c.rect(41,23,4,3,'K');c.rect(34,30,7,2,'s')
    poly(c,[(31,35),(43,35),(49,47),(47,53),(28,53),(25,47)],'B')
    line(c,[(29,40),(24,48),(34,51)],'S',5);line(c,[(45,40),(50,48),(40,51)],'S',5)
    line(c,[(31,53),(31,63),(26,69)],'D',7);line(c,[(43,53),(43,63),(48,69)],'D',7)
    d=round(4*sin(t*2*pi));poly(c,[(60+d,14),(65+d,11),(70+d,15),(67+d,20),(62+d,19)],'O')
    c.outline();return c


def frame_amazed(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,40,17,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    for x in (23,47):
        c.rect(x,33,11,10,'W');c.rect(x+3,35,5,6,'K');c.rect(x+4,35,2,2,'W');c.rect(x,28,11,3,'H')
    poly(c,[(34,47),(43,47),(47,52),(43,58),(34,58),(30,52)],'K');c.rect(35,53,7,3,'M')
    for x,y,phase in ((12,13,0),(41,7,2),(66,16,4)):
        d=3+round(2*sin(t*2*pi+phase));poly(c,[(x,y-d),(x+2,y-2),(x+d,y),(x+2,y+2),(x,y+d),(x-2,y+2),(x-d,y),(x-2,y-2)],'Y')
    c.outline();return c


def frame_annoyed(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,31,16,shirt='G',shirt_sh='g',hair='h',expr='neutral')
    line(c,[(14,32),(24,36)],'K',3);line(c,[(47,32),(37,36)],'K',3)
    c.rect(17,38,8,3,'K');c.rect(37,38,8,3,'K');line(c,[(23,51),(40,49)],'K',3)
    # A buzzing fly repeatedly circles near the ear.
    x=62+round(7*cos(t*2*pi));y=29+round(8*sin(t*2*pi))
    c.rect(x-4,y-2,8,5,'D');c.rect(x-5,y-7,5,6,'C');c.rect(x+1,y-7,5,6,'C')
    line(c,[(55,44),(60,48),(56,53)],'R',2)
    c.outline();return c


def frame_annoying(f,n):
    c=Canvas();t=f/n
    # Alarm clock repeatedly rings while a nearby person covers an ear.
    draw_portrait(c,25,17,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    line(c,[(9,35),(17,38)],'K',3);line(c,[(37,35),(29,38)],'K',3);line(c,[(18,51),(26,47),(33,51)],'K',2)
    poly(c,[(5,69),(5,47),(10,40),(15,42),(14,54),(15,69)],'S')
    d=round(2*sin(t*8*pi));x=59+d;y=45
    poly(c,[(x-13,y-12),(x+12,y-12),(x+15,y-4),(x+15,y+9),(x+8,y+15),(x-8,y+15),(x-15,y+9),(x-15,y-4)],'R')
    c.rect(x-9,y-7,18,16,'W');line(c,[(x,y-4),(x,y+1),(x+6,y+4)],'K',2)
    c.rect(x-13,y-16,9,5,'D');c.rect(x+5,y-16,9,5,'D');c.rect(x-11,y+15,4,5,'D');c.rect(x+7,y+15,4,5,'D')
    if f%4<2:line(c,[(45,20),(49,24),(45,27)],'O',2);line(c,[(72,20),(76,24),(72,28)],'O',2)
    c.outline();return c


def frame_brave(f,n):
    c=Canvas();t=f/n
    # A child steps forward across a narrow bridge above water.
    c.rect(3,60,74,14,'B')
    for x in range(7,70,16):line(c,[(x,67),(x+6,64),(x+12,67)],'C',2)
    c.rect(3,48,14,15,'T');c.rect(64,48,13,15,'T');c.rect(13,49,54,6,'t')
    d=round(16*t);x=23+d
    poly(c,[(x-6,9),(x+7,9),(x+12,15),(x+12,23),(x+6,29),(x-6,29),(x-11,23),(x-11,15)],'E')
    c.rect(x-10,9,21,6,'h');c.rect(x+4,19,4,3,'K');c.rect(x-5,29,14,12,'G')
    s=round(4*sin(t*4*pi));line(c,[(x-2,41),(x-5+s,48)],'D',5);line(c,[(x+6,41),(x+8-s,48)],'D',5)
    line(c,[(x-4,31),(x-13,28)],'E',4);line(c,[(x+8,31),(x+16,27)],'E',4)
    c.outline();return c


def frame_cheerful(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,40,12,shirt='Y',shirt_sh='y',hair='H',expr='neutral')
    line(c,[(21,32),(27,28),(33,32)],'K',3);line(c,[(47,32),(53,28),(59,32)],'K',3)
    c.rect(20,40,7,5,'M');c.rect(53,40,7,5,'M')
    poly(c,[(26,43),(54,43),(50,51),(44,55),(36,55),(30,51)],'K');c.rect(31,44,18,4,'W');c.rect(36,51,8,3,'M')
    d=round(3*sin(t*2*pi));line(c,[(7,54),(13,48+d),(15,38+d)],'S',6);line(c,[(73,54),(67,48-d),(65,38-d)],'S',6)
    c.outline();return c


def frame_ambitious(f,n):
    c=Canvas();t=f/n
    # A climber progresses toward a high summit and its goal flag.
    poly(c,[(3,72),(23,43),(34,55),(56,13),(77,72)],'N')
    poly(c,[(56,13),(77,72),(51,72),(61,56),(48,39)],'n')
    c.rect(56,4,3,17,'D');poly(c,[(59,4),(73,4),(69,10),(59,12)],'R')
    x=24+round(14*t);y=54-round(21*t)
    c.rect(x-4,y-16,10,9,'S');c.rect(x-5,y-17,12,4,'H');c.rect(x-5,y-7,11,12,'B');c.rect(x-9,y-6,5,9,'O')
    line(c,[(x+5,y-5),(x+13,y-10)],'S',3);line(c,[(x-1,y+4),(x-5,y+11)],'D',4);line(c,[(x+5,y+4),(x+11,y+7)],'D',4)
    c.outline();return c


def frame_confident(f,n):
    c=Canvas();t=f/n
    # An upright speaker stands calmly at a lectern facing an audience.
    draw_portrait(c,40,5,shirt='B',shirt_sh='b',hair='A',expr='neutral')
    c.rect(23,26,6,4,'K');c.rect(50,26,6,4,'K');line(c,[(30,38),(40,42),(49,38)],'K',3)
    c.rect(20,51,40,19,'T');c.rect(17,48,46,6,'t');c.rect(26,69,28,7,'T')
    d=round(3*sin(t*2*pi));line(c,[(57,43),(65,38+d),(69,28+d)],'S',5)
    for x in (7,70):c.rect(x-4,68,8,8,'D')
    c.outline();return c

PERSONALITY={
 'alone':(frame_alone,'One person sits on an otherwise empty park bench.'),
 'amazed':(frame_amazed,'Wide eyes, raised eyebrows and an open mouth express amazement.'),
 'annoyed':(frame_annoyed,'An irritated person frowns at a fly buzzing near their ear.'),
 'annoying':(frame_annoying,'A repeatedly ringing alarm clock disturbs a person who covers an ear.'),
 'brave':(frame_brave,'A child carefully steps across a narrow bridge despite the challenge.'),
 'cheerful':(frame_cheerful,'A smiling person with bright expression and raised hands conveys cheerfulness.'),
 'ambitious':(frame_ambitious,'A climber strives toward a distant summit and goal flag.'),
 'confident':(frame_confident,'An upright and composed speaker addresses an audience at a lectern.'),
}
