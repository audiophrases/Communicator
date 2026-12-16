"""Individually authored social greetings and conversational reactions. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi


def frame_hello(f,n):
    c=Canvas();t=f/n
    # Friendly face and open raised hand waving from side to side.
    draw_portrait(c,29,10,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    line(c,[(20,41),(29,46),(38,41)],'K',3)
    d=round(4*sin(t*2*pi))
    line(c,[(45,66),(59,52),(59+d,38)],'S',8)
    poly(c,[(53+d,38),(50+d,26),(53+d,23),(57+d,30),(57+d,15),(61+d,14),(64+d,27),(65+d,17),(69+d,18),(70+d,34),(65+d,42)],'S')
    line(c,[(47,15),(44,20),(46,25)],'O',2)
    c.outline();return c


def frame_hi(f,n):
    c=Canvas();t=f/n
    # Two friends greet one another with a casual high five.
    for x,col,hair in ((18,'G','h'),(62,'P','A')):
        c.rect(x-8,20,17,17,'E');c.rect(x-8,20,17,5,hair)
        c.rect(x-4,29,3,3,'K');c.rect(x+3,29,3,3,'K')
        line(c,[(x-4,33),(x,35),(x+4,33)],'K',1)
        c.rect(x-11,37,23,24,col)
        line(c,[(x-5,61),(x-5,74)],'D',6);line(c,[(x+5,61),(x+5,74)],'D',6)
    d=round(9*min(1,t*2))
    line(c,[(26,42),(31,29),(31+d,16)],'E',5)
    line(c,[(54,42),(49,29),(49-d,16)],'S',5)
    if t>.5:
        line(c,[(40,9),(40,3)],'Y',2);line(c,[(34,10),(28,5)],'Y',2);line(c,[(46,10),(52,5)],'Y',2)
    c.outline();return c


def frame_hey(f,n):
    c=Canvas();t=f/n
    # One speaker calls to catch the attention of someone facing away.
    draw_portrait(c,20,17,shirt='O',shirt_sh='o',hair='H',expr='neutral')
    c.rect(23,40,9,8,'K');c.rect(25,41,5,3,'W')
    poly(c,[(25,66),(29,48),(36,40),(41,43),(37,50),(34,67)],'S')
    c.rect(53,19,20,22,'h');c.rect(57,41,13,9,'E');c.rect(50,49,26,23,'B')
    if t>.5:c.rect(54,24,7,13,'E');c.rect(55,28,3,3,'K')
    d=round(3*sin(t*2*pi));line(c,[(39,30),(46+d,27)],'O',3);line(c,[(40,36),(48+d,37)],'O',3)
    c.outline();return c


def frame_bye(f,n):
    c=Canvas();t=f/n
    # A person waves goodbye while walking toward the right edge.
    x=26+round(22*t)
    c.rect(x-8,15,17,17,'S');c.rect(x-8,15,17,6,'H');c.rect(x+3,24,3,3,'K')
    c.rect(x-9,32,19,24,'G');c.rect(x-13,35,7,16,'O')
    d=round(4*sin(t*4*pi));line(c,[(x-4,56),(x-7+d,73)],'D',6);line(c,[(x+5,56),(x+8-d,73)],'D',6)
    line(c,[(x-7,36),(x-17,25),(x-19,13+d)],'S',5)
    c.rect(x-22,7+d,7,9,'S');line(c,[(8,13),(4,18),(8,23)],'O',2)
    c.outline();return c


def frame_goodbye(f,n):
    c=Canvas();t=f/n
    # Two people exchange a farewell at a departing train's window.
    c.rect(4,63,72,5,'D');c.rect(4,70,72,3,'N')
    x=29+round(12*t);c.rect(x,19,46,43,'B');c.rect(x,19,46,6,'b');c.rect(x+5,29,23,22,'C')
    c.rect(x+9,32,11,11,'S');c.rect(x+9,32,11,4,'H');c.rect(x+8,43,13,8,'G')
    d=round(3*sin(t*2*pi));line(c,[(x+18,44),(x+24,36+d)],'S',3)
    c.rect(x+5,58,8,7,'K');c.rect(x+32,58,8,7,'K')
    c.rect(11,26,12,13,'E');c.rect(11,26,12,4,'h');c.rect(9,39,16,19,'P')
    line(c,[(22,42),(28,32),(29,23-d)],'E',4);line(c,[(13,58),(12,72)],'D',5);line(c,[(21,58),(22,72)],'D',5)
    c.outline();return c


def frame_excuse_me(f,n):
    c=Canvas();t=f/n
    # A person politely signals before passing between two others.
    for x,col in ((13,'B'),(67,'G')):
        c.rect(x-7,18,14,15,'S');c.rect(x-7,18,14,5,'H');c.rect(x-9,33,18,25,col)
        line(c,[(x-4,58),(x-4,73)],'D',5);line(c,[(x+4,58),(x+4,73)],'D',5)
    y=28-round(9*t);c.rect(34,y,13,13,'E');c.rect(34,y,13,4,'h');c.rect(32,y+13,17,21,'P')
    line(c,[(33,y+18),(26,y+9),(26,y+1)],'E',4);line(c,[(37,y+34),(34,y+46)],'D',5);line(c,[(44,y+34),(47,y+46)],'D',5)
    poly(c,[(32,3),(50,3),(54,8),(50,14),(42,14),(38,18),(38,14),(32,14)],'W');c.rect(36,7,3,3,'N');c.rect(43,7,3,3,'N')
    c.outline();return c


def frame_welcome(f,n):
    c=Canvas();t=f/n
    # Host opens a doorway and gestures warmly toward the interior.
    c.rect(44,7,30,66,'T');c.rect(49,12,20,55,'Y');c.rect(44,12,5,55,'H')
    draw_portrait(c,25,11,shirt='G',shirt_sh='g',hair='A',expr='neutral')
    line(c,[(16,42),(25,47),(34,42)],'K',3)
    d=round(4*sin(t*2*pi));line(c,[(37,60),(50,51),(61,48+d)],'S',6)
    poly(c,[(58,43+d),(67,45+d),(65,51+d),(58,53+d)],'S')
    c.outline();return c


GREETINGS={
 'hello':(frame_hello,'A smiling person greets the viewer with an open waving hand.'),
 'hi':(frame_hi,'Two friends greet each other with a casual high five.'),
 'hey':(frame_hey,'A speaker calls to catch another person\'s attention.'),
 'bye':(frame_bye,'A departing person waves while walking away.'),
 'goodbye':(frame_goodbye,'Two people exchange a farewell as a train departs.'),
 'excuse me':(frame_excuse_me,'A person politely requests space to pass between others.'),
 'welcome':(frame_welcome,'A smiling host opens a doorway and gestures invitingly inside.'),
}
