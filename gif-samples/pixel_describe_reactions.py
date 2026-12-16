"""Individual semantic scenes for reactions and emotional states. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_unhappy(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,40,9,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    line(c,[(20,28),(29,24)],'K',3);line(c,[(51,24),(60,28)],'K',3)
    c.rect(24,32,5,4,'K');c.rect(51,32,5,4,'K')
    line(c,[(28,49),(34,43),(46,43),(52,49)],'K',3)
    d=round(2*sin(t*2*pi));line(c,[(29,52+d),(40,53+d),(51,52+d)],'s',2)
    c.outline();return c


def frame_upset(f,n):
    c=Canvas();t=f/n
    # A child cries after discovering a broken favourite toy.
    draw_portrait(c,31,5,shirt='P',shirt_sh='p',hair='A',expr='neutral')
    line(c,[(14,24),(22,20)],'K',2);line(c,[(37,20),(46,24)],'K',2)
    line(c,[(14,30),(20,34),(26,30)],'K',3);line(c,[(36,30),(42,34),(48,30)],'K',3)
    line(c,[(22,44),(31,39),(40,44)],'K',3)
    y=36+round(10*t);c.rect(17,y,4,7,'C');c.rect(42,y+2,4,7,'C')
    poly(c,[(43,59),(53,53),(59,58),(55,64),(48,68)],'T');poly(c,[(61,59),(68,53),(75,59),(72,70),(62,70)],'T')
    c.rect(48,55,3,3,'K');c.rect(69,59,3,3,'K');c.outline();return c


def frame_mad(f,n):
    c=Canvas();t=f/n
    draw_portrait(c,40,11,shirt='R',shirt_sh='r',hair='h',expr='neutral')
    line(c,[(19,26),(33,33)],'K',4);line(c,[(61,26),(47,33)],'K',4)
    c.rect(24,36,7,4,'K');c.rect(49,36,7,4,'K');c.rect(29,45,22,10,'K');c.rect(32,46,16,5,'W')
    for x in (17,56):c.rect(x,40,8,6,'R')
    d=round(3*sin(t*4*pi));line(c,[(8,20+d),(3,12+d),(9,5+d)],'R',3);line(c,[(72,20-d),(77,12-d),(71,5-d)],'R',3)
    c.outline();return c


def frame_scared(f,n):
    c=Canvas();t=f/n
    # A startled person hides behind a cushion during a thunderstorm.
    draw_portrait(c,31,15,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    for x in (15,35):
        c.rect(x,30,10,10,'W');c.rect(x+3,33,5,5,'K')
    line(c,[(16,25),(24,21)],'H',3);line(c,[(36,21),(44,25)],'H',3)
    d=round(2*sin(t*4*pi));poly(c,[(8,48+d),(50,48+d),(54,69+d),(5,69+d)],'B')
    c.rect(9,52+d,6,9,'S');c.rect(44,52+d,6,9,'S')
    poly(c,[(54,9),(68,9),(74,16),(72,24),(51,24),(48,16)],'D')
    if f%6<4:poly(c,[(60,24),(72,24),(65,36),(73,36),(55,55),(59,40),(51,40)],'Y')
    c.outline();return c


def frame_surprising(f,n):
    c=Canvas();t=f/n
    # A jack-in-the-box springs unexpectedly from a closed box.
    c.rect(17,44,46,29,'B');c.rect(20,66,40,7,'b');c.rect(36,44,8,29,'Y')
    d=round(23*min(1,max(0,(t-.15)*3)))
    if d>0:
        line(c,[(40,48),(32,44),(47,40),(32,36),(46,32),(40,48-d)],'N',3)
        y=40-d;poly(c,[(28,y),(34,y-8),(47,y-8),(53,y),(49,y+12),(32,y+12)],'S')
        c.rect(33,y-1,4,4,'K');c.rect(44,y-1,4,4,'K');line(c,[(34,y+6),(40,y+9),(47,y+6)],'K',2)
        poly(c,[(27,y-7),(23,y-13),(37,y-11),(43,y-17),(54,y-7)],'R')
    if t<.15:c.rect(14,39,52,7,'b')
    else:poly(c,[(15,44),(5,30),(13,26),(26,40)],'b')
    c.outline();return c


def frame_unpleasant(f,n):
    c=Canvas();t=f/n
    # A person recoils from an overflowing, foul-smelling rubbish bin.
    draw_portrait(c,24,12,shirt='C',shirt_sh='c',hair='A',expr='neutral')
    line(c,[(9,31),(16,34),(22,31)],'K',3);line(c,[(28,31),(35,34),(41,31)],'K',3)
    line(c,[(17,45),(24,41),(31,45)],'K',3)
    poly(c,[(48,42),(74,42),(70,73),(52,73)],'D');c.rect(46,39,30,5,'n')
    poly(c,[(48,39),(51,30),(58,33),(64,27),(72,39)],'T')
    for i in range(2):
        x=56+i*11+round(3*sin(t*2*pi+i));line(c,[(x,27),(x-3,19),(x+3,12),(x,5)],'G',3)
    c.outline();return c


def frame_pleasant(f,n):
    c=Canvas();t=f/n
    # A smiling person enjoys sunshine and the fragrance of a flower.
    draw_portrait(c,30,13,shirt='Y',shirt_sh='y',hair='H',expr='neutral')
    line(c,[(14,31),(20,27),(26,31)],'K',2);line(c,[(34,31),(40,27),(46,31)],'K',2)
    line(c,[(21,43),(30,48),(39,43)],'K',3)
    c.rect(59,7,10,10,'Y')
    for x,y in ((64,2),(64,21),(53,12),(73,12)):c.rect(x,y,3,3,'O')
    d=round(2*sin(t*2*pi));line(c,[(61,71),(61+d,46)],'G',4)
    for x,y in ((-6,0),(6,0),(0,-6),(0,6)):c.rect(58+d+x,43+y,7,7,'M')
    c.rect(59+d,44,6,6,'Y');poly(c,[(61,61),(71,53),(73,63),(61,67)],'g')
    c.outline();return c

REACTIONS={
 'unhappy':(frame_unhappy,'A downcast face with raised inner eyebrows and a deep frown.'),
 'upset':(frame_upset,'A child cries after discovering a broken favourite toy.'),
 'mad':(frame_mad,'An angry face clenches its teeth and displays sharply lowered eyebrows.'),
 'scared':(frame_scared,'A frightened person shields themselves with a cushion during thunder.'),
 'surprising':(frame_surprising,'A toy unexpectedly springs out of a jack-in-the-box.'),
 'unpleasant':(frame_unpleasant,'A person recoils from an overflowing, foul-smelling rubbish bin.'),
 'pleasant':(frame_pleasant,'A smiling person enjoys sunshine and the fragrance of a flower.'),
}
