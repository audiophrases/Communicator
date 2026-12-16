"""Individual conversational reactions and affirmative expressions. Visual review pending."""
from generate_pixel_direct import Canvas,draw_portrait
from pixel_core_actions import poly,line
from math import sin,pi,cos


def frame_ah(f,n):
    c=Canvas();t=f/n
    # Recognition: a person suddenly understands an idea.
    draw_portrait(c,29,17,shirt='B',shirt_sh='b',hair='H',expr='neutral')
    c.rect(16,35,6,5,'K');c.rect(36,35,6,5,'K')
    if t<.3:
        line(c,[(22,48),(36,48)],'K',2)
    else:
        poly(c,[(22,47),(35,47),(38,52),(34,58),(23,58),(20,52)],'K');c.rect(25,53,8,3,'M')
    col='Y' if t>.3 else 'N'
    poly(c,[(53,12),(59,7),(68,7),(74,13),(74,23),(66,31),(66,36),(60,36),(60,31),(53,23)],col)
    c.rect(59,36,9,6,'D');c.rect(61,43,5,3,'n')
    if t>.3:line(c,[(50,6),(46,2)],'O',2);line(c,[(74,5),(78,2)],'O',2);line(c,[(76,21),(79,21)],'O',2)
    c.outline();return c


def frame_oh(f,n):
    c=Canvas();t=f/n
    # A mildly surprised expression reacts to a small dropped object.
    draw_portrait(c,30,9,shirt='C',shirt_sh='c',hair='A',expr='neutral')
    for x in (14,35):
        c.rect(x,26,10,8,'W');c.rect(x+5,28,4,5,'K')
        c.rect(x,22,10,2,'H')
    d=round(2*sin(t*2*pi));poly(c,[(25,40-d),(35,40-d),(39,45),(35,51+d),(25,51+d),(21,45)],'K');c.rect(27,46,6,3,'M')
    x=62;y=35+round(29*t)
    poly(c,[(x-7,y),(x-3,y-7),(x+5,y-7),(x+9,y),(x+5,y+7),(x-3,y+7)],'R')
    if t>.75:line(c,[(49,72),(75,72)],'N',2)
    c.outline();return c


def frame_wow(f,n):
    c=Canvas();t=f/n
    # An excited spectator admires a spectacular firework in the night sky.
    draw_portrait(c,27,28,shirt='P',shirt_sh='p',hair='h',expr='neutral')
    for x in (12,34):
        c.rect(x,45,10,8,'W');c.rect(x+5,46,4,5,'K')
    poly(c,[(19,58),(36,58),(38,64),(31,70),(23,68)],'K');c.rect(23,59,12,3,'W')
    x,y=54,22;r=7+round(14*sin(pi*t))
    for i in range(10):
        a=i*pi/5;xx=x+round(r*cos(a));yy=y+round(r*sin(a))
        line(c,[(x+round(5*cos(a)),y+round(5*sin(a))),(xx,yy)],('Y','R','C','M','O')[i%5],3)
    c.rect(x-3,y-3,7,7,'W');c.outline();return c


def frame_ok(f,n):
    c=Canvas();t=f/n
    # A hand makes a recognizable thumb-and-index OK gesture.
    poly(c,[(24,68),(22,49),(15,39),(12,30),(15,21),(22,17),(31,19),(38,27),(44,25),(47,7),(52,5),(56,10),(53,30),(58,12),(63,12),(66,17),(61,35),(67,23),(73,24),(75,30),(66,49),(56,60),(53,73)],'S')
    poly(c,[(24,23),(19,26),(19,32),(25,38),(33,33),(34,28),(29,23)],'K')
    poly(c,[(23,26),(22,30),(26,34),(30,31),(30,27)],'W')
    line(c,[(38,35),(46,40),(47,49)],'s',3);c.rect(25,68,29,7,'B')
    d=round(2*sin(t*2*pi));line(c,[(6,48+d),(10,52+d),(17,45+d)],'G',3)
    c.outline();return c


def frame_all_right(f,n):
    c=Canvas();t=f/n
    # A person checks an intact bicycle and confirms that everything is in order.
    for x in (18,61):
        line(c,[(x+round(14*cos(i*pi/12)),55+round(14*sin(i*pi/12))) for i in range(25)],'D',3)
        for a in (0,pi/2,pi/4,3*pi/4):line(c,[(x+round(12*cos(a)),55+round(12*sin(a))),(x-round(12*cos(a)),55-round(12*sin(a)))],'N',1)
    line(c,[(18,55),(33,34),(45,55),(18,55),(49,34),(61,55)],'B',3)
    line(c,[(49,34),(54,25),(63,25)],'D',3);c.rect(26,29,15,4,'H')
    p=min(1,t*2);x=29+round(23*p);line(c,[(22,13),(29,20),(x,20-round(17*p))],'G',4)
    c.outline();return c


def frame_yeah(f,n):
    c=Canvas();t=f/n
    # A casual affirmative nod accompanied by a friendly thumbs-up.
    d=round(3*sin(t*4*pi));draw_portrait(c,27,9+d,shirt='G',shirt_sh='g',hair='H',expr='neutral')
    line(c,[(18,41+d),(27,46+d),(36,41+d)],'K',3)
    poly(c,[(51,66),(49,44),(55,39),(59,27),(59,19),(64,17),(69,22),(67,36),(75,36),(77,43),(72,58),(66,66)],'E')
    line(c,[(60,43),(73,43)],'e',2);line(c,[(60,49),(71,49)],'e',2);line(c,[(60,55),(69,55)],'e',2)
    c.rect(51,64,16,8,'B');c.outline();return c

REACTIONS_SOCIAL={
 'ah':(frame_ah,'A face expresses recognition as an idea bulb lights up.'),
 'oh':(frame_oh,'A mildly surprised person reacts to a dropped object.'),
 'wow':(frame_wow,'An excited spectator admires an expanding colourful firework.'),
 'ok':(frame_ok,'A recognizable thumb-and-index OK hand gesture.'),
 'all right':(frame_all_right,'An intact bicycle receives a confirmation check after inspection.'),
 'yeah':(frame_yeah,'A friendly person nods and gives a casual thumbs-up.'),
}
